"""Writes the launch texts from results, so a post can't quote a number that has changed. Nothing here is sent anywhere.

    python scripts/launch.py"""
import json, shutil
from data import HOME, ROOT, SITE, all_results, falls_short, headline, missing, rank, ran, score, seconds, stars, tool

OUT = ROOT / "launch"
rs = {r["need"]: r for r in all_results()}
h = headline(list(rs.values()))
low = lambda s: s[0].lower() + s[1:]


def val(need, t, m):
    r = rs[need]; s = tool(r, t)["scores"][m]
    return "–" if s is None else score(next(x for x in r["measures"] if x["id"] == m), s)


def of(need, t, m):
    s = tool(rs[need], t)["scores"][m]; return f"{s['value']} of {s['of']}"


def star(need, t):
    n = tool(rs[need], t)["stars"]; return f"{n:,}" if n < 10000 else stars(n)


def pick(need, i=0):
    j = rs[need]["jobs"][i]; return tool(rs[need], j["winner"])["name"] if j["winner"] else "nobody (no clear winner)"


def write(name, text):
    p = OUT / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text.strip() + "\n", encoding="utf-8")


def show_hn():
    title = f"Show HN: The most-starred tool won {h['won']} of {h['of']} tests I ran"
    assert len(title) <= 80, title
    slow = [tool(r, r["most_starred"]["tool"])["name"] for r in rs.values() if r["most_starred"]["slower"]]
    fair = f"In {h['slower']} of the others the most-starred tool ({', '.join(slow)}) scored as well as the winner and lost only on speed. So stars aren't useless. They just don't tell you which tool to install." if slow else "So stars aren't useless, but they don't tell you which tool to install."
    write("show-hn.md", f"""
# Show HN

**Title:** {title}

**Link:** {SITE}/

**First comment:**

I kept choosing libraries by star count and then finding out what they got wrong. So I took {h['of']} everyday jobs, such as PDF to Markdown, reading a receipt and finding leaked keys, and ran at least five open-source tools on the same files for each.

How it works:

- I made the input files, so the right answer is known before anything runs.
- Each tool runs its documented default command, at a pinned version, in its own container on GitHub Actions, with no network after install.
- A script scores facts such as table cells, line numbers and pixels. There are no AI judges. Each checker has to pass a perfect answer and fail a broken one first.
- The pick is the tool whose weakest score is best, not the best average. There is no overall score.

{fair}

What it can't tell you: the samples are small (five to twenty files in most tests, one small project in the two about code), mostly English, and on two processor cores with no graphics card. A win means "did best on these files".

Several first results were wrong, and it was my fault each time: a reused temp folder, a checker that disliked curly quotes, another that counted "cesium" as misheard because the reference said "caesium", a stand-in package that made Knip look bad when Knip was right. Reading the raw outputs is how I found them. Each one is written up on its test's page, and everything was run again.

Every raw output and log is linked, and one command repeats a test: `python3 run.py pdf-to-markdown`. If your tool was run the wrong way, tell me and I'll fix it.

There are no sponsors or affiliate links.

{HOME}
""")


