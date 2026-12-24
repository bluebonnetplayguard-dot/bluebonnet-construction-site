"""Homepage banner sizes. Usage: python3 _build/banner.py banner-original.png  (needs numpy, opencv, Pillow)
Desktop: the owner's banner as supplied. Phone: the same photo and lettering, logo stacked larger so it can be read."""
import os, sys, numpy as np, cv2
from PIL import Image
src = cv2.imread(sys.argv[1]).astype(np.float32)          # BGR 2034x773
H, W = src.shape[:2]
b, g, r = src[..., 0], src[..., 1], src[..., 2]
s = W / 2000.0
box = lambda x0, y0, x1, y1: [int(v * s) for v in (x0, y0, x1, y1)]
mx = src.max(2); mn = src.min(2)
# lettering: near-white cream, or saturated brand orange
core = ((mn > 150) | ((r > 200) & (g < 130) & (b < 60))).astype(np.uint8)
reg = np.zeros((H, W), np.uint8)
for q in ((305, 240, 645, 520), (645, 250, 1690, 512)):
    x0, y0, x1, y1 = box(*q); reg[y0:y1, x0:x1] = 1
core &= reg
n, lab, st, _ = cv2.connectedComponentsWithStats(core, connectivity=8)
keep = np.zeros_like(core)
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] > 60: keep[lab == i] = 1

# clean plate under the letters (mostly covered again by the new layout + scrim)
plate = cv2.inpaint(src.astype(np.uint8), cv2.dilate(keep, np.ones((17, 17), np.uint8)), 9, cv2.INPAINT_TELEA)


CW, CH = 1080, 950
x0, y0, x1, _ = box(1060, 88, 2000, 760)
k = CW / (x1 - x0)
bg = cv2.resize(plate[y0:, x0:x1], None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4)
canvas = np.zeros((CH, CW, 3), np.float32); canvas[:] = (11, 11, 11)
h = min(CH, bg.shape[0]); canvas[:h] = bg[:h]
yy = np.arange(CH, dtype=np.float32)[:, None, None]; xx = np.arange(CW, dtype=np.float32)[None, :, None]
sm = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
canvas = canvas * (1 - .93 * sm((yy - 520) / 150)) + 11 * .93 * sm((yy - 520) / 150)       # floor for the wordmark
fade = sm((yy - (h - 90)) / 85); canvas = canvas * (1 - fade) + 11 * fade                      # no hard photo edge
def put(q, w, px, py):
    a0, b0, a1, b1 = box(*q)
    m = cv2.GaussianBlur(cv2.dilate(keep, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 1.0)
    part = (src * np.clip(m, 0, 1)[..., None])[b0:b1, a0:a1]
    f = w / (a1 - a0); part = cv2.resize(part, None, fx=f, fy=f, interpolation=cv2.INTER_AREA if f < 1 else cv2.INTER_CUBIC)
    ph, pw = part.shape[:2]; z = canvas[py:py + ph, px:px + pw]; np.maximum(z, part, out=z)
put((300, 244, 642, 514), 372, 34, 232)
put((650, 254, 1686, 508), 1020, 30, 652)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "img")
phone = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8)[..., ::-1])
full = Image.open(sys.argv[1]).convert("RGB")
def save(im, w, name):
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) if w != im.width else im
    im.save(f"{out}/{name}-{w}.webp", quality=80, method=6); im.save(f"{out}/{name}-{w}.jpg", quality=80, optimize=True, progressive=True)
for w in (1024, 1440, 2034): save(full, w, "banner")
for w in (780, 1080): save(phone, w, "banner-phone")
# share image: same banner, 1200x630, logo centered with room at both edges
c = full.crop((276, 0, 276 + 1472, 773)).resize((1200, 630), Image.LANCZOS)
c.save(f"{out}/og.jpg", quality=84, optimize=True, progressive=True)
