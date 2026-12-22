# -*- coding: utf-8 -*-
"""
Build the Arabic Rijal / Jarh & Ta'dil module data for Rijal ul Hadith Pro.

Source (read-only):  ../islamicurdubooks-scraper/data/islamic_urdu_books.sqlite3
Also reads:          data.AM  (to link profiles to the app's 33k narrator records)

Outputs (rijal_ar/):
  meta.json            stats, book list, tabaqah list
  profiles.json.gz     34k Arabic narrator profiles (compact arrays)
  hadith_index.json.gz global hadith index -> [book_id, hadith_number]
  quotes_XX.json.gz    Jarh & Ta'dil quotes, sharded by rawy_id % 16
  edges_XX.json.gz     teachers/students, sharded by rawy_id % 16
  appear_XX.json.gz    hadith appearances (global indexes), sharded by rawy_id % 16

All payloads are gzip-compressed and read by the app with DecompressionStream.

Run:
  python tools/build_rijal_ar.py
  python tools/build_rijal_ar.py --db "C:/path/to/islamic_urdu_books.sqlite3"
"""

import argparse
import collections
import gzip
import json
import os
import re
import sqlite3
import sys
import time
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DB = os.path.join(ROOT, '..', 'islamicurdubooks-scraper', 'data', 'islamic_urdu_books.sqlite3')
DATA_AM = os.path.join(ROOT, 'data.AM')
OUT_DIR = os.path.join(ROOT, 'rijal_ar')
SHARDS = 16

FIELD_SPLIT_RE = re.compile(
    r"(والد۔|والد-|والدہ-|بھائی بہن-|بیویاں-|بچے-|ولادت-|وفات-|بجگہ-|جگہ-|کیسے-|قیام-|کنیت-|-طبعی وفات-|-طبعی وفات)"
)
USD_RE = re.compile(r"^([^\s]+(?:\s+[^\s]+){0,5}?)\s+((?:[بدعس]\s+){1,4})(.*)$")


