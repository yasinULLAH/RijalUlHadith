# -*- coding: utf-8 -*-
"""
Build alternate .AM datasets for the ?Select search scope from Maktaba Jibreel.

Outputs (project root):
  quran.AM    One record per ayah: Arabic + Urdu + English + Maarif tafsir excerpt
  seerat.AM   Seerah / Shama'il / Companions pages
  tareekh.AM  History pages (Tabari, Ibn Kathir, Ibn Khaldun ...)
  lughat.AM   Dictionaries & Qur'anic glossaries
  arabi.AM    Arabic originals (fiqh / language reference works)
  All.AM      Combined library (the four book scopes, size-capped)

Every record is one line:
  @@ <title / heading> | <text>

The "@@" prefix marks a document record; the app renders it as a readable
document instead of a narrator profile.

Run:
  python tools/build_alt_datasets.py
  python tools/build_alt_datasets.py --mj-root "D:/Maktaba Jibreel ..." --quran-budget-mb 12
"""

import argparse
import json
import os
import re
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_MJ = os.path.join(ROOT, '..', 'Maktaba Jibreel Andriod Version With Books and info')

CATEGORIES = {
    'seerat': ('seerah_dataset', 'seerah_books.jsonl', 9.0, 25),
    'tareekh': ('history_dataset', 'history_books.jsonl', 9.0, 20),
    'lughat': ('lughat_dataset', 'lughat_books.jsonl', 8.0, 12),
    'arabi': ('arabic_books_dataset', 'arabic_books_books.jsonl', 10.0, 14),
}

TAG_RE = re.compile(r'<[^>]{1,40}>')


def clean_text(s, max_chars):
    if not s:
        return ''
    s = TAG_RE.sub(' ', str(s))
    s = s.replace('..', '۔۔')
    s = re.sub(r'[\r\n\t]+', ' ', s)
    s = re.sub(r'\s{2,}', ' ', s).strip()
    if max_chars and len(s) > max_chars:
        cut = s[:max_chars]
        sp = cut.rfind(' ')
        s = cut[:sp] if sp > max_chars * 0.6 else cut
    return s


def write_records(path, records, budget_bytes):
    """Write records until the file reaches the byte budget; returns (count, bytes)."""
    total = 0
    count = 0
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        for header, text in records:
            line = '@@ ' + header + ' | ' + text + '\n'
            b = line.encode('utf-8')
            if total + len(b) > budget_bytes:
                break
            f.write(line)
            total += len(b)
            count += 1
    os.replace(tmp, path)
    return count, total


def iter_book_pages(mj_root, folder, filename, langs, min_text, min_avg, max_books, per_page_chars):
    """Yield (header, text) for pages of the largest text-rich books."""
    path = os.path.join(mj_root, folder, filename)
    if not os.path.exists(path):
        print('  missing dataset:', path)
        return
    books = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            try:
                d = json.loads(line)
            except Exception:
                continue
            if d.get('language') not in langs:
                continue
            tl = int(d.get('text_length') or 0)
            pages = int(d.get('total_pages_with_text') or 0)
            if tl < min_text or pages < 20:
                continue
            if pages and tl / pages < min_avg:
                continue
            books.append(d)
    books.sort(key=lambda b: int(b.get('text_length') or 0), reverse=True)
    selected = books[:max_books]
    print('  %s: %d text-rich books, using top %d' % (folder, len(books), len(selected)))
    for d in selected:
        title = (d.get('title') or '').strip()
        author = (d.get('author') or '').strip()
        head = title + ((' — ' + author) if author else '')
        for pg in (d.get('pages') or []):
            text = clean_text(pg.get('text'), per_page_chars)
            if len(text) < 120:
                continue
            yield (head + ' — صفحہ ' + str(pg.get('page', '')), text)


