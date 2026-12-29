# Decisions

One line each, newest at the bottom. All dates are 2026.

## Setting up

- 28 Dec: The build brief stays out of this repo. It is planning notes, not part of the product.
- 28 Dec: The pick for a need is the tool whose *weakest* measure is best ("weakest first"), not the best average. It avoids a made-up overall score, and it matches what people want: no nasty surprise. The rule is in `runner/rank.py`, committed before any tool ran.
- 28 Dec: Scores within 2 points count as equal. If tools are still equal, one that is at least ten times as fast wins; otherwise the answer is "no clear winner".
- 28 Dec: The headline number counts a win only on each need's first job, and only an outright win. Ties are reported separately.
- 28 Dec: Every timing includes starting the program and loading its models. It is the one definition that treats a Rust binary and a Python library the same way.
- 28 Dec: Tools run as root inside the container, but with every Linux capability dropped, no network, no secrets, and limits on memory, processors and time.
- 28 Dec: Models that a tool downloads on first use are fetched during install by one throwaway run. The network is cut after that.
- 28 Dec: Python tools run on 3.12, because some candidates don't install on newer versions yet.
- 28 Dec: There is no website. The repo shows everything itself: each test page compares the outputs, and one JSON file holds the data. That leaves less to maintain and nothing to host.
- 28 Dec: The website is back, on GitHub Pages, which costs nothing. It is built from the same results as the README, so there is still only one place where numbers live. Test inputs are shown with scripts off, because contributors can add them.
- 28 Dec: Commits made by the scheduled jobs carry the owner's name. Each one that adds results links to the run that produced them.
- 28 Dec: The repo was moved to a fresh copy just before launch, to keep a private email address out of it. Files, dates and messages are the same, but links to test runs in commits from before the move no longer open. Every test was run again after it.

## Choosing tools and files