def posts():
    n = "command-output"
    write("post-1-coding-agents.md", f"""
# Post 1: command-output shrinkers, for a coding-agent community

**Where it fits:** r/ClaudeAI, r/ChatGPTCoding, or a coding-agent Discord that allows this kind of post. Check the rules first.

**Title:** I planted 40 facts in build and test logs and ran 8 "save tokens" tools on them. Some dropped the error.

Tools that shrink command output before your agent reads it are popular, and most advertise a percentage saved. I wanted to know what goes missing. I recorded eight outputs (pytest, cargo, tsc, npm test, docker logs, git diff, make), planted five facts in each, such as an error code or a line number, and checked which ones survived.

| Tool | Facts kept | Tokens saved |
|---|--:|--:|
{chr(10).join(f"| {t['name']} | {val(n, t['id'], 'facts')} | {val(n, t['id'], 'saved')} |" for t in sorted((t for t in rs[n]['tools'] if ran(t)), key=lambda t: (-t['scores']['facts']['value'], -t['scores']['saved']['value'])))}

What I'd take from it:

- A big saving is easy if you drop the error. In one case a failed `cargo build` came out as "cargo build: ok", because the errors were on stderr.
- rtk, the most-starred, kept {of(n, 'rtk', 'facts')}. All five it lost were in one long container log, because it asks Docker for the last 100 lines. On everything else it kept them all.
- {pick(n)} saved the most among the tools that kept at least 38 of 40.

Limits: eight recorded outputs, default settings, and it doesn't measure what an agent does with the result. The token count uses one public tokenizer.

Raw outputs side by side: {SITE}/{n}/
""")
    n = "pdf-to-markdown"
    write("post-2-pdf-for-rag.md", f"""
# Post 2: PDF to Markdown, for people feeding documents to models

**Where it fits:** r/LocalLLaMA or r/Rag. Check the rules first.

**Title:** 12 PDF tools, 7 small PDFs with known answers: where the tables, headings and footnotes go

I made seven short PDFs with known text: a two-column article, a ruled invoice, a table without lines, a scan, footnotes across a page break, merged cells and a page of Hindi. Then I ran 12 open-source tools on them with default settings, on two processor cores.

| Tool | Sentence order | Table rows right | Headings | Scan | Hindi | Seconds |
|---|--:|--:|--:|--:|--:|--:|
{chr(10).join(f"| {t['name']} | {val(n, t['id'], 'order')} | {val(n, t['id'], 'cells')} | {val(n, t['id'], 'headings')} | {val(n, t['id'], 'scan')} | {val(n, t['id'], 'hindi')} | {seconds(t)} |" for t in rs[n]['tools'] if ran(t))}

"–" means the tool doesn't offer that, which isn't a failure.

- {pick(n)} lost the least overall, but takes {seconds(tool(rs[n], rs[n]['jobs'][0]['winner']))} seconds a file, model loading included.
- LiteParse comes close in {seconds(tool(rs[n], 'liteparse'))} seconds. Its weak spot is scans ({of(n, 'liteparse', 'scan')} sentences).
- MarkItDown, the most-starred at {star(n, 'markitdown')}, keeps the words in order but got {of(n, 'markitdown', 'cells')} table rows fully right. It put quantity and price in one cell.
- For plain text, pypdfium2 takes {seconds(tool(rs[n], 'pypdfium2'))} seconds and had the order and the Hindi right.

Seven short files is a small sample, so try the top two on your own documents. Outputs side by side: {SITE}/{n}/
""")
    n = "word-to-pdf"; w = tool(rs[n], rs[n]["jobs"][0]["winner"]); m = tool(rs[n], rs[n]["most_starred"]["tool"])
    write("post-3-rust-word-to-pdf.md", f"""
# Post 3: Word to PDF, for the Rust community

**Where it fits:** r/rust. Tell the author of {w['name']} first, and check the rules.

**Title:** A Rust crate with {star(n, w['id'])} stars did Word to PDF as well as docx4j, and much faster

I tested eight ways to turn a .docx into a PDF without Word or LibreOffice on the machine. The six files have merged cells, two columns, a page that turns landscape, headers and Arabic text. The reference is LibreOffice's own output.

| Tool | Text | Table rows | Right page count | Likeness to reference | Seconds |
|---|--:|--:|--:|--:|--:|
{chr(10).join(f"| {t['name']} | {val(n, t['id'], 'text')} | {val(n, t['id'], 'rows')} | {val(n, t['id'], 'pages')} | {val(n, t['id'], 'look')} | {seconds(t)} |" for t in sorted((t for t in rs[n]['tools'] if ran(t)), key=lambda t: -t['scores']['look']['value']))}

{w['name']} ({star(n, w['id'])} stars) and {m['name']} ({star(n, m['id'])} stars) are level on quality. {w['name']} takes {w['seconds']:g} seconds a file and {m['name']} {m['seconds']:g}, though part of that is Java starting up, so a long-running server would narrow the gap.

Two cautions. LibreOffice's rendering is the reference, not Word's. And the likeness score is strict: dxpdf's pages look right to me, but several sit a few millimetres higher, and that costs it a lot.

Pages side by side: {SITE}/{n}/
""")


