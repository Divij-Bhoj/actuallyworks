"""Makes seven ordinary PDFs with known contents, using three different PDF producers.
Needs Chrome or Chromium, LibreOffice, reportlab, pillow, and the DejaVu and Noto Sans Devanagari fonts."""
import glob, io, json, os, pathlib, random, shutil, subprocess
out = pathlib.Path(__file__).parent / "inputs"; out.mkdir(exist_ok=True)
S = ["The river gauge at Marlow failed on the ninth of March.", "Engineers replaced the float within two days of the report.",
     "Readings from the old sensor were kept for comparison.", "Three volunteers checked the log by hand every morning.",
     "Their notes matched the digital record in most cases.", "Two gaps appeared where the battery had run flat.",
     "A spare unit was installed beside the lock gate.", "Water levels rose sharply after the second storm.",
     "The warning reached residents before the towpath flooded.", "Nobody was hurt and the lock reopened on Friday.",
     "Costs stayed below the figure agreed in January.", "A full review will be published before the summer."]
pad = " Staff described the week as busy but orderly, and thanked neighbours for lending pumps and sandbags."
INV = [["Item", "Qty", "Unit price", "Tax", "Line total"], ["Desk lamp", "4", "$1,250.00", "18%", "$5,900.00"],
       ["Office chair", "2", "$7,499.00", "18%", "$17,697.64"], ["Whiteboard", "1", "$3,200.00", "12%", "$3,584.00"],
       ["Marker set", "10", "$85.00", "12%", "$952.00"], ["HDMI cable", "6", "$340.00", "18%", "$2,407.20"],
       ["Extension cord", "3", "$610.00", "18%", "$2,159.40"]]
SUR = [["Region", "2024", "2025", "Change"], ["North", "412", "455", "+43"], ["South", "388", "371", "-17"],
       ["Coastal towns", "209", "264", "+55"], ["Highlands", "97", "101", "+4"], ["Islands", "45", "39", "-6"]]

# 1. two-column page, printed by Chrome
body = "".join(f"<p>{s}{pad if i % 3 == 0 else ''}</p>" for i, s in enumerate(S))
(out / "paper.html").write_text(f"""<html><head><meta charset=utf-8><style>@page{{size:A4;margin:18mm}}body{{font:11pt Georgia,serif}}
.c{{column-count:2;column-gap:10mm;column-fill:auto;height:92mm;text-align:justify}}h1{{font-size:20pt}}h2{{font-size:13pt}}</style></head>
<body><h1>Field Report on the Marlow Gauge</h1><div class=c>{body}</div><h2>Next steps</h2>
<p>The café owner’s “temporary” pump — a 2× spare — stays until May.</p></body></html>""", encoding="utf-8")
chrome = os.environ.get("CHROME") or next(c for c in ("google-chrome", "chromium", "chrome") if shutil.which(c))
def chrome_pdf(name):
    subprocess.run([chrome, "--headless", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={out / (name + '.pdf')}",
                    (out / f"{name}.html").resolve().as_uri()], check=True, capture_output=True)
chrome_pdf("paper")

# 2. invoice with a ruled table, made by LibreOffice
trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in INV)
(out / "invoice.html").write_text(f"""<html><head><meta charset=utf-8></head><body style='font-family:DejaVu Sans;font-size:10pt'>
<h1>Invoice 2047</h1><p>Bill to: Zoë Müller, Façade Studio</p><table border=1 cellpadding=4>{trs}</table>
<p>Payment due within 30 days. Late fee ≤ 2% per month.</p></body></html>""", encoding="utf-8")
subprocess.run(["soffice", "--headless", "--convert-to", "pdf:writer_web_pdf_Export", "--outdir", str(out), str(out / "invoice.html")],
               check=True, capture_output=True)

# 3. report with a table that has no lines, made by ReportLab
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import ListFlowable, ListItem, Paragraph, SimpleDocTemplate, Table
pdfmetrics.registerFont(TTFont("DV", glob.glob("/usr/share/fonts/**/DejaVuSans.ttf", recursive=True)[0]))
st = getSampleStyleSheet()
for k in ("Normal", "Heading1", "Heading2", "BodyText"): st[k].fontName = "DV"
P = lambda t, s="BodyText": Paragraph(t, st[s])
SimpleDocTemplate(str(out / "survey.pdf"), pagesize=A4, invariant=1).build([
    P("Annual Visitor Survey", "Heading1"), P("Summary", "Heading2"),
    P("Visits grew in three of five regions. The efficient ferry timetable helped, and staff offered first-aid training to 38 guides."),
    ListFlowable([ListItem(P(x)) for x in ("Longer weekday opening hours", "A single ticket for all museums", "Free entry for under-12s")], bulletType="bullet"),
    P("Visits by region", "Heading2"), Table(SUR, style=[("FONTNAME", (0, 0), (-1, -1), "DV")]),
    P("Method", "Heading2"), P("Counts come from door sensors, corrected for staff entries.")])

# 4. a photocopied letter: one picture on the page, no text layer
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
SCAN = ["The north gate will stay closed until the masonry is repaired.", "Visitors should use the entrance on Harbour Street instead.",
        "Two guides will stand at the crossing between nine and five.", "Deliveries are accepted at the rear yard before eleven.",
        "The lift serves every floor except the bell tower.", "Refunds are paid within ten working days.",
        "Please carry this letter when you collect your badge.", "Questions can be sent to the site office at any time."]
