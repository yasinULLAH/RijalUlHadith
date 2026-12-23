# GitHub Repository Metadata — رجال الحدیث (Rijal ul Hadith Pro)

Use this file to fill the **About** panel of the GitHub repository (Settings → General / Edit repository details). All fields are ready to copy-paste.

---

## 1. Repository Name (suggested)

`rijal-ul-hadith-pro`

Alternatives:
- `rijal-ul-hadith`
- `rijal-al-hadith`

---

## 2. Description (About — short, max ~160 characters)

**English:**
> Complete offline Hadith narrator & Sahabah encyclopedia (PWA, Android APK & Portable Windows EXE) — 33k+ Urdu & 34k+ Arabic profiles, Jarh wa Ta'dil, and 55 Hadith books built in.

**Urdu:**
> حدیث کے راویوں اور صحابہ کرام کا مکمل آف لائن انسائیکلوپیڈیا (PWA، اینڈرائیڈ APK اور ونڈوز پورٹیبل EXE) — اردو و عربی رجال، جرح و تعدیل اور 55 کتبِ حدیث پہلے سے شامل۔

**Short bilingual:**
> رجال الحدیث — Offline Hadith narrator & Sahabah encyclopedia · 33k+ records · Regex search · Genealogy · Mu'asarah.

---

## 3. Website Field

Set to your live hosted URL, for example:

```
https://<your-username>.github.io/rijal-ul-hadith-pro/
```

---

## 4. Topics (Tags)

Add these in the About panel (GitHub allows up to 20):

```
hadith
rijal-ul-hadith
asma-al-rijal
sahabah
islamic-library
hadith-narrators
islamic-studies
urdu
arabic
regex-search
offline-first
pwa
progressive-web-app
javascript
single-page-app
tailwindcss
chartjs
localstorage
indexeddb
islamic-app
```

Core 10 if you want a shorter list:

```
hadith, rijal-ul-hadith, sahabah, islamic-library, urdu, regex-search, offline-first, pwa, javascript, islamic-app
```

---

## 5. Long Description (for Marketplace / Portfolio / README intro)

**Rijal ul Hadith Pro** is a mobile-first, offline-capable single-page web application for the study of Hadith narrators (*Rijal al-Hadith / Asma al-Rijal*) and the Companions (*Sahabah*). It bundles 33,018 records — 25,251 structured narrator profiles and 7,767 *Usd al-Ghabah* classical biographies — into a fast research studio with:

- Urdu/Arabic/English search, full Urdu regex operators (`۔ ، / & ' ٪` and legacy Maktabatullah syntax), synonyms and English→Urdu dictionary support.
- Multi-facet filtering by record type, death century, manner of death, city, and search scope.
- Interactive genealogy explorer and clickable city navigation.
- Side-by-side comparison of up to 3 narrators with chronological *Mu'asarah* overlap analysis.
- Bookmarks, research notes, search history, JSON backup/restore, and TXT export.
- Analytics dashboard with KPI cards, century chart, top centers of Hadith, daily spotlight, and 8 curated collections.
- 4 themes, adjustable typography, Urdu RTL / English LTR interface, keyboard shortcuts, and full PWA offline support.

No server, no login, no tracking — all personal research data stays on the user's device.

---

## 6. Social Preview Image

| Field | Value |
|---|---|
| Image file | `social-preview.png` (**1280×640**) — ready to upload |
| Suggested preview text | **Rijal ul Hadith Pro** · Offline Hadith Narrators & Sahabah Encyclopedia · Android Live & Offline APKs · Windows Portable EXE |
| Where to set | Repository Settings → General → Social preview → Edit → Upload `social-preview.png` |

> Tip: create a 1280×640 banner with the app name in Arabic/Urdu and English, the emerald `#047857` theme color, and the line "33,000+ Narrators · Offline Research Studio".

---

### Direct Release Downloads (Auto-built via GitHub Actions)
- **Android Live APK (Recommended):** `https://github.com/yasinULLAH/RijalUlHadith/releases/latest/download/RijalUlHadith-live.apk`
- **Android Offline APK:** `https://github.com/yasinULLAH/RijalUlHadith/releases/latest` (`RijalUlHadith-v<version>-offline.apk`)
- **Windows Portable EXE (Full Offline):** `https://github.com/yasinULLAH/RijalUlHadith/releases/latest/download/RijalUlHadith-portable.exe`
- **Releases Page & SHA256SUMS:** `https://github.com/yasinULLAH/RijalUlHadith/releases`

## 7. Repository Settings Checklist

- [ ] **About → Description**: paste section 2
- [ ] **About → Website**: paste section 3
- [ ] **About → Topics**: paste section 4
- [ ] **Social preview**: upload a 1280×640 banner (section 6)
- [ ] **Releases**: tag `v1.0.0` and attach the app folder as a ZIP
- [ ] **Issues**: enable for bug reports and feature requests
- [ ] **Discussions**: optional — enable for scholarly feedback
- [ ] **License**: add a `LICENSE` file if you want to publish usage terms
- [ ] **Pages**: enable GitHub Pages from the `main` branch root to host the PWA live

---

## 8. HTML / Open Graph Meta (already added to `index.html`)

The `<head>` of `index.html` now includes:

- `description`, `keywords`, `author`, `robots`, `color-scheme`
- Open Graph: `og:type`, `og:title`, `og:description`, `og:image`, `og:locale`, `og:locale:alternate`, `og:site_name`
- Twitter Card: `twitter:card`, `twitter:title`, `twitter:description`, `twitter:image`

These tags help search engines and social platforms show a correct title, description and icon when the hosted app link is shared.

---

## 9. Suggested Release Notes (v1.0.0)

```
Rijal ul Hadith Pro — v1.0.0

- 33,018 narrator & Sahabah records (data.AM)
- Multilingual Urdu/Arabic/English search with Urdu regex operators
- Advanced filters, sorting, and refine-within-results
- Interactive genealogy explorer & clickable cities
- Compare up to 3 narrators with Mu'asarah overlap analysis
- Bookmarks, research notes, search history, JSON backup/restore
- Analytics dashboard, century chart, quick collections, daily spotlight
- 4 themes, typography controls, Urdu/English UI, PWA offline support
```
