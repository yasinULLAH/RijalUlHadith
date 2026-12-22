# 📚 رجال الحدیث — Rijal ul Hadith Pro · Comprehensive Feature Report

> **Complete, detailed and professional report of every module, feature, functionality and capability in the application.**

---

## 📊 Database at a Glance

| 📌 Metric | 🔢 Value |
|---|---|
| Total records in `data.AM` | **33,018** |
| Structured narrator profiles (`structured`) | **25,251** |
| *Usd al-Ghabah* classical biographies (`usd`) | **7,767** |
| Martyrs identified (`شہید`) | **317** |
| Embedded instant-preview records | **55** |
| Synonym groups (`fatawa.js` + built-in) | **271 + 14** |
| English → Urdu dictionary entries (`eng_ur_db.js` + built-in) | **~9,970 + 27** |
| Main modules / tabs | **8** (Search, Sahih Muslim, Arabic Rijal, Hadith Books, Explore, Compare, Saved, Tools) |
| Themes | **4** (Daylight, Compact, Soft, Night) |
| UI languages | **2** (Urdu RTL / English LTR) |
| External runtime dependencies | Tailwind CSS, Chart.js, Lucide, Google Fonts (all CDN) |
| Backend / login required | **None — 100% client-side** |

---

## 🧩 Module & Feature Matrix

