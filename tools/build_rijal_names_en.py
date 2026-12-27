import argparse
import gzip
import json
import os
import re

DEFAULT_SRC = r"C:\phpserver\www\urdu-english-fiqh-corpus\gemini_rijal_tasks\rijal_names_en_map.json"
DEFAULT_OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "rijal_ar", "names_en.json.gz")


def clean_key(text):
    return re.sub(r"\s+", " ", (text or "").replace("\ufeff", "")).strip()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", default=DEFAULT_SRC)
    parser.add_argument("--out", default=DEFAULT_OUT)
    args = parser.parse_args()

    with open(args.src, "r", encoding="utf-8") as f:
        raw_map = json.load(f)

    cleaned = {}
    for k, v in raw_map.items():
        ck = clean_key(k)
        cv = (v or "").strip()
        if ck and cv:
            cleaned[ck] = cv

    payload = json.dumps(cleaned, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    tmp = args.out + ".tmp"
    with open(tmp, "wb") as f:
        with gzip.GzipFile(filename="", mode="wb", fileobj=f, compresslevel=9, mtime=0) as gz:
            gz.write(payload)
    os.replace(tmp, args.out)

    gz_size = os.path.getsize(args.out)
    print(f"entries={len(cleaned)} raw={len(payload)/1048576:.2f} MB gz={gz_size/1048576:.2f} MB out={args.out}")


if __name__ == "__main__":
    main()
