"""Makes launch/cli.gif: twelve seconds of the real command line, typed and answered. The text is what the CLI prints, not a mock-up."""
import os, re, subprocess
from PIL import Image, ImageDraw, ImageFont
from data import ROOT

W, H, PAD, SIZE, LINE = 1000, 620, 28, 17, 23
def font(style):
    p = subprocess.run(["fc-match", "-f", "%{file}", f"Liberation Mono:style={style}"], capture_output=True, text=True, check=True).stdout; return ImageFont.truetype(p, SIZE)
F = {False: font("Regular"), True: font("Bold")}
INK, DIM, GREEN, BG = "#e9ecef", "#9aa4ae", "#6fd3ab", "#14171a"
ASK = "node cli/index.js pdf to markdown"

out = subprocess.run(["node", "-e", "process.stdout.isTTY=true;process.stdout.columns=88;process.argv.splice(1,0,'x');await import('./cli/index.js')", "--", *ASK.split()[2:], "--offline"], cwd=ROOT, capture_output=True, text=True, env={**os.environ, "NO_COLOR": ""}).stdout
assert "\x1b[" in out, "expected the coloured output"
lines = [l for l in out.replace(", from the copy in this package", "").split("\n")][1:]


def frame(typed, shown, cursor):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im); y = PAD; cw = F[False].getlength("m")
    d.text((PAD, y), "$ ", font=F[False], fill=GREEN); d.text((PAD + 2 * cw, y), typed, font=F[True], fill=INK)
    if cursor:
        d.rectangle([PAD + (2 + len(typed)) * cw, y, PAD + (3 + len(typed)) * cw, y + SIZE + 2], fill=INK)
    y += LINE * 1.5
    for l in shown:
        x, bold, ink = PAD, False, INK
        for part in re.split(r"(\x1b\[[\d;]*m)", l):
            m = re.fullmatch(r"\x1b\[([\d;]*)m", part)
            if m:
                bold, ink = {"0": (False, INK), "1": (True, INK), "2": (False, DIM), "1;32": (True, GREEN)}[m[1]]
            else:
                d.text((x, y), part, font=F[bold], fill=ink); x += F[bold].getlength(part)
        y += LINE
    return im


fit = int((H - PAD * 2 - LINE * 1.5) // LINE); shots = [(frame("", [], True), 600)]
shots += [(frame(ASK[:i], [], True), 55) for i in range(1, len(ASK) + 1)] + [(frame(ASK, [], False), 700)]
shots.append((frame(ASK, lines[:fit], False), 12000 - sum(t for _, t in shots)))
pal = shots[-1][0].quantize(48); frames = [im.quantize(palette=pal, dither=Image.Dither.NONE) for im, _ in shots]
to = ROOT / "launch" / "cli.gif"; to.parent.mkdir(exist_ok=True)
frames[0].save(to, save_all=True, append_images=frames[1:], duration=[t for _, t in shots], loop=0, optimize=True)
print(f"{to.relative_to(ROOT)}: {len(frames)} frames, {sum(t for _, t in shots) / 1000:.1f} s, {to.stat().st_size // 1024} KB")