| 📋 Module & Features | ✨ Key Capabilities | 🔐 Security & Access |
|---------------------|-------------------|-------------------|
| **🔍 Core Search Engine**<br>✅ Live search with 180 ms debounce<br>✅ Instant Enter / button search<br>✅ Arabic / Urdu / English multilingual search<br>✅ Word-order-independent AND matching<br>✅ Exact-phrase ordered mode<br>✅ Multi-branch AND (`&` / `\|`) and OR (`/`) queries<br>✅ Safe HTML search-term highlighting<br>✅ Search timing badge (ms)<br>✅ Result count display<br>✅ Infinite scroll + Load More (40 per page)<br>✅ Secondary refine-within-results field<br>✅ Random "منتخب راوی" discovery (20 records)<br>✅ One-tap result export (TXT, up to 500 records) | ⚡ Order-independent O(k) matching — no freeze even on 33k records<br>🔎 Diacritic & letter-variant normalization (أ→ا، ي→ی، ك→ک، ة→ہ)<br>📝 Highlighted matches inside Arabic/Urdu/English text<br>📱 Works with `dir="auto"` for all scripts<br>📤 Raw-record text export | 🛡️ HTML-escaped rendering of all results and highlights<br>🔄 Invalid patterns fall back to safe literal search<br>👁️ Role-free local use — no login<br>📝 Search queries saved only in local history |
| **📜 Arabic Rijal & Jarh/Ta'dil (رجال عربی)**<br>✅ 34,109 Arabic profiles<br>✅ 180,868 quotes with citations<br>✅ Ibn Hajar & Dhahabi ranks<br>✅ 295,874 teacher/student links<br>✅ 6.33M isnad appearances across 58 books<br>✅ Tabaqah + quality filters<br>✅ Name search (Arabic-normalized)<br>✅ Linked Urdu profile / fallback search<br>✅ Lazy gzip shards + IndexedDB cache | 🧑‍⚖️ Classical Jarh & Ta'dil research<br>🔗 Narrator network exploration<br>📚 Hadith provenance across the corpus<br>🧭 Rapid profile discovery<br>📱 Mobile-friendly sheets | 🛡️ All text HTML-escaped<br>📦 Native `DecompressionStream`<br>🗄️ Profiles/index cached in IndexedDB<br>⚡ Shards loaded on demand<br>🧯 Graceful retry + errors |
| **📚 Hadith Books Reader (کتب حدیث)**<br>✅ 36,270 hadiths / 6 books<br>✅ 357 chapter groups<br>✅ Arabic with tashkeel toggle<br>✅ Urdu translations with translator<br>✅ Takhreej + grading badges<br>✅ In-book Arabic/Urdu/English search<br>✅ Exact hadith-number jump<br>✅ Chain narrators → Arabic profiles<br>✅ Prev/next + copy<br>✅ Deep links from Rijal appearances | 📖 Read the Sahih Sitta offline<br>🔗 Isnad → Jarh & Ta'dil in one tap<br>🔍 Fast in-book search<br>📱 Mobile reader sheet | 🛡️ HTML-escaped text<br>📦 gzip + `DecompressionStream`<br>💾 Per-book IndexedDB cache<br>⚡ One book in memory at a time |
| **📖 Sahih Muslim Reader (صحیح مسلم)**<br>✅ 7,748 hadiths across 57 books<br>✅ 1,353 chapters / sections with counts<br>✅ 14,155 isnad chains rendered as pills<br>✅ Clickable narrator pills → full narrator profile<br>✅ Book dropdown + chapter chips + paginated cards<br>✅ Tashkeel toggle (lazy vocalized matn)<br>✅ Matn + narrator search across all books<br>✅ Narrator filter from detail sheet<br>✅ Copy/share hadith with isnad citation<br>✅ 197 blank-matn records handled gracefully<br>✅ Explore KPI card + top 12 narrators | 📚 Complete Sahih Muslim reading experience<br>🔗 Every sanad narrator links to the rijāl database<br>🔍 Search within matn or chain names<br>🎛️ Book/section navigation<br>📋 One-tap citation copy/share<br>📊 Live dataset KPIs | 🛡️ All hadith text and narrator names HTML-escaped<br>💾 IndexedDB cache (`rijal_sm_data_v1`)<br>📥 Tashkeel cached separately (`rijal_sm_tashkeel_v1`)<br>🔐 No external requests after load |
| **🧪 Urdu Regex Operator Engine**<br>✅ 1-tap operator chips insert symbols at cursor<br>✅ `۔` any characters (0+) → `.*`<br>✅ `،` at least one character → `.+`<br>✅ `/` word-level OR<br>✅ `&` branch AND<br>✅ `'` optional single character → `.?`<br>✅ `٪` exact whole word<br>✅ `ٓ` letter-gap wildcard<br>✅ `11۔20` numeric length range<br>✅ `لفظ؛` optional word<br>✅ `a:b` character class<br>✅ `؎` any single character<br>✅ `؟` zero-to-two characters<br>✅ `٭` start-of-text anchor<br>✅ Legacy Maktabatullah syntax compatibility<br>✅ Built-in visual guide with "Try" samples | 🎯 Precise scholarly queries (e.g. `فر۔ض`, `انک'ر`, `عمر٪`)<br>📚 100% Maktabatullah syntax compatible badge<br>🧩 Compiler converts legacy operators to valid regex safely<br>🧪 Sample buttons run live searches instantly | 🛡️ All user input escaped before RegExp construction<br>🧯 Try/catch fallback to literal search<br>📝 No unsafe `eval` — patterns compiled from constants only |
| **🎛️ Search Options**<br>✅ اعراب نظرانداز / Ignore Harakat (default ON)<br>✅ ترتیب آزاد / Any Order (default ON)<br>✅ مترادف الفاظ / Synonyms (default OFF)<br>✅ انگریزی→اردو / Eng→Urdu Dictionary (default OFF)<br>✅ Instant re-run on toggle<br>✅ Visual active state on chips | 🌍 Search with or without diacritics<br>🔁 Synonym expansion (مکہ = مكة = Makkah = Mecca)<br>🔤 English query translated to Arabic/Urdu<br>⚡ Instant feedback | ✅ Wrapped rule engine — no monkey-patching<br>🛡️ Escaped synonym terms<br>📝 Options are session state only |
| **🗂️ Advanced Filters (Bottom Sheet)**<br>✅ Record type: All / Structured / Usd al-Ghabah<br>✅ Era by death century: 1–50, 51–100, 101–150, 151–200, 201–300, 301+ AH<br>✅ Manner of death: All / Martyr / Natural<br>✅ City of residence: Medina, Makkah, Kufa, Basra, Damascus, Baghdad, Egypt, Hijaz, Sham<br>✅ Search field scope: All / Name & Kunyah / Family Tree / Cities & Dates<br>✅ Active filter count badge<br>✅ Removable active filter pills<br>✅ Reset Filters + Apply Filters | 🎯 Multi-dimensional result narrowing<br>📊 Missing death-year records excluded from era filters<br>🏷️ One-tap filter removal from pills<br>🔄 Scope changes target normalized name/family/geo strings | ✅ Filter state resets cleanly<br>📝 No persistent filter leakage between sessions<br>🛡️ Normalized comparisons against injection |
| **↕️ Sorting & Refinement**<br>✅ Relevance<br>✅ Shortest record first<br>✅ Death year ascending (AH ↑)<br>✅ Death year descending (AH ↓)<br>✅ Alphabetical (Arabic locale)<br>✅ Secondary filter box with own debounce<br>✅ Clear secondary filter button | ⚡ Instant re-sort on change<br>📏 Length-based study of concise vs detailed entries<br>🕰️ Chronological ordering of narrators | ✅ Safe array copy before sorting<br>🛡️ Locale-aware Arabic collation |
| **👤 Narrator Detail Sheet**<br>✅ Opens from cards, bookmarks, notes, compare, spotlight<br>✅ Type badge (Narrator / Martyr / Usd al-Ghabah)<br>✅ Era badge (وفات N AH · صدی M)<br>✅ Arabic + English name + Kunyah card<br>✅ Birth & death cards with place<br>✅ Cities of residence as clickable pills<br>✅ Strict structured vs classical biography views<br>✅ Classical source sigla legend (ب د ع س)<br>✅ Full classical biography text<br>✅ Personal research note box with auto-save<br>✅ "View Raw data.AM Entry" collapsible<br>✅ Bookmark / Compare / Copy Citation / Share actions<br>✅ Backdrop click & Esc to close | 🧬 Rich genealogy and chronology in one sheet<br>📍 Click city → filtered search<br>📋 One-tap formatted citation for papers<br>📤 Web Share API with clipboard fallback<br>💾 Auto-saving note with "✓ Saved" indicator | 🛡️ All fields HTML-escaped<br>🔐 No data leaves the device<br>🖱️ Event propagation stopped on action buttons |
| **🌳 Interactive Genealogy Explorer**<br>✅ Father, Mother, Siblings, Spouses, Children sections<br>✅ Heuristic name splitting into clickable pills<br>✅ `jumpToName` search on first 3 meaningful words<br>✅ Handles "None" values gracefully<br>✅ Connects every family member to the search engine | 👨‍👩‍👧‍👦 Navigate the family graph without manual typing<br>🔗 Seamless detail → search → detail loop<br>🧭 Removes parentheses and keeps best-recall tokens | ✅ Names escaped in onclick attributes<br>🛡️ Quotes escaped against attribute breakout<br>📝 Every jump is recorded in search history |
| **⚖️ Compare & Isnad Mu'asarah**<br>✅ Add up to 3 narrators from any card, sheet, or list<br>✅ Compare counter badges (desktop rail + mobile nav)<br>✅ Pairwise chronological overlap analysis<br>✅ Est. birth = death − 65 AH when birth unknown<br>✅ "معاصرت ممکن" green verdict<br>✅ "عدم معاصرت" red verdict<br>✅ "تاریخی ڈیٹا نامکمل" slate verdict<br>✅ Shared cities detection<br>✅ Side-by-side comparison cards (kunyah, birth, death, residence, father, manner)<br>✅ Load Example demo comparison<br>✅ Clear all comparison<br>✅ Remove individual narrator | 🕰️ Mu'asarah (contemporary overlap) estimate per pair<br>🏙️ Shared geographic connection analysis<br>📊 Clear color-coded verdict badges<br>🎯 Up to 3-way pairwise matrix (3 pairs) | ✅ Note clearly states it is a study aid, not a definitive verdict<br>🛡️ All names and cities escaped<br>💾 Compare list persisted in localStorage (`rijal_compare`) |
| **🔖 Bookmarks (محفوظ راوی)**<br>✅ One-tap bookmark on cards and detail sheet<br>✅ Bookmark counter (rail + mobile badge)<br>✅ Saved tab listing with full narrator cards<br>✅ Remove from bookmarks<br>✅ Persisted in `localStorage`<br>✅ Deterministic record keys survive reloads | 🗂️ Personal research shortlist<br>⚡ Instant add/remove feedback via toast<br>🔄 Works across sessions | 🔐 Stored only on device<br>🛡️ Duplicate-safe array handling<br>💾 Storage wrapper catches blocked-storage errors |
| **📝 Research Notes**<br>✅ Per-narrator note textarea<br>✅ Auto-save on typing<br>✅ "✓ Saved" indicator (1.2 s)<br>✅ Notes list in Saved tab<br>✅ Click note → open narrator<br>✅ Delete note with dedicated button<br>✅ Notes shown badge on narrator cards<br>✅ `dir="auto"` for Arabic/Urdu/English notes<br>✅ Persisted in `localStorage` | ✍️ Personal commentary, references, jarh-o-ta'deel notes<br>🔎 Easy retrieval from notes list<br>📋 Notes merge cleanly on backup restore | 🔐 Device-only storage<br>🛡️ Note content escaped before rendering<br>🗑️ Explicit delete action |
| **🕘 Search History**<br>✅ Last 25 searches stored<br>✅ Recent strip of 8 one-tap chips<br>✅ Full history list in Saved tab<br>✅ Click to re-run query<br>✅ Delete single item<br>✅ Clear all with confirmation modal<br>✅ 4 starter queries for first-time users<br>✅ Legacy `searchT` migration support | 🔁 Resume previous research instantly<br>📱 One-tap chips under the search box<br>🧹 Granular history management | 🛡️ All queries escaped with `escHtml`<br>💾 Local-only storage (`rijal_history`)<br>✅ Confirmation required before clearing all |
| **💡 Discovery & Quick Collections**<br>✅ 20 random featured narrators<br>✅ Daily/featured Narrator Spotlight<br>✅ "Next Narrator" randomizer<br>✅ 8 curated quick collections: Khulafa & 10 Mubasharah, Mothers of the Believers, Martyrs, Female Narrators, Usd al-Ghabah, Madinah, Kufa, Basra<br>✅ One-tap collection launches search<br>✅ Clickable spotlight opens detail | 🎲 New discoveries with one tap<br>📚 Ready-made scholarly queries<br>⏱️ Instant collection results | ✅ Rich records prioritized in random sampling<br>🛡️ Safe state resets before each collection<br>📝 Collections respect active search options |
| **📈 Analytics Dashboard (Explore)**<br>✅ 4 KPI cards: Total, Structured, Usd al-Ghabah, Martyrs<br>✅ Chart.js century bar chart (1st, 2nd, 3rd, 4th+ AH)<br>✅ Top 14 centers of Hadith with counts<br>✅ Clickable city chips<br>✅ Daily narrator spotlight<br>✅ Auto-recompute on dataset load<br>✅ Chart resize on tab activation | 📊 Visual data insights<br>🏙️ Geographic distribution at a glance<br>🕰️ Era distribution of narrators<br>🔄 Live updates after loading new data | 👁️ Read-only analytics<br>🛡️ Chart data from parsed, escaped values<br>📱 Responsive canvas |
| **📖 Companion Dictionaries**<br>✅ `fatawa.js` synonym group parser (271 groups)<br>✅ `eng_ur_db.js` English→Urdu parser (~9,970 entries)<br>✅ Built-in fallback synonyms (14 groups)<br>✅ Built-in English→Urdu map (27 entries)<br>✅ Live counts displayed in Tools<br>✅ Graceful silent failure if files missing<br>✅ Works with multi-word English keys | 🌐 Synonym-aware scholarly search<br>🔤 English-first search convenience<br>📦 Works offline via built-in fallbacks<br>⚡ Parsed once at startup | ✅ Only loaded over HTTP/HTTPS<br>🛡️ HTML responses rejected<br>🧯 Fetch errors caught silently |
| **💾 Database Manager & Loader**<br>✅ Embedded 55-record instant preview<br>✅ IndexedDB cache check on boot<br>✅ Streaming `data.AM` fetch with progress bar<br>✅ Automatic IndexedDB caching<br>✅ Local file upload (`.AM`, `.am`, `.txt`, `.json`)<br>✅ Network reload (`Reload data.AM`)<br>✅ Clear offline cache with confirmation<br>✅ Active source / total / dictionary counters<br>✅ `--1--` or newline delimiter support<br>✅ HTML-response validation<br>✅ `?Select` multi-database bar: data.AM, quran.AM, lughat.AM, seerat.AM, tareekh.AM, arabi.AM, All.AM<br>✅ Cache-first alternate DB loading with per-file cache | ⚡ Interactive in under 50 ms<br>📶 Streamed progress percentage<br>📂 Works on `file://` via file picker<br>🗃️ Multi-dataset research scopes<br>🔁 One-click reload | ✅ IDB errors caught<br>🛡️ Non-dataset HTML rejected<br>👁️ Local files read as text only<br>🗑️ Cache clear requires confirmation<br>🔐 Bookmarks/notes untouched by cache clear |
| **💿 Backup, Restore & Export**<br>✅ JSON backup of bookmarks, notes, history<br>✅ Timestamped export payload<br>✅ Restore by merging bookmarks, notes, history<br>✅ Invalid JSON rejected with toast<br>✅ Export current search results (TXT, up to 500)<br>✅ One-click download helper<br>✅ File input reset for repeat imports | 🛟 Protect personal research<br>🔄 Move research between devices<br>📤 Share raw result records<br>🧩 Non-destructive merge restore | ✅ JSON shape validated<br>🛡️ No execution of imported content<br>📝 Import merges only known fields<br>🗂️ Blob URL revoked after download |
| **🎨 Themes & Visual Design**<br>✅ Daylight Emerald theme<br>✅ Compact Flat research theme<br>✅ Soft Neumorphism theme<br>✅ Night reading theme<br>✅ CSS variable-driven theming<br>✅ Theme persisted in `localStorage`<br>✅ Islamic emerald/gold palette<br>✅ Responsive card-based layout<br>✅ Bottom sheets on mobile / centered dialogs on desktop<br>✅ Active nav states<br>✅ Highlight styling per theme<br>✅ RTL-friendly logical properties | 🎨 Comfortable reading day and night<br>📱 Mobile-first responsive design<br>🖥️ Desktop side-rail layout<br>⚡ Instant theme switch<br>✨ Polished hover/active micro-interactions | ✅ No external theme scripts<br>💾 Safe localStorage wrapper<br>🛡️ Theme values mapped from fixed set |
| **🔤 Typography & Reading Controls**<br>✅ Font size slider 85%–140% (5% steps)<br>✅ Live font size percentage display<br>✅ 3 script fonts: Amiri Naskh, Noto Nastaliq/Jameel Noori, System Sans<br>✅ Live Arabic sample preview<br>✅ Applies to reader text & titles<br>✅ Settings persisted | 👓 Accessibility for all ages<br>📜 Classical Naskh vs Urdu Nastaliq choice<br>📱 Better readability on small screens | ✅ Predefined font maps only<br>💾 Persisted locally<br>🛡️ CSS custom property scaling |
| **🌍 Language & RTL Support**<br>✅ Urdu / English UI toggle<br>✅ 35+ i18n labels<br>✅ Automatic `dir="rtl"` / `dir="ltr"`<br>✅ `lang` attribute update<br>✅ Persisted language choice<br>✅ Bilingual UI badge (EN / اردو)<br>✅ Arabic/Urdu fonts loaded from Google Fonts | 🌐 Inclusive bilingual interface<br>📐 Correct RTL layout mirroring<br>🔄 Instant switching<br>📱 All labels localized | ✅ Fixed i18n dictionary (no eval)<br>🛡️ `textContent` used for labels<br>💾 Local persisted preference |
| **📱 PWA & Offline Mode**<br>✅ Web App Manifest (standalone)<br>✅ Theme & background colors<br>✅ 192×192 app icon<br>✅ Service worker registration on HTTPS/localhost<br>✅ App-shell cache-first strategy<br>✅ Old cache cleanup on activate<br>✅ Offline dataset via IndexedDB<br>✅ Installable on Android/desktop | 📲 App-like installed experience<br>🌐 Works fully offline after first load<br>⚡ Fast repeat launches<br>🔄 Auto-update cache name management | ✅ Service worker scope limited to app<br>🔐 Cache only static shell + local data<br>🧯 Registration failure ignored safely |
| **📄 Extra Pages**<br>✅ `help.html` — Urdu Regex guide with operator table<br>✅ Back-to-app button<br>✅ `vid.html` — video helper page<br>✅ `?video=` title parameter<br>✅ `?ytube=` URL parameter<br>✅ Strict YouTube domain validation<br>✅ Safe `target="_blank" rel="noopener noreferrer"`<br>✅ Error message for invalid links | 📚 Standalone shareable help page<br>🎬 Safe video link launcher<br>📱 Mobile-friendly layouts | ✅ Only `https://youtube.com`, `www.youtube.com`, `youtu.be` accepted<br>🛡️ `noopener noreferrer` on external link<br>🧼 Text content set via `textContent` |
| **🧭 Navigation & Shell**<br>✅ 5-tab navigation<br>✅ Desktop sticky side rail<br>✅ Mobile bottom tab bar with pill indicators<br>✅ Compare & Saved count badges<br>✅ Sticky top header<br>✅ Fullscreen toggle<br>✅ Help button<br>✅ Toast notifications<br>✅ Confirmation modal<br>✅ Keyboard shortcuts (`/` search, `Esc` close)<br>✅ Scroll-to-top on tab change<br>✅ Loading banner with dismiss | 🧭 Consistent navigation on all devices<br>🔔 Immediate action feedback<br>⌨️ Keyboard-friendly research<br>🖱️ Modal confirmations for destructive actions | ✅ Esc closes all overlays<br>🛡️ Confirm resolver cleared after use<br>📝 Toast messages non-blocking |
| **🔐 Privacy & Security**<br>✅ Zero backend / zero accounts<br>✅ No tracking or analytics<br>✅ No cookies<br>✅ HTML escaping on all dataset rendering<br>✅ XSS-safe highlighting<br>✅ Safe localStorage wrapper<br>✅ Backup import validation<br>✅ HTML rejection on data fetch<br>✅ YouTube URL validation<br>✅ No `eval` / dynamic code execution<br>✅ External share fallback to clipboard | 🔒 Complete local privacy<br>🛡️ Defense-in-depth rendering<br>🧯 Graceful degradation on blocked storage<br>📋 Transparent data handling | ✅ Data stays on user device<br>✅ Inputs validated before use<br>✅ Errors caught without breaking app<br>✅ README documents CDN caveat for air-gapped use |
| **⚡ Performance & Reliability**<br>✅ Precomputed normalized search strings<br>✅ Single-pass dataset parsing<br>✅ O(k) order-independent matching<br>✅ Paginated rendering (40 cards)<br>✅ IntersectionObserver infinite scroll<br>✅ Debounced search & secondary filter<br>✅ Embedded instant preview<br>✅ IndexedDB dataset cache<br>✅ Chart destroyed before re-create<br>✅ Graceful fallbacks at every step<br>✅ Zero-regression core engine | 🚀 Fast on 33k records<br>📱 Smooth on low-end phones<br>🔄 No reload loops<br>🛟 Always interactive even when files missing<br>🧠 Low memory footprint | ✅ No blocking scripts<br>🛡️ Try/catch around async boot<br>✅ Safe DOM insertion |

