# -*- coding: utf-8 -*-
"""
Build compact web data for the Sahih Muslim module from the two Excel files.

Inputs (project root):
  - Hadith_SahihMuslim_CoreInfo.xlsx
  - Hadith_SahihMuslim_DetailsInfo_Sanad_Narrators.xlsx

Outputs (project root):
  - sahih_muslim.json          (unvocalized matn, books/sections, chains, narrator map)
  - sahih_muslim_tashkeel.json (vocalized matn array, loaded lazily by the UI)

Run:
  python tools/build_sahih_muslim.py
"""

import collections
import json
import os
import re
import sys
import unicodedata

import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE_XLSX = os.path.join(ROOT, "Hadith_SahihMuslim_CoreInfo.xlsx")
DETAILS_XLSX = os.path.join(ROOT, "Hadith_SahihMuslim_DetailsInfo_Sanad_Narrators.xlsx")
DATA_AM = os.path.join(ROOT, "data.AM")

OUT_MAIN = os.path.join(ROOT, "sahih_muslim.json")
OUT_TASHKEEL = os.path.join(ROOT, "sahih_muslim_tashkeel.json")

FIELD_SPLIT_RE = re.compile(
    r"(والد۔|والد-|والدہ-|بھائی بہن-|بیویاں-|بچے-|ولادت-|وفات-|بجگہ-|جگہ-|کیسے-|قیام-|کنیت-|-طبعی وفات-|-طبعی وفات)"
)
USD_RE = re.compile(r"^([^\s]+(?:\s+[^\s]+){0,5}?)\s+((?:[بدعس]\s+){1,4})(.*)$")


def load_sheet(path):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb.worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    header = [str(h).strip() if h is not None else "" for h in rows[0]]
    out = []
    for r in rows[1:]:
        d = dict(zip(header, r))
        # skip completely empty rows if any
        if all(v is None or str(v).strip() == "" for v in r):
            continue
        out.append(d)
    return out


