# -*- coding: utf-8 -*-
"""
Build enrichment data for the existing Sahih Muslim module (Excel-based).

Inputs:
  Hadith_SahihMuslim_CoreInfo.xlsx                    (Excel hadith numbering)
  sahih_muslim.json                                   (app narrator names -> nid)
  ../islamicurdubooks-scraper/data/...sqlite3         (grading, takhreej, Urdu, relations, profiles)

Output:
  sahih_muslim_extra.json.gz

Content:
  map[]   one entry per Excel hadith index -> scraped pk (0 if unmatched)
  x{}     scraped pk -> [grading, takhreej, urdu[[translator,text]], relCount, rels[[book,num,grade,sim,isTakhreej]]]
  books{} referenced book id -> Arabic name
  narr{}  Excel narrator id -> Arabic Rijal rawy_id (conservative name match)

Run:
  python tools/build_sm_extra.py
"""

import collections
import gzip
import json
import os
import re
import sqlite3
import sys
import time

import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, '..', 'islamicurdubooks-scraper', 'data', 'islamic_urdu_books.sqlite3')
CORE = os.path.join(ROOT, 'Hadith_SahihMuslim_CoreInfo.xlsx')
SM = os.path.join(ROOT, 'sahih_muslim.json')
OUT = os.path.join(ROOT, 'sahih_muslim_extra.json.gz')


def norm_ar(s):
    if not s:
        return ''
    s = str(s)
    s = re.sub(r'[\u064B-\u065F\u0670\u06D6-\u06ED\u0610-\u061A\u0640\uFEFF\u200E\u200F]', '', s)
    s = re.sub(r'[أإآٱ]', 'ا', s)
    s = re.sub(r'[ىيئ]', 'ي', s)
    s = s.replace('ك', 'ک').replace('ة', 'ه').replace('ۃ', 'ه').replace('ھ', 'ه').replace('ؤ', 'و')
    s = re.sub(r'[^\w\s\u0600-\u06FF]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()


def variants(name):
    n = norm_ar(name)
    out = []
    if not n:
        return out
    out.append(n)
    base = re.split(r'[،,]', n)[0].strip()
    if base and base != n:
        out.append(base)
    toks = base.split()
    if len(toks) >= 3:
        out.append(' '.join(toks[:3]))
    return out


def short(s, limit):
    if not s:
        return ''
    s = re.sub(r'\s+', ' ', str(s)).strip()
    return s if len(s) <= limit else s[:limit].rstrip() + '…'


def main():
    if not os.path.exists(DB):
        sys.exit('DB not found: ' + DB)
    con = sqlite3.connect('file:' + DB.replace('\\', '/') + '?mode=ro', uri=True)
    con.row_factory = sqlite3.Row

    print('Loading Excel numbering ...')
    ws = openpyxl.load_workbook(CORE, read_only=True, data_only=True).worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    hdr = [str(h).strip() if h else '' for h in rows[0]]
    recs = [dict(zip(hdr, r)) for r in rows[1:] if any(v not in (None, '') for v in r)]
    print('  rows:', len(recs))

    print('Indexing scraped Sahih Muslim (book 2) ...')
    scraped = {}
    for r in con.execute("""SELECT pk, hadith_no, hadith_number, grading, takhreej
                            FROM hadiths WHERE book_id=2"""):
        if r['hadith_no'] is not None:
            scraped.setdefault(int(r['hadith_no']), r)
        if r['hadith_number']:
            try:
                scraped.setdefault(int(str(r['hadith_number']).strip()), r)
            except ValueError:
                pass

    mapping = []
    mapped = 0
    extras = {}
    books = {}
    for rec in recs:
        try:
            no = int(float(rec['HadithNo']))
        except Exception:
            no = None
        s = scraped.get(no) if no else None
        if not s:
            mapping.append(0)
            continue
        t0 = time.time()
        pk = s['pk']
        mapping.append(pk)
        mapped += 1
        if pk in extras:
            continue
        ur = []
        for t in con.execute("""SELECT translator, text FROM translations
                                WHERE hadith_pk=? AND language='ur'
                                ORDER BY position, id LIMIT 2""", (pk,)):
            ur.append([short(t['translator'], 120), short(t['text'], 1400)])
        rel_count = con.execute("SELECT COUNT(*) FROM hadith_relations WHERE source_hadith_pk=?", (pk,)).fetchone()[0]
        rels = []
        for rr in con.execute("""SELECT target_book_id, target_hadith_number, grading, similarity_pct,
                                        is_takhreej, target_book_name
                                 FROM hadith_relations WHERE source_hadith_pk=?
                                 ORDER BY position, id LIMIT 3""", (pk,)):
            rels.append([
                rr['target_book_id'], short(rr['target_hadith_number'], 40),
                short(rr['grading'], 40), rr['similarity_pct'], 1 if rr['is_takhreej'] else 0,
            ])
            if rr['target_book_id']:
                books[rr['target_book_id']] = rr['target_book_name'] or ''
        extras[pk] = [
            short(s['grading'], 900), short(s['takhreej'], 1800), ur, rel_count, rels,
        ]

    # Referenced book names (fill missing from books table)
    for b in con.execute('SELECT id, name_ar FROM books'):
        if b['id'] in books and not books[b['id']]:
            books[b['id']] = b['name_ar'] or ''

    print('Mapped hadiths:', mapped, '/', len(recs), '| extras:', len(extras))

    print('Matching Sahih Muslim narrators to Arabic Rijal profiles ...')
    profiles = list(con.execute('SELECT rawy_id, name_short, name_full FROM narrator_profiles'))
    idx = collections.defaultdict(set)
    for p in profiles:
        for name in (p['name_short'], p['name_full']):
            for k in variants(name)[:2]:
                idx[k].add(p['rawy_id'])
    sm = json.load(open(SM, encoding='utf-8'))
    narr_links = {}
    stats = collections.Counter()
    for nid, info in sm.get('narrators', {}).items():
        name = (info[0] or '')
        cands = set()
        for k in variants(name):
            if k in idx:
                cands = idx[k]
                break
        if len(cands) == 1:
            narr_links[nid] = next(iter(cands))
            stats['linked'] += 1
        elif len(cands) > 1:
            stats['ambiguous'] += 1
        else:
            stats['unmatched'] += 1
    print('  narrator links:', dict(stats))

    payload = {
        'v': 1,
        'count': len(recs),
        'map': mapping,
        'x': {str(k): v for k, v in extras.items()},
        'books': {str(k): v for k, v in books.items()},
        'narr': narr_links,
    }
    raw = json.dumps(payload, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    tmp = OUT + '.tmp'
    with open(tmp, 'wb') as f:
        with gzip.GzipFile(filename='', mode='wb', fileobj=f, compresslevel=9, mtime=0) as g:
            g.write(raw)
    os.replace(tmp, OUT)
    print('Wrote %s — %.1f MB raw, %.1f MB gzip' % (OUT, len(raw) / 1048576, os.path.getsize(OUT) / 1048576))


if __name__ == '__main__':
    main()
