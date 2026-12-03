"""Combine stills into a numbered contact sheet, to check faces, hair color, props and whether left and right are reversed at a glance.

    python -I contact_sheet.py out.jpg stills/S01.png stills/S02.png ...
    python -I contact_sheet.py out.jpg --dir stills S01 S02 S03      # IDs only; .png is added
    python -I contact_sheet.py out.jpg --dir stills --cols 4 --width 400 "S0*.png"   # wildcards work

Uses Pillow only; no ffmpeg needed.
"""
import argparse
import glob
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def resolve(items, base):
    out = []
    for it in items:
        p = Path(it)
        if base and not p.is_absolute():
            p = Path(base) / (it if p.suffix else f"{it}.png")
        if any(c in str(p) for c in "*?["):
            hits = sorted(h for h in glob.glob(str(p)) if Path(h).is_file())
            if not hits:
                sys.exit(f"no images match: {p}")
            out += [Path(h) for h in hits]
        else:
            out.append(p)
    return out


def label_font(size):
    for name in ("arial.ttf", "DejaVuSans.ttf", "Arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def positive_int(x):
    v = int(x)
    if v <= 0:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return v


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Contact sheet of stills")
    ap.add_argument("out")
    ap.add_argument("images", nargs="+", help="image paths, or image IDs when using --dir")
    ap.add_argument("--dir", help="folder containing the images")
    ap.add_argument("--cols", type=positive_int, default=3)
    ap.add_argument("--width", type=positive_int, default=560, help="tile width in pixels (tiles are 16:9)")
    a = ap.parse_args()

    paths = resolve(a.images, a.dir)
    if not paths:
        sys.exit("no images matched")
    missing = [str(p) for p in paths if not p.is_file()]
    if missing:
        sys.exit("image files not found: " + ", ".join(missing))
    tw, gap = a.width, 6
    th = round(tw * 9 / 16)
    rows = -(-len(paths) // a.cols)
    sheet = Image.new("RGB", (a.cols * tw + (a.cols + 1) * gap, rows * th + (rows + 1) * gap), (12, 14, 20))
    f = label_font(max(12, tw // 22))
    for k, p in enumerate(paths):
        im = Image.open(p).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        d = ImageDraw.Draw(im)
        box = d.textbbox((8, 6), p.stem, font=f)
        d.rectangle((0, 0, box[2] + 8, box[3] + 6), fill=(0, 0, 0))
        d.text((8, 6), p.stem, font=f, fill=(235, 235, 235))
        sheet.paste(im, (gap + (k % a.cols) * (tw + gap), gap + (k // a.cols) * (th + gap)))
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    sheet.convert("RGB").save(a.out, quality=88)
    print(f"{a.out}  ({len(paths)} images, {a.cols}x{rows})")


if __name__ == "__main__":
    main()