def norm_ar(s):
    """Aggressive Arabic normalization for linking narrator names across datasets."""
    if not s:
        return ""
    s = str(s)
    s = re.sub(r"[\u064B-\u065F\u0670\u06D6-\u06ED\u0610-\u061A\u0640\uFEFF\u200E\u200F]", "", s)
    s = re.sub(r"[أإآٱ]", "ا", s)
    s = re.sub(r"[ىيئ]", "ي", s)
    s = s.replace("ك", "ک")
    s = s.replace("ة", "ه").replace("ۃ", "ه").replace("ه", "ه").replace("ھ", "ه")
    s = s.replace("ؤ", "و")
    s = re.sub(r"[^\w\s\u0600-\u06FF]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def norm_en(s):
    if not s:
        return ""
    s = str(s)
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = s.lower()
    s = s.replace("‘", "'").replace("’", "'").replace("`", "'")
    s = re.sub(r"\(\s*\d+\s*\)\s*$", "", s).strip()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def parse_data_am_lines():
    """Return parsed headers for every non-empty data.AM line (same indexing as the app)."""
    with open(DATA_AM, "r", encoding="utf-8", errors="replace") as f:
        content = f.read().replace("\ufeff", "")
    # IMPORTANT: match the browser exactly (text.split(/\\r?\\n/) + trim/filter).
    # Python's splitlines() also splits on \f, \v and other Unicode separators,
    # which would shift every record index after such a character.
    lines = [l for l in re.split(r"\r?\n", content) if l.strip()]
    recs = []
    for i, raw in enumerate(lines):
        clean = raw.replace("\uFEFF", "").strip()
        is_structured = (".." in clean) or ("وفات-" in clean) or ("قیام-" in clean) or ("والد۔" in clean)
        if is_structured:
            parts = FIELD_SPLIT_RE.split(clean)
            header = (parts[0] if parts else "").strip()
            if ".." in header:
                ar, en = header.split("..", 1)
            else:
                ar, en = header, ""
            recs.append({"idx": i, "type": "structured", "ar": ar.strip(), "en": en.strip()})
        else:
            m = USD_RE.match(clean)
            if m:
                ar = m.group(1).strip()
            else:
                ar = " ".join(clean.split()[:4])
            recs.append({"idx": i, "type": "usd", "ar": ar.strip(), "en": ""})
    return recs


def build_narrator_mapping(details):
    recs = parse_data_am_lines()
    by_ar = collections.defaultdict(list)
    for r in recs:
        key = norm_ar(r["ar"])
        if key:
            by_ar[key].append(r)

    # Gather mapped name candidates per narrator id
    ids = {}
    for row in details:
        try:
            nid = int(float(row["Narrator ID-Mapped"]))
        except Exception:
            continue
        info = ids.setdefault(nid, {"ar": collections.Counter(), "en": collections.Counter()})
        ar = str(row.get("Narrator Name-Mapped-Ar") or "").strip()
        en = str(row.get("Narrator Name-Mapped-En") or "").strip()
        if ar:
            info["ar"][ar] += 1
        if en and not re.fullmatch(r"B\d+_H\d+_S\d+_N\d+_O\d+", en):
            info["en"][en] += 1

    am_index = {}
    stats = collections.Counter()
    unresolved_examples = []

    for nid, info in sorted(ids.items()):
        if nid == 0:
            continue
        ar_main = info["ar"].most_common(1)[0][0] if info["ar"] else ""
        variants = {norm_ar(ar_main)}
        for part in re.split(r"[،,]", ar_main):
            if norm_ar(part):
                variants.add(norm_ar(part))
        variants.discard("")

        candidates = []
        for v in variants:
            for r in by_ar.get(v, []):
                if r not in candidates:
                    candidates.append(r)
        match_kind = "exact"

        if not candidates:
            match_kind = "prefix"
            for v in variants:
                if len(v) < 4:
                    continue
                for key, arr in by_ar.items():
                    if len(key) < 4:
                        continue
                    if key.startswith(v) or v.startswith(key):
                        for r in arr:
                            if r not in candidates:
                                candidates.append(r)

        if len(candidates) > 1:
            en_variants = set()
            for en in info["en"]:
                ne = norm_en(en)
                if ne:
                    en_variants.add(ne)
            filtered = [r for r in candidates if norm_en(r["en"]) and norm_en(r["en"]) in en_variants]
            if filtered:
                candidates = filtered
                match_kind += "+en"
            else:
                # Prefer structured records over Usd al-Ghabah when still ambiguous
                structured = [r for r in candidates if r["type"] == "structured"]
                if structured:
                    candidates = structured
                    match_kind += "+struct"

        if candidates:
            # final tiebreak: longest raw record (usually richer structured profile) then lowest idx
            chosen = candidates[0]
            if len(candidates) > 1:
                # Prefer exact ar match over prefix
                exacts = [r for r in candidates if norm_ar(r["ar"]) in variants]
                pool = exacts if exacts else candidates
                chosen = pool[0]
                stats["ambiguous_multi"] += 1
            am_index[nid] = chosen["idx"]
            stats[match_kind] += 1
        else:
            am_index[nid] = -1
            stats["unresolved"] += 1
            if len(unresolved_examples) < 10:
                unresolved_examples.append((nid, ar_main))

    return ids, am_index, stats, unresolved_examples, recs


def main():
    if not os.path.exists(CORE_XLSX) or not os.path.exists(DETAILS_XLSX):
        sys.exit("Excel files not found in project root.")
    if not os.path.exists(DATA_AM):
        sys.exit("data.AM not found in project root.")

    core = load_sheet(CORE_XLSX)
    details = load_sheet(DETAILS_XLSX)

    print(f"Loaded core rows: {len(core)}, details rows: {len(details)}")

    # ---- Books (57) ----
    books_by_no = {}
    for r in core:
        ch = int(float(r["ChapterNo"]))
        if ch not in books_by_no:
            books_by_no[ch] = [
                str(r.get("ChapterTitleAr") or "").strip(),
                str(r.get("ChapterTitleEn") or "").strip(),
            ]
    # Some blank-text rows have missing English chapter title; fill from other rows
    for r in core:
        ch = int(float(r["ChapterNo"]))
        en = str(r.get("ChapterTitleEn") or "").strip()
        if en and not books_by_no[ch][1]:
            books_by_no[ch][1] = en
    max_book = max(books_by_no)
    books = []
    for n in range(1, max_book + 1):
        ar, en = books_by_no.get(n, ["", ""])
        # strip redundant trailing ' - كتاب ...' from English title? preserve original
        books.append([ar, en])

    # ---- Sections (chapter:unit) in order ----
    sections_map = {}
    section_order = []
    for r in core:
        ch = int(float(r["ChapterNo"]))
        un = int(float(r["UnitNo"]))
        key = f"{ch}:{un}"
        title = str(r.get("UnitTitleAr") or "").strip()
        if key not in sections_map:
            sections_map[key] = title
            section_order.append(key)
        elif not sections_map[key] and title:
            sections_map[key] = title
    sections = []
    for key in section_order:
        ch_s, un_s = key.split(":")
        sections.append([int(ch_s), int(un_s), sections_map[key]])

    # ---- Hadiths (index = HadithNo - 1; verify sequential) ----
    core_sorted = sorted(core, key=lambda r: int(float(r["HadithNo"])))
    hadiths = []
    tashkeel = []
    for r in core_sorted:
        ch = int(float(r["ChapterNo"]))
        un = int(float(r["UnitNo"]))
        ghair = str(r.get("HadithText_GhairMushakkal") or "").strip()
        mush = str(r.get("HadithText_Mushakkal") or "").strip()
        hadiths.append([ch, un, ghair])
        tashkeel.append(mush)
    # ensure HadithNo is sequential 1..N
    hnos = [int(float(r["HadithNo"])) for r in core_sorted]
    if hnos != list(range(1, len(hnos) + 1)):
        print("WARNING: HadithNo is not sequential 1..N; mapping hadithNo -> index may differ")

    # ---- Narrators + chains ----
    id_info, am_index, map_stats, unresolved_examples, am_recs = build_narrator_mapping(details)
    print("Narrator mapping stats:", dict(map_stats))
    if unresolved_examples:
        print("Unresolved examples:", unresolved_examples[:5])

    # group details by hadith -> sanad -> order
    by_hadith = collections.defaultdict(lambda: collections.defaultdict(list))
    unmapped_names = []
    unmapped_index = {}
    chain_rows = 0
    for r in details:
        try:
            hno = int(float(r["HadithNo"]))
            sano = int(float(r["SanadNo"]))
            order = int(float(r["Order"]))
            nid = int(float(r["Narrator ID-Mapped"]))
        except Exception:
            continue
        chain_rows += 1
        if nid == 0:
            raw_name = str(r.get("Narrator Name") or "").strip()
            if raw_name not in unmapped_index:
                unmapped_index[raw_name] = len(unmapped_names)
                unmapped_names.append(raw_name)
            ref = -(unmapped_index[raw_name] + 1)
        else:
            ref = nid
        by_hadith[hno][sano].append((order, ref))

    chains = []
    total_sanads = 0
    for hno in range(1, len(hadiths) + 1):
        sanads_for_h = []
        for sano in sorted(by_hadith.get(hno, {})):
            entries = sorted(by_hadith[hno][sano], key=lambda x: x[0])
            sanads_for_h.append([ref for _, ref in entries])
            total_sanads += 1
        chains.append(sanads_for_h)

    # Narrator display table: id string -> [ar, en, amIdx]
    narrators = {}
    for nid, info in sorted(id_info.items()):
        if nid == 0:
            continue
        ar = info["ar"].most_common(1)[0][0] if info["ar"] else ""
        en = info["en"].most_common(1)[0][0] if info["en"] else ""
        en = re.sub(r"\s*\(\s*\d+\s*\)\s*$", "", en).strip()
        narrators[str(nid)] = [ar, en, int(am_index.get(nid, -1))]

    payload = {
        "version": 1,
        "source": "Hadith_SahihMuslim_CoreInfo.xlsx + Hadith_SahihMuslim_DetailsInfo_Sanad_Narrators.xlsx",
        "stats": {
            "hadiths": len(hadiths),
            "books": len(books),
            "sections": len(sections),
            "sanads": total_sanads,
            "narrators": len(narrators),
            "chainRows": chain_rows,
            "blankMatn": sum(1 for x in hadiths if not x[2]),
        },
        "books": books,
        "sections": sections,
        "hadiths": hadiths,
        "chains": chains,
        "narrators": narrators,
        "unmapped": unmapped_names,
    }

    with open(OUT_MAIN, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
    with open(OUT_TASHKEEL, "w", encoding="utf-8") as f:
        json.dump(tashkeel, f, ensure_ascii=False, separators=(",", ":"))

    print(f"Wrote {OUT_MAIN}: {os.path.getsize(OUT_MAIN) / 1024:.0f} KB")
    print(f"Wrote {OUT_TASHKEEL}: {os.path.getsize(OUT_TASHKEEL) / 1024:.0f} KB")
    print("Payload stats:", payload["stats"])
    print("Mapped narrator ids:", len(narrators), "with data.AM index:", sum(1 for v in narrators.values() if v[2] >= 0))
    print("Unmapped raw names:", len(unmapped_names))


if __name__ == "__main__":
    main()
