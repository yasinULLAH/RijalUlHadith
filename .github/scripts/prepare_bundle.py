import os
import re
import shutil
import sys
import urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

ROOT_FILES = [
    "index.html",
    "fatawa.js",
    "eng_ur_db.js",
    "scopes.json",
    "version.json",
    "icon.png",
    "icon-192.png",
    "icon-512.png",
    "icon-maskable-512.png",
    "favicon.ico",
    "apple-touch-icon.png",
    "manifest.webmanifest",
    "data.AM",
    "All.AM",
    "arabi.AM",
    "lughat.AM",
    "quran.AM",
    "seerat.AM",
    "tareekh.AM",
    "sahih_muslim.json",
    "sahih_muslim_tashkeel.json",
    "sahih_muslim_extra.json.gz",
]

ROOT_DIRS = [
    "rijal_ar",
    "books",
]

VENDOR_ASSETS = [
    ("tailwind.js", "https://cdn.tailwindcss.com/3.4.17"),
    ("chart.umd.min.js", "https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"),
    ("d3.min.js", "https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js"),
    ("lucide.min.js", "https://unpkg.com/lucide@0.460.0/dist/umd/lucide.min.js"),
]


def download_vendor(dest_dir):
    vendor_dir = os.path.join(dest_dir, "vendor")
    os.makedirs(vendor_dir, exist_ok=True)
    for filename, url in VENDOR_ASSETS:
        target = os.path.join(vendor_dir, filename)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = resp.read()
        if len(data) < 1024:
            raise RuntimeError(f"Vendor download too small: {url}")
        with open(target, "wb") as f:
            f.write(data)
        print(f"Vendored {filename} ({len(data):,} bytes)")


def patch_index_html(index_path):
    with open(index_path, "r", encoding="utf-8") as f:
        html = f.read()

    replacements = [
        ("https://cdn.tailwindcss.com/3.4.17", "./vendor/tailwind.js"),
        ("https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js", "./vendor/chart.umd.min.js"),
        ("https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js", "./vendor/d3.min.js"),
        ("https://unpkg.com/lucide@0.460.0/dist/umd/lucide.min.js", "./vendor/lucide.min.js"),
    ]
    for old, new in replacements:
        if old not in html:
            raise RuntimeError(f"Expected CDN URL not found in index.html: {old}")
        html = html.replace(old, new)

    html = re.sub(
        r'<link\b[^>]*fonts\.(?:googleapis|gstatic)\.com[^>]*>\s*',
        "",
        html,
        flags=re.IGNORECASE,
    )
    html = re.sub(
        r'<script\b[^>]*pwa-register\.js[^>]*>\s*</script\s*>\s*',
        "",
        html,
        flags=re.IGNORECASE,
    )

    with open(index_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)


def copy_bundle(dest_dir):
    if os.path.exists(dest_dir):
        shutil.rmtree(dest_dir)
    os.makedirs(dest_dir, exist_ok=True)

    for rel in ROOT_FILES:
        src = os.path.join(ROOT, rel)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(dest_dir, rel))
        else:
            raise FileNotFoundError(f"Missing required file: {src}")

    for rel_dir in ROOT_DIRS:
        src_dir = os.path.join(ROOT, rel_dir)
        if not os.path.isdir(src_dir):
            raise FileNotFoundError(f"Missing required dir: {src_dir}")
        shutil.copytree(src_dir, os.path.join(dest_dir, rel_dir))

    download_vendor(dest_dir)
    patch_index_html(os.path.join(dest_dir, "index.html"))

    total = 0
    count = 0
    for r, _, files in os.walk(dest_dir):
        for name in files:
            total += os.path.getsize(os.path.join(r, name))
            count += 1
    print(f"Prepared bundle at {dest_dir}: {count} files, {total / (1024 * 1024):.2f} MB")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: prepare_bundle.py <output_dir>")
    copy_bundle(os.path.abspath(sys.argv[1]))