def norm_ar(s):
    """Arabic normalization shared with the app's search engine."""
    if not s:
        return ""
    s = str(s)
    s = re.sub(r"[\u064B-\u065F\u0670\u06D6-\u06ED\u0610-\u061A\u0640\uFEFF\u200E\u200F]", "", s)
    s = re.sub(r"[أإآٱ]", "ا", s)
    s = re.sub(r"[ىيئ]", "ي", s)
    s = s.replace("ك", "ک")
    s = s.replace("ة", "ه").replace("ۃ", "ه").replace("ھ", "ه")
    s = s.replace("ؤ", "و")
    s = re.sub(r"[^\w\s\u0600-\u06FF]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def norm_en(s):
    if not s:
        return ""
    s = unicodedata.normalize("NFKD", str(s))
    s = "".join(ch for ch in s if not unicodedata.combining(ch)).lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def hijri_years(text):
    if not text:
        return []
    years = set()
    for m in re.finditer(r"(\d{1,4})\s*(?:هـ|ه\b|AH)", text):
        try:
            y = int(m.group(1))
        except ValueError:
            continue
        if 1 <= y <= 1500:
            years.add(y)
    return sorted(years)


def parse_data_am(path):
    """Parse data.AM exactly like the browser does (line index = record index)."""
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        content = f.read().replace("\ufeff", "")
    lines = [l for l in re.split(r"\r?\n", content) if l.strip()]
    out = []
    for idx, raw in enumerate(lines):
        clean = raw.strip()
        structured = (".." in clean) or ("وفات-" in clean) or ("قیام-" in clean) or ("والد۔" in clean)
        ar = en = kunyah = place = death = ""
        if structured:
            parts = FIELD_SPLIT_RE.split(clean)
            header = (parts[0] if parts else "").strip()
            if ".." in header:
                ar, en = header.split("..", 1)
            else:
                ar = header
            for j in range(1, len(parts), 2):
                tag = parts[j]
                val = (parts[j + 1] if j + 1 < len(parts) else "").strip()
                if tag == "کنیت-":
                    kunyah = val
                elif tag == "وفات-":
                    death = val
                elif tag in ("قیام-", "بجگہ-"):
                    place += " " + val
        else:
            m = USD_RE.match(clean)
            ar = (m.group(1) if m else " ".join(clean.split()[:4])).strip()
        out.append({
            "i": idx,
            "ar": ar.strip(),
            "en": en.strip(),
            "kunyah": kunyah.strip(),
            "place": place.strip(),
            "years": hijri_years(death),
        })
    return out


def name_variants(name):
    """Ordered (key, tier) variants used for matching Arabic names."""
    n = norm_ar(name)
    if not n:
        return []
    out = [(n, 5, "full")]
    base = re.split(r"[،,]", n)[0].strip()
    if base and base != n:
        out.append((base, 4, "base"))
    toks = base.split()
    if len(toks) >= 3:
        out.append((" ".join(toks[:3]), 2, "first3"))
    if len(toks) - 1 >= 2:
        out.append((" ".join(toks[:-1]), 1, "trim1"))
    if len(toks) - 2 >= 2:
        out.append((" ".join(toks[:-2]), 0, "trim2"))
    return out


def build_link_map(am_records, profiles):
    """Conservatively link scraper profiles to data.AM records."""
    am_index = collections.defaultdict(set)
    for rec in am_records:
        for key, _pts, _tier in name_variants(rec["ar"]):
            am_index[key].add(rec["i"])

    links = {}
    stats = collections.Counter()
    for p in profiles:
        variants = name_variants(p["name_short"] or p["name_full"] or "")
        if not variants:
            stats["no_name"] += 1
            continue
        cands = {}
        for key, pts, tier in variants:
            for ci in am_index.get(key, ()):
                cands[ci] = max(cands.get(ci, -99), pts)
        if not cands:
            stats["unmatched"] += 1
            continue

        years = hijri_years(p["death_text"])
        kun = norm_ar(p["kunyah"])
        res_tokens = set(norm_ar(p["residence"]).replace("،", " ").split()) if p["residence"] else set()

        scored = []
        for ci, pts in cands.items():
            rec = am_records[ci]
            score = pts
            if kun and rec["kunyah"] and norm_ar(rec["kunyah"]) == kun:
                score += 3
            if years and rec["years"] and any(abs(rec["years"][0] - y) <= 2 for y in years):
                score += 4
            if res_tokens:
                overlap = len(res_tokens & set(norm_ar(rec["place"]).replace("،", " ").split()))
                score += min(2, overlap)
            scored.append((score, ci, pts))
        scored.sort(reverse=True)
        best = scored[0]
        second = scored[1] if len(scored) > 1 else None
        if second and second[0] == best[0]:
            stats["ambiguous_tie"] += 1
            continue
        threshold = 4 if best[2] >= 4 else 6
        if best[0] < threshold:
            stats["low_score"] += 1
            continue
        links[p["rawy_id"]] = best[1]
        stats["linked"] += 1

    return links, stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=DEFAULT_DB)
    ap.add_argument("--data-am", default=DATA_AM)
    ap.add_argument("--out", default=OUT_DIR)
    ap.add_argument("--shards", type=int, default=SHARDS)
    args = ap.parse_args()

    if not os.path.exists(args.db):
        sys.exit("Database not found: " + args.db)
    if not os.path.exists(args.data_am):
        sys.exit("data.AM not found: " + args.data_am)

    t0 = time.time()
    os.makedirs(args.out, exist_ok=True)
    # Remove payloads from older uncompressed builds (keep meta.json).
    for name in os.listdir(args.out):
        if name.endswith(".json") and name != "meta.json":
            try:
                os.remove(os.path.join(args.out, name))
            except OSError:
                pass

    con = sqlite3.connect("file:" + args.db.replace("\\", "/") + "?mode=ro", uri=True)
    con.row_factory = sqlite3.Row

    print("Reading books ...")
    books = []
    book_by_id = {}
    for r in con.execute("SELECT id, slug, name_ar, name_en, death_year_hijri FROM books ORDER BY display_order, id"):
        row = [r["id"], r["slug"], r["name_ar"] or "", r["name_en"] or "", r["death_year_hijri"]]
        books.append(row)
        book_by_id[r["id"]] = row

    print("Reading profiles ...")
    profiles = []
    for r in con.execute("""
        SELECT rawy_id, name_short, name_full, kunyah, laqab, nasab, tabaqah, residence,
               death_text, country_of_death, kinship, travel_countries,
               rank_ibn_hajar, rank_dhahabi, narrations_count
        FROM narrator_profiles ORDER BY rawy_id"""):
        profiles.append({
            "rawy_id": r["rawy_id"],
            "name_short": (r["name_short"] or "").strip(),
            "name_full": (r["name_full"] or "").strip(),
            "kunyah": (r["kunyah"] or "").strip(),
            "laqab": (r["laqab"] or "").strip(),
            "nasab": (r["nasab"] or "").strip(),
            "tabaqah": (r["tabaqah"] or "").strip(),
            "residence": (r["residence"] or "").strip(),
            "death_text": (r["death_text"] or "").strip(),
            "country": (r["country_of_death"] or "").strip(),
            "kinship": (r["kinship"] or "").strip(),
            "travel": (r["travel_countries"] or "").strip(),
            "rank_ih": (r["rank_ibn_hajar"] or "").strip(),
            "rank_dh": (r["rank_dhahabi"] or "").strip(),
            "narrations": r["narrations_count"] or 0,
        })
    print("  profiles:", len(profiles))

    print("Reading data.AM for name linking ...")
    am_records = parse_data_am(args.data_am)
    print("  data.AM records:", len(am_records))
    links, link_stats = build_link_map(am_records, profiles)
    print("  link stats:", dict(link_stats))

    # hadith index (global) -> [book_id, number]
    print("Reading hadith index ...")
    hadith_index = []
    hadith_pk_to_idx = {}
    for r in con.execute("""
        SELECT pk, book_id, COALESCE(NULLIF(hadith_number,''), NULLIF(hadith_no,''), CAST(pk AS TEXT)) AS num
        FROM hadiths ORDER BY pk"""):
        hadith_pk_to_idx[r["pk"]] = len(hadith_index)
        hadith_index.append([r["book_id"], r["num"]])
    print("  hadiths:", len(hadith_index))
    write_json(os.path.join(args.out, "hadith_index.json.gz"), hadith_index, compact=True, gz=True)

    # Jarh & Ta'dil quotes
    print("Reading Jarh & Ta'dil ...")
    quote_map = collections.defaultdict(list)
    quote_rows = 0
    for r in con.execute("""
        SELECT rawy_id, tab_key, scholar_name, quote_text, citation
        FROM narrator_jarh_tadil ORDER BY rawy_id, position, id"""):
        quote_map[r["rawy_id"]].append([
            r["tab_key"] or "",
            r["scholar_name"] or "",
            r["quote_text"] or "",
            r["citation"] or "",
        ])
        quote_rows += 1
    print("  quote rows:", quote_rows, "profiles:", len(quote_map))

    # Teacher / student edges
    print("Reading teacher/student edges ...")
    edge_map = collections.defaultdict(lambda: {"t": [], "s": []})
    edge_rows = 0
    for r in con.execute("""
        SELECT rawy_id, relation_role, related_rawy_id, related_name
        FROM narrator_edges ORDER BY rawy_id, position, id"""):
        role = r["relation_role"] or ""
        key = "t" if role.startswith("teacher") or "استاذ" in role else "s"
        edge_map[r["rawy_id"]][key].append([r["related_rawy_id"], (r["related_name"] or "")[:120]])
        edge_rows += 1
    print("  edge rows:", edge_rows, "profiles:", len(edge_map))

    # Appearances: distinct narrator/hadith pairs, stored as global hadith indexes
    print("Reading isnad appearances (this can take a few minutes) ...")
    appear_map = collections.defaultdict(list)
    appear_pairs = 0
    for r in con.execute("""
        SELECT n.rawy_id AS rid, n.hadith_pk AS hp
        FROM hadith_isnad_nodes n
        WHERE COALESCE(n.rawy_id, 0) > 0
        GROUP BY n.rawy_id, n.hadith_pk"""):
        hi = hadith_pk_to_idx.get(r["hp"])
        if hi is None:
            continue
        appear_map[r["rid"]].append(hi)
        appear_pairs += 1
    print("  appearance pairs:", appear_pairs, "profiles:", len(appear_map))

    # profiles.json : array rows, fixed field order (see app's RA_FIELDS)
    # [rawy_id, name_short, kunyah, nasab, tabaqah, residence, death_text, country,
    #  kinship, travel, rank_ih, rank_dh, narrations, am, name_full, laqab,
    #  quotesCount, teachersCount, studentsCount, appearancesCount, deathYear]
    print("Writing profiles ...")
    prof_rows = []
    for p in profiles:
        rid = p["rawy_id"]
        edge = edge_map.get(rid)
        prof_rows.append([
            rid, p["name_short"], p["kunyah"], p["nasab"], p["tabaqah"],
            p["residence"], p["death_text"], p["country"], p["kinship"], p["travel"],
            p["rank_ih"], p["rank_dh"], p["narrations"], links.get(rid, -1), p["name_full"], p["laqab"],
            len(quote_map.get(rid, ())),
            len(edge["t"]) if edge else 0,
            len(edge["s"]) if edge else 0,
            len(appear_map.get(rid, ())),
            (hijri_years(p["death_text"]) or [0])[0],
        ])
    write_json(os.path.join(args.out, "profiles.json.gz"), {"p": prof_rows}, compact=True, gz=True)

    # Shard lazy payloads
    shards = max(1, args.shards)
    quote_buckets = [dict() for _ in range(shards)]
    edge_buckets = [dict() for _ in range(shards)]
    appear_buckets = [dict() for _ in range(shards)]
    for rid, rows in quote_map.items():
        quote_buckets[rid % shards][str(rid)] = rows
    for rid, obj in edge_map.items():
        edge_buckets[rid % shards][str(rid)] = {k: v for k, v in obj.items() if v}
    for rid, rows in appear_map.items():
        rows.sort()
        appear_buckets[rid % shards][str(rid)] = rows

    print("Writing shards ...")
    for i in range(shards):
        write_json(os.path.join(args.out, "quotes_%02d.json.gz" % i), quote_buckets[i], compact=True, gz=True)
        write_json(os.path.join(args.out, "edges_%02d.json.gz" % i), edge_buckets[i], compact=True, gz=True)
        write_json(os.path.join(args.out, "appear_%02d.json.gz" % i), appear_buckets[i], compact=True, gz=True)

    tabaqat = sorted({p["tabaqah"] for p in profiles if p["tabaqah"]})
    meta = {
        "version": 1,
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "islamicurdubooks.com scrape (SQLite) + data.AM name linking",
        "shards": shards,
        "counts": {
            "profiles": len(profiles),
            "profilesLinked": len(links),
            "quoteProfiles": len(quote_map),
            "quoteRows": quote_rows,
            "edgeProfiles": len(edge_map),
            "edgeRows": edge_rows,
            "appearanceProfiles": len(appear_map),
            "appearancePairs": appear_pairs,
            "books": len(books),
            "hadiths": len(hadith_index),
        },
        "linkStats": dict(link_stats),
        "books": books,
        "tabaqat": tabaqat,
    }
    write_json(os.path.join(args.out, "meta.json"), meta, compact=False)

    total = 0
    for name in os.listdir(args.out):
        total += os.path.getsize(os.path.join(args.out, name))
    print("Done in %.1fs — %d files, %.1f MB" % (time.time() - t0, len(os.listdir(args.out)), total / 1048576))


def write_json(path, obj, compact, gz=False):
    tmp = path + ".tmp"
    data = json.dumps(obj, ensure_ascii=False, separators=(",", ":") if compact else None,
                      indent=None if compact else 1).encode("utf-8")
    if gz:
        with open(tmp, "wb") as f:
            with gzip.GzipFile(filename="", mode="wb", fileobj=f, compresslevel=9, mtime=0) as gz_f:
                gz_f.write(data)
    else:
        with open(tmp, "wb") as f:
            f.write(data)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
