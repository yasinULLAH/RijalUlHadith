# -*- coding: utf-8 -*-
"""
Build the Hadith Books (Sahih Sitta) reader data for Rijal ul Hadith Pro.

Sources (read-only):
  ../islamicurdubooks-scraper/data/islamic_urdu_books.sqlite3   (catalog + chapters)
  ../islamicurdubooks-scraper/data/books/book-XX-<slug>.json.gz (hadith shards)

Outputs (books/):
  catalog.json            all selected books with chapters, a `default` flag
                          and the shard size (bytes)
  book-XX-<slug>.json.gz  hadith shards copied from the scraper export

The 6 canonical books (ids 1-6) are flagged `"default": true`; every other book
is `"default": false` and is only loaded when the user picks it in the app.

Run:
  python tools/build_hadith_books.py                 # all 58 books (6 default)
  python tools/build_hadith_books.py --books 1,2,3   # a custom selection
"""

import argparse
import gzip
import json
import os
import shutil
import sqlite3
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DB = os.path.join(ROOT, '..', 'islamicurdubooks-scraper', 'data', 'islamic_urdu_books.sqlite3')
DEFAULT_SRC = os.path.join(ROOT, '..', 'islamicurdubooks-scraper', 'data', 'books')
OUT_DIR = os.path.join(ROOT, 'books')
DEFAULT_BOOKS = 'all'
# Books always offered as "installed" in the app; the rest download on demand.
DEFAULT_IDS = {1, 2, 3, 4, 5, 6}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', default=DEFAULT_DB)
    ap.add_argument('--src', default=DEFAULT_SRC)
    ap.add_argument('--out', default=OUT_DIR)
    ap.add_argument('--books', default=DEFAULT_BOOKS, help='"all" or comma-separated book ids')
    ap.add_argument('--force', action='store_true', help='copy shards even if the target exists')
    args = ap.parse_args()

    if not os.path.exists(args.db):
        sys.exit('Database not found: ' + args.db)
    if not os.path.isdir(args.src):
        sys.exit('Shard folder not found: ' + args.src)
    os.makedirs(args.out, exist_ok=True)

    con = sqlite3.connect('file:' + args.db.replace('\\', '/') + '?mode=ro', uri=True)
    con.row_factory = sqlite3.Row

    all_books = list(con.execute("""
        SELECT id, display_order, slug, name_ar, name_en, author_ar, death_year_hijri, declared_hadiths
        FROM books ORDER BY display_order, id"""))

    if args.books.strip().lower() == 'all':
        selected = all_books
    else:
        ids = {int(x) for x in args.books.split(',') if x.strip()}
        selected = [b for b in all_books if b['id'] in ids]
    if not selected:
        sys.exit('No matching books')

    catalog_books = []
    copied = skipped = missing = 0
    total_bytes = 0

    for b in selected:
        name = 'book-%02d-%s.json.gz' % (b['id'], b['slug'])
        src = os.path.join(args.src, name)
        dst = os.path.join(args.out, name)
        count = con.execute('SELECT COUNT(*) FROM hadiths WHERE book_id=?', (b['id'],)).fetchone()[0]

        # Books with no scraped hadiths cannot be read in the app — skip them.
        if count <= 0:
            print('  skip empty: %s' % name)
            continue

        size = 0
        if os.path.exists(src):
            if args.force or not os.path.exists(dst) or os.path.getmtime(src) > os.path.getmtime(dst):
                shutil.copy2(src, dst)
                copied += 1
            else:
                skipped += 1
            size = os.path.getsize(dst) if os.path.exists(dst) else 0
            total_bytes += size
        else:
            missing += 1
            print('  missing shard:', name)

        # chapters: include only chapters that have hadiths
        chapters = []
        for c in con.execute("""
            SELECT ch.id, ch.chapter_no, ch.title_ar, ch.title_ur, ch.title_en,
                   COUNT(h.pk) AS n
            FROM chapters ch LEFT JOIN hadiths h ON h.chapter_id = ch.id
            WHERE ch.book_id = ?
            GROUP BY ch.id HAVING n > 0
            ORDER BY COALESCE(ch.chapter_no, 9999), ch.id""", (b['id'],)):
            chapters.append([
                c['id'], c['chapter_no'], c['title_ar'] or '', c['title_ur'] or '',
                c['title_en'] or '', c['n'],
            ])

        catalog_books.append({
            'id': b['id'],
            'slug': b['slug'],
            'name_ar': b['name_ar'] or '',
            'name_en': b['name_en'] or '',
            'author_ar': b['author_ar'] or '',
            'death': b['death_year_hijri'],
            'declared': b['declared_hadiths'] or 0,
            'count': count,
            'size': size,
            'default': b['id'] in DEFAULT_IDS,
            'shard': name,
            'chapters': chapters,
        })
        print('  book %2d %-38s hadiths=%-6d chapters=%-3d %s' % (
            b['id'], b['slug'], count, len(chapters),
            'default' if b['id'] in DEFAULT_IDS else 'optional'))

    catalog = {
        'version': 2,
        'generated': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'source': 'islamicurdubooks.com',
        'source_url': 'https://islamicurdubooks.com/',
        'book_count': len(catalog_books),
        'default_count': sum(1 for b in catalog_books if b['default']),
        'books': catalog_books,
    }
    tmp = os.path.join(args.out, 'catalog.json.tmp')
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(catalog, f, ensure_ascii=False, separators=(',', ':'))
    os.replace(tmp, os.path.join(args.out, 'catalog.json'))

    print('Done: %d books, copied=%d skipped=%d missing=%d, shards %.1f MB'
          % (len(catalog_books), copied, skipped, missing, total_bytes / 1048576))


if __name__ == '__main__':
    main()