ttf = lambda n: next(iter(glob.glob(f"/usr/share/fonts/**/{n}.ttf", recursive=True)))
rng = random.Random(7); im = Image.new("L", (1654, 2339), 250); d = ImageDraw.Draw(im); f = ImageFont.truetype(ttf("DejaVuSerif"), 34); y = 240
d.text((190, y), "Notice to Visitors", font=ImageFont.truetype(ttf("DejaVuSerif-Bold"), 52), fill=25); y += 150
for s in SCAN:
    line = ""
    for w in s.split():
        if d.textlength(line + " " + w, font=f) > 1230: d.text((190, y), line, font=f, fill=35); y += 54; line = w
        else: line = (line + " " + w).strip()
    d.text((190, y), line, font=f, fill=35); y += 96
im = im.rotate(0.7, fillcolor=250, resample=Image.BICUBIC).filter(ImageFilter.GaussianBlur(0.8))
px = im.load()
for _ in range(9000): px[rng.randrange(1654), rng.randrange(2339)] = rng.randrange(90, 200)
buf = io.BytesIO(); im.save(buf, "JPEG", quality=45)
c = canvas.Canvas(str(out / "scan.pdf"), pagesize=A4, invariant=1); c.drawImage(ImageReader(buf), 0, 0, *A4); c.save()

# 5. two pages with running headers, page numbers, footnotes, and two sentences that cross the page break
NOTES = ["Measured at the east pier, not the harbour mouth.", "The 1987 survey used a different datum.", "Excludes vessels under six metres."]
BODY = ["Traffic through the harbour rose steadily between April and June.", "Most arrivals came from the two island routes.",
        "The harbour master counted four hundred and twelve arrivals."]
SPAN = [("The new fenders absorbed the impact of the larger ferries far better", "than the timber ones they had replaced the previous autumn."),
        ("Divers who inspected the footings reported no movement at all,", "although silt had gathered along the western edge.")]
c = canvas.Canvas(str(out / "footnotes.pdf"), pagesize=A4, invariant=1); W, H = A4
def furniture(p):
    c.setFont("DV", 8); c.drawString(72, H - 40, "Harbour Authority Quarterly Bulletin"); c.drawRightString(W - 72, 30, f"Page {p} of 3")
def lines(y, items, size=11):
    for t, mark in items:
        c.setFont("DV", size); c.drawString(72, y, t)
        if mark: x = 72 + c.stringWidth(t, "DV", size); c.setFont("DV", 6.5); c.drawString(x + 1, y + 4, mark)
        y -= 20
furniture(1); lines(H - 90, [(BODY[0], "1"), (BODY[1], "2"), (SPAN[0][0], "")])
c.line(72, 100, 200, 100); c.setFont("DV", 8); c.drawString(72, 86, "1 " + NOTES[0]); c.drawString(72, 74, "2 " + NOTES[1]); c.showPage()
furniture(2); lines(H - 90, [(SPAN[0][1], ""), (BODY[2], "3"), (SPAN[1][0], "")])
c.line(72, 100, 200, 100); c.setFont("DV", 8); c.drawString(72, 86, "3 " + NOTES[2]); c.showPage()
furniture(3); lines(H - 90, [(SPAN[1][1], "")]); c.save()

# 6. a table with merged cells, printed by Chrome
MERGED = {"Support": [["April", "318", "301"], ["May", "294", "290"], ["June", "347", "322"]], "Billing": [["April", "120", "118"], ["May", "133", "127"]],
          "Repairs": [["April", "76", "61"], ["May", "81", "79"], ["June", "92", "70"]]}
t = "".join("<tr>" + (f"<td rowspan={len(v)}>{k}</td>" if i == 0 else "") + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for k, v in MERGED.items() for i, r in enumerate(v))
(out / "merged.html").write_text(f"""<html><head><meta charset=utf-8><style>@page{{size:A4;margin:20mm}}body{{font:11pt DejaVu Sans}}td,th{{border:1px solid #333;padding:4px 14px}}
table{{border-collapse:collapse}}</style></head><body><h1>Tickets by team</h1><table><tr><th rowspan=2>Team</th><th rowspan=2>Month</th><th colspan=2>Tickets</th></tr>
<tr><th>Opened</th><th>Closed</th></tr>{t}</table><p>Figures are for the second quarter.</p></body></html>""", encoding="utf-8")
chrome_pdf("merged")

# 7. a page of Hindi, printed by Chrome
HINDI = ["पुस्तकालय सोमवार को बंद रहता है।", "नए सदस्य अपना पहचान पत्र साथ लाएँ।", "बच्चों की किताबें दूसरी मंज़िल पर हैं।", "एक बार में पाँच किताबें ली जा सकती हैं।",
         "देर से लौटाने पर प्रतिदिन दो रुपये लगेंगे।", "वाचनालय शाम सात बजे तक खुला है।"]
(out / "hindi.html").write_text("<html lang=hi><head><meta charset=utf-8><style>@page{size:A4;margin:20mm}body{font:14pt 'Noto Sans Devanagari'}</style></head><body><h1>पुस्तकालय के नियम</h1>"
                                + "".join(f"<p>{s}</p>" for s in HINDI) + "</body></html>", encoding="utf-8")
chrome_pdf("hindi")
(out / "truth.json").write_text(json.dumps({"sentences": S, "invoice": INV, "survey": SUR, "scan": SCAN, "notes": NOTES, "body": BODY,
    "span": [" ".join(p) for p in SPAN], "merged": [r for v in MERGED.values() for r in v], "hindi": HINDI}, ensure_ascii=False, indent=1), encoding="utf-8")