- 28 Dec: Inputs are committed, except fake keys (GitHub's scanner would block them), audio (too big) and the unused-code project (it needs a fake `node_modules`). Those are rebuilt from a fixed seed for each run.
- 28 Dec: The speech clips are the first ten in FLEURS that fit the length limit and contain no numbers. Picking by rule means nobody picked favourites.
- 28 Dec: The background-removal pictures use scanned 3D objects placed in real photos from Poly Haven, all CC0. It is the only cheap way to know the exact outline.
- 28 Dec: Two well-known unused-code tools whose repos are archived (ts-prune and unimported) were tested anyway, because people still install them.
- 28 Dec: Tesseract is the version Debian ships. The project publishes no Linux binaries of its own.
- 28 Dec: Commands in the output-shrinking test are stand-ins that replay a recorded output and exit code. That way every tool sees the same bytes.
- 28 Dec: Ream needs a Chinese font installed on Linux before it starts. Its README says so, so it got one.
- 28 Dec: LeanCTX refuses to run `docker` until it is allowed once. We allowed it, as its message asks.
- 28 Dec: Surya, Gotenberg, docx2pdf, git-secrets and others were skipped. The reason is on each test's page.
- 28 Dec: No need had to be swapped for one from the reserve list.
- 28 Dec: Eight more tests, one for each area that had none: language, broken JSON, names, file kinds, units, time zones, code colouring and screenshots. An empty area tells a visitor the project isn't for them.
- 28 Dec: Tools for a different job were left out: JSON5 parsers read a looser format and don't repair, partial-json only reads JSON that is still arriving, SymSpell corrects words rather than finding a name in a list, and dssim and SSIM tools give a likeness score instead of an answer.
- 28 Dec: Unit questions avoid units that differ between countries or have several definitions, such as cups, spoons, calories and horsepower.
- 28 Dec: For time zones, two zones count as the same if their clocks agree all through 2027. That is what a person asking the time cares about.
- 28 Dec: Code colouring is scored only on words everyone agrees about, such as a comment or a keyword. How a theme colours the rest is taste.

## Changed after seeing results

- 28 Dec: The harness reused a temporary folder between files, so OpenDataLoader was handed another file's output. Our fault. Every run now gets an empty folder, and everyone was run again.
- 28 Dec: The HTML checker marked wrapped links and curly quotes as wrong. Fixed, and everyone was scored again.
- 28 Dec: The article pages first had one-sentence paragraphs, which no real article has. They were rewritten and everyone was run again.
- 28 Dec: Four tools failed because of a new release of something they depend on: docling and backgroundremover (PyTorch 2.16), PaddleOCR (PaddlePaddle 3.3.1) and faster-whisper (PyAV 19). Each was run with the older version its own maintainers or issue tracker point to, and each page says a plain install breaks.
- 28 Dec: Knip was marked down for flagging `@types/express`. Knip was right: our stand-in for express claimed to ship types. The stand-ins now match the real packages, and everyone was run again.
- 28 Dec: LeanCTX leaves output alone when it goes straight to a file. All wrapped commands now go through a pipe.
- 28 Dec: Added to the ranking rule: nobody wins with a zero. When it was added it changed no result.
- 28 Dec: The wording of the reasons was changed so each names the score that decided. Picks weren't affected.
- 28 Dec: The speed gap that settles a draw was first 1.25 times, then 1.5, and is now 2. We raised it after two runs of the background test: transparent-background took 26 seconds a picture in one and 39 in the next, on the same files. With a smaller gap the pick depended on which machine a tool got. Under the new rule withoutbg no longer wins that test.
- 28 Dec: The speed gap that settles a draw went from 2 to 10. A full run on new machines gave every tool the same scores but very different times: marker took 6 seconds in one run and 16 in another. Under the old rule transparent-background would have won the background test, on a lucky machine. RapidOCR, Fallow and marker lose picks that rested on speed.
- 28 Dec: The command line runs from a clone, not `npx actuallyworks`. The package isn't on npm, so anyone could take the name and our instructions would run their code.
- 28 Dec: The invoice in the PDF test is in dollars with everyday prices, not rupees, because the readers are everywhere. The outputs come from a new run, not from editing the old ones.
- 28 Dec: Tests are grouped by area, and the wanted ones are listed in `wanted.yml`. The folders stay flat under `needs/`, so moving a test to another area never breaks a link.
- 28 Dec: A merged pull request starts its own run, and the pages are rebuilt after it. Contributors never have to build pages, so a pull request with old ones isn't an error.
- 28 Dec, languages: Turkish and Greek capitals had been written the English way. Fixed.
- 28 Dec, broken JSON: two answers our own rule about half words allows were marked wrong, and fix-busted-json was run with the wrong function. Fixed.
- 28 Dec, names: one query out of 68 decided the pick, which is too thin. We added 46 before running again. fuzzball had failed because our script loaded it the wrong way.
- 28 Dec, file kinds: some files were too small or bare to be fair, and some tools need a few real bytes to go on. They are real files now.
- 28 Dec, units: cups and tablespoons were replaced. Qalculate! had answered "165 lb + 5.5 oz" and we read 165. Numbat had taken "-40" for an option.
- 28 Dec, code colouring: a wrapper that Chroma puts around all code was read as a comment, and a few marks were ones tools can fairly disagree about. The pick went from Pygments to Shiki.
- 28 Dec, screenshots: one pair out of 20 decided the pick, so there are 36 now. Resemble.js couldn't start until it got a newer canvas package.

## Raw outputs we read

Best, worst and most-starred for each test, opened by hand.

- 28 Dec, PDF to Markdown: docling (best) rejoins a sentence split across pages, which no other tool did. It adds stray spaces inside some Hindi words, which the check ignores. pdfplumber (worst at order) mixes two columns. markitdown (most-starred) squeezes five columns into three, splits the merged-cell table in two and leaves `(cid:127)` where bullets were. The scores match what we saw.
- 28 Dec, command output: Headroom (best) keeps logs and long builds short but leaves small outputs untouched. ztk (worst) prints "cargo build: ok" for a failed build, because the errors are on stderr. rtk (most-starred) reports 0 errors for a log with five problems, because it only asks Docker for the last 100 lines. We checked that our stand-in honours `--tail` the way Docker does.
- 28 Dec, Word to PDF: docxide-pdf (best) and docx4j (most-starred) are hard to tell from the reference by eye. XDocReport (worst) puts a two-column page in one column. dxpdf looks right, but several pages sit a few millimetres high, and the likeness score is hard on that. The page says so.
- 28 Dec, HTML to Markdown: pandoc (best) is clean, though it puts a blank header on a table that has none, as markitdown does too. The Go html-to-markdown and Turndown (worst) run table cells together unless a table option is on. markitdown (most-starred) doesn't escape "1." or "#" in plain text.
- 28 Dec, article text: defuddle (best) returns tidy HTML rather than plain text, and the check reads the text inside it. It still lets in a newsletter box and, on one page, the whole footer. jusText (worst) returns nothing for three of the eight pages. newspaper3k (most-starred) loses five sentences of the recipe and lets in the footer on two pages.
- 28 Dec, receipts: RapidOCR and PaddleOCR (most-starred) read the same words on the receipts we opened. They tie for first with docTR. Tesseract (worst on photos) drops the price column. With `--psm 6` it reads 56 of 62, so that run is shown beside the default.
- 28 Dec, leaked secrets: gitleaks (best and most-starred) misses a database password, a Telegram token and a Basic header. detect-secrets (worst on look-alikes) flags six harmless files, including a git commit hash. One look-alike, the all-X Slack address, is arguable, and it counts the same against everyone. Reading gitleaks' output also showed that our masking missed one fake Slack address. That is fixed.
- 28 Dec, unused code: Fallow and Knip (most-starred) both got everything, so they tie for first. unimported flags a worker, a command and a public entry point that are in use, and ts-unused-exports (worst) flags three live exports.
- 28 Dec, speech: Whisper (best on accuracy and most-starred) gets nearly every word, and its mistakes are small ("a customer's needs" for "the customer's need"). PocketSphinx (worst) turns "understand speech" into "understand beach" once there is noise. Its own README calls it far from the state of the art. Reading the outputs showed that our checker counted "dragonflies", "can not" and "cesium" as mistakes. That is fixed, and everyone was run again.
- 28 Dec, backgrounds: withoutbg, transparent-background and rembg (most-starred) all cut out all ten pictures cleanly, and we can't tell them apart by eye at normal size. IMG.LY and backgroundremover (worst) and CarveKit all fail on the same picture, scissors in front of patterned armchairs, and do well on the other nine.
- 28 Dec, languages: ELD (best) got every line. franc (most-starred) goes wrong on short questions: "Wo ist der Bahnhof?" comes back as Afrikaans.
- 28 Dec, broken JSON: json-repair (best and most-starred) slips only on a list cut off inside a name. half-json (worst) closes what was cut short but can't take single quotes or text around the JSON.
- 28 Dec, names: Fuse.js (best and most-starred) got every name. fuzzysort (worst) looks for the typed letters in order, so any wrong letter finds nothing. That suits a search box, not a typo.
- 28 Dec, file kinds: Magika (best overall and most-starred) is the only one that tells CSS, Markdown and YAML from plain text. It calls an AVIF picture a video. Siegfried (worst on text) says plain text for most code, by design: it is built for archives.
- 28 Dec, units: Pint, GNU Units and Qalculate! got every answer. math.js (most-starred) doesn't know knots, nautical miles, light years or troy ounces.
- 28 Dec, time zones: three tools got every place. tz-lookup trades borders for size, and puts Tornio in Sweden.
- 28 Dec, code colouring: Shiki (best) got every mark. highlight.js (most-starred) misses LIMIT in SQL and takes a # inside a Bash string for a comment. The gaps are small.
- 28 Dec, screenshots: Resemble.js (best balance) lets through a missing thin line, but raises the fewest false alarms. pixelmatch (most-starred) finds 19 of 20 changes and objects to text drawn a fraction of a pixel over. looks-same (worst on false alarms) misses nothing and objects to most redrawn pages.
- 28 Dec, agents: we asked Claude Code to choose a tool for every job, hoping to open the README with the result. The guess that it picks by popularity was wrong and the main number flips under fair changes, so the README stays as it was. The answers are in `agents/`. It is the one set of numbers here that didn't come from GitHub Actions.
- 29 Dec, agents: we asked Opus and Sonnet about all 104 wanted jobs too, to see whether they name tools that are archived or don't exist. Haiku was left out because few people code with it. The round had no web search, and the write-up says so.
- 29 Dec: `check` and a Claude Code plugin. Other tools already find archived dependencies; this one also says where another tool did better in our tests. It installs from GitHub, so nothing is on npm.
- 29 Dec: past GitHub's 60 lookups an hour, `check` asks ecosyste.ms. An old "not archived" there counts as unknown.
- 29 Dec: Claude is credited as co-author from here on, because it wrote most of the code.
