"""Palette audit of a captured page (COLOR-001/002/005 pixel checks). Stdlib + Pillow.

Usage:  python scripts/palette_audit.py <capture>/desktop-full.jpg [more images] [--slice 900]
Definitions match the colour study (references-db/research/color-surfaces.md §1):
  near-neutral = HSV saturation < 0.12 or value < 0.12 (black counts as neutral); chromatic = the rest;
  strong chroma = S >= 0.35 and V >= 0.25; hue families = 12 sectors of 30 degrees, adjacent sectors
  merged, counted at >= 0.3 % and >= 1 % of the page.
Prints overall shares, hue families, and chromatic % per viewport-height slice (top to bottom), so the
chroma budget (neutral shell, colour in bounded zones, peak where intended) can be checked, not guessed.
Product screenshots inside the page count too: read the slice series, not only the total.
"""
import colorsys, sys

try:
    from PIL import Image
except ImportError:
    sys.exit("palette_audit.py needs Pillow")


def _pixels(img):
    """Pillow >= 12 renames getdata (removed in 14); support both."""
    f = getattr(img, "get_flattened_data", None)
    return f() if f else img.getdata()


def audit(path, slice_px=None):
    im = Image.open(path).convert("RGB")
    W, H = im.size
    if not slice_px:  # one viewport height: 900 at 1440 wide, scaled for other widths (mobile @2x → 844*2 at 780)
        slice_px = int(900 * W / 1440) if W >= 1000 else int(844 * W / 390)
    k = 360 / W
    small = im.resize((360, max(1, int(H * k))))
    sl = max(1, int(slice_px * k))
    px = list(_pixels(small))
    total = len(px)
    neutral = strong = 0
    sectors = [0] * 12
    rows = []
    for y in range(0, small.height, sl):
        band = small.crop((0, y, 360, min(small.height, y + sl)))
        bp = list(_pixels(band))
        chrom = sum(1 for r, g, b in bp if not _neutral(r, g, b))
        rows.append(round(100 * chrom / max(1, len(bp))))
    for r, g, b in px:
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        if s < 0.12 or v < 0.12:
            neutral += 1
            continue
        sectors[int(h * 12) % 12] += 1
        if s >= 0.35 and v >= 0.25:
            strong += 1

    def families(thr):
        on = [c / total >= thr for c in sectors]
        if all(on):
            return 1
        n, i = 0, 0
        start = on.index(False)  # walk the circle from an off sector so wrap-around merges correctly
        for j in range(12):
            cur = on[(start + j) % 12]
            if cur and not on[(start + j - 1) % 12]:
                n += 1
        return n

    print(f"{path}  ({W}x{H}, slice {slice_px}px)")
    print(f"  neutral {100 * neutral / total:.1f} %  chromatic {100 * (total - neutral) / total:.1f} %  strong {100 * strong / total:.1f} %")
    print(f"  hue families: {families(0.003)} at >=0.3 %, {families(0.01)} at >=1 %   sectors(30deg) % = "
          + " ".join(f"{h * 30}:{100 * c / total:.1f}" for h, c in enumerate(sectors) if c / total >= 0.003))
    print(f"  chromatic % per slice: {rows}")


def _neutral(r, g, b):
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    return s < 0.12 or v < 0.12


if __name__ == "__main__":
    args = sys.argv[1:]
    sp = None
    if "--slice" in args:
        i = args.index("--slice"); sp = int(args[i + 1]); del args[i:i + 2]
    if not args:
        print(__doc__); sys.exit(0)
    for a in args:
        audit(a, sp)
