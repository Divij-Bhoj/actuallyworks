# Show HN

**Title:** Show HN: The most-starred tool won 2 of 10 tests I ran

**Link:** https://divij-bhoj.github.io/actuallyworks/

**First comment:**

I kept choosing libraries by star count and then finding out what they got wrong. So I took 10 everyday jobs, such as PDF to Markdown, reading a receipt and finding leaked keys, and ran at least five open-source tools on the same files for each.

How it works:

- I made the input files, so the right answer is known before anything runs.
- Each tool runs its documented default command, at a pinned version, in its own container on GitHub Actions, with no network after install.
- A script scores facts such as table cells, line numbers and pixels. There are no AI judges. Each checker has to pass a perfect answer and fail a broken one first.
- The pick is the tool whose weakest score is best, not the best average. There is no overall score.

In 4 of the others the most-starred tool (docx4j, PaddleOCR, rembg, Knip) scored as well as the best and lost only on speed. So stars aren't useless. They just don't tell you which tool to install.

What it can't tell you: the samples are small (five to twenty files in most tests, one small project in the two about code), mostly English, and on two processor cores with no graphics card. A win means "did best on these files".

Several first results were wrong, and it was my fault each time: a reused temp folder, a checker that disliked curly quotes, another that counted "cesium" as misheard because the reference said "caesium", a stand-in package that made Knip look bad when Knip was right. Reading the raw outputs is how I found them. Each one is written up on its test's page, and everything was run again.

Every raw output and log is linked, and one command repeats a test: `python3 run.py pdf-to-markdown`. If your tool was run the wrong way, tell me and I'll fix it.

There are no sponsors or affiliate links.

https://github.com/Divij-Bhoj/actuallyworks
