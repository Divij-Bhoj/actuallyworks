"""Writes six Word files with python-docx, then makes the reference PDFs with LibreOffice.
LibreOffice is the reference, not the truth: Word itself may lay a page out slightly differently."""
import json, pathlib, subprocess, zipfile
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image, ImageDraw
out = pathlib.Path(__file__).parent / "inputs"; out.mkdir(exist_ok=True); TEXT, ROWS = {}, {}


def new(font="Liberation Serif", size=11):
    d = Document(); s = d.sections[0]; s.page_width, s.page_height = Cm(21), Cm(29.7)
    for n in ("Normal", "Title", "Heading 1", "Heading 2", "List Bullet", "List Number"):
        st = d.styles[n]; st.font.name = font; rf = st.element.get_or_add_rPr().get_or_add_rFonts()
        for a in list(rf.attrib): del rf.attrib[a]
        for a in ("ascii", "hAnsi", "cs", "eastAsia"): rf.set(qn(f"w:{a}"), font)
    d.styles["Normal"].font.size = Pt(size)
    return d


def shade(cell, color):
    x = OxmlElement("w:shd"); x.set(qn("w:val"), "clear"); x.set(qn("w:fill"), color); cell._tc.get_or_add_tcPr().append(x)


def field(p, code):
    for kind, text in (("begin", None), (None, code), ("end", None)):
        r = p.add_run()
        if kind: e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), kind)
        else: e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = text
        r._r.append(e)


def table(d, rows, style="Table Grid", head=True):
    t = d.add_table(len(rows), len(rows[0]), style=style); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, r in enumerate(rows):
        for j, c in enumerate(r):
            t.cell(i, j).text = c
            if head and i == 0:
                t.cell(i, j).paragraphs[0].runs[0].bold = True; shade(t.cell(i, j), "D9E2F3")
    return t


def save(d, name, text, rows=()):
    d.core_properties.author = "actuallyworks"; d.save(out / f"{name}.docx"); TEXT[name] = list(text); ROWS[name] = [list(r) for r in rows]


# letter: header, footer, alignment, bold and italic
d = new(); T = ["Harbour Trust", "14 Quay Lane, Easton", "Dear Ms Adeyemi,", "Thank you for your letter about the mooring at berth nine.", "The repair will begin on Monday and should take four days.",
     "Your boat can stay at berth twelve until the work is done.", "There is no charge for the move.", "Yours sincerely,", "Tomas Reyes, Harbour Master"]
s = d.sections[0]; s.header.paragraphs[0].text = T[0]; s.header.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT; s.footer.paragraphs[0].text = T[1]; s.footer.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
d.add_paragraph(T[2]); p = d.add_paragraph(); p.add_run(T[3] + " "); p.add_run(T[4]).bold = True; p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
d.add_paragraph().add_run(T[5]).italic = True; r = d.add_paragraph().add_run(T[6]); r.font.color.rgb = RGBColor(0xB0, 0x20, 0x20); r.underline = True
d.add_paragraph(T[7]).paragraph_format.space_before = Pt(24); d.add_paragraph(T[8]).paragraph_format.space_before = Pt(36); save(d, "letter", T)

# invoice: ruled table, merged total row, right-aligned money
R = [["Item", "Qty", "Price", "Total"], ["Oak plank, 2 m", "14", "€38.50", "€539.00"], ["Brass hinge", "40", "€4.25", "€170.00"], ["Marine varnish, 1 l", "6", "€27.90", "€167.40"], ["Delivery", "1", "€45.00", "€45.00"]]
d = new("Liberation Sans", 10); d.add_heading("Invoice 3318", 1); d.add_paragraph("Issued 2 December 2026 to Søren Ågård"); t = table(d, R + [["Amount due", "", "", "€921.40"]])
m = t.cell(5, 0).merge(t.cell(5, 2)); m.text = "Amount due"
for i in range(1, 6):
    for j in range(1, 4):
        if not (i == 5 and j < 3): t.cell(i, j).paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
d.add_paragraph("Please pay within 21 days."); save(d, "invoice", ["Invoice 3318", "Issued 2 December 2026 to Søren Ågård", "Please pay within 21 days."], R + [["Amount due", "€921.40"]])

# report: headings, numbered and bulleted lists, page numbers, a page break and enough text to flow over pages
d = new(); par = ["The survey covered every footbridge in the district between March and October.", "Each bridge was visited twice, once in dry weather and once after heavy rain.", "Two people recorded the condition separately and compared notes afterwards.",
     "Where they disagreed, a third visit settled the question.", "Most defects were small and could be fixed in a single day.", "Corrosion was worst where road salt drained onto the steel."]