---

## 🏆 System Highlights

| 🌟 Category | 🎯 Key Achievements |
|------------|-------------------|
| **📚 Data Depth** | 33,018 records — 25,251 structured narrator profiles and 7,767 *Usd al-Ghabah* classical biographies, with 317 identified martyrs and 55 embedded instant-preview records |
| **🔎 Search Intelligence** | Multilingual Arabic/Urdu/English search, full Urdu regex operator engine (6 primary + 9 extended/legacy operators), AND/OR logic, order-free matching, diacritic normalization, exact-word mode |
| **🌐 Bilingual Research Aids** | 271 synonym groups (`fatawa.js`) and ~9,970 English→Urdu dictionary entries (`eng_ur_db.js`) with built-in offline fallbacks |
| **🧬 Genealogy & Chronology** | Interactive clickable family tree, clickable city filters, era badges, death-century analytics and pairwise Mu'asarah (contemporary overlap) estimation |
| **🔖 Personal Research Workspace** | Bookmarks, auto-saving per-narrator notes, 25-item search history, JSON backup/restore with merge, TXT result export |
| **📊 Analytics** | 4 KPI cards, Chart.js century distribution chart, top 14 centers of Hadith, daily narrator spotlight and 8 curated quick collections |
| **🎨 Accessibility & UX** | 4 themes, 85–140% font sizing, Amiri/Nastaliq/System fonts, Urdu RTL / English LTR toggle, fullscreen mode, keyboard shortcuts, mobile-first responsive layout |
| **📱 Offline & PWA** | Installable PWA with service-worker app-shell cache, IndexedDB dataset cache, streaming load progress, local file loading, and `?Select` multi-database support |
| **🔐 Privacy** | 100% client-side — no server, no login, no tracking; all data stays on the user's device; XSS-safe rendering; validated imports |
| **🖨️ Safe Sharing** | Copy formatted citation, Web Share API with clipboard fallback, safe YouTube helper page, standalone regex help page |

