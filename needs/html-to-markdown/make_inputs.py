"""Writes five HTML pages and, for each, the structure a correct Markdown version must have."""
import json, pathlib
out = pathlib.Path(__file__).parent / "inputs"; out.mkdir(exist_ok=True)
page = lambda title, body: f"<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\"><title>{title}</title></head>\n<body>\n{body}\n</body></html>\n"

DOCS = {
 "guide": ("Installing the logger", """<h1>Installing the logger</h1>
<p>The logger runs on <strong>any</strong> board with a <em>serial</em> port. Read the <a href="https://example.com/boards?type=serial&amp;page=2">board list</a> first.</p>
<h2>Steps</h2>
<ol><li>Flash the firmware
  <ul><li>Hold the reset button</li><li>Run the flasher
    <ul><li>Wait for the green light</li></ul></li></ul></li>
<li>Connect the sensor</li><li>Open the console</li></ol>
<h3>Flashing from a terminal</h3>
<pre><code class="language-bash">flash --port /dev/ttyUSB0 \\
  --image logger_v2.bin
# wait for "done"</code></pre>
<p>Use <code>flash --help</code> for the rest. See also <a href="/docs/errors" title="Error codes">the error codes</a>.</p>"""),
 "release": ("Release notes", """<header><h1>Release 4.2</h1></header>
<h2 id="new">What&rsquo;s new</h2>
<ul><li><p>Faster start-up</p></li><li><p>New <code>--quiet</code> flag</p><p>It hides progress bars.</p></li><li>Smaller images</li></ul>
<h2>Timings</h2>
<table><thead><tr><th>Task</th><th>4.1</th><th>4.2</th></tr></thead>
<tbody><tr><td>Cold start</td><td>820 ms</td><td>410 ms</td></tr><tr><td>Warm start</td><td>95 ms</td><td>90 ms</td></tr><tr><td>Export | CSV</td><td>2.1 s</td><td>1.8 s</td></tr></tbody></table>
<h4>Upgrading</h4>
<pre><code class="language-python">def upgrade(path):
    if not path.exists():
        return None

    return path.read_text()</code></pre>
<p>Thanks to <a href="https://example.com/u/mira_k">mira_k</a>.</p>"""),
 "plain-table": ("Opening hours", """<h1>Opening hours</h1>
<table border="1"><tr><td>Day</td><td>Opens</td><td>Closes</td></tr><tr><td>Monday</td><td>09:00</td><td>17:30</td></tr>
<tr><td>Saturday</td><td>10:00</td><td><b>14:00</b></td></tr><tr><td>Sunday</td><td>closed</td><td></td></tr></table>
<h2>Notes</h2>
<p>First line<br>second line</p>
<blockquote><p>Ring the bell if the door is shut.</p></blockquote>"""),
 "literal": ("Literal characters", """<h1>Characters that Markdown would eat</h1>
<p>Set *all* files with snake_case_name to 0.</p><p>1. is not a list here</p><p># neither is this a heading</p>
<p>Use &lt;div&gt; for blocks &amp; [brackets] stay.</p><p>A price of 5 * 3 * 2 dollars</p><p>+ plus sign first</p>
<h2>Links in odd places</h2>
<ul><li><a href="https://example.com/a_(b)">Brackets in the address</a></li><li><a href="https://example.com/x y">Space in the address</a></li></ul>"""),
 "messy": ("Exported from an editor", """<div><div><h2><span style="font-size:18pt">Meeting <b>notes</b></span></h2></div>
<p><span>Present: </span><span><strong>Asha</strong></span><span>, <strong>Tom</strong></span></p>
<ul>
  <li><span>Budget</span></li>
  <ul><li>Travel</li><li>Hardware</li></ul>
  <li>Dates</li>
</ul>
<table><tbody><tr><th>Who</th><th>What</th></tr><tr><td><p>Asha</p></td><td><p>Book the <a href="https://example.com/room">room</a></p></td></tr><tr><td>Tom</td><td>Send the invoice</td></tr></tbody></table>
<h3></h3><p>&nbsp;</p><script>var tracking = "do not keep";</script><style>.x{color:red}</style>
<h3>Next meeting</h3><p>Friday&nbsp;at noon.</p></div>"""),
}
TRUTH = {
 "headings": [["guide", 1, "Installing the logger"], ["guide", 2, "Steps"], ["guide", 3, "Flashing from a terminal"], ["release", 1, "Release 4.2"], ["release", 2, "What’s new"], ["release", 2, "Timings"],
              ["release", 4, "Upgrading"], ["plain-table", 1, "Opening hours"], ["plain-table", 2, "Notes"], ["literal", 1, "Characters that Markdown would eat"], ["literal", 2, "Links in odd places"],
              ["messy", 2, "Meeting notes"], ["messy", 3, "Next meeting"]],
 "lists": [["guide", "ol", 1, "Flash the firmware"], ["guide", "ul", 2, "Hold the reset button"], ["guide", "ul", 2, "Run the flasher"], ["guide", "ul", 3, "Wait for the green light"], ["guide", "ol", 1, "Connect the sensor"],
           ["guide", "ol", 1, "Open the console"], ["release", "ul", 1, "Faster start-up"], ["release", "ul", 1, "New --quiet flag"], ["release", "ul", 1, "Smaller images"],
           ["messy", "ul", 1, "Budget"], ["messy", "ul", 2, "Travel"], ["messy", "ul", 2, "Hardware"], ["messy", "ul", 1, "Dates"]],
 "tables": [["release", ["Task", "4.1", "4.2"]], ["release", ["Cold start", "820 ms", "410 ms"]], ["release", ["Warm start", "95 ms", "90 ms"]], ["release", ["Export | CSV", "2.1 s", "1.8 s"]],
            ["plain-table", ["Day", "Opens", "Closes"]], ["plain-table", ["Monday", "09:00", "17:30"]], ["plain-table", ["Saturday", "10:00", "14:00"]], ["plain-table", ["Sunday", "closed", ""]],
            ["messy", ["Who", "What"]], ["messy", ["Asha", "Book the room"]], ["messy", ["Tom", "Send the invoice"]]],
 "code": [["guide", "bash", "flash --port /dev/ttyUSB0 \\\n  --image logger_v2.bin\n# wait for \"done\""], ["release", "python", "def upgrade(path):\n    if not path.exists():\n        return None\n\n    return path.read_text()"]],
 "inline_code": [["guide", "flash --help"], ["release", "--quiet"]],
 "links": [["guide", "board list", "https://example.com/boards?type=serial&page=2"], ["guide", "the error codes", "/docs/errors"], ["release", "mira_k", "https://example.com/u/mira_k"],
           ["literal", "Brackets in the address", "https://example.com/a_(b)"], ["literal", "Space in the address", "https://example.com/x%20y"], ["messy", "room", "https://example.com/room"]],
 "literal": [["literal", "Set *all* files with snake_case_name to 0."], ["literal", "1. is not a list here"], ["literal", "# neither is this a heading"], ["literal", "Use <div> for blocks & [brackets] stay."],
             ["literal", "A price of 5 * 3 * 2 dollars"], ["literal", "+ plus sign first"]],
}
for k, (t, b) in DOCS.items():
    (out / f"{k}.html").write_text(page(t, b), encoding="utf-8")
(out / "truth.json").write_text(json.dumps(TRUTH, ensure_ascii=False, indent=1), encoding="utf-8")
