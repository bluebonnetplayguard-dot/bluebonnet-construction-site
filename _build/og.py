"""Social share image (1200x630): blueprint grid, section line work, logo, headline."""
import os
import sys; sys.path.insert(0, os.path.dirname(__file__))
from content import PHONE
from PIL import Image, ImageDraw, ImageFont
R = os.path.join(os.path.dirname(__file__), "..")
W, H = 1200, 630
im = Image.new("RGB", (W, H), (6, 21, 50)); d = ImageDraw.Draw(im)
for x in range(0, W, 12): d.line([(x, 0), (x, H)], fill=(14, 32, 66) if x % 96 else (24, 46, 88))
for y in range(0, H, 12): d.line([(0, y), (W, y)], fill=(14, 32, 66) if y % 96 else (24, 46, 88))
ln = (214, 227, 251); mark = (255, 138, 76); water = (108, 192, 255); grass = (63, 154, 99)
g = [(0, 470), (90, 470), (105, 446), (480, 446), (510, 468), (570, 474), (680, 490), (790, 474), (850, 470), (1010, 470), (1065, 525), (1120, 470), (1200, 470)]
d.line(g, fill=ln, width=4, joint="curve")
d.rectangle([128, 432, 456, 446], outline=ln, width=3)
d.line([(140, 432), (140, 352), (444, 352), (444, 432)], fill=ln, width=3)
d.line([(120, 354), (292, 328), (464, 354)], fill=ln, width=3)
for x in (470, 492): d.rounded_rectangle([x, 410, x + 10, 446], radius=4, outline=mark, width=3)
d.line([(540, 512), (668, 516)], fill=grass, width=9); d.line([(692, 520), (1062, 530)], fill=grass, width=9)
d.rectangle([668, 490, 692, 540], outline=ln, width=3)
for k in range(6): d.ellipse([560 + k * 80, 508, 568 + k * 80, 516], fill=water)
F = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
big = ImageFont.truetype(F, 74); mid = ImageFont.truetype(F, 30); sm = ImageFont.truetype(F, 26)
logo = Image.open(os.path.join(R, "assets/img/logo-bcg-white.png")).convert("RGBA"); logo.thumbnail((150, 150))
im.paste(logo, (W - 60 - logo.width, 50), logo)
d.text((60, 62), "Drainage, site work and concrete in Tomball, TX", font=mid, fill=mark)
d.text((60, 110), "Built right below", font=big, fill=(255, 255, 255))
d.text((60, 192), "the surface.", font=big, fill=(255, 255, 255))
d.text((60, 282), "Bluebonnet Construction Group   |   " + PHONE, font=sm, fill=(185, 198, 218))
d.text((60, 580), "bluebonnetconstructiongroup.com", font=sm, fill=(185, 198, 218))
im.save(os.path.join(R, "assets/img/og.jpg"), quality=86, optimize=True, progressive=True)
print("og.jpg written")
