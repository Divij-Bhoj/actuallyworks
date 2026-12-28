"""Makes one small file of each kind, then takes its name away. truth.txt lists the answers that count for each.
Sound and video need ffmpeg, and the program needs gcc. Without them, the files already in the folder are kept."""
import bz2, gzip, io, json, lzma, pathlib, shutil, sqlite3, subprocess, tarfile, tempfile, zipfile
from PIL import Image, ImageDraw
out = pathlib.Path(__file__).parent / "inputs"; out.mkdir(exist_ok=True)
DAY = (2026, 12, 28, 0, 0, 0)

pic = Image.radial_gradient("L").resize((240, 180)).convert("RGB"); ImageDraw.Draw(pic).ellipse((45, 30, 195, 150), fill="#0a4d39", outline="#f4d35e", width=6)


def img(fmt, **k):
    b = io.BytesIO(); pic.save(b, fmt, **k); return b.getvalue()


def zipped(files, first=None):
    """first: a member stored without compression at the front, the way EPUB and OpenDocument ask for."""
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w", zipfile.ZIP_DEFLATED) as z:
        for n, t in ([first] if first else []) + list(files.items()):
            z.writestr(zipfile.ZipInfo(n, DAY), t, zipfile.ZIP_STORED if first and n == first[0] else zipfile.ZIP_DEFLATED)
    return b.getvalue()


def tarred(fmt):
    b = io.BytesIO()
    with tarfile.open(fileobj=b, mode="w", format=fmt) as t:
        i = tarfile.TarInfo("notes/today.txt"); d = b"Water the plants.\n" * 20; i.size = len(d); i.mtime = 1798416000; t.addfile(i, io.BytesIO(d))
    return b.getvalue()


def database():
    with tempfile.TemporaryDirectory() as d:
        c = sqlite3.connect(f"{d}/x"); c.execute("create table orders (id integer primary key, item text, price real)"); c.executemany("insert into orders values (?, ?, ?)", [(i, ["lamp", "chair", "desk"][i % 3], i * 1.5) for i in range(400)]); c.commit(); c.close()
        return pathlib.Path(d, "x").read_bytes()


def media(*args):
    if not shutil.which("ffmpeg"):
        return None
    with tempfile.TemporaryDirectory() as d:
        f = f"{d}/x.{args[0]}"
        subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", args[1], "-t", "2", "-map_metadata", "-1", "-fflags", "+bitexact", *args[2:], f], check=True)
        return pathlib.Path(f).read_bytes()


def program():
    if not shutil.which("gcc"):
        return None
    with tempfile.TemporaryDirectory() as d:
        pathlib.Path(d, "x.c").write_text('#include <stdio.h>\nint main(void) { puts("Water the plants."); return 0; }\n')
        subprocess.run(["gcc", "-Os", "-s", "-o", f"{d}/x", f"{d}/x.c"], check=True); return pathlib.Path(d, "x").read_bytes()


OOXML = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument"


def office(part, kind, body, flip=False):
    f = {"[Content_Types].xml": f'{OOXML}<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/{part}" ContentType="application/vnd.openxmlformats-officedocument.{kind}.main+xml"/></Types>',
         "_rels/.rels": f'{OOXML}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="{REL}" Target="{part}"/></Relationships>', part: OOXML + body}
    return zipped(dict(reversed(f.items())) if flip else f)


W = '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>Meeting notes</w:t></w:r></w:p></w:body></w:document>'
DOCX = lambda flip=False: office("word/document.xml", "wordprocessingml.document", W, flip)
XLSX = office("xl/workbook.xml", "spreadsheetml.sheet", '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheets/></workbook>')
PPTX = office("ppt/presentation.xml", "presentationml.presentation", '<p:presentation xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"/>')
PDF = b"%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj\n3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 200 200]>>endobj\ntrailer<</Root 1 0 R>>\n%%EOF\n"
PY = '''import csv
from pathlib import Path


def totals(path):
    """Adds up each customer's orders."""
    seen = {}
    with Path(path).open() as f:
        for row in csv.DictReader(f):
            seen[row["customer"]] = seen.get(row["customer"], 0) + float(row["amount"])
    return seen


if __name__ == "__main__":
    print(totals("orders.csv"))
'''
JS = '''const cart = [];

export function add(item, count = 1) {
  const found = cart.find((x) => x.id === item.id);
  if (found) found.count += count;
  else cart.push({ ...item, count });
  return cart.reduce((sum, x) => sum + x.price * x.count, 0);
}

document.querySelector("#buy").addEventListener("click", () => add({ id: 7, price: 40 }));
'''
HTML = "<!doctype html>\n<html lang=\"en\">\n<head><title>Opening hours</title></head>\n<body><h1>Opening hours</h1><p>Nine to five, closed on Sundays.</p></body>\n</html>\n"
PLAIN = "Dear Ana,\n\nThank you for the lamp. It arrived on Tuesday and looks lovely by the window.\nCome and see it when you are next in town.\n\nBest wishes,\nMargaret\n"
T = ["text/plain"]
ZIP = ["application/zip", "application/x-zip-compressed", "application/x-zip"]
X = "application/vnd.openxmlformats-officedocument."