---

## 🗂️ Tab-by-Tab Function Reference

| 🖥️ Tab | 🎯 Purpose | ✅ What You Can Do |
|---|---|---|
| **🔍 تلاش / Search** | Find any narrator | Search in 3 languages, use operators, apply filters, refine & sort, discover random narrators, export results, open details |
| **📖 صحیح مسلم / Sahih Muslim** | Read and research Sahih Muslim | Browse 57 books and 1,353 chapters, search matn/narrators, toggle Tashkeel, click isnad narrators, copy/share hadiths |
| **📜 رجال (عربی) / Arabic Rijal** | Jarh & Ta'dil research | Search 34,109 Arabic profiles, filter by tabaqah/rank, read 180,868 quotes with citations, explore teachers/students, see isnad appearances in 58 books, open the linked Urdu profile |
| **📚 کتب حدیث / Hadith Books** | Read the Sahih Sitta | Switch between 6 books, filter by chapter, search Arabic/Urdu/English or hadith number, toggle tashkeel, read translations/takhreej/grading, click chain narrators for Jarh & Ta'dil profiles, copy or step through hadiths |
| **🧭 دریافت / Explore** | Understand the dataset | View KPIs, daily spotlight, quick collections, century chart, top cities |
| **⚖️ موازنہ / Compare** | Compare narrators | Add up to 3 narrators, view overlap verdicts and shared cities, load example, clear list |
| **🔖 محفوظ / Saved** | Keep your research | Manage bookmarks, notes, history, and backup/restore |
| **🛠️ ٹولز / Tools** | Configure & manage | View database counters, load/reload/clear cache, adjust fonts, read regex guide, try samples |

---

## 📁 File Inventory

| File | Type | Purpose |
|---|---|---|
| `index.html` | App | Full application shell, styles, markup, i18n, embedded preview, core engine |
| `data.AM` | Dataset | 33,018 narrator records (newline-delimited UTF-8) |
| `eng_ur_db.js` | Dictionary | English→Urdu mapping (~9,970 entries) |
| `fatawa.js` | Dictionary | 271 synonym groups |
| `fatawa_eng.js` | Notes | English synonym replacement notes |
| `help.html` | Page | Standalone Urdu regex guide |
| `vid.html` | Page | Safe YouTube video helper |
| `manifest.webmanifest` | PWA | App manifest |
| `sw.js` | PWA | Service worker (app-shell cache) |
| `icon.png` | Asset | 192×192 app icon |
| `localforage.js` | Library | Optional IndexedDB wrapper |
| `jquery.min.js` | Library | Legacy helper (unused by core engine) |

---

## 👨‍💻 Created By

<div align="center">

**Yasin Ullah** – Bannu Software Solutions
📱 WhatsApp: 0336-1593533

*Building innovative educational technology solutions for Pakistan and beyond*

</div>
