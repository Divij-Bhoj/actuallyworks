"""Prints eight shop receipts as pictures, then 'photographs' each one: bent, tilted, badly lit, blurred and noisy.
The line items and totals are made up here, so the right answers are known."""
import glob, json, pathlib, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
out = pathlib.Path(__file__).parent / "inputs"; out.mkdir(exist_ok=True)
font = lambda n, s: ImageFont.truetype(next(iter(glob.glob(f"/usr/share/fonts/**/{n}.ttf", recursive=True))), s)
SHOPS = [("CORNER GROCER", "LiberationMono-Regular", "EUR"), ("Blue Door Cafe", "DejaVuSansMono", "GBP"), ("HARDWARE & HOME", "LiberationMono-Bold", "USD"), ("Pharmacy Plus", "DejaVuSans", "EUR"),
         ("Greenleaf Books", "LiberationSerif-Regular", "USD"), ("CITY FUEL 24", "DejaVuSansMono-Bold", "GBP"), ("Noodle House", "LiberationSans-Regular", "USD"), ("Market Hall", "LiberationMono-Regular", "EUR")]
GOODS = ["Whole Milk 1L", "Brown Bread", "Eggs x12", "Olive Oil 500ml", "Green Tea", "Basmati Rice 2kg", "Dish Soap", "AA Batteries", "Oat Biscuits", "Tomato Soup", "Paper Towels", "Orange Juice", "Dark Chocolate", "Cheddar 400g", "Ground Coffee",
         "Wood Screws 40mm", "Paint Brush", "Masking Tape", "Light Bulb E27", "Flat White", "Almond Croissant", "Lentil Curry", "Miso Ramen", "Spring Rolls", "Notebook A5", "Travel Guide", "Hand Cream", "Vitamin C", "Plasters", "Diesel 31.4L"]
rng = random.Random(2026); truth = {}


def receipt(i, shop, face, cur):
    items, seen = [], set()
    for name in rng.sample(GOODS, rng.randint(6, 9)):
        while (p := rng.randrange(85, 4999)) in seen: pass
        seen.add(p); items.append((name, p))
    tot = sum(p for _, p in items); m = lambda c: f"{c // 100}.{c % 100:02d}"
    W = 620; f, big, small = font(face, 25), font(face, 38), font(face, 20); rows = 11 + len(items); im = Image.new("L", (W, 90 + rows * 40), 250); d = ImageDraw.Draw(im); y = 34
    def mid(t, f): nonlocal y; d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=30); y += 34
    def pair(a, b, f, ink=35): nonlocal y; d.text((42, y), a, font=f, fill=ink); d.text((W - 42 - d.textlength(b, font=f), y), b, font=f, fill=ink); y += 38
    mid(shop, big); y += 16; mid(f"{12 + i} Station Road", small); mid(f"2026-11-{10 + i}  1{i}:4{i}", small); y += 8; d.line((40, y, W - 40, y), fill=60, width=2); y += 14
    for n, p in items: pair(n, m(p), f)
    y += 4; d.line((40, y, W - 40, y), fill=60, width=2); y += 14; pair(f"TOTAL {cur}", m(tot), font(face, 31), 15); y += 8; pair("Card", m(tot), small); y += 8; mid("Thank you", small)
    return im.crop((0, 0, W, y + 20)), items, m(tot)


def photo(im):
    a = np.asarray(im, float); h, w = a.shape; pad = 70; H, W = h + 2 * pad, w + 2 * pad
    yy, xx = np.mgrid[0:H, 0:W].astype(float); t = np.deg2rad(rng.uniform(-4, 4)); cx, cy = W / 2, H / 2
    x, y = (xx - cx) * np.cos(t) + (yy - cy) * np.sin(t), -(xx - cx) * np.sin(t) + (yy - cy) * np.cos(t)
    k = rng.uniform(-0.05, 0.05); x = x * (1 + k * y / H); y = y + rng.uniform(5, 9) * np.sin(x / w * 3.1 + rng.random() * 3); x = x + rng.uniform(2, 5) * np.sin(y / h * 7)
    sx, sy = x + w / 2, y + h / 2; ok = (sx >= 0) & (sx < w - 1) & (sy >= 0) & (sy < h - 1); x0, y0 = np.clip(sx, 0, w - 2).astype(int), np.clip(sy, 0, h - 2).astype(int); fx, fy = np.clip(sx - x0, 0, 1), np.clip(sy - y0, 0, 1)
    v = a[y0, x0] * (1 - fx) * (1 - fy) + a[y0, x0 + 1] * fx * (1 - fy) + a[y0 + 1, x0] * (1 - fx) * fy + a[y0 + 1, x0 + 1] * fx * fy
    v = np.where(ok, v, 95 + 12 * np.sin(xx / 23) + 6 * np.sin(yy / 7)); v *= 0.62 + 0.38 * np.clip(1.15 - np.hypot(xx - W * rng.uniform(.2, .8), yy - H * rng.uniform(.2, .8)) / np.hypot(H, W), 0, 1)
    v += np.random.default_rng(rng.randrange(10**6)).normal(0, 7, v.shape)
    return Image.fromarray(np.clip(v, 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(rng.uniform(0.8, 1.3)))


for i, (shop, face, cur) in enumerate(SHOPS):
    im, items, tot = receipt(i, shop, face, cur); n = f"receipt{i + 1}"
    im.convert("RGB").save(out / f"{n}-print.jpg", quality=88); photo(im).convert("RGB").save(out / f"{n}-photo.jpg", quality=72)
    truth[n] = {"items": [[a, f"{p // 100}.{p % 100:02d}"] for a, p in items], "total": tot}
(out / "truth.json").write_text(json.dumps(truth, indent=1))
