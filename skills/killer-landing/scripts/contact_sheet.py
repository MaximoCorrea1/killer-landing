"""Side-by-side montage of captured folds — the adaptability check (do different briefs look different?).

Usage: python scripts/contact_sheet.py <out.jpg> <label=image> [<label=image> ...] [--width 720]
Example: python scripts/contact_sheet.py sheet.jpg A=runs/BM-A-skill/.landing-qa/self-1/desktop-fold.jpg C=runs/BM-C-skill/.landing-qa/self-1/desktop-fold.jpg
Lays images out in rows of up to 3, each scaled to --width, label printed top-left. Stdlib + Pillow.
"""
import math, sys

try:
    from PIL import Image, ImageDraw
except ImportError:
    sys.exit("contact_sheet.py needs Pillow")


def main(argv):
    width = 720
    if "--width" in argv:
        i = argv.index("--width"); width = int(argv[i + 1]); del argv[i:i + 2]
    if len(argv) < 2:
        print(__doc__); return
    out, items = argv[0], [a.split("=", 1) for a in argv[1:]]
    tiles = []
    for label, path in items:
        im = Image.open(path).convert("RGB")
        im = im.resize((width, int(im.height * width / im.width)))
        cell = Image.new("RGB", (width, im.height + 28), (24, 24, 24))
        cell.paste(im, (0, 28))
        ImageDraw.Draw(cell).text((8, 8), label, fill=(255, 220, 0))
        tiles.append(cell)
    cols = min(3, len(tiles))
    rows = math.ceil(len(tiles) / cols)
    row_h = [max(t.height for t in tiles[r * cols:(r + 1) * cols]) for r in range(rows)]
    sheet = Image.new("RGB", (cols * width + (cols - 1) * 12, sum(row_h) + (rows - 1) * 12), (24, 24, 24))
    y = 0
    for r in range(rows):
        for c, t in enumerate(tiles[r * cols:(r + 1) * cols]):
            sheet.paste(t, (c * (width + 12), y))
        y += row_h[r] + 12
    sheet.save(out, quality=85)
    print(out, sheet.size)


if __name__ == "__main__":
    main(sys.argv[1:])