def build_quran(mj_root, out_path, budget_bytes, tafsir_chars):
    path = os.path.join(mj_root, 'quran_dataset', 'quran_parallel.jsonl')
    if not os.path.exists(path):
        print('  missing Qur\'an dataset:', path)
        return 0, 0

    def pick(d, keys):
        for k in keys:
            v = d.get(k)
            if v and (v.get('text') or '').strip():
                return v
        return None

    def recs():
        with open(path, encoding='utf-8') as f:
            for line in f:
                try:
                    d = json.loads(line)
                except Exception:
                    continue
                s = d.get('surah')
                a = d.get('ayah')
                name = d.get('surah_name') or ''
                if not s or not a:
                    continue
                tr = d.get('translations') or {}
                tf = d.get('tafsirs') or {}
                ur = pick(tr, ['2990', '2992', '2996'])
                en = pick(tr, ['3000', '2993', '3025'])
                taf = pick(tf, ['3021', '3048', '3031'])
                parts = []
                arabic = clean_text(d.get('arabic'), 1200)
                if arabic:
                    parts.append('عربی: ' + arabic)
                if ur:
                    parts.append('اردو (' + (ur.get('author') or 'ترجمہ') + '): ' + clean_text(ur.get('text'), 900))
                if en:
                    parts.append('English (' + (en.get('author') or 'translation') + '): ' + clean_text(en.get('text'), 900))
                if taf:
                    parts.append('تفسیر (' + (taf.get('author') or 'معارف القرآن') + '): ' + clean_text(taf.get('text'), tafsir_chars))
                header = 'قرآن کریم — سورۃ ' + name + ' (' + str(s) + ':' + str(a) + ')'
                if d.get('is_basmala'):
                    header += ' — بسم اللہ'
                yield (header, ' '.join(parts))

    count, total = write_records(out_path, recs(), budget_bytes)
    return count, total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mj-root', default=DEFAULT_MJ)
    ap.add_argument('--out', default=ROOT)
    ap.add_argument('--quran-budget-mb', type=float, default=13.0)
    ap.add_argument('--tafsir-chars', type=int, default=900)
    ap.add_argument('--per-page-chars', type=int, default=4000)
    ap.add_argument('--all-budget-mb', type=float, default=26.0)
    args = ap.parse_args()

    if not os.path.isdir(args.mj_root):
        sys.exit('Maktaba Jibreel folder not found: ' + args.mj_root)
    os.makedirs(args.out, exist_ok=True)
    t0 = time.time()

    if sys.stdout.encoding and 'utf' not in sys.stdout.encoding.lower():
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except Exception:
            pass

    print('Building quran.AM ...')
    qn, qb = build_quran(args.mj_root, os.path.join(args.out, 'quran.AM'),
                         int(args.quran_budget_mb * 1048576), args.tafsir_chars)
    print('  quran.AM: %d ayahs, %.1f MB' % (qn, qb / 1048576))

    generated = {}
    for key, (folder, filename, budget_mb, max_books) in CATEGORIES.items():
        print('Building %s.AM ...' % key)
        it = iter_book_pages(args.mj_root, folder, filename, {'ur', 'ar'}, 20000, 200, max_books, args.per_page_chars)
        count, total = write_records(os.path.join(args.out, key + '.AM'), it, int(budget_mb * 1048576))
        generated[key] = (count, total)
        print('  %s.AM: %d records, %.1f MB' % (key, count, total / 1048576))

    # All.AM = the four book scopes combined (no Qur'an, no duplicate titles)
    print('Building All.AM ...')

    def all_records():
        for key in ('seerat', 'tareekh', 'lughat', 'arabi'):
            folder, filename, _budget, max_books = CATEGORIES[key]
            yield from iter_book_pages(args.mj_root, folder, filename, {'ur', 'ar'}, 20000, 200, max_books, args.per_page_chars)

    ac, ab = write_records(os.path.join(args.out, 'All.AM'), all_records(), int(args.all_budget_mb * 1048576))
    print('  All.AM: %d records, %.1f MB' % (ac, ab / 1048576))

    # Size manifest: the PHP dev server serves .AM chunked (no Content-Length),
    # so the app uses this file for exact progress percentages.
    files = {}
    for name in ('quran.AM', 'seerat.AM', 'tareekh.AM', 'lughat.AM', 'arabi.AM', 'All.AM'):
        path = os.path.join(args.out, name)
        if os.path.exists(path):
            files[name] = os.path.getsize(path)
    manifest = {'generated': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'files': files}
    tmp = os.path.join(args.out, 'scopes.json.tmp')
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, ensure_ascii=False, separators=(',', ':'))
    os.replace(tmp, os.path.join(args.out, 'scopes.json'))
    print('  scopes.json: %d sizes' % len(files))

    print('Done in %.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
