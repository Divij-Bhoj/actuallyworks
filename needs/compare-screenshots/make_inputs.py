"""Draws pairs of screenshots of a made-up shop. In some pairs something really changed. In the others only the drawing differs,
the way it does when the same page is opened on two computers. truth.txt says which is which."""
import json, pathlib, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
out = pathlib.Path(__file__).parent / "inputs" / "pairs"; out.mkdir(parents=True, exist_ok=True)
W, H = 640, 420
INK, SOFT, LINE, GREEN = "#1c2430", "#667085", "#d9dee5", "#0b6e4f"
CART = [("Desk lamp", "1", "$40.00"), ("Office chair", "2", "$370.00"), ("HDMI cable", "3", "$36.00")]


def text(im, at, s, size, fill, shift, bold):
    """Draws the text eight times too large and shrinks it, so it can sit between two pixels. bold is how dark the smoothed edges come out."""
    font = ImageFont.load_default(size * 8); w, h = int(font.getlength(s)) // 8 + 4, size * 2
    big = Image.new("L", (w * 8, h * 8)); ImageDraw.Draw(big).text((round(shift * 8), 0), s, font=font, fill=255)
    mask = big.resize((w, h), Image.Resampling.BOX).point([round(255 * (v / 255) ** bold) for v in range(256)])
    im.paste(Image.new("RGB", (w, h), fill), at, mask)


def page(shift=0.0, bold=1.0, smooth=8, **o):
    """shift moves the text by part of a pixel, bold is how dark its smoothed edges are, and smooth is how finely round shapes are drawn. None of them changes what's on the page."""
    im = Image.new("RGB", (W, H), "#ffffff"); d = ImageDraw.Draw(im); T = lambda at, s, size, fill=INK: text(im, at, s, size, fill, shift, bold)
    d.rectangle((0, 0, W, 48), fill=GREEN); T((24, 14), "Harbour Store", 18, "#ffffff"); T((470, 16), "Orders   Account", 14, "#ffffff")
    T((24, 72), o.get("title", "Your basket"), 24)
    for i, (item, n, price) in enumerate(o.get("cart", CART)):
        y = 122 + 40 * i; T((24, y), item, 16); T((330, y), n, 16); T((430, y), price, 16)
        if i != o.get("no_line"):
            d.line((24, y + 29, 520, y + 29), fill=LINE)
    T((330, 262), "Total", 16, SOFT); T((430, 262), o.get("total", "$446.00"), 16)
    if o.get("hint", True):
        T((24, 262), "Delivery in 3 to 5 days", 13, o.get("hint_ink", "#98a2b3"))
    x, y = o.get("button_at", (400, 310)); big = Image.new("L", (150 * smooth, 40 * smooth)); ImageDraw.Draw(big).rounded_rectangle((0, 0, 150 * smooth - 1, 40 * smooth - 1), 9 * smooth, fill=255)
    im.paste(Image.new("RGB", (150, 40), o.get("button", GREEN)), (x, y), big.resize((150, 40), Image.Resampling.BOX)); T((x + 42, y + 11), o.get("label", "Pay now"), 16, "#ffffff")
    d.rectangle((24, 318, 40, 334), outline=SOFT); T((50, 317), "Send me news", 14, SOFT)
    if o.get("ticked"):
        d.line((27, 326, 31, 331, 38, 321), fill=GREEN, width=2)
    if o.get("badge", True):
        dot = Image.new("L", (18 * smooth, 18 * smooth)); ImageDraw.Draw(dot).ellipse((0, 0, 18 * smooth - 1, 18 * smooth - 1), fill=255); im.paste(Image.new("RGB", (18, 18), "#d92d20"), (596, 14), dot.resize((18, 18), Image.Resampling.BOX))
    r = random.Random(7); sky = Image.new("RGB", (80, 60)); sky.putdata([(120 + x + r.randrange(6), 150 + y + r.randrange(6), 205 - y) for y in range(60) for x in range(80)]); im.paste(sky.filter(ImageFilter.GaussianBlur(1)), (536, 122))
    return im


def nudged(im, by, box=None):
    """Every colour a hair lighter or darker, as when two graphics cards round differently."""
    r = random.Random(11); px = im.load(); x0, y0, x1, y1 = box or (0, 0, W, H)
    for y in range(y0, y1):
        for x in range(x0, x1):
            px[x, y] = tuple(min(255, max(0, c + r.randint(-by, by))) for c in px[x, y])
    return im


swap = lambda i, row: [row if j == i else c for j, c in enumerate(CART)]
CHANGED = {
    "one digit of a price": page(cart=swap(0, ("Desk lamp", "1", "$46.00"))), "a missing letter": page(cart=swap(1, ("Ofice chair", "2", "$370.00"))), "a missing row": page(cart=CART[:2]),
    "a thin line gone": page(no_line=1), "the button moved by one pixel": page(button_at=(401, 310)), "a slightly different green": page(button="#0b6e6a"), "a pale hint gone": page(hint=False), "a ticked box": page(ticked=True),
    "the red dot gone": page(badge=False), "a full stop added": page(title="Your basket."), "a decimal comma": page(total="$446,00"), "the hint a shade paler": page(hint_ink="#c3cad5"),
    "a different word on the button": page(label="Pay later"), "a swapped order of rows": page(cart=[CART[1], CART[0], CART[2]]), "a capital letter": page(title="Your Basket"), "one more of an item": page(cart=swap(2, ("HDMI cable", "4", "$36.00"))),
    "the button moved down by three pixels": page(button_at=(400, 313)), "a minus sign": page(total="-$446.00"), "the button a brighter green": page(button="#0b8a4f"), "another thin line gone": page(no_line=2),
}
SAME = {
    "the same page saved twice": page(), "text drawn a quarter of a pixel over": page(shift=.25), "text edges smoothed a little darker": page(bold=.8), "round corners drawn more coarsely": page(smooth=3),
    "colours off by one": nudged(page(), 1, (0, 0, W, 116)), "a photo with a little noise": nudged(page(), 4, (536, 122, 616, 182)), "text and corners both redrawn": page(shift=.125, bold=.9, smooth=4), "colours off by two": nudged(page(), 2, (0, 116, 400, 250)),
    "text drawn an eighth of a pixel over": page(shift=.125), "text drawn three eighths of a pixel over": page(shift=.375), "text edges smoothed a little lighter": page(bold=1.25), "text edges smoothed much darker": page(bold=.65),
    "round corners drawn very coarsely": page(smooth=2), "a photo with less noise": nudged(page(), 2, (536, 122, 616, 182)), "colours off by one lower down": nudged(page(), 1, (0, 300, W, H)), "darker text edges and a noisy photo": nudged(page(bold=.85), 3, (536, 122, 616, 182)),
}
pairs = [(k, True, v) for k, v in CHANGED.items()] + [(k, False, v) for k, v in SAME.items()]; random.Random(3).shuffle(pairs); base = page(); truth = {}
for i, (what, changed, im) in enumerate(pairs, 1):
    base.save(out / f"{i:02}-before.png", optimize=True); im.save(out / f"{i:02}-after.png", optimize=True); truth[f"{i:02}"] = {"what": what, "changed": changed}
(out.parent / "truth.txt").write_text(json.dumps(truth, indent=1) + "\n")
