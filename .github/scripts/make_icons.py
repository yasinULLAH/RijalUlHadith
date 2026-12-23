import os
import sys
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(ROOT, "icon.png")


def make_android_icons(res_dir):
    img = Image.open(SRC).convert("RGBA")
    densities = {
        "mipmap-mdpi": 48,
        "mipmap-hdpi": 72,
        "mipmap-xhdpi": 96,
        "mipmap-xxhdpi": 144,
        "mipmap-xxxhdpi": 192,
    }
    for folder, size in densities.items():
        out_dir = os.path.join(res_dir, folder)
        os.makedirs(out_dir, exist_ok=True)
        canvas = img.resize((size, size), Image.LANCZOS)
        canvas.save(os.path.join(out_dir, "ic_launcher.png"), "PNG", optimize=True)
        bg = Image.new("RGBA", (size, size), (11, 110, 79, 255))
        fg = img.copy()
        pad = int(size * 0.72)
        fg.thumbnail((pad, pad), Image.LANCZOS)
        bg.paste(fg, ((size - fg.width) // 2, (size - fg.height) // 2), fg)
        bg.save(os.path.join(out_dir, "ic_launcher_round.png"), "PNG", optimize=True)
    print(f"Generated Android launcher icons in {res_dir}")


def make_windows_ico(out_path):
    img = Image.open(SRC).convert("RGBA").resize((256, 256), Image.LANCZOS)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    img.save(out_path, format="ICO", sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    print(f"Generated Windows icon at {out_path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: make_icons.py <android|windows> <output_path>")
    mode, target = sys.argv[1], os.path.abspath(sys.argv[2])
    if mode == "android":
        make_android_icons(target)
    elif mode == "windows":
        make_windows_ico(target)
    else:
        raise SystemExit(f"Unknown mode: {mode}")
