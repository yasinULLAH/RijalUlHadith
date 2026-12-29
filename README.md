# رجال الحدیث — Rijal ul Hadith Pro

> **Advanced Hadith Narrator & Sahabah Encyclopedia with Urdu / Arabic / English Regex Search, Interactive Genealogy Explorer, and Isnad Mu'asarah (Contemporary Overlap) Comparator.**
>
> **ایک جدید ترین حدیث راویوں اور صحابہ کرام کا انسائیکلوپیڈیا — اردو، عربی اور انگریزی میں دقیق تلاش، خاندانی نسب کا انٹرایکٹیو نقشہ، اور راویوں کی معاصرت کا موازنہ۔**

[![PWA Ready](https://img.shields.io/badge/PWA-Ready-047857)](manifest.webmanifest)
[![Offline](https://img.shields.io/badge/Offline-100%25%20Full%20Data-0d9488)](sw.js)
[![Live APK](https://img.shields.io/badge/Android-Live%20APK%20(Recommended)-047857?logo=android&logoColor=white)](https://github.com/yasinULLAH/RijalUlHadith/releases/latest/download/RijalUlHadith-live.apk)
[![Offline APK](https://img.shields.io/badge/Android-Offline%20APK-3DDC84?logo=android&logoColor=white)](https://github.com/yasinULLAH/RijalUlHadith/releases/latest)
[![Windows EXE](https://img.shields.io/badge/Windows-Portable%20EXE-0078D6?logo=windows&logoColor=white)](https://github.com/yasinULLAH/RijalUlHadith/releases/latest/download/RijalUlHadith-portable.exe)
[![Records](https://img.shields.io/badge/Records-33%2C018-b45309)](data.AM)
[![Languages](https://img.shields.io/badge/Languages-اردو%20%7C%20English-047857)](#-language-support)

## Direct Downloads (Android Live APK, Offline APK & Windows Portable EXE)

Built automatically via GitHub Actions (`.github/workflows/build-release.yml`) with permanent release signing, `zipalign` + `apksigner` verification, and `SHA256SUMS.txt` on every release.

| Variant | Direct Download | Notes |
|---|---|---|
| **Android — Live APK** *(Recommended)* | **[Download RijalUlHadith-live.apk](https://github.com/yasinULLAH/RijalUlHadith/releases/latest/download/RijalUlHadith-live.apk)** | Thin WebView APK — install once and forget, needs internet only for the first launch, then works offline and updates itself from the web. |
| **Android — Offline APK** | **[Get Latest Offline APK](https://github.com/yasinULLAH/RijalUlHadith/releases/latest)** (`RijalUlHadith-v<version>-offline.apk`) | Full app and complete dataset inside the file (`data.AM`, all 48 `rijal_ar/` shards, Sahih Muslim, all 55 Hadith books & alternate `.AM` scopes). Works with zero internet forever; install newer releases to update (your data is kept). |
| **Windows — Portable EXE** | **[Download RijalUlHadith-portable.exe](https://github.com/yasinULLAH/RijalUlHadith/releases/latest/download/RijalUlHadith-portable.exe)** | Single portable EXE for Windows — no installer, runs offline from any folder or USB stick (`F11` / `Alt+Enter` toggles fullscreen). |
| **All Releases & Checksums** | [View Releases & SHA256SUMS.txt](https://github.com/yasinULLAH/RijalUlHadith/releases) | Auto-versioned releases with changelogs and SHA-256 verification hashes. |

> **Which Android APK should I pick?**
> - **Live APK** is the recommended daily driver (tiny download, self-updating via Service Worker, works offline after the first load). Note: GitHub Pages caches assets for ~10 minutes — if an update is not visible yet, fully close and reopen the app once.
> - **Offline APK** is for frozen/archived deployments or devices that will never see the internet.
> - **Data separation between variants:** Both APKs are signed with the same permanent keystore so each updates itself cleanly over its own older versions. However, the Live APK uses a separate Android package ID (`.live`) so both can be installed side by side — **saved data (bookmarks, notes, caches) is NOT shared between the Offline APK and Live APK**. Use **Tools → Export / Import JSON Backup** inside the app when switching variants.
> - **OEM installer tip (e.g., Infinix XOS):** If Android's installer hangs on *"Installing..."* for a valid signed APK, temporarily disabling **Google Play Protect** during installation resolves it.

---

## Table of Contents

1. [What Is This App?](#1-what-is-this-app)
2. [Key Highlights](#2-key-highlights)
3. [Running the App](#3-running-the-app)
4. [Project Structure](#4-project-structure)
5. [Database & Data Format](#5-database--data-format)
6. [Search Engine](#6-search-engine)
7. [Module 1 — Search (تلاش)](#7-module-1--search-تلاش)
8. [Module 2 — Explore & Analytics (دریافت)](#8-module-2--explore--analytics-دریافت)
9. [Module 3 — Compare & Isnad Mu'asarah (موازنہ)](#9-module-3--compare--isnad-muasarah-موازنہ)
10. [Module 4 — Saved, Notes & History (محفوظ)](#10-module-4--saved-notes--history-محفوظ)
11. [Narrator Detail Sheet](#11-narrator-detail-sheet)
12. [Module 5 — Tools & Settings (ٹولز)](#12-module-5--tools--settings-ٹولز)
13. [Companion Dictionaries](#13-companion-dictionaries)
14. [Themes, Typography & Language Support](#14-themes-typography--language-support)
15. [Offline, PWA & Data Management](#15-offline-pwa--data-management)
16. [Extra Pages](#16-extra-pages)
17. [Keyboard Shortcuts](#17-keyboard-shortcuts)
18. [Tech Stack](#18-tech-stack)
19. [Privacy & Security](#19-privacy--security)
20. [Troubleshooting](#20-troubleshooting)
21. [Complete Urdu Documentation (اردو میں مکمل رہنمائی)](#اردو-میں-مکمل-رہنمائی)
22. [Credits](#credits)

---

## 1. What Is This App?

**Rijal ul Hadith Pro** is a mobile-first, offline-capable web application (PWA) for studying the narrators of Hadith (*Rijal al-Hadith* / *Asma al-Rijal*) and the Companions (*Sahabah*). It is built as a single-page studio that lets a researcher:

- Search **33,018 records** in Arabic, Urdu, and English using both plain queries and powerful Urdu **regex operators** (`۔ ، / & ' ٪` and more).
- Filter results by record type, death century (AH era), manner of death (martyr / natural), city of residence, and search-field scope.
- Open a rich **Narrator Detail** sheet with genealogy, dates, cities, teacher/method, classical source sigla, personal research notes, citation copy, and share.
- **Compare** up to 3 narrators side-by-side and calculate chronological **Mu'asarah** (contemporary overlap) and shared cities.
- Explore **analytics**: KPI cards, a daily/featured narrator spotlight, quick collections, a century distribution chart, and top centers of Hadith.
- Save **bookmarks**, write **research notes**, review **search history**, and **back up / restore** all personal research as JSON.
- Study the **Arabic rijal corpus**: 34,109 Arabic narrator profiles with Jarh & Ta'dil quotes, tabaqat, Ibn Hajar / Dhahabi ranks, teacher/student links, and isnad appearances across 58 hadith books.
- Work **offline** after the first load through IndexedDB caching and a service worker, with 4 visual themes, adjustable Arabic/Urdu font size and script style, and an Urdu/English interface toggle.

The application has **no backend and no login**. Every record is stored in the local `data.AM` file; personal research data (bookmarks, notes, history) is stored only in the browser on the user's device.

---

## 2. Key Highlights

| Area | What you get |
|---|---|
| **Data** | 33,018 entries in `data.AM` — 25,251 structured narrator profiles + 7,767 *Usd al-Ghabah* classical biographies; 317 martyrs identified; 55 rich records embedded as an instant preview |
| **Search** | Live search (180 ms debounce), plain text, regex operators, AND (`&`) / OR (`/`) logic, order-independent AND, diacritic/harakat ignoring, English→Urdu dictionary, synonyms, exact-word matching |
| **Sahih Muslim** | 7,748 hadiths across 57 books and 1,353 chapters, with 14,155 isnad chains; clickable narrator chains, Tashkeel toggle, matn/narrator search, and narrator-detail appearance links — plus grading, takhreej, Urdu translations and cross-references for 7,563 hadiths |
| **Arabic Rijal (new)** | 34,109 Arabic narrator profiles, 180,868 Jarh & Ta'dil quotes with citations, Ibn Hajar / Dhahabi ranks, tabaqat, 295,874 teacher/student links, and 6.33M isnad appearances across all 58 hadith books |
| **Hadith Books (new)** | Sahih Sitta reader — 36,270 hadiths across Bukhari, Muslim, Abu Dawud, Tirmidhi, Nasa'i and Ibn Majah, with Arabic (tashkeel toggle), Urdu translations, takhreej, grading, and chain narrators linked to the Arabic Rijal profiles. **49 further collections** (Muwatta Malik, Musnad Ahmad, Riyad al-Salihin, Bulugh al-Maram, Mishkat, Adab al-Mufrad, …) are listed and load **on demand only** — nothing extra is downloaded until you pick a book |
| **Alternate scopes (new)** | `?Select` mode now has real data: Qur'an (6,236 ayahs — Arabic + Urdu + English + Maarif tafsir), Seerah, History, Dictionaries and Arabic books |
| **Filters** | Record type, death-century era (6 ranges), manner of death, 9 city facets, search scope (all / name / family / geo), secondary refinement inside results |
| **Sorting** | Relevance, shortest, death year ascending, death year descending, alphabetical |
| **Discovery** | Random featured narrators, daily narrator spotlight, 8 curated quick collections, clickable family tree, clickable city pills |
| **Comparison** | Up to 3 narrators side-by-side, pairwise contemporary-overlap estimate, shared cities, demo comparison |
| **Research tools** | Bookmarks, auto-saving notes per narrator, search history (last 25), JSON backup & restore, export up to 500 result records to TXT |
| **Analytics** | 4 KPI cards, Chart.js century bar chart, top 14 cities of Hadith |
| **UI/UX** | 4 themes (Daylight, Compact, Soft Neumorphism, Night), 85–140% font scale, 3 script fonts, Urdu/English toggle with RTL/LTR, fullscreen, mobile bottom nav + desktop side rail, bottom sheets, toasts, confirmation modal, desktop horizontal scrolling for every chip row (chapters, options, sections) |
| **Offline/PWA** | IndexedDB dataset cache, service worker app-shell cache, installable manifest, graceful fallback file picker when `data.AM` cannot be fetched |
| **Data formats** | Newline-delimited or `--1--`-delimited records; local `data.AM` (or `.am`, `.txt`, `.json`) upload; optional alternate databases in `?Select` mode |

---

## 3. Running the App

### Option 0 — Standalone Apps (Live APK / Offline APK / Portable EXE — Easiest)
- **Android Live APK *(Recommended)*:** [RijalUlHadith-live.apk](https://github.com/yasinULLAH/RijalUlHadith/releases/latest/download/RijalUlHadith-live.apk) — install once, needs internet only for the first launch, works offline afterwards and updates itself from GitHub Pages.
- **Android Offline APK:** [Latest Offline APK](https://github.com/yasinULLAH/RijalUlHadith/releases/latest) (`RijalUlHadith-v<version>-offline.apk`) — full app and complete dataset built in; works with zero internet forever.
- **Windows Portable EXE:** [RijalUlHadith-portable.exe](https://github.com/yasinULLAH/RijalUlHadith/releases/latest/download/RijalUlHadith-portable.exe) — single portable file, no install needed, works offline from any folder or USB stick.

All builds are generated automatically by GitHub Actions (`.github/workflows/build-release.yml`). Both APKs are signed with the same permanent keystore so each updates itself cleanly in place. Note that `.live` is a separate Android package ID, so data is not shared between the Offline APK and Live APK (use JSON backup Export/Import to move notes and bookmarks).

### Option A — Quick local preview
1. Keep all files in the same folder.
2. Open `index.html` in any modern browser.
3. The app loads **55 embedded preview narrators** instantly. To load the full 33,018 records, click **Load data.AM (33k+)** in the banner and pick the `data.AM` file from the folder.

### Option B — Local web server (recommended)
Serve the folder over HTTP/HTTPS (for example with any static server). On first load the app will:
1. Show the embedded preview immediately.
2. Check the IndexedDB cache for `data.AM`.
3. Stream `data.AM` with a live progress bar, parse it, and cache it for offline use.
4. Show the toast `مکمل ڈیٹابیس لوڈ ہو گیا (33,018 راوی)`.

### Option C — Hosting / PWA install
Deploy the folder to any static host (GitHub Pages, Netlify, Vercel, etc.). Open it once with internet. On Chrome/Edge/Android the browser can **Install app**; the service worker (`sw.js`) caches the app shell and the dataset is kept in IndexedDB for offline use.

> **Note:** Companion dictionaries (`eng_ur_db.js`, `fatawa.js`) and the optional alternate databases load only when served over HTTP/HTTPS. Over `file://` the built-in fallback dictionaries are used.

---

## 4. Project Structure

| File | Role |
|---|---|
| `index.html` | The entire application: styles, markup, i18n strings, embedded 55-record preview, and the core engine (parser, search compiler, UI, storage) |
| `data.AM` | Full database — 33,018 narrator records (~7.2 MB UTF-8, line-delimited) |
| `sahih_muslim.json` | Generated Sahih Muslim dataset — 7,748 hadiths, 57 books, 1,353 chapters, 14,155 chains, 1,996 mapped narrators (~5.3 MB) |
| `sahih_muslim_tashkeel.json` | Lazy-loaded vocalized (Tashkeel) matn array for the Sahih Muslim reader (~7.4 MB) |
| `sahih_muslim_extra.json.gz` | Enrichment for the Sahih Muslim reader: grading, takhreej, Urdu translations, cross-references and narrator links (1.8 MB gzip) |
| `tools/build_sm_extra.py` | Builder for the Sahih Muslim enrichment pack |
| `rijal_ar/` | Arabic Rijal pack (gzip JSON): 34,109 profiles, Jarh & Ta'dil quotes, teacher/student edges, isnad appearances, book list, hadith index, and 68,909 verified English name transliterations (`names_en.json.gz`) |
| `books/` | Hadith Books pack: `catalog.json` (all books with a `default` flag and shard size) plus per-book gzip shards. The 6 canonical books are bundled/installed; the other collections are listed and downloaded **only when the user selects them** |
| `tools/build_rijal_ar.py` | Builder that reads the `islamicurdubooks-scraper` SQLite database and writes the `rijal_ar/` pack |
| `tools/build_rijal_names_en.py` | Builder that packages the verified 68,909 Arabic→English rijal transliteration map into `rijal_ar/names_en.json.gz` |
| `tools/build_hadith_books.py` | Builder that copies the scraper's per-book shards and generates `books/catalog.json` |
| `quran.AM`, `seerat.AM`, `tareekh.AM`, `lughat.AM`, `arabi.AM`, `All.AM` | Alternate search scopes for `?Select` mode, built from the Maktaba Jibreel datasets (document records) |
| `tools/build_alt_datasets.py` | Builder for the alternate `.AM` scopes (Qur'an parallel corpus + Maktaba Jibreel book datasets) |
| `tools/build_sahih_muslim.py` | Build script that converts the two Sahih Muslim Excel files into the compact JSON datasets and resolves narrator IDs to `data.AM` record indices |
| `eng_ur_db.js` | Companion English→Urdu dictionary (~9,970 mappings) used by the "Eng→Urdu" search option |
| `fatawa.js` | Companion synonym groups (271 groups) used by the "Synonyms" search option |
| `fatawa_eng.js` | Placeholder / notes file for English synonym replacements |
| `help.html` | Standalone Urdu Regex & Search guide page with the operator table |
| `vid.html` | Standalone video helper page: reads `?video=<title>&ytube=<url>` and shows a safe YouTube button (only allows `youtube.com` / `youtu.be` links) |
| `manifest.webmanifest` | PWA manifest (name, short name, standalone display, theme & background colors, icons) |
| `sw.js` | Service worker: caches app shell, cache-first fetch for GET requests |
| `icon.png` | App icon (192×192) |
| `localforage.js` | Optional storage helper library (the app prefers it when present, otherwise uses its own IndexedDB wrapper) |
| `jquery.min.js` | Legacy helper library kept in the repo (not required by the current engine) |

---

## 5. Database & Data Format

`data.AM` contains **33,018 records**. Records are separated by `--1--` if present, otherwise by newlines; the parser handles both. Each record is classified automatically as one of two types:

### 5.1 Structured Narrator Profile (`structured` — 25,251 records)
The header has the form `Arabic Name..English Name`, followed by labeled Urdu fields:

| Field marker | Stored as | Meaning |
|---|---|---|
| `والد۔` / `والد-` | `father` | Father |
| `والدہ-` | `mother` | Mother |
| `بھائی بہن-` | `siblings` | Siblings |
| `بیویاں-` | `spouses` | Spouses |
| `بچے-` | `children` | Children |
| `ولادت-` | `birth` (with parsed Hijri year) | Birth date / year |
| `وفات-` | `death` (with parsed Hijri year) | Death date / year |
| `بجگہ-` | `deathPlace` | Place of death |
| `جگہ-` | `birthPlace` / `deathPlace` | Place (interpreted by context) |
| `کیسے-` | `manner` | Manner of death (`شہید` → martyr) |
| `قیام-` | `residence` + `cities[]` | Cities of residence (split on `/`, `,`, `،`) |
| `کنیت-` | `kunyah` | Kunyah (patronymic title) |
| `-طبعی وفات-` | `manner = natural` | Natural death marker |

**Derived data computed at load time:** normalized full text (`normAll`), normalized name (`normName`), normalized family (`normFamily`), normalized geography (`normGeo`), birth/death Hijri years, death century, and a deterministic record key (FNV-1a hash + name prefix) used for bookmarks, notes, and compare lists.

### 5.2 *Usd al-Ghabah* Classical Biography (`usd` — 7,767 records)
- Format: `Name <sigla> biography text`.
- **Source sigla** are decoded in the detail view:
  - `ب` = ابن عبد البر (الاستیعاب) — Ibn Abd al-Barr (al-Isti'ab)
  - `د` = ابن مندہ (معرفۃ الصحابہ) — Ibn Mandah
  - `ع` = ابو نعیم الاصبہانی — Abu Nu'aym al-Isfahani
  - `س` = ابو موسیٰ المدینی — Abu Musa al-Madini

### 5.3 Embedded Preview
`window.EMBEDDED_SAMPLE_RECORDS` holds **55 selected narrators** so the app is interactive immediately, even on `file://` or in a sandboxed view.

### 5.4 Loading Local / Alternate Data
- **Tools → Load Local data.AM** (or the banner button): accepts `.AM`, `.am`, `.txt`, `.json`; loaded records are cached in IndexedDB.
- **Tools → Reload data.AM**: clears the cache and re-fetches from the network.
- **Tools → Clear Offline IndexedDB Cache**: wipes cached datasets (bookmarks and notes are kept in `localStorage` and are not touched).
- **?Select URL mode**: open the app with `Select` in the URL (e.g. `index.html?Select`) to show the **دائرہ تلاش** bar with alternative dataset chips: `data.AM` (رجال الحدیث), `quran.AM` (قرآن تفسیر), `lughat.AM` (لغات), `seerat.AM` (سیرت), `tareekh.AM` (تاریخ), `arabi.AM` (الکتب العربیۃ), `All.AM` (تمام کتب). Each file is cached separately in IndexedDB. All six alternate scopes ship with real data — see §5.7.

### 5.5 Arabic Rijal Pack (`rijal_ar/`)
The **رجال (عربی)** tab is fed by gzip-compressed JSON built from the `islamicurdubooks-scraper` database:

| File | Contents |
|---|---|
| `meta.json` | Counts, 58-book list (`id, slug, name_ar, name_en, death`), shard count |
| `profiles.json.gz` | 34,109 rows: `[rawy_id, name_short, kunyah, nasab, tabaqah, residence, death_text, country, kinship, travel, rank_ibn_hajar, rank_dhahabi, narrations, data.AM index, name_full, laqab, quotesCount, teachersCount, studentsCount, appearancesCount, deathYear]` |
| `hadith_index.json.gz` | Global hadith index → `[book_id, hadith_number]` (337,440 entries) |
| `names_en.json.gz` | 68,909 verified exact English transliterations (`ar` → `en`, plain ASCII, ~1.23 MB gzipped; 100.00% coverage across `profiles` names/kunyah/laqab/nasab/places, `edges`, `quotes` scholars, and `data.AM` Arabic-only USD entries) |
| `quotes_00..15.json.gz` | Jarh & Ta'dil quotes per narrator: `[tab_key, scholar, quote, citation]`, sharded by `rawy_id % 16` |
| `edges_00..15.json.gz` | `{t: [[rawy_id, name]], s: [...]}` teachers/students, sharded by `rawy_id % 16` |
| `appear_00..15.json.gz` | Sorted global hadith indexes per narrator (isnad appearances), sharded by `rawy_id % 16` |

The browser decompresses these with the native `DecompressionStream` API. `profiles`, `hadith_index`, and `names_en` are cached in IndexedDB (with `names_en.json.gz` enabling English display and search across Arabic Rijal cards, detail sheets, scholar badges, teacher/student chips, and `data.AM` USD entries); the quote/edge/appearance shards are fetched lazily only when a profile is opened.

**Rebuild** (requires the scraper database / verified map):

```bash
python tools/build_rijal_ar.py
python tools/build_rijal_ar.py --db "C:/path/to/islamic_urdu_books.sqlite3"
python tools/build_rijal_names_en.py
```

Name links to `data.AM` are conservative: a profile is linked only when the normalized Arabic name has a single best candidate, optionally confirmed by kunyah, death year or residence. Unlinked profiles still offer a “search in data.AM” button.

### 5.6 Hadith Books Pack (`books/`)
The **کتب حدیث** tab reads per-book shards exported from the scraper:

| File | Contents |
|---|---|
| `catalog.json` | Every readable book with author, death year, hadith count, shard name, shard `size` (bytes), a `default` flag and the chapter list `[id, no, title_ar, title_ur, title_en, count]` |
| `book-XX-<slug>.json.gz` | `{book_id, slug, hadiths: [...]}`; each hadith has `pk, num, scheme, chap_id, bab_ar/ur/en, ch_ar/ur/en, ar, ap, notes, takhreej, grading, ur[], en[], narrs[], meta, src` |

**Default vs on-demand books.** The six canonical books (`id` 1–6) are marked `"default": true` and are the only ones offered as *installed*. Every other collection has `"default": false` and appears in the book selector under **مزید کتب (پہلی بار کھولنے پر ڈاؤن لوڈ)** with a `⬇` marker and its approximate size. Such a book is **not fetched by default** — its shard is downloaded the first time the user selects it, then cached in IndexedDB and shown as `✔ محفوظ`. The selector groups the two sets with `<optgroup>`. Books with zero scraped hadiths are omitted by the builder.

The UI caches the small compressed shard bytes in IndexedDB and decompresses them with `DecompressionStream` on open (caching the decompressed JSON — 48 MB for Bukhari — was too large to store reliably), then builds a normalized in-book search index (Arabic + Urdu + English + number + chapter). Narrator IDs in `narrs[]` are the same `rawy_id`s used by the Arabic Rijal pack, so chain chips open the full Jarh & Ta'dil profile. Appearance chips in the Arabic Rijal tab deep-link into the reader for **any catalogued book** — if it is not yet downloaded it loads on the spot, and only falls back to the source page when the load fails.

**Rebuild / extend**:

```bash
python tools/build_hadith_books.py                   # all books (6 default + the rest on-demand, ~245 MB)
python tools/build_hadith_books.py --books 1,2,3     # a custom selection
```

### 5.7 Alternate Search Scopes (`?Select`)
The `?Select` chips load real line-delimited datasets. Every record is one line:

```
@@ <title / heading> | <text>
```

The `@@` prefix marks a **document record**: the app shows a `مستند / Document` badge and renders the full text in the detail sheet (instead of the narrator field parser).

| File | Records | Contents |
|---|---|---|
| `quran.AM` | 6,236 | One record per ayah: Arabic + Urdu (Jalandhari) + English (Pickthall) + Maarif al-Qur'an tafsir excerpt |
| `seerat.AM` | 2,527 | Seerah / Shama'il / Companions pages (top 25 text-rich books) |
| `tareekh.AM` | 2,309 | History pages (Tabari, Ibn Kathir, Ibn Khaldun and others) |
| `lughat.AM` | 1,476 | Dictionaries and Qur'anic glossaries |
| `arabi.AM` | 3,252 | Arabic originals (fiqh / language reference works) |
| `All.AM` | 7,887 | Combined book scopes (size-capped) |

Text is cleaned of inline book markup, whitespace-collapsed and capped per page (`--per-page-chars`, default 4,000) so the files stay searchable on mobile. Rebuild:

```bash
python tools/build_alt_datasets.py
python tools/build_alt_datasets.py --quran-budget-mb 13 --all-budget-mb 26
```

### 5.8 Sahih Muslim Enrichment (`sahih_muslim_extra.json.gz`)
The original Sahih Muslim reader is built from the two Excel files. It is enriched by matching Excel `HadithNo` directly to the scraped `hadith_no` (7,563 / 7,748 mapped):

| Field | Contents |
|---|---|
| `map[]` | Excel hadith index → scraped primary key (`0` when unmatched) |
| `x{}` | Per hadith: grading, takhreej, up to 2 Urdu translations, relation count, top 3 cross-references `[book, number, grade, similarity, isTakhreej]` |
| `books{}` | Referenced book id → Arabic book name |
| `narr{}` | Excel narrator id → Arabic Rijal `rawy_id` (1,175 conservative matches) |

The reader shows a **Source enrichment** block under each matn (grading, expandable Urdu translation, takhreej and clickable cross-references). Cross-references open the internal Books reader for the six bundled books and the source page otherwise. Narrator sheets gain an **Open Arabic profile & Jarh/Ta'dil** button when the narrator is matched.

```bash
python tools/build_sm_extra.py
```

---

## 6. Search Engine

### 6.1 Search Options (chips under the search box)
| Option | Default | Effect |
|---|---|---|
| **اعراب نظرانداز / Ignore Harakat** | ON | Strips diacritics and normalizes Arabic/Urdu letter variants (`أ إ آ ٱ→ا`, `ى ي ئ→ی`, `ك→ک`, `ة ۃ ه ھ→ہ`, `ؤ→و`), lowercases English |
| **ترتیب آزاد / Any Order** | ON | Query words may appear in any order (fast order-independent AND); turn OFF for exact phrase order |
| **مترادف الفاظ / Synonyms** | OFF | Expands single-word terms using built-in synonym groups + `fatawa.js` groups (e.g. مکہ = مكة = Makkah = Mecca) |
| **انگریزی→اردو / Eng→Urdu** | OFF | Translates English query words to Urdu/Arabic using the built-in dictionary + `eng_ur_db.js` (e.g. `Bukhari` → `البخاري|Bukhari`) |

Toggling any option re-runs the active search immediately.

### 6.2 Query Logic
- `&` (also `|`) joins **AND branches**: every branch must match. Example: `أبو بكر&عمر بن الخطاب`.
- `/` is **OR** inside a branch: any alternative matches. Example: `Makkah/Medina`.
- Whitespace separates terms; with **Any Order** ON, all terms must be present (order-free). With it OFF, terms must appear in the given order.
- The `activeHighlightTerms` are marked with `<mark>` in results; highlighting is HTML-safe (no tag corruption or XSS).

### 6.3 Urdu Regex Operators (1-tap buttons + full engine)
The operator chips insert symbols directly at the cursor. The same syntax is compatible with Maktabatullah-style queries.

| Operator | Meaning | Regex equivalent | Example |
|---|---|---|---|
| `۔` | Any characters (0 or more) between parts | `.*` | `فر۔ض` → فرض، فریضہ، فرائض |
| `،` | At least one character in between | `.+` | `شر،ط` → شرائط، مشروط |
| `/` | OR between words | `(?:a\|b)` | `Makkah/Medina` |
| `&` | Combine two complete searches (AND) | branches | `أبو بكر&عمر بن الخطاب` |
| `'` | At most one character in between | `.?` | `انک'ر` → انکار، انکر |
| `٪` | Exact whole word only | word boundary | `عمر٪` |

**Extended legacy operators** parsed by the engine:

| Symbol | Effect |
|---|---|
| `ٓ` after a word (e.g. `انکارٓ`) | Allows at most one letter between each adjacent letter |
| `11۔20` (digit `۔` digit) | Range of 11 to 20 characters (`\d۔\d+` → `.{n,m}`) |
| `لفظ؛` | Makes the preceding word optional |
| `a:b` | Character class `[ab]` |
| `؎` | Any single character (`.`) |
| `؟` | Zero to two characters (`.{0,2}`) |
| `٭` | Anchor `^` |
| `|` | Treated as `&` (AND) |

If a generated pattern is invalid, the engine safely falls back to a literal search so the app never crashes.

### 6.4 Search Flow
1. Typing triggers a debounced search (180 ms); pressing **Enter** or the **تلاش / Search** button runs it immediately and saves the query to history.
2. Results are filtered by active facets, then by the query branches, and rendered in pages of 40 cards. More cards load automatically on scroll (IntersectionObserver) or with **مزید دکھائیں / Load More**.
3. A timing badge shows the search time in **ms**, and a count line shows **کل نتائج / Total Results**.
4. When there are results, a **secondary filter** row appears (refine within results + sort dropdown); the **ایکسپورٹ / Export** button also appears.
5. When no query and no filter is active, the app shows **20 random featured narrators**.

---

## 7. Module 1 — Search (تلاش)

- **Search box** with `dir="auto"` (handles Arabic, Urdu, English), placeholder, clear (`✕`) button, and search button.
- **Filter button** with an active-count badge (orange dot).
- **Search option chips** (section 6.1) and **1-tap operator bar** (section 6.3) with a help button.
- **Secondary filter row**: `txtR` field to refine within results and a sort dropdown:
  - ترتیب: مطابقت (Relevance)
  - مختصر پہلے (Shortest)
  - وفات: قدیم سے جدید (AH ↑)
  - وفات: جدید سے قدیم (AH ↓)
  - حروفِ تہجی (A–Z / ا–ی)
- **Recent searches strip**: up to 8 recent queries as one-tap chips.
- **Active filters bar**: removable pills showing each active facet (`key: value ✕`).
- **Result meta bar**: count, timing badge, **منتخب راوی (Discover)** button, **ایکسپورٹ (Export)** button.
- **Result cards** show: type badge (شہید / طبعی وفات / أسد الغابة with sigla), name in Arabic script, English name, kunyah/death/residence pills, a short snippet, bookmark and compare buttons. Clicking a card opens the detail sheet.
- **Infinite scroll + Load More** with progress (`rendered / total`).
- **No-results state** with guidance to relax filters or enable options.

### Advanced Filters (bottom sheet)
| Facet | Values |
|---|---|
| **Record type** | سب (All), منظم راوی (Structured), أسد الغابة (Usd al-Ghabah) |
| **Era (death century AH)** | 1–50, 51–100, 101–150, 151–200, 201–300, 301+ |
| **Manner of death** | سب, شہید (Martyr), طبعی وفات (Natural) |
| **City of residence** | Medina, Makkah, Kufa, Basra, Damascus, Baghdad, Egypt, Hijaz, Sham |
| **Search scope** | All Fields, Name & Kunyah, Family Tree, Cities & Dates |

Buttons: **Reset Filters** and **Apply Filters** (applies and closes). Records without a death year are excluded when an era facet is active.

### Result Export
**ایکسپورٹ / Export** downloads `rijal-search-results.txt` containing the raw records of the current results (up to the first 500) separated by blank lines.

---

## 7A. Sahih Muslim Module (صحیح مسلم)

A dedicated reader for the complete Sahih Muslim dataset:

- **57 books / 1,353 chapters / 7,748 hadiths**, with a book dropdown, chapter chips, and paginated hadith cards.
- **14,155 isnad chains** rendered as clickable narrator pills (teacher → Companion → ﷺ). Every mapped narrator opens the existing rich Narrator Detail sheet.
- **Narrator Detail enrichment:** the detail sheet shows that narrator's Sahih Muslim appearances (unique hadith count + sanad count), a preview of up to five hadiths with clickable chains, and a button to open the full filtered hadith list.
- **Tashkeel toggle:** the unvocalized matn loads by default; turning on اعراب lazy-loads `sahih_muslim_tashkeel.json` and rerenders the visible cards.
- **Search:** searches matn text and narrator names across all books; combines with a narrator filter and paginates 20 hadiths at a time.
- **Explore KPIs:** hadith/book/sanad/narrator counts, chapter and chain-row totals, and top 12 narrators with links into the filtered reader.
- **Offline/PWA:** the main dataset is cached in IndexedDB (`rijal_sm_data_v1`); the Tashkeel array is cached separately after first use.

Rebuild the generated datasets after changing the Excel sources:

```bash
python tools/build_sahih_muslim.py
```

---

## 8. Module 2 — Explore & Analytics (دریافت)

- **KPI cards:** کل اندراجات (Total entries), منظم راوی پروفائلز (Structured profiles), أسد الغابة (صحابہ), شہداء کرام (Martyrs).
- **Narrator Spotlight (راویِ خصوصی):** one featured structured narrator per day (by day-of-month), with **اگلا راوی (Next narrator)** for a random one; clicking opens the detail sheet.
- **Quick Collections (موضوعاتی مجموعے):** 8 one-tap searches:
  1. خلفائے راشدین و عشرہ مبشرہ
  2. امہات المؤمنین
  3. شہداء (Martyrs — death facet)
  4. خواتین راویات (Female narrators — `بنت/أم`)
  5. أسد الغابة (Usd al-Ghabah — type facet)
  6. اہلِ مدینہ
  7. اہلِ کوفہ
  8. اہلِ بصرہ
- **Century chart:** Chart.js bar chart of structured narrators with death years across 1st, 2nd, 3rd, and 4th+ centuries AH.
- **Top Centers of Hadith (اہم علمی مراکز):** up to 14 most frequent cities as clickable chips with counts; clicking filters the search by that city.

All analytics are recomputed from the loaded dataset whenever data changes.

---

## 9. Module 3 — Compare & Isnad Mu'asarah (موازنہ)

- Add up to **3 narrators** using the compare icon on any card, in a detail sheet, or from saved items. The compare badge on the navigation shows the current count.
- **مثال دیکھیں (Load Example)** fills the list with the first 3 records that have dates and cities; **صاف کریں (Clear)** empties it.
- **Mu'asarah analysis card** for every pair:
  - Uses birth year if known, otherwise estimates birth as `death − 65` AH.
  - Computes the overlap of lifespans:
    - Overlap → `معاصرت ممکن (Contemporary Overlap: ~N yrs)` (green badge)
    - Gap → `عدم معاصرت (Gap: ~N yrs between lifespans)` (red badge)
    - Missing dates → `تاریخی ڈیٹا نامکمل (Dates unavailable)` (slate badge)
  - Lists **مشترکہ شہر (shared cities)** when present.
- **Side-by-side cards** show kunyah, birth, death, residence, father, manner of death, with a remove button and a clickable name that opens the detail sheet.

> **Note:** the lifespan estimate is a helper for study, not a definitive biographical verdict.

---

## 10. Module 4 — Saved, Notes & History (محفوظ)

- **محفوظ راوی (Bookmarks):** all bookmarked narrators rendered as cards (same actions as search results).
- **تحقیقی نوٹس (Notes):** every narrator with a saved note, showing the note text; click to open the narrator; **حذف** to delete a note.
- **تلاش کی تاریخ (History):** full search history (last 25), click to re-run, `✕` per item, and **تمام تاریخ حذف کریں** with confirmation. First-time users see 4 starter queries.
- **Backup JSON:** downloads `rijal-research-backup.json` with `{ app, exportedAt, bookmarks, notes, history }`.
- **Restore:** imports a backup file and **merges** (union) bookmarks and history and merges notes; invalid files show a toast.

All of this is stored in `localStorage` under the keys `rijal_bookmarks`, `rijal_notes`, `rijal_history`.

---

## 11. Narrator Detail Sheet

Opened from any card, search result, bookmark, note, compare card, or spotlight. Header actions:

| Action | Behavior |
|---|---|
| **Bookmark** | Add/remove from bookmarks |
| **Compare** | Add/remove from compare list (max 3) |
| **Copy Citation** | Copies a formatted citation (Arabic name, English name, kunyah, death, residence, source line) |
| **Share** | Uses the Web Share API when available; otherwise copies the text |
| **Close** | Closes the sheet (also via backdrop click or `Esc`) |

Body content:

- **Structured profile:**
  - Name card (Arabic, English, kunyah) with type badge and era badge (`وفات N AH (صدی M)` when a death year exists).
  - Birth & death cards with place; **Cities of Residence** as clickable pills (click = jump to search filtered by that city).
  - **Interactive Family Tree** for father, mother, siblings, spouses, and children — every name is a clickable pill that runs a search on the first 3 words of that name.
  - **Sahih Muslim Appearances** — unique hadith count, sanad count, preview hadiths with clickable chains, and a link to the full filtered reader.
  - **Personal Research Note** textarea (auto-saves to `localStorage`; shows `✓ Saved`).
  - **View Raw data.AM Entry** collapsible block.
- **Usd al-Ghabah record:**
  - **Classical Source Sigla** legend badges.
  - Full Arabic biography body.
  - Personal research note and raw-entry block.

Actions **jumpToName** (opens search tab, resets facets, searches the name, adds to history) and **jumpToCity** (opens search tab, clears query, resets facets, sets the city facet) connect the detail sheet with the Search module.

---

## 12. Module 5 — Tools & Settings (ٹولز)

### Database & Offline Cache Manager
- Shows **Active Source**, **Total Narrators**, **Synonyms (fatawa.js)** count, and **Eng→Urdu Dict** count.
- Buttons: **Load Local data.AM**, **Reload data.AM**, **Clear Offline IndexedDB Cache** (with confirmation dialog).

### Typography & Reading Preferences
- **Arabic / Urdu Font Size** slider: 85%–140% in 5% steps, applied live to all reader text and saved.
- **Script Font Style**: `Amiri Naskh (Classic Hadith Print)`, `Noto Nastaliq Urdu / Jameel Noori`, `System Clean Sans / Arabic`.
- Live sample preview.

### Advanced Urdu Regex Guide
- 6 operator cards (symbol, title, description, sample, **آزمائیں / Try** button that runs the sample search).
- Also reachable from the help button in the side rail or the operator bar (opens Tools and scrolls to the guide).

---

## 13. Companion Dictionaries

| File | Loaded when | Content | Used by |
|---|---|---|---|
| `fatawa.js` | HTTP/HTTPS | 271 synonym groups defined as `.rp("a-b-c")` | Synonyms option; count shown in Tools |
| `eng_ur_db.js` | HTTP/HTTPS | ~9,970 mapping entries `english/multiword-urdu\|...` | Eng→Urdu option; count shown in Tools |
| Built-in fallback | Always | 14 synonym groups + 27 English→Urdu entries | Works even offline / on `file://` |

Both files are parsed by `loadCompanionDictionaries()`, fail silently if missing, and refresh the Tools counters.

---

## 14. Themes, Typography & Language Support

### Themes (top bar buttons)
| Theme | Look |
|---|---|
| **Daylight** | Emerald daylight palette (default) |
| **Compact** | Flat, compact research layout with smaller radius and no shadows |
| **Soft** | Soft neumorphism surfaces |
| **Night** | Dark reading theme |

Theme choice is stored in `localStorage` (`rijal_theme`). Font scale (`rijal_font_scale`) and script font (`rijal_script_font`) are also persisted.

### Language Toggle
- Button in the top bar (`EN` / `اردو`). Switches interface labels between Urdu and English via the `I18N` dictionary, sets `dir="rtl"` for Urdu and `dir="ltr"` for English, and saves the choice (`rijal_lang`).
- Data content remains in its original Arabic/Urdu/English form.
- Urdu-first layout; all labels have English equivalents.

### Fullscreen
The maximize button toggles browser fullscreen.

---

## 15. Offline, PWA & Data Management

### Boot sequence (`bootDatabase`)
1. Render the **55 embedded preview records** immediately (interactive in under 50 ms).
2. Check **IndexedDB** (`RijalUlHadithProDB` → `datasets` → key `Data`) for a cached full dataset.
3. If not cached and running on http(s): fetch `data.AM`, stream with progress %, validate it is not HTML, split records, render, and cache.
4. If fetch fails (or running on `file://`): show the banner with **Load data.AM (33k+)** file picker and a dismiss button.
5. `showToast` messages confirm successful loads.

### Storage layers
| Layer | Key(s) | Holds |
|---|---|---|
| `localStorage` | `rijal_lang`, `rijal_theme`, `rijal_font_scale`, `rijal_script_font`, `rijal_bookmarks`, `rijal_notes`, `rijal_compare`, `rijal_history`, `db` | Preferences and personal research data |
| `IndexedDB` / `localforage` | `Data`, alternate DB names | Cached datasets |
| Browser Cache API | `rijal-ul-hadith-v1` (via `sw.js`) | App shell assets (`./`, `index.html`, `help.html`, `vid.html`, `icon.png`, `manifest.webmanifest`) |

### Service worker
Registered only on HTTPS or `localhost`. Install caches the shell; activate removes old caches; fetch is cache-first with network fallback for GET requests.

### PWA manifest
`name`: رجال الحدیث — Rijal ul Hadith Pro · `short_name`: رجال الحدیث · `display`: standalone · `theme_color`: `#047857` · `background_color`: `#f6f8f7` · icon `icon.png` 192×192.

---

## 16. Extra Pages

- **`help.html`** — standalone Urdu Regex & Search guide (operator table with examples and a back-to-app button). The same guide is also built into Tools.
- **`vid.html`** — standalone video helper. Accepts `?video=<Title>&ytube=<YouTube URL>`; it validates that the URL starts with `https://youtube.com/`, `https://www.youtube.com/`, or `https://youtu.be/` before showing the **YouTube پر دیکھیں** button; otherwise it reports that no valid link was provided.

---

## 17. Keyboard Shortcuts

| Key | Action |
|---|---|
| `/` | Focus the search box (when not typing in an input/textarea) |
| `Esc` | Close the detail sheet, filter sheet, or confirmation modal |
| `Enter` in search box | Run search immediately and save to history |

---

## 18. Tech Stack

- **HTML/CSS/JavaScript** — single-file engine in `index.html` (no build step, no framework).
- **Tailwind CSS 3.4.17** (CDN) for utility layout.
- **Chart.js 4.4.1** (CDN) for the century analytics chart.
- **Lucide 0.460.0** (CDN) for icons.
- **Google Fonts**: Amiri, Inter, Noto Nastaliq Urdu.
- **localforage** (optional local copy) with a built-in IndexedDB fallback.
- **PWA**: manifest + service worker.

---

## 19. Privacy & Security

- **No server, no accounts, no analytics, no tracking.** All research data stays in the user's browser.
- **XSS-safe rendering:** all dataset text passes through `escHtml` before insertion into the DOM; search highlighting (`highlightSafe`) escapes text before wrapping matches in `<mark>`.
- **Input validation:** local DB files are parsed as text; alternate DB files reject HTML responses; `vid.html` only accepts YouTube links; backup restore validates JSON shape and ignores unknown fields.
- **Safe storage wrapper:** `localStorage` access is wrapped in try/catch so the app keeps working when storage is blocked.
- **Graceful failure:** missing dictionaries, alternate DBs, or data files never break the app; the worst case is the embedded preview.
- **External CDN note:** Tailwind, Chart.js, Lucide, and Google Fonts load from public CDNs; for a fully air-gapped deployment, self-host those assets.

---

## 20. Troubleshooting

| Problem | Cause | Solution |
|---|---|---|
| Only 55 narrators show | `data.AM` was not fetched (opened via `file://`, or missing on host) | Use the banner's **Load data.AM (33k+)** button, or serve over HTTP |
| Progress bar stuck / load fails | Network issue or `data.AM` missing/blocked | Click **Reload data.AM** in Tools, or load the local file |
| Alternate DB chip shows "not available" | The file (e.g. `quran.AM`) is not in the folder | Add the file next to `index.html` and reload |
| No results found | Too strict filters/options | Reset filters, enable **اعراب نظرانداز**, enable **مترادف الفاظ**, or simplify the query |
| English word finds nothing | Eng→Urdu is off or word is missing | Enable **انگریزی→اردو**; try Arabic/Urdu spelling |
| Notes/bookmarks disappeared | Browser data was cleared | Restore from a JSON backup (Saved → Restore) |
| Search seems slow on a big query | Very broad pattern over 33k records | Add a name word or filter; results are still bounded |
| Fonts look different offline | Google Fonts unavailable offline | Use the **System Clean Sans** script font option |
| Share does nothing | Browser has no Web Share API | The text is copied to the clipboard instead |

---

# اردو میں مکمل رہنمائی

> **یہ حصہ مکمل طور پر اردو میں ہے اور انگریزی حصے کے تمام نکات کا احاطہ کرتا ہے۔**

## ۱۔ یہ ایپ کیا ہے؟

**رجال الحدیث — Rijal ul Hadith Pro** حدیث کے راویوں (*رجال الحدیث / اسماء الرجال*) اور صحابہ کرام کے مطالعے کے لیے ایک جدید، موبائل فرینڈلی اور آف لائن چلنے والی ویب ایپلیکیشن (PWA) ہے۔ یہ ایک ہی اسکرین (اسٹوڈیو) پر محقق کو یہ سہولیات دیتی ہے:

- **33,018 اندراجات** میں عربی، اردو اور انگریزی میں تلاش — سادہ الفاظ اور اردو **ریگولر ایکسپریشن** نشانات (`۔ ، / & ' ٪` وغیرہ) دونوں سے۔
- تلاش کے نتائج کو **قسم** (منظم راوی / أسد الغابة)، **صدیِ وفات**، **نوعیتِ وفات** (شہید / طبعی)، **شہرِ قیام** اور **تلاش کے دائرے** (نام / خاندان / شہر و تواریخ) کے مطابق فلٹر کرنا۔
- کسی بھی راوی کی **تفصیلی ونڈو** کھولنا: نسب، تواریخ، شہر، کنیت، طریقۂ وفات، کلاسیکی ماخذ کے رموز، ذاتی تحقیقی نوٹ، حوالہ کاپی کرنا اور شیئر کرنا۔
- **3 راویوں تک کا موازنہ** اور ان کی **معاصرت (Isnad Mu'asarah)** اور مشترکہ شہروں کا تجزیہ۔
- **دریافت** صفحہ: اعداد و شمار کے کارڈز، راویِ خصوصی، موضوعاتی مجموعے، صدیوں کا چارٹ اور اہم علمی مراکز۔
- **بک مارک**، **تحقیقی نوٹس**، **تلاش کی تاریخ**، اور تمام ذاتی تحقیق کا **JSON بیک اپ / بحالی**۔
- **آف لائن** استعمال (پہلی بار لوڈ کے بعد)، **4 تھیمز**، عربی/اردو فونٹ کا سائز اور اسکرپٹ، اور **اردو/انگریزی** انٹرفیس۔

ایپ میں **کوئی سرور اور کوئی لاگ اِن نہیں**۔ تمام ریکارڈز مقامی `data.AM` فائل میں ہیں، اور ذاتی تحقیق (بک مارک، نوٹس، تاریخ) صرف صارف کے براؤزر میں محفوظ رہتی ہے۔

## ۲۔ اہم خصوصیات ایک نظر میں

| شعبہ | تفصیل |
|---|---|
| **ڈیٹا** | `data.AM` میں 33,018 اندراجات — 25,251 منظم راوی پروفائلز + 7,767 أسد الغابة کے کلاسیکی تراجم؛ 317 شہداء؛ 55 منتخب ریکارڈز فوری پری ویو کے طور پر اندر شامل |
| **تلاش** | فوری تلاش (180 ms)، سادہ متن، ریگولر آپریٹرز، AND (`&`) / OR (`/`)، ترتیب آزاد تلاش، اعراب نظرانداز، انگریزی→اردو لغت، مترادف الفاظ، مکمل لفظ |
| **فلٹرز** | ریکارڈ کی قسم، صدیِ وفات (6 حدود)، نوعیتِ وفات، 9 شہر، تلاش کا دائرہ، نتائج کے اندر مزید فلٹر |
| **ترتیب** | مطابقت، مختصر پہلے، وفات قدیم→جدید، وفات جدید→قدیم، حروفِ تہجی |
| **دریافت** | منتخب راوی (20 تصادفی)، روزانہ راویِ خصوصی، 8 موضوعاتی مجموعے، کلک کے قابل خاندانی نسب اور شہر |
| **موازنہ** | 3 راویوں تک ساتھ ساتھ، ہر جوڑے کی معاصرت کا تخمینہ، مشترکہ شہر، مثال دیکھیں |
| **تحقیقی ٹولز** | بک مارک، خودکار نوٹ، تلاش کی تاریخ (آخری 25)، JSON بیک اپ/بازیافت، نتائج کا TXT ایکسپورٹ (500 تک) |
| **تجزیات** | 4 KPI کارڈز، Chart.js صدی چارٹ، 14 اہم شہر |
| **ظاہری شکل** | 4 تھیمز (Daylight, Compact, Soft, Night)، 85–140% فونٹ سائز، 3 اسکرپٹ فونٹس، اردو/انگریزی ٹوگل، فل اسکرین، موبائل بوٹم نیویگیشن، ڈیسک ٹاپ سائیڈ ریل، بٹم شیٹس، ٹوسٹ، تصدیقی ڈائیلاگ |
| **آف لائن/PWA** | IndexedDB کیشے، سروس ورکر، انسٹال ایبل مینی فیسٹ، `data.AM` نہ ملنے پر مقامی فائل چننے کا آپشن |

## ۳۔ ایپ کیسے چلائیں؟

**0) اسٹینڈ الون ایپس (سب سے آسان):**
- **اینڈرائیڈ Live APK (تجویز کردہ):** [RijalUlHadith-live.apk](https://github.com/yasinULLAH/RijalUlHadith/releases/latest/download/RijalUlHadith-live.apk) — ایک بار انسٹال کریں؛ پہلی بار انٹرنیٹ، بعد میں آف لائن اور خودکار اپڈیٹ۔
- **اینڈرائیڈ Offline APK:** [تازہ ترین Offline APK](https://github.com/yasinULLAH/RijalUlHadith/releases/latest) — پورا ڈیٹا اندر شامل، بغیر انٹرنیٹ بھی چلے۔
- **ونڈوز Portable EXE:** [RijalUlHadith-portable.exe](https://github.com/yasinULLAH/RijalUlHadith/releases/latest/download/RijalUlHadith-portable.exe) — بغیر انسٹالیشن آف لائن۔

**الف) فوری مقامی پری ویو:** تمام فائلیں ایک ہی فولڈر میں رکھیں اور `index.html` کھولیں۔ ایپ فوراً 55 اندراجات دکھاتی ہے۔ مکمل 33,018 ریکارڈز کے لیے بینر میں **Load data.AM (33k+)** دبائیں اور `data.AM` منتخب کریں۔

**ب) مقامی ویب سرور (تجویز کردہ):** فولڈر کو HTTP/HTTPS پر چلائیں۔ ایپ پہلے پری ویو دکھاتی ہے، پھر کیشے دیکھتی ہے، پھر `data.AM` کو پروگریس بار کے ساتھ لوڈ کر کے آف لائن محفوظ کر لیتی ہے، اور `مکمل ڈیٹابیس لوڈ ہو گیا (33,018 راوی)` کا پیغام دیتی ہے۔

**ج) ہوسٹنگ / انسٹال (PWA):** فولڈر کسی بھی اسٹیٹک ہوسٹ (GitHub Pages وغیرہ) پر رکھیں۔ Chrome/Edge پر **Install app** سے ایپ انسٹال ہو سکتی ہے اور سروس ورکر ایپ شیل کو آف لائن کر دیتا ہے۔

> نوٹ: `eng_ur_db.js` اور `fatawa.js` صرف HTTP/HTTPS پر لوڈ ہوتے ہیں۔ `file://` پر بلٹ اِن لغت استعمال ہوتی ہے۔

## ۴۔ فائلوں کا تعارف

| فائل | کام |
|---|---|
| `index.html` | پوری ایپ: اسٹائل، مارک اپ، ترجمے، 55 ریکارڈز کا پری ویو، اور مکمل انجن |
| `data.AM` | مکمل ڈیٹابیس (33,018 ریکارڈز، تقریباً 7.2 MB) |
| `eng_ur_db.js` | انگریزی→اردو لغت (~9,970 اندراجات) |
| `fatawa.js` | مترادف الفاظ کے 271 گروپس |
| `fatawa_eng.js` | انگریزی متبادل نوٹس کی فائل |
| `help.html` | اردو ریگولر ایکسپریشن گائیڈ کا الگ صفحہ |
| `vid.html` | ویڈیو مددگار صفحہ (`?video=` اور `?ytube=`) |
| `manifest.webmanifest` | PWA مینی فیسٹ |
| `sw.js` | سروس ورکر (آف لائن کیشے) |
| `icon.png` | ایپ آئیکن (192×192) |
| `localforage.js` | اختیاری اسٹوریج لائبریری |
| `jquery.min.js` | پرانی مددگار لائبریری (موجودہ انجن کو اس کی ضرورت نہیں) |

## ۵۔ ڈیٹا اور ریکارڈ کی ساخت

`data.AM` میں **33,018 ریکارڈز** ہیں۔ ریکارڈز `--1--` سے الگ ہوں یا نئی لائن سے — انجن دونوں سمجھتا ہے۔ ہر ریکارڈ خودکار طور پر دو قسموں میں سے ایک ہوتا ہے:

### الف) منظم راوی پروفائل (`structured` — 25,251)
پیغام کی ساخت: `عربی نام..انگریزی نام` کے بعد یہ نشانات:

| نشان | مطلب |
|---|---|
| `والد۔` یا `والد-` | والد |
| `والدہ-` | والدہ |
| `بھائی بہن-` | بھائی بہن |
| `بیویاں-` | ازواج |
| `بچے-` | اولاد |
| `ولادت-` | ولادت (ہجری سال نکالا جاتا ہے) |
| `وفات-` | وفات (ہجری سال نکالا جاتا ہے) |
| `بجگہ-` | جائے وفات |
| `جگہ-` | جگہ (سیاق کے مطابق ولادت/وفات) |
| `کیسے-` | طریقۂ وفات (`شہید` → شہید) |
| `قیام-` | شہرِ قیام (`/` `,` `،` سے الگ) |
| `کنیت-` | کنیت |
| `-طبعی وفات-` | طبعی وفات کا نشان |

لوڈ کے وقت ہر ریکارڈ کے لیے نارملائزڈ متن (اعراب کے بغیر، عربی/اردو حروف یکساں)، نام، خاندان، شہر و تواریخ، ہجری سال، صدی اور ایک مستقل شناختی کوڈ (بک مارک/نوٹ/موازنے کے لیے) بنا دیے جاتے ہیں۔

### ب) أسد الغابة کا کلاسیکی ترجمہ (`usd` — 7,767)
ساخت: `نام <رموز> متن`۔ رموز کی وضاحت تفصیلی ونڈو میں دکھائی جاتی ہے:
- `ب` = ابن عبد البر (الاستیعاب)
- `د` = ابن مندہ (معرفۃ الصحابہ)
- `ع` = ابو نعیم الاصبہانی
- `س` = ابو موسیٰ المدینی

### ج) لوڈنگ کے دیگر طریقے
- **Tools → Load Local data.AM** (یا بینر کا بٹن): `.AM`، `.am`، `.txt`، `.json` فائلیں قبول کرتا ہے اور IndexedDB میں محفوظ کرتا ہے۔
- **Tools → Reload data.AM**: کیشے صاف کر کے نیٹ ورک سے دوبارہ لوڈ۔
- **Tools → Clear Offline IndexedDB Cache**: کیش شدہ ڈیٹاسیٹ صاف (بک مارک اور نوٹس محفوظ رہتے ہیں)۔
- **?Select موڈ**: یو آر ایل میں `Select` ہو (مثلاً `index.html?Select`) تو **دائرہ تلاش** بار ظاہر ہوتی ہے: `data.AM` (رجال الحدیث)، `quran.AM` (قرآن تفسیر)، `lughat.AM` (لغات)، `seerat.AM` (سیرت)، `tareekh.AM` (تاریخ)، `arabi.AM` (الکتب العربیۃ)، `All.AM` (تمام کتب)۔ ہر فائل الگ کیش ہوتی ہے؛ فائل نہ ہو تو پیغام آتا ہے۔

## ۶۔ تلاش کا انجن

### اختیارات
| اختیار | ڈیفالٹ | اثر |
|---|---|---|
| **اعراب نظرانداز** | آن | اعراب ہٹا کر `أ إ آ ٱ→ا`، `ى ي ئ→ی`، `ك→ک`، `ة ۃ ه ھ→ہ`، `ؤ→و` یکساں کرتا ہے اور انگریزی چھوٹے حروف کرتا ہے |
| **ترتیب آزاد** | آن | الفاظ کی ترتیب اہم نہیں (تیز AND)؛ بند کرنے پر عین وہی ترتیب لازمی |
| **مترادف الفاظ** | آف | ایک لفظ کے مترادفات (بلٹ اِن + `fatawa.js`) شامل کرتا ہے، مثلاً مکہ = مكة = Makkah |
| **انگریزی→اردو** | آف | انگریزی لفظ کو اردو/عربی میں بدلتا ہے (بلٹ اِن + `eng_ur_db.js`)، مثلاً `Bukhari` → `البخاري\|Bukhari` |

کوئی بھی اختیار بدلنے پر تلاش فوراً دوبارہ چلتی ہے۔

### تلاش کی منطق
- `&` (اور `|`) = **AND** شاخیں: ہر شاخ لازمی۔ مثال: `أبو بكر&عمر بن الخطاب`۔
- `/` = ایک شاخ میں **OR**: کوئی بھی متبادل چلے گا۔ مثال: `Makkah/Medina`۔
- خالی جگہ سے الگ الفاظ؛ **ترتیب آزاد** آن ہو تو تمام الفاظ کہیں بھی ہوں۔

### اردو ریگولر آپریٹرز (ایک ٹیپ بٹن)
| نشان | مطلب | مثال |
|---|---|---|
| `۔` | درمیان میں کوئی بھی حروف (0 یا زیادہ) | `فر۔ض` → فرض، فریضہ، فرائض |
| `،` | کم از کم ایک حرف | `شر،ط` → شرائط، مشروط |
| `/` | لفظ یا دوسرا لفظ (OR) | `Makkah/Medina` |
| `&` | دو مکمل تلاشوں کو یکجا (AND) | `أبو بكر&عمر بن الخطاب` |
| `'` | زیادہ سے زیادہ ایک حرف | `انک'ر` → انکار، انکر |
| `٪` | صرف مکمل لفظ | `عمر٪` |

**اضافی (لیگیسی) نشانات:** `ٓ` (ہر حرف کے درمیان ایک حرف کی گنجائش)، `11۔20` (11 سے 20 حروف کی حد)، `لفظ؛` (اختیاری لفظ)، `a:b` (حروف کا مجموعہ)، `؎` (کوئی ایک حرف)، `؟` (0 سے 2 حروف)، `٭` (شروع سے لنگر)، اور `|` کو `&` کی طرح۔ اگر کوئی پٹرن غلط ہو تو انجن سادہ متن کی تلاش پر واپس آ جاتا ہے۔

### تلاش کا بہاؤ
1. لکھتے ہی تلاش (180 ms تاخیر)؛ **Enter** یا **تلاش** بٹن سے فوراً چلتی ہے اور تاریخ میں محفوظ ہوتی ہے۔
2. نتائج پہلے فلٹرز سے، پھر تلاش سے چھانتے ہیں؛ کارڈ 40 کے صفحوں میں آتے ہیں، نیچے اسکرول پر مزید خودکار لوڈ ہوتے ہیں (یا **مزید دکھائیں**)۔
3. وقت کا بیج (ms) اور کل نتائج کا شمار دکھتا ہے۔
4. نتائج آنے پر **ثانوی فلٹر** (نتائج کے اندر تلاش + ترتیب) اور **ایکسپورٹ** بٹن ظاہر ہوتے ہیں۔
5. کوئی تلاش اور کوئی فلٹر نہ ہو تو **20 منتخب راوی** دکھتے ہیں۔

## ۷۔ ماڈیول 1 — تلاش

- **سرچ باکس** (`dir="auto"`، صاف کرنے کا ✕، تلاش بٹن)۔
- **فلٹر بٹن** با فعال فلٹرز کا شمار (نارنجی نشان)۔
- **اختیاری چیپس** اور **آپریٹر بار** مع مدد بٹن۔
- **ثانوی فلٹر**: `txtR` خانہ اور ترتیب:
  - مطابقت (Relevance)
  - مختصر پہلے (Shortest)
  - وفات: قدیم سے جدید (AH ↑)
  - وفات: جدید سے قدیم (AH ↓)
  - حروفِ تہجی (A–Z / ا–ی)
- **حالیہ تلاشوں کی پٹی**: آخری 8 تلاشیں، ایک ٹیپ پر دوبارہ چلائیں۔
- **فعال فلٹرز کی پٹی**: ہر فعال فلٹر الگ ہٹایا جا سکتا ہے۔
- **نتائج کے کارڈ**: قسم کا بیج (شہید / طبعی وفات / أسد الغابة مع رموز)، عربی نام، انگریزی نام، کنیت/وفات/قیام کے بیج، مختصر تعارف، بک مارک اور موازنہ بٹن۔ کارڈ دبانے پر تفصیل کھلتی ہے۔
- **مزید لوڈنگ** (`دکھائے گئے / کل`) اور **کوئی نتیجہ نہیں** کی حالت میں رہنمائی۔

### ایڈوانس فلٹرز (بٹم شیٹ)
| فلٹر | اختیارات |
|---|---|
| **ڈیٹا کی قسم** | سب / منظم راوی / أسد الغابة |
| **دورِ وفات** | 1–50، 51–100، 101–150، 151–200، 201–300، 301+ ہجری |
| **نوعیتِ وفات** | سب / شہید / طبعی وفات |
| **شہرِ قیام** | مدینہ، مکہ، کوفہ، بصرہ، دمشق، بغداد، مصر، حجاز، شام |
| **تلاش کا دائرہ** | مکمل اندراج / صرف نام و کنیت / خاندان و نسب / شہر اور تواریخ |

بٹن: **Reset Filters** اور **Apply Filters**۔ صدی کا فلٹر لگانے پر وہ ریکارڈز خارج ہوتے ہیں جن کا سنِ وفات نامعلوم ہو۔

### نتائج کا ایکسپورٹ
**ایکسپورٹ** بٹن `rijal-search-results.txt` ڈاؤن لوڈ کرتا ہے جس میں موجودہ نتائج کے اصل ریکارڈز (پہلے 500 تک) خالی سطر سے الگ ہوتے ہیں۔

## ۸۔ ماڈیول 2 — دریافت اور تجزیات

- **KPI کارڈز:** کل اندراجات، منظم راوی پروفائلز، أسد الغابة (صحابہ)، شہداء کرام۔
- **راویِ خصوصی:** مہینے کے دن کے مطابق ایک منظم راوی؛ **اگلا راوی** سے تصادفی؛ دبانے پر تفصیل کھلتی ہے۔
- **موضوعاتی مجموعے:** خلفائے راشدین و عشرہ مبشرہ، امہات المؤمنین، شہداء، خواتین راویات، أسد الغابة، اہلِ مدینہ، اہلِ کوفہ، اہلِ بصرہ — ہر ایک ایک ٹیپ کی تلاش۔
- **صدیوں کا چارٹ:** Chart.js کی بار چارٹ (پہلی، دوسری، تیسری، چوتھی+ صدی ہجری)۔
- **اہم علمی مراکز:** 14 سب سے زیادہ آنے والے شہر، تعداد کے ساتھ؛ دبانے پر اسی شہر کی تلاش۔

ڈیٹا بدلنے پر یہ سب خودکار طور پر نئے سرے سے بنتے ہیں۔

## ۹۔ ماڈیول 3 — موازنہ اور معاصرت

- کسی بھی کارڈ، تفصیل یا محفوظ فہرست سے **3 راویوں تک** شامل کریں؛ نیویگیشن پر شمار دکھتا ہے۔
- **مثال دیکھیں** پہلے 3 مکمل ریکارڈز (تواریخ اور شہروں والے) شامل کرتا ہے؛ **صاف کریں** خالی کرتا ہے۔
- **تحلیلِ معاصرت:** اگر سنِ ولادت نہ ہو تو `وفات − 65` ہجری سے تخمینہ۔ پھر دونوں کی زندگیوں کا دورانیہ ملایا جاتا ہے:
  - اوورلیپ ہو تو `معاصرت ممکن (Contemporary Overlap: ~N yrs)` (سبز)
  - نہ ہو تو `عدم معاصرت (Gap: ~N yrs between lifespans)` (سرخ)
  - تاریخ نہ ہو تو `تاریخی ڈیٹا نامکمل` (سلٹ)
  - **مشترکہ شہر** بھی دکھائے جاتے ہیں۔
- **ساتھ ساتھ کارڈز:** کنیت، ولادت، وفات، قیام، والد، نوعیتِ وفات؛ ہٹانے کا بٹن اور نام دبانے پر تفصیل۔

> یہ تخمینہ مطالعے کی مدد کے لیے ہے، حتمی تاریخی فیصلہ نہیں۔

## ۱۰۔ ماڈیول 4 — محفوظ، نوٹس اور تاریخ

- **محفوظ راوی (Bookmarks):** تمام بک مارک شدہ راوی کارڈز کی صورت میں۔
- **تحقیقی نوٹس:** ہر وہ راوی جس کا نوٹ محفوظ ہو؛ دبانے پر تفصیل؛ **حذف** سے نوٹ ختم۔
- **تلاش کی تاریخ:** آخری 25 تلاشیں؛ دبانے پر دوبارہ چلیں؛ `✕` سے ایک ہٹائیں؛ **تمام تاریخ حذف کریں** تصدیق کے بعد۔ پہلی بار 4 نمونہ تلاشیں دکھتی ہیں۔
- **Backup JSON:** `rijal-research-backup.json` (`app, exportedAt, bookmarks, notes, history`)۔
- **Restore:** بیک اپ فائل درآمد کر کے بک مارک/تاریخ کو یکجا (merge) اور نوٹس کو یکجا کرتا ہے؛ غلط فائل پر پیغام۔

یہ سب براؤزر کے `localStorage` میں `rijal_bookmarks`، `rijal_notes`، `rijal_history` کے نام سے محفوظ ہوتا ہے۔

## ۱۱۔ راوی کی تفصیلی ونڈو

اوپر کے بٹن: **بک مارک**، **موازنہ**، **حوالہ کاپی** (نام، انگریزی نام، کنیت، وفات، قیام، ماخذ)، **شیئر** (Web Share یا کاپی)، **بند** (بیک ڈراپ یا Esc سے بھی)۔

**منظم پروفائل:** نام کارڈ (عربی، انگریزی، کنیت) مع قسم اور دور کے بیج (`وفات N AH (صدی M)`)؛ ولادت و وفات کے کارڈ؛ **شہرِ قیام** کے کلک کے قابل بیج (کلک = اسی شہر کی تلاش)؛ **خاندان و نسب** (والد، والدہ، بھائی بہن، ازواج، اولاد) — ہر نام کلک کے قابل ہے اور پہلے 3 الفاظ سے تلاش چلاتا ہے؛ **ذاتی تحقیقی نوٹ** (خودکار محفوظ، `✓ Saved`)؛ **اصل ریکارڈ دیکھیں**۔

**أسد الغابة ریکارڈ:** **رموزِ مصادر** کی وضاحت، مکمل عربی متن، ذاتی نوٹ، اور اصل ریکارڈ۔

**jumpToName** (تلاش ٹیب کھول کر نام سے تلاش اور تاریخ میں اضافہ) اور **jumpToCity** (تلاش ٹیب، فلٹر صاف، شہر کا فلٹر لگا کر تلاش) تفصیل کو تلاش کے ماڈیول سے جوڑتے ہیں۔

## ۱۲۔ ماڈیول 5 — ٹولز اور ترتیبات

- **ڈیٹابیس منیجر:** فعال ماخذ، کل راوی، مترادفات کی تعداد، انگریزی→اردو لغت کی تعداد؛ بٹن: **Load Local data.AM**، **Reload data.AM**، **Clear Offline IndexedDB Cache** (تصدیق کے ساتھ)۔
- **خط و مطالعہ:** فونٹ سائز 85%–140% (5% قدم)، اسکرپٹ فونٹ (Amiri، Nastaliq، System)، زندہ نمونہ۔
- **ریگولر ایکسپریشن گائیڈ:** 6 آپریٹر کارڈز مع **آزمائیں** بٹن۔ سائیڈ ریل کے مدد بٹن سے بھی کھلتی ہے۔

## ۱۳۔ معاون لغات

| فائل | کب لوڈ ہوتی ہے | مواد | کہاں استعمال |
|---|---|---|---|
| `fatawa.js` | HTTP/HTTPS | 271 مترادف گروپس (`.rp("a-b-c")`) | مترادف الفاظ؛ تعداد Tools میں |
| `eng_ur_db.js` | HTTP/HTTPS | ~9,970 انگریزی→اردو اندراجات | انگریزی→اردو؛ تعداد Tools میں |
| بلٹ اِن | ہمیشہ | 14 مترادف گروپس + 27 انگریزی→اردو اندراجات | آف لائن / `file://` پر بھی |

فائل نہ ملے تو خاموشی سے نظرانداز ہوتی ہے اور ایپ نہیں رکتی۔

## ۱۴۔ تھیمز، خط اور زبان

- **تھیمز:** Daylight (ڈیفالٹ)، Compact (فلیٹ، چھوٹے کونے)، Soft (نیومورفک)، Night (رات کا اندھیرا)۔ انتخاب محفوظ (`rijal_theme`)۔
- **زبان:** اوپر کے بٹن سے اردو/انگریزی؛ اردو میں RTL اور انگریزی میں LTR؛ انتخاب محفوظ (`rijal_lang`)۔ مواد اپنی اصل زبان میں رہتا ہے۔
- **فونٹ سائز اور اسکرپٹ** بھی محفوظ رہتے ہیں۔
- **فل اسکرین** بٹن۔

## ۱۵۔ آف لائن، PWA اور ڈیٹا کا انتظام

**بوٹ ترتیب:** (1) 55 اندراجات فوراً، (2) IndexedDB کیشے کی جانچ (`RijalUlHadithProDB` → `datasets` → `Data`)، (3) http(s) پر `data.AM` پروگریس بار کے ساتھ لوڈ اور کیش، (4) ناکامی پر بینر اور فائل چننے کا بٹن، (5) ٹوسٹ پیغام۔

**اسٹوریج:** `localStorage` میں ترجیحات و ذاتی تحقیق؛ IndexedDB/`localforage` میں ڈیٹاسیٹ کیشے؛ Cache API (`rijal-ul-hadith-v1`) میں ایپ شیل۔

**سروس ورکر:** صرف HTTPS یا `localhost` پر رجسٹر ہوتا ہے؛ انسٹال پر شیل کیش، پرانے کیشے حذف، GET کے لیے کیشے اول۔

**مینی فیسٹ:** نام رجال الحدیث — Rijal ul Hadith Pro، اسٹینڈ الون، تھیم `#047857`، آئیکن `icon.png`۔

## ۱۶۔ اضافی صفحات

- **`help.html`:** اردو ریگولر ایکسپریشن گائیڈ (آپریٹر ٹیبل، مثالیں، واپس ایپ کا بٹن)۔ یہی گائیڈ Tools میں بھی ہے۔
- **`vid.html`:** `?video=<عنوان>&ytube=<لنک>`؛ صرف `youtube.com` / `youtu.be` والے محفوظ `https` لنک قبول کرتا ہے، ورنہ پیغام دکھاتا ہے۔

## ۱۷۔ کی بورڈ شارٹ کٹس

| کلید | کام |
|---|---|
| `/` | سرچ باکس پر فوکس (جب کسی خانے میں نہ لکھ رہے ہوں) |
| `Esc` | تفصیل / فلٹر / تصدیقی ڈائیلاگ بند |
| سرچ باکس میں `Enter` | فوری تلاش اور تاریخ میں محفوظ |

## ۱۸۔ ٹیکنالوجی

HTML/CSS/JavaScript (ایک ہی `index.html`، کوئی بلڈ اسٹیپ نہیں) · Tailwind CSS 3.4.17 (CDN) · Chart.js 4.4.1 (CDN) · Lucide 0.460.0 (CDN) · Google Fonts (Amiri، Inter، Noto Nastaliq Urdu) · localforage (اختیاری) · PWA (manifest + service worker)۔

## ۱۹۔ رازداری اور تحفظ

- **کوئی سرور، اکاؤنٹ، ٹریکنگ یا اینالیٹکس نہیں** — تمام ذاتی ڈیٹا صرف صارف کے براؤزر میں۔
- **XSS سے محفوظ:** تمام ڈیٹا `escHtml` سے گزر کر DOM میں آتا ہے؛ ہائی لائٹنگ بھی محفوظ۔
- **توثیق:** مقامی فائل متنی طور پر پڑھی جاتی ہے؛ متبادل ڈیٹابیس فائلیں HTML مسترد کرتی ہیں؛ `vid.html` صرف یوٹیوب لنک؛ بیک اپ بحالی JSON کی ساخت جانچتی ہے۔
- **محفوظ اسٹوریج ریپر:** `localStorage` بلاک ہو تو بھی ایپ چلتی رہتی ہے۔
- **نرم ناکامی:** کوئی فائل نہ ملے تو کم از کم پری ویو چلتا ہے۔
- **نوٹ:** Tailwind، Chart.js، Lucide اور Google Fonts عوامی CDN سے آتے ہیں؛ مکمل طور پر بند نیٹ ورک کے لیے انہیں خود ہوسٹ کریں۔

## ۲۰۔ مسائل کا حل

| مسئلہ | وجہ | حل |
|---|---|---|
| صرف 55 راوی دکھیں | `data.AM` لوڈ نہیں ہوا (`file://` یا فائل غائب) | بینر سے **Load data.AM (33k+)**، یا HTTP پر چلائیں |
| پروگریس بار رک جائے | نیٹ ورک یا `data.AM` غائب/بلاک | Tools سے **Reload data.AM** یا مقامی فائل لوڈ کریں |
| متبادل ڈیٹابیس "دستیاب نہیں" | فائل (مثلاً `quran.AM`) فولڈر میں نہیں | فائل `index.html` کے ساتھ رکھیں اور ری لوڈ کریں |
| کوئی نتیجہ نہیں | سخت فلٹر/اختیارات | فلٹر ری سیٹ کریں، **اعراب نظرانداز** / **مترادف الفاظ** آن کریں، یا تلاش آسان کریں |
| انگریزی لفظ سے کچھ نہیں ملا | **انگریزی→اردو** بند ہے یا لفظ لغت میں نہیں | اختیار آن کریں؛ عربی/اردو املا آزمائیں |
| نوٹ/بک مارک غائب | براؤزر ڈیٹا صاف ہوا | JSON بیک اپ سے بحال کریں |
| تلاش سست لگے | بہت وسیع پٹرن 33k ریکارڈز پر | نام کا کوئی لفظ یا فلٹر شامل کریں |
| آف لائن فونٹ مختلف | Google Fonts آف لائن نہیں | **System Clean Sans** اسکرپٹ فونٹ چنیں |
| شیئر نہ چلے | براؤزر میں Web Share API نہیں | متن خودبخود کاپی ہو جاتا ہے |

---

## Credits

<div align="center">

**رجال الحدیث — Rijal ul Hadith Pro**
Built as a free, offline-first research studio for students and scholars of Hadith.

**Yasin Ullah** — Bannu Software Solutions
📱 WhatsApp: 0336-1593533

*Building innovative educational technology solutions for Pakistan and beyond.*

</div>


---

## 🤲 Dua for Acceptance | دعائے قبولیت و التجا

> **وَإِذْ يَرْفَعُ إِبْرَاهِيمُ الْقَوَاعِدَ مِنَ الْبَيْتِ وَإِسْمَاعِيلُ رَبَّنَا تَقَبَّلْ مِنَّا ۖ إِنَّكَ أَنتَ السَّمِيعُ الْعَلِيمُ**
>
> *"Wa idh yarfa'u Ibrāhīmu al-qawā'ida mina al-bayti wa Ismā'īl, Rabbanā taqabbal minnā innaka anta as-Samī'u al-'Alīm."*
>
> **English Translation:** "And [mention] when Ibrāhīm was raising the foundations of the House and Ismā'īl, [saying], 'Our Lord, accept [this] from us. Indeed, You are the Hearing, the Knowing.'" — **Surah Al-Baqarah 2:127**
>
> **اردو ترجمہ:** "اور (وہ وقت بھی یاد کرو) جب ابراہیم (علیہ السلام) اور اسماعیل (علیہ السلام) بیت اللہ کی بنیادیں اٹھا رہے تھے (اور دعا مانگ رہے تھے کہ) **اے ہمارے رب! ہم سے (یہ خدمت) قبول فرما لے، بے شک تو ہی خوب سننے والا، خوب جاننے والا ہے۔**" — **سورۃ البقرۃ ۲:۱۲۷**

**عاجزانہ التجا و دعا (Urdu):**

یا اللہ! یا ارحم الراحمین! یا اکرم الاکرمین! اے ہمارے خالق و مالک، اے بے سہاروں کے سہارے اور اے ٹوٹے دلوں کے ملجا و ماویٰ!

ہم نہایت عاجزی، انکساری، شرمندگی اور شکستہ دلی کے ساتھ تیرے درِ اقدس پر ہاتھ پھیلائے کھڑے ہیں۔ ہماری کوئی اوقات نہیں، ہماری کوئی حیثیت نہیں، نہ ہمارا علم تیرے لائق ہے اور نہ ہماری یہ ٹوٹی پھوٹی محنت تیری عظمت کے شایانِ شان ہے — اگر تیرا فضل و کرم شاملِ حال نہ ہو تو ہم کچھ بھی نہیں۔ یا اللہ! جیسے تو نے سیدنا ابراہیم اور سیدنا اسماعیل علیہما السلام کی اس دعا کو شرفِ قبولیت بخشا تھا، آج اسی سنتِ ابراہیمی کے صدقے، اپنے پیارے حبیب حضرت محمد مصطفیٰ ﷺ کے طفیل، اپنی بے پایاں رحمت سے ہماری اس ناچیز سی کوشش، اس پروجیکٹ اور اس ادنیٰ سی خدمت کو اپنی بارگاہِ عالیہ میں شرفِ قبولیت عطا فرما۔

یا اللہ! اس کام کو ہم سے **قبولِ عامہ، قبولِ تامہ اور قبولِ دائمہ** عطا فرما۔ اسے ہر قسم کے ریا، دکھاوے، عُجب، تکبر، فخر اور نفسانی آمیزش سے پاک رکھ، اور اسے صرف اور صرف اپنی خالص رضا کے لیے خالص بنا دے۔ یا اللہ! ہم سے اس کام کے دوران جو بھی کوتاہیاں، غلطیاں، لغزشیں اور کمی رہ گئی ہوں، تو اپنے عفو و درگزر سے انہیں معاف فرما اور اپنی قدرتِ کاملہ سے انہیں خیر اور نفع سے بدل دے۔

یا اللہ! اس کاوش کو قیامت تک آنے والی پوری امتِ مسلمہ کے لیے علمِ نافع، ہدایت، خیر اور برکت کا ذریعہ بنا دے۔ اسے ہمارے لیے، ہمارے والدین کے لیے، ہمارے اساتذہ، مشائخ، اہلِ خانہ، احباب اور ہر اس شخص کے لیے جس نے اس کام میں ذرہ برابر بھی حصہ لیا یا اس سے فائدہ اٹھایا، **صدقۂ جاریہ، ذخیرۂ آخرت، نجات کا سبب اور تیری رضا و جنت الفردوس میں بلندیِ درجات کا ذریعہ** بنا دے۔ یا اللہ! اس کی وجہ سے ہمیں کبھی مایوسی، تکلیف یا رسوائی نہ دکھا، بلکہ اس کے نور کو دنیا کے کونے کونے تک پہنچا دے اور مرنے کے بعد بھی ہماری قبروں میں اس کی ٹھنڈک اور روشنی پہنچاتا رہ۔

یا اللہ! ہمارے دلوں کو توڑ دے مگر اپنی یاد اور محبت سے جوڑ دے، ہمارے ہاتھوں سے صرف وہی کام لے جو تجھے پسند ہو، اور ہمارا خاتمہ ایمان، عافیت اور تیری مکمل رضا پر فرما۔ یا اللہ! تو ہی سننے والا ہے، تو ہی جاننے والا ہے، تیرے سوا ہمارا کوئی نہیں — پس تو اسے قبول فرما لے، قبول فرما لے، قبول فرما لے!

**آمِین، ثم آمِین، یا رب العالمین، برحمتک یا ارحم الراحمین۔**

**Heartfelt Arabic Supplication:**

*اللَّهُمَّ إِنَّا نَسْأَلُكَ بِذِلَّتِنَا وَعَجْزِنَا وَافْتِقَارِنَا إِلَيْكَ، وَبِاسْمِكَ الْأَعْظَمِ وَرَحْمَتِكَ الَّتِي وَسِعَتْ كُلَّ شَيْءٍ، أَنْ تَتَقَبَّلَ مِنَّا هَذَا الْعَمَلَ الْيَسِيرَ قَبُولًا عَامًّا تَامًّا دَائِمًا خَالِصًا لِوَجْهِكَ الْكَرِيمِ. اللَّهُمَّ اجْعَلْهُ عِلْمًا نَافِعًا، وَصَدَقَةً جَارِيَةً، وَذُخْرًا لَنَا وَلِوَالِدَيْنَا وَلِمَشَايِخِنَا وَلِلْمُسْلِمِينَ أَجْمَعِينَ يَوْمَ لَا يَنْفَعُ مَالٌ وَلَا بَنُونَ إِلَّا مَنْ أَتَى اللَّهَ بِقَلْبٍ سَلِيمٍ. اللَّهُمَّ طَهِّرْ نِيَّاتِنَا مِنَ الرِّيَاءِ وَالْعُجْبِ وَالسُّمْعَةِ، وَاغْفِرْ تَقْصِيرَنَا وَزَلَّاتِنَا، وَانْفَعْ بِهِ عِبَادَكَ إِلَى يَوْمِ الدِّينِ، إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ. آمِينَ يَا رَبَّ الْعَالَمِينَ.*

**Humble English Dua:**

*O Allah, Most Merciful of all who show mercy, we stand before You in utter humility, helplessness, and need — fully aware that our knowledge is small, our effort is imperfect, and we have nothing worthy of Your Majesty except Your boundless grace. Just as You accepted the supplication of Prophet Ibrahim and Prophet Ismail (peace be upon them), we beg You, for the sake of Your beloved Messenger ﷺ and Your infinite mercy, to accept this humble work from us with **complete, universal, and everlasting acceptance (Qabool-e-Aama, Taama, and Daima)**.*

*Purify our intentions from every trace of showing off, pride, or self-admiration, and make it purely for Your noble Countenance. Forgive every shortcoming, mistake, and oversight in it. Make it beneficial knowledge, a source of guidance for the Ummah until the Day of Judgment, and an enduring charity (Sadaqah Jariyah), a treasure for the Hereafter, and a means of forgiveness and elevation for us, our parents, our teachers, our elders, our families, and everyone who contributed to or benefited from it. Indeed, You alone are the All-Hearing, the All-Knowing. **Ameen, thumma Ameen, Ya Rabbal Alameen.***