f = d.sections[0].footer.paragraphs[0]; f.add_run("Page "); field(f, "PAGE"); d.add_heading("Footbridge survey", 0); d.add_heading("How it was done", 1)
for i in range(5): d.add_paragraph(" ".join(par[(i + k) % 6] for k in range(6)))
d.add_heading("Findings", 1); nums = ["Replace the deck at Mill Lane", "Repaint the railings at Canal Street", "Close the Abbey steps until spring"]; buls = ["Eleven bridges need no work", "Four need new handrails", "One must be rebuilt"]
for x in nums: d.add_paragraph(x, style="List Number")
for x in buls: d.add_paragraph(x, style="List Bullet")
for i in range(4): d.add_paragraph(" ".join(par[(i * 2 + k) % 6] for k in range(6)))
d.add_paragraph().add_run().add_break(WD_BREAK.PAGE); d.add_heading("Next steps", 1); d.add_paragraph("The council will publish a timetable in February."); save(d, "report", ["Footbridge survey", "How it was done", "Findings", *nums, *buls, *par, "Next steps", "The council will publish a timetable in February."])

# brochure: a picture, two columns, a coloured box
im = Image.new("RGB", (900, 360), "#2f6f8f"); g = ImageDraw.Draw(im); g.ellipse((330, 60, 570, 300), fill="#f2c14e"); g.polygon([(0, 360), (280, 170), (560, 360)], fill="#1d4e5f"); g.polygon([(420, 360), (700, 200), (900, 360)], fill="#163d4a"); im.save(out / "pic.png")
d = new("Liberation Sans"); d.add_heading("Evening walks", 1); d.add_picture(str(out / "pic.png"), width=Cm(15)); (out / "pic.png").unlink()
s = d.add_section(0); c = s._sectPr.find(qn("w:cols")); c = c if c is not None else s._sectPr.makeelement(qn("w:cols")); c.set(qn("w:num"), "2"); c.set(qn("w:space"), "708")
if c.getparent() is None: s._sectPr.append(c)
B = ["Walks leave from the lighthouse at seven.", "The coastal route takes about ninety minutes.", "Bring a torch and a warm layer.", "Dogs are welcome on a short lead.", "The path is steep after the second gate.", "Tea is served at the end.",
     "Groups of more than ten should call ahead.", "Children must walk with an adult."]
for i in range(3):
    for x in (B if i == 0 else B[i:] ): d.add_paragraph(x)
save(d, "brochure", ["Evening walks", *B])

# timetable: a landscape page after a portrait one, and a table that breaks across pages with a repeated header row
d = new("Liberation Sans", 9); d.add_heading("Ferry timetable", 1); d.add_paragraph("Times are local. Sunday sailings are on the next page."); s = d.add_section(2); s.orientation = WD_ORIENT.LANDSCAPE; s.page_width, s.page_height = Cm(29.7), Cm(21)
R = [["Sailing", "From", "To", "Leaves", "Arrives", "Vessel"]] + [[f"S{100 + i}", ("Easton", "Skerry", "Holm")[i % 3], ("Skerry", "Holm", "Easton")[i % 3], f"{6 + i // 3:02d}:{(i % 3) * 20:02d}", f"{6 + i // 3:02d}:{(i % 3) * 20 + 15:02d}", ("Tern", "Plover")[i % 2]] for i in range(42)]
t = table(d, R); h = OxmlElement("w:tblHeader"); h.set(qn("w:val"), "true"); t.rows[0]._tr.get_or_add_trPr().append(h); save(d, "timetable", ["Ferry timetable", "Times are local. Sunday sailings are on the next page."], R)

# scripts: Cyrillic, Greek, accents and tab stops
d = new("DejaVu Sans", 11); X = ["Привет, это короткое письмо.", "Καλημέρα σε όλους.", "Žluťoučký kůň skočil přes plot.", "Straße, façade, naïve, œuvre."]
d.add_heading("Four alphabets", 1)
for x in X: d.add_paragraph(x)
p = d.add_paragraph("Total"); p.paragraph_format.tab_stops.add_tab_stop(Cm(12)); p.add_run("\t1 204,50"); save(d, "scripts", ["Four alphabets", *X, "1 204,50"])

(out / "reference").mkdir(exist_ok=True)
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(out / "reference"), *map(str, sorted(out.glob("*.docx")))], check=True, capture_output=True)
(out / "truth.json").write_text(json.dumps({"text": TEXT, "rows": ROWS}, ensure_ascii=False, indent=1), encoding="utf-8")
