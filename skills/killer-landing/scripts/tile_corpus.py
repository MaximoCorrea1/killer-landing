"""Tile the killer-landing screenshot corpus for vision analysis.

Why: vision input is downscaled to ~1.15 MP / 1568 px long edge. A 1920x19000
full-page screenshot read whole becomes a ~150 px-wide strip, so long pages are
cut into 1920x1080 viewport tiles (60 px overlap) plus one overview sheet that
shows the whole page in columns (rhythm, density, colour distribution).

Usage:  python tools/tile_corpus.py <corpus_dir> <out_dir>
Writes: <out_dir>/tiles/REF-XXX/*.jpg, <out_dir>/overviews/REF-XXX_overview.jpg,
        <out_dir>/sheets/corpus-sheet-N.jpg, <out_dir>/tiles/index.json
"""
import json, math, os, sys
from PIL import Image, ImageDraw

# Stable IDs. Order: full pages (natural filename order), long concepts, viewport/hero shots.
REFS = [
    ("REF-001", "full-page-screenshot.jpeg", "full-page"),
    ("REF-002", "full-page-screenshot (1).jpeg", "full-page"),
    ("REF-003", "full-page-screenshot (2).jpeg", "full-page"),
    ("REF-004", "full-page-screenshot (3).jpeg", "full-page"),
    ("REF-005", "full-page-screenshot (4).jpeg", "full-page"),
    ("REF-006", "full-page-screenshot (5).jpeg", "full-page"),
    ("REF-007", "full-page-screenshot (6).jpeg", "full-page"),
    ("REF-008", "full-page-screenshot (7).jpeg", "full-page"),
    ("REF-009", "full-page-screenshot (8).jpeg", "full-page"),
    ("REF-010", "full-page-screenshot (9).jpeg", "full-page"),
    ("REF-011", "full-page-screenshot (10).jpeg", "full-page"),
    ("REF-012", "full-page-screenshot (11).jpeg", "full-page"),
    ("REF-013", "full-page-screenshot (12).jpeg", "full-page"),
    ("REF-014", "full-page-screenshot (13).jpeg", "full-page"),
    ("REF-015", "full-page-screenshot (14).jpeg", "full-page"),
    ("REF-016", "full-page-screenshot (15).jpeg", "full-page"),
    ("REF-017", "full-page-screenshot (16).jpeg", "full-page"),
    ("REF-018", "full-page-screenshot (17).jpeg", "full-page"),
    ("REF-019", "original-fc34f65b45cf1163f5a416cc6fbdcbc5.webp", "long-concept"),
    ("REF-020", "descarga.png", "tall-concept"),
    ("REF-021", "descarga (1).png", "tall-concept"),
    ("REF-022", "Captura.PNG", "hero-capture"),
    ("REF-023", "adasdasd.PNG", "hero-capture"),
    ("REF-024", "HX9VwtsaQAAzBVM.jfif", "hero-shot"),
    ("REF-025", "HYCNZ8mbgAA1UtR.jfif", "hero-shot"),
    ("REF-026", "HYCNdNzbQAAgCLI.jfif", "hero-shot"),
    ("REF-027", "15cf30fa602a8f422b19eb1627aa1831.jpg", "hero-shot"),
    ("REF-028", "225efaba33ebcbf75547fb44db29522d.jpg", "hero-shot"),
    ("REF-029", "3efeadb61d5e07a56f7f6e8d3e6fd3e9.jpg", "hero-shot"),
    ("REF-030", "7691a7608cb6cd8bea1975417261e75c.jpg", "hero-shot"),
    ("REF-031", "827d4e7372865bb44e56e682ef53b923.jpg", "hero-shot"),
    ("REF-032", "9e00c4087360356c79897015e2c2977b.jpg", "hero-shot"),
    ("REF-033", "c7d81e93ed7b378827092ea5b920b4c8.jpg", "hero-shot"),
]
TILE_H, OVERLAP, Q = 1080, 60, 86
MAX_PIX = 1_150_000


def tile(im, ref, out):
    w, h = im.size
    tile_h = TILE_H if w >= 1400 else int(w * 1080 / 1920 * 1.9)  # narrow concepts: taller tiles
    stride, tiles, y, n = tile_h - OVERLAP, [], 0, 1
    os.makedirs(out, exist_ok=True)
    while y < h:
        y1 = min(y + tile_h, h)
        if y1 - y < 200 and tiles:  # fold a tiny remainder into the previous tile's range
            break
        name = f"{ref}_t{n:02d}_y{y:05d}-{y1:05d}.jpg"
        im.crop((0, y, w, y1)).save(os.path.join(out, name), quality=Q)
        tiles.append({"file": name, "y0": y, "y1": y1})
        y += stride; n += 1
    return tiles


def overview(im, path):
    w, h = im.size
    r = h / w
    k = max(1, round(math.sqrt(1.4 * r)))
    cw = int(math.sqrt(MAX_PIX / r) * 0.98)
    small = im.resize((cw, int(cw * r)), Image.LANCZOS)
    col_h, gap = math.ceil(small.height / k), 12
    sheet = Image.new("RGB", (k * cw + (k - 1) * gap, col_h), (255, 0, 255))
    for i in range(k):
        sheet.paste(small.crop((0, i * col_h, cw, min((i + 1) * col_h, small.height))), (i * (cw + gap), 0))
    sheet.save(path, quality=Q)
    return {"columns": k, "scale": round(cw / w, 4), "read": "top-to-bottom, then next column"}


def sheets(entries, corpus, out):
    """3x3 grids of first viewports (orchestrator triage only)."""
    thumbs = []
    for ref, fn, _ in entries:
        im = Image.open(os.path.join(corpus, fn)).convert("RGB")
        w, h = im.size
        crop = im.crop((0, 0, w, min(h, int(w * 9 / 16))))
        crop.thumbnail((640, 360), Image.LANCZOS)
        cell = Image.new("RGB", (640, 380), (20, 20, 20))
        cell.paste(crop, ((640 - crop.width) // 2, 20))
        ImageDraw.Draw(cell).text((6, 4), ref, fill=(255, 255, 0))
        thumbs.append(cell)
    os.makedirs(out, exist_ok=True)
    for s in range(math.ceil(len(thumbs) / 9)):
        grid = Image.new("RGB", (1920, 1140), (20, 20, 20))
        for i, t in enumerate(thumbs[s * 9:(s + 1) * 9]):
            grid.paste(t, ((i % 3) * 640, (i // 3) * 380))
        grid.save(os.path.join(out, f"corpus-sheet-{s + 1}.jpg"), quality=Q)


def main(corpus, out):
    index = {}
    for ref, fn, kind in REFS:
        im = Image.open(os.path.join(corpus, fn)).convert("RGB")
        w, h = im.size
        rec = {"file": fn, "kind": kind, "width": w, "height": h}
        if h / w > 1.6 or h > 1600:
            rec["tiles"] = tile(im, ref, os.path.join(out, "tiles", ref))
            os.makedirs(os.path.join(out, "overviews"), exist_ok=True)
            rec["overview"] = overview(im, os.path.join(out, "overviews", f"{ref}_overview.jpg"))
        index[ref] = rec
    with open(os.path.join(out, "tiles", "index.json"), "w") as f:
        json.dump(index, f, indent=1)
    sheets(REFS, corpus, os.path.join(out, "sheets"))
    print(sum(len(r.get("tiles", [])) for r in index.values()), "tiles;",
          sum(1 for r in index.values() if "overview" in r), "overviews")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
