#!/usr/bin/env python3
"""Build storyboard sheets from single keyframe images.

Image models (ChatGPT included) break when asked for several panels in one
image: panels get squeezed, characters drift between panels and labels or
numbers appear. Generate every keyframe as its own image instead, then let
this script crop each one to 9:16 and lay them out with scene number, time
and dialogue under each panel.

Usage:
    python3 tools/storyboard_sheet.py PANELS_DIR OUT_DIR [--per-sheet 5]

PANELS_DIR holds files named KF01..KF15 (any of .png .jpg .jpeg .webp).
A missing panel is drawn as a grey placeholder, so a sheet can be built
while panels are still being generated.
"""
import argparse
import sys
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# S01E02 EVERY SCROLL shot list (Uretim Paketi, H bolumu)
SHOTS = [
    ("00:00-00:06", 'TEKO: "Don\'t scroll. I can see you."'),
    ("00:06-00:12", 'XOLO: "They always scroll. Say something interesting."'),
    ("00:12-00:18", 'TEKO: "Knock knock." / "They\'re supposed to say \'who\'s there.\'"'),
    ("00:18-00:24", 'TEKO: "Tap the screen. Once."  [son saniye donma]'),
    ("00:24-00:30", 'TEKO: "You FROZE us!" / SUN GOD: "Spilled my cacao. Rude."'),
    ("00:30-00:36", 'TEKO: "Put your thumb here." / "Hi."'),
    ("00:36-00:42", 'XOLO: "Now tilt your phone." / TEKO: "OTHER way!"  [CapCut egilme]'),
    ("00:42-00:48", 'SUN GOD: "A new god with one finger." / XOLO: "And no attention span."'),
    ("00:48-00:54", 'TEKO: "Let me see you." / "Oh... You look tired." / XOLO: "They all do."  [tam siyah]'),
    ("00:54-01:00", 'TEKO: "I\'m coming out." / XOLO: "Bad timing."'),
    ("01:00-01:06", 'TEKO: "Grab my hand!"'),
    ("01:06-01:12", 'SUN GOD: "Now it\'s in the show."'),
    ("01:12-01:18", 'TEKO: "Waaaait-"'),
    ("01:18-01:24", 'SUN GOD: "...Where did he go?" / XOLO: "Your other videos."'),
    ("01:24-01:30", 'XOLO: "If you find him... don\'t swipe."'),
]

PANEL_W, PANEL_H = 540, 960          # 9:16
CAPTION_H = 190
GAP = 24
MARGIN = 40
BG = (24, 21, 19)
FG = (236, 228, 214)
MUTED = (160, 150, 138)
EXTS = (".png", ".jpg", ".jpeg", ".webp")


def font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"]
    for n in names:
        for d in ("/usr/share/fonts/truetype/dejavu/", ""):
            try:
                return ImageFont.truetype(d + n, size)
            except OSError:
                pass
    return ImageFont.load_default()


def find_panel(folder: Path, idx: int):
    for ext in EXTS:
        for name in (f"KF{idx:02d}{ext}", f"kf{idx:02d}{ext}"):
            p = folder / name
            if p.exists():
                return p
    return None


def crop_9x16(img: Image.Image) -> Image.Image:
    w, h = img.size
    target = 9 / 16
    if w / h > target:            # too wide: cut the sides
        nw = round(h * target)
        x = (w - nw) // 2
        img = img.crop((x, 0, x + nw, h))
    elif w / h < target:          # too tall: cut top and bottom
        nh = round(w / target)
        y = (h - nh) // 2
        img = img.crop((0, y, w, y + nh))
    return img.resize((PANEL_W, PANEL_H), Image.LANCZOS)


def placeholder(idx: int) -> Image.Image:
    img = Image.new("RGB", (PANEL_W, PANEL_H), (70, 66, 62))
    d = ImageDraw.Draw(img)
    d.text((PANEL_W // 2, PANEL_H // 2), f"KF{idx:02d}\neksik", fill=MUTED,
           font=font(40, True), anchor="mm", align="center")
    return img


def build(panels: Path, out: Path, per_sheet: int):
    out.mkdir(parents=True, exist_ok=True)
    f_num, f_time, f_line = font(30, True), font(22), font(21)
    report = []
    for s in range(0, len(SHOTS), per_sheet):
        idxs = list(range(s + 1, min(s + per_sheet, len(SHOTS)) + 1))
        W = MARGIN * 2 + len(idxs) * PANEL_W + (len(idxs) - 1) * GAP
        H = MARGIN * 2 + PANEL_H + CAPTION_H
        sheet = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(sheet)
        for k, i in enumerate(idxs):
            x = MARGIN + k * (PANEL_W + GAP)
            src = find_panel(panels, i)
            if src:
                with Image.open(src) as im:
                    w, h = im.size
                    panel = crop_9x16(im.convert("RGB"))
                report.append(f"KF{i:02d}: {src.name} {w}x{h}")
            else:
                panel = placeholder(i)
                report.append(f"KF{i:02d}: missing")
            sheet.paste(panel, (x, MARGIN))
            # Shorts UI safe zone guide (estimate): top 12%, bottom 25%, right 15%
            g = (120, 112, 104)
            d.line([(x, MARGIN + PANEL_H * 0.12), (x + PANEL_W, MARGIN + PANEL_H * 0.12)], fill=g, width=1)
            d.line([(x, MARGIN + PANEL_H * 0.75), (x + PANEL_W, MARGIN + PANEL_H * 0.75)], fill=g, width=1)
            d.line([(x + PANEL_W * 0.85, MARGIN), (x + PANEL_W * 0.85, MARGIN + PANEL_H)], fill=g, width=1)
            t, line = SHOTS[i - 1]
            cy = MARGIN + PANEL_H + 16
            d.text((x, cy), f"{i}", fill=FG, font=f_num)
            d.text((x + 52, cy + 6), t, fill=MUTED, font=f_time)
            for j, row in enumerate(textwrap.wrap(line, 44)[:5]):
                d.text((x, cy + 48 + j * 26), row, fill=FG, font=f_line)
        name = out / f"storyboard_{idxs[0]:02d}-{idxs[-1]:02d}.png"
        sheet.save(name)
        report.append(f"-> {name}")
    print("\n".join(report))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("panels", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--per-sheet", type=int, default=5)
    a = ap.parse_args()
    if not a.panels.is_dir():
        sys.exit(f"not a folder: {a.panels}")
    build(a.panels, a.out, a.per_sheet)


if __name__ == "__main__":
    main()