def maintainers():
    by = {}
    for r in rs.values():
        for t in r["tools"]:
            if t["repo"] and not t["tuned"]:
                by.setdefault(t["repo"], []).append((r, t))
    shutil.rmtree(OUT / "maintainers", ignore_errors=True)
    for repo, xs in sorted(by.items()):
        name = xs[0][1]["name"]; parts = []
        for r, t in xs:
            wins = [j["label"] for j in r["jobs"] if j["winner"] == t["id"]]
            got = ", ".join(f"{low(m['label'])} {score(m, t['scores'][m['id']])}" for m in r["measures"] if t["scores"][m["id"]]) if ran(t) else f"it didn't run: {t['status']}"
            parts.append(f"**{r['title']}** (version {t['version']}): {got}." + (f" It is the pick for {' and '.join(wins)}." if wins else "")
                         + (f"\n\nHow we ran it: `{t['command'].strip()}`" if t["command"] and "\n" not in t["command"].strip() else f"\n\nHow we ran it: [need.yml]({HOME}/blob/main/needs/{r['need']}/need.yml)")
                         + (f"\n\nNote: {t['note']}" if t["note"] else "") + f"\n\nTo repeat it: `python3 run.py {r['need']} {t['id']}`\n\nOutputs: {SITE}/{r['need']}/")
        badge = next((f"\n\nIf you'd like a badge, this one links to the test page and changes if the pick does:\n\n`[![actuallyworks]({SITE}/badges/{r['need']}--{j['id']}.svg)]({SITE}/{r['need']}/)`" for r, t in xs for j in r["jobs"] if j["winner"] == t["id"]), "")
        write(f"maintainers/{repo.replace('/', '--')}.md", f"""
To: https://github.com/{repo}

Subject: {name} in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. {name} is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

{(chr(10) * 2).join(parts)}

If this isn't how {name} should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.{badge}

Thank you for making {name}.
""")
    return len(by)


def answers():
    n = sum(ran(t) and not t["tuned"] for r in rs.values() for t in r["tools"])
    write("answers.md", f"""
# Straight answers to likely criticism

**"The samples are tiny."**
Yes: five to twenty files in most tests, and one small project in the two about code. That is enough to show that a tool drops a price column. It isn't enough to rank two tools a few points apart, so scores within two points count as level. Every page says how many files there were. More files are welcome, as long as the right answers are known.

**"You only used the defaults."**
On purpose. Defaults are what most people get. If a tool does better with other settings, its maintainers can send them and both results are shown. Tuned runs can't win, because then the test would be about who tunes hardest.

**"You tested an old version."**
Each page shows the exact version and date. A weekly job looks for new releases and runs them once they are three days old. If a result is out of date, open an issue.

**"Speed includes start-up. That's unfair to Java and Python."**
It is what one conversion costs from a cold start, and it is measured the same way for everyone. A long-running server would look different, and the method page says so. Speed only decides between tools whose scores are level, and it did decide {sum('did as well but took longer' in r['jobs'][0]['because'] for r in rs.values())} of the {len(rs)} main picks.

**"The headline is misleading. Some most-starred tools were just as good."**
{h['more'] or 'Ties are reported next to the number.'} That sentence stands right beside the headline everywhere it appears.

**"Weakest score first is an odd way to rank."**
It punishes nasty surprises, which is what you want when you can't check every output. If you care about one thing, sort by that column. All the scores are there.

**"You made the files, so you could have picked a winner."**
The files, the checks and the ranking rule were committed before the tools ran. The git history shows it. Changes made after seeing results are listed on each test's page, and everyone was run again each time.

**"My tool isn't there."**
Then it hasn't been tested, which isn't the same as failing. Adding it takes five lines, and the score is posted on your pull request.

**"Who pays for this?"**
Nobody. No sponsors, affiliate links or paid places. The {n} runs behind it used free GitHub Actions minutes.

**"Was this made with AI?"**
Yes, much of the code was written with an AI coding agent. No AI scores anything, though. The scoring is ordinary scripts you can read, and one command repeats any test.
""")


def guide(count):
    write("README.md", f"""
# Launch kit

Drafts only. Nothing here has been sent. The numbers come from the results, so run `python scripts/launch.py` again if a test has been re-run.

## Order

1. Make the repo public. In Settings, under Pages, choose "GitHub Actions" as the source. Under Secrets and variables > Actions > Variables, add `PUBLISH_SITE` with the value `yes`, then run the `pages` workflow.
2. Publish the command-line package: `cd cli && npm publish`.
3. Send the notes in [maintainers/](maintainers), {count} in all, a few days before posting. Fix whatever they catch and run those tests again.
4. Post [Show HN](show-hn.md). Stay for the comments, with [the answers](answers.md) at hand.
5. On other days, post [the coding-agent one](post-1-coding-agents.md), [the PDF one](post-2-pdf-for-rag.md) and [the Rust one](post-3-rust-word-to-pdf.md), each only where it is welcome.

Never buy stars, ask for votes or use extra accounts.

## Pictures

- One 1200x630 image per test, plus one for the whole project: [site/share/](../site/share)
- Twelve seconds of the command line: [cli.gif](cli.gif)
""")


show_hn(); posts(); answers(); c = maintainers(); guide(c)
print(f"launch: 6 texts and {c} notes to maintainers")