FILES = {
    "media": [
        ("png", img("PNG"), ["image/png"]), ("jpg", img("JPEG"), ["image/jpeg"]), ("gif", img("GIF"), ["image/gif"]), ("webp", img("WEBP"), ["image/webp"]), ("bmp", img("BMP"), ["image/bmp", "image/x-ms-bmp", "image/x-bmp"]),
        ("tiff", img("TIFF"), ["image/tiff"]), ("ico", img("ICO", sizes=[(32, 32)]), ["image/x-icon", "image/vnd.microsoft.icon", "image/ico"]), ("avif", img("AVIF"), ["image/avif"]),
        ("mp3", media("mp3", "sine", "-id3v2_version", "3", "-metadata", "title=Tone"), ["audio/mpeg", "audio/mp3"]), ("wav", media("wav", "sine", "-ar", "8000"), ["audio/wav", "audio/x-wav", "audio/vnd.wave", "audio/wave"]),
        ("flac", media("flac", "sine", "-ar", "8000"), ["audio/flac", "audio/x-flac"]), ("ogg", media("ogg", "sine", "-c:a", "libvorbis"), ["audio/ogg", "application/ogg", "audio/vorbis"]),
        ("m4a", media("m4a", "sine", "-c:a", "aac"), ["audio/mp4", "audio/x-m4a", "audio/m4a", "video/mp4"]), ("mp4", media("mp4", "testsrc=size=320x240:rate=10", "-pix_fmt", "yuv420p"), ["video/mp4", "application/mp4"]),
        ("webm", media("webm", "testsrc=size=320x240:rate=10", "-c:v", "libvpx"), ["video/webm"]), ("mkv", media("mkv", "testsrc=size=320x240:rate=10", "-pix_fmt", "yuv420p"), ["video/x-matroska", "video/matroska", "application/x-matroska"]),
        ("avi", media("avi", "testsrc=size=320x240:rate=10"), ["video/x-msvideo", "video/avi", "video/vnd.avi", "video/msvideo"])],
    "documents": [
        ("pdf", PDF, ["application/pdf"]), ("docx", DOCX(), [X + "wordprocessingml.document"]), ("xlsx", XLSX, [X + "spreadsheetml.sheet"]), ("pptx", PPTX, [X + "presentationml.presentation"]),
        ("odt", zipped({"content.xml": '<?xml version="1.0" encoding="UTF-8"?>\n<office:document-content xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0" office:version="1.3"><office:body><office:text><text:p>Meeting notes</text:p></office:text></office:body></office:document-content>', "META-INF/manifest.xml": '<?xml version="1.0" encoding="UTF-8"?>\n<manifest:manifest xmlns:manifest="urn:oasis:names:tc:opendocument:xmlns:manifest:1.0" manifest:version="1.3"><manifest:file-entry manifest:full-path="/" manifest:media-type="application/vnd.oasis.opendocument.text"/></manifest:manifest>'}, ("mimetype", "application/vnd.oasis.opendocument.text")), ["application/vnd.oasis.opendocument.text"]),
        ("epub", zipped({"META-INF/container.xml": "<container/>", "book.opf": "<package/>"}, ("mimetype", "application/epub+zip")), ["application/epub+zip"]),
        ("rtf", b"{\\rtf1\\ansi\\deff0{\\fonttbl{\\f0 Arial;}}\\f0\\fs24 Meeting notes\\par}\n", ["text/rtf", "application/rtf"]),
        ("zip", zipped({"notes/today.txt": "Water the plants.\n", "notes/later.txt": "Buy a lamp.\n"}), ZIP), ("gz", gzip.compress(b"Water the plants.\n" * 9, mtime=0), ["application/gzip", "application/x-gzip"]),
        ("bz2", bz2.compress(b"Water the plants.\n" * 9), ["application/x-bzip2", "application/bzip2", "application/x-bzip"]), ("xz", lzma.compress(b"Water the plants.\n" * 9), ["application/x-xz", "application/xz"]),
        ("tar", tarred(tarfile.GNU_FORMAT), ["application/x-tar", "application/tar", "application/x-gtar"]), ("sqlite", database(), ["application/vnd.sqlite3", "application/x-sqlite3", "application/sqlite3", "application/x-sqlite"]),
        ("elf", program(), ["application/x-executable", "application/x-elf", "application/x-executable-elf", "application/x-sharedlib", "application/x-pie-executable"]), ("wasm", b"\0asm\1\0\0\0\x01\x04\x01\x60\0\0\x03\x02\x01\0\x0a\x04\x01\x02\0\x0b", ["application/wasm"])],
    "text": [
        ("txt", PLAIN, T), ("html", HTML, ["text/html"]), ("json", json.dumps({"name": "lamp", "price": 40, "tags": ["new", "home"], "stock": {"north": 3, "south": 0}}, indent=2), ["application/json"]),
        ("csv", "customer,item,amount,date\nAna,lamp,40.00,2026-03-01\nBen,chair,185.00,2026-03-02\nCho,desk,320.50,2026-03-02\nDev,cable,12.00,2026-03-05\n", ["text/csv", "application/csv"]),
        ("xml", '<?xml version="1.0" encoding="UTF-8"?>\n<orders>\n  <order id="1"><item>lamp</item><price>40</price></order>\n  <order id="2"><item>chair</item><price>185</price></order>\n</orders>\n', ["text/xml", "application/xml"]),
        ("svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#0b6e4f"/><path d="M8 17l5 5L24 11" stroke="#fff"/></svg>\n', ["image/svg+xml", "image/svg"]),
        ("py", PY, ["text/x-python", "text/x-script.python", "application/x-python", "text/x-python3", "application/x-python-code"]), ("js", JS, ["text/javascript", "application/javascript", "application/x-javascript"]),
        ("sh", '#!/bin/sh\nset -e\nfor f in *.log; do\n  gzip -9 "$f"\ndone\necho "packed $(ls *.gz | wc -l) files"\n', ["text/x-shellscript", "application/x-sh", "text/x-sh", "application/x-shellscript", "text/x-script.sh"]),
        ("css", "body { margin: 0; font: 16px/1.5 system-ui; }\n.card { border-radius: 8px; padding: 16px; background: #f5f7f9; }\n@media (max-width: 700px) { .card { padding: 8px; } }\n", ["text/css"]),
        ("md", "# Harbour\n\nA small tool that **packs** log files.\n\n## Install\n\n```sh\npip install harbour\n```\n\n- [Docs](https://example.com/docs)\n- [Changes](CHANGES.md)\n", ["text/markdown", "text/x-markdown"]),
        ("c", '#include <stdio.h>\n\nint main(int argc, char **argv) {\n    for (int i = 1; i < argc; i++)\n        printf("%d: %s\\n", i, argv[i]);\n    return 0;\n}\n', ["text/x-c", "text/x-csrc", "text/x-c++"]),
        ("eml", "From: Ana <ana@example.com>\nTo: Ben <ben@example.com>\nSubject: The lamp\nDate: Mon, 02 Mar 2026 09:14:00 +0000\nMessage-ID: <1@example.com>\nMIME-Version: 1.0\nContent-Type: text/plain; charset=utf-8\n\nIt arrived today, thank you.\n", ["message/rfc822"]),
        ("yaml", "name: test\non:\n  push:\n    branches: [main]\njobs:\n  build:\n    runs-on: ubuntu-24.04\n    steps:\n      - run: make test\n", ["application/yaml", "application/x-yaml", "text/yaml", "text/x-yaml"])],
    "tricky": [   # None means "I don't know", which is a fair answer for plain text from a tool that doesn't do text
        ("gif-words", "GIF89a is the version most tools write today. The older one is GIF87a.\nBoth are described on the same page.\n", T + [None]),
        ("pk-words", "PK is short for Phil Katz, who wrote the first zip program.\nHe lived in Milwaukee.\n", T + [None]), ("bm-words", "BMW opened a new showroom on the harbour road last week.\nIt is open on Saturdays.\n", T + [None]),
        ("html-in-text", "To make a heading, write <h1>Opening hours</h1> and save the page.\nThen open it in a browser and check that it looks right.\n", T + [None]), ("utf16", "\ufeff" + PLAIN, T + [None]),
        ("late-pdf", b"\n\nprinted by harbour\n" + PDF, ["application/pdf"]), ("flipped-docx", DOCX(True), [X + "wordprocessingml.document"]), ("zip-of-docx", zipped({"letters/notes.docx": DOCX(), "letters/read me.txt": "Two letters.\n"}), ZIP),
        ("old-tar", None, ["application/x-tar", "application/tar", "application/x-gtar"]), ("bare-mp3", media("mp3", "sine", "-id3v2_version", "0", "-write_xing", "0"), ["audio/mpeg", "audio/mp3"]),
        ("cut-png", img("PNG")[:60], ["image/png"]), ("empty", b"", ["inode/x-empty", "application/x-empty", "text/plain", None, ""])],
}
old = bytearray(tarred(tarfile.USTAR_FORMAT)); old[257:345] = b"\0" * 88; old[148:156] = b" " * 8; old[148:156] = b"%06o\0 " % sum(old[:512])   # a tar from before 1988 has no "ustar" mark

truth = {}
for group, rows in FILES.items():
    d = out / group; d.mkdir(exist_ok=True); truth[group] = {}
    for i, (what, data, ok) in enumerate(rows, 1):
        f = d / f"{i:02}"; truth[group][f.name] = {"what": what, "ok": ok}
        data = bytes(old) if what == "old-tar" else data.encode("utf-16-le" if what == "utf16" else "utf-8") if isinstance(data, str) else data
        if data is not None:
            f.write_bytes(data)
        assert f.exists(), f"{what} needs ffmpeg or gcc"
(out / "truth.txt").write_text(json.dumps(truth, indent=1) + "\n")
