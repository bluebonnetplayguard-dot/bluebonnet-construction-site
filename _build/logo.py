"""The slanted B: writes the two SVG logos and the PNG icons. Usage: python3 _build/logo.py (needs Pillow)."""
import os, re
from PIL import Image, ImageDraw
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
VB = (174, 287, 880, 660)
SHADOW = "M201 917H831L934 825L980 658L996 676L951 838L841 938H195ZM1030 380L1046 398L1009 527L927 600L912 585L993 513Z"
B = "M374 296H947L1030 380L993 513L912 585L980 658L934 825L831 917H182ZM544 413L516 509H787Q832 490 846 451L853 422Q829 395 816 363Q774 408 735 413ZM476 675L440 799H718Q724 799 726 793L760 681Q761 675 755 675Z"
SLASH = "M390 594L932 529L881 587L625 592L339 631Z"
ORANGE, BLACK, CREAM = "#ff5e00", "#0b0b0b", "#f8edd9"
def svg(letter):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str, VB))}" role="img" aria-label="Bluebonnet Construction Group">'
            f'<path fill="{ORANGE}" d="{SHADOW}"/><path fill="{letter}" fill-rule="evenodd" d="{B}"/><path fill="{ORANGE}" d="{SLASH}"/></svg>\n')
def polys(d):
    out, pts, cur = [], [], (0, 0)
    for c, a in re.findall(r"([MLHQZ])([^MLHQZ]*)", d):
        n = [float(v) for v in re.findall(r"-?[\d.]+", a)]
        if c in "ML": cur = (n[0], n[1]); pts.append(cur)
        elif c == "H": cur = (n[0], cur[1]); pts.append(cur)
        elif c == "Q":
            p0, p1, p2 = cur, (n[0], n[1]), (n[2], n[3])
            pts += [tuple((1-t)**2*p0[i] + 2*t*(1-t)*p1[i] + t*t*p2[i] for i in (0, 1)) for t in (k/12 for k in range(1, 13))]; cur = p2
        else: out.append(pts); pts = []
    return out
def png(name, size, letter, bg, pad=.14, radius=0):
    S = size * 6; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, S - 1, S - 1], radius * S, fill=bg)
    k = S * (1 - 2 * pad) / VB[2]; ox, oy = S * pad, (S - VB[3] * k) / 2
    f = lambda ps: [((x - VB[0]) * k + ox, (y - VB[1]) * k + oy) for x, y in ps]
    for p in polys(SHADOW): d.polygon(f(p), fill=ORANGE)
    b = polys(B); d.polygon(f(b[0]), fill=letter)
    for hole in b[1:]: d.polygon(f(hole), fill=bg)
    for p in polys(SLASH): d.polygon(f(p), fill=ORANGE)
    im.resize((size, size), Image.LANCZOS).save(os.path.join(OUT, name), optimize=True)
for n, c in (("black", BLACK), ("cream", CREAM)):
    with open(os.path.join(OUT, f"assets/img/logo-b-{n}.svg"), "w") as fh: fh.write(svg(c))
png("favicon.png", 96, CREAM, BLACK, .1, .18)
png("apple-touch-icon.png", 180, CREAM, BLACK, .14)
png("assets/img/logo-b-512.png", 512, BLACK, CREAM, .12)
