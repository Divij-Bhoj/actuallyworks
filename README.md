# actuallyworks

Awesome lists tell you what exists. This tells you what works.

<!-- headline:start -->
<!-- headline:end -->

<!-- table:start -->
<!-- table:end -->

![A PDF invoice, and what two tools made of it](site/picture.png)

Star this so you can find it the next time you're choosing a library.

## How testing works

1. Every tool gets the same files and its documented default command, at a pinned version.
2. The right answers are known before any tool runs, because we made the files or planted the facts.
3. Each tool runs in its own container on GitHub's servers, with no network after install.
4. A script does the scoring, and must first pass a perfect answer and fail a broken one.
5. The pick is the tool whose *weakest* score is best. Close calls go to one that is clearly faster, or to nobody.

The full rules are in [METHODOLOGY.md](METHODOLOGY.md). Every test page links its raw outputs and logs.

## Use it

- **Command line:** `npx actuallyworks pdf to markdown`
- **Coding agents:** give yours [SKILL.md](skill/SKILL.md), so it checks here before choosing a library.
- **Website:** [compare outputs side by side](https://divij-bhoj.github.io/actuallyworks/), or read the [JSON](site/api.md).

## Repeat a test

With Docker and Python 3 installed:

```bash
python3 run.py html-to-markdown
```

## Ask for a test

[Open a request](https://github.com/Divij-Bhoj/actuallyworks/issues/new?template=request-a-test.yml). The one with the most 👍 goes next.

<!-- requests:start -->
<!-- requests:end -->

To add a tool, [change five lines](CONTRIBUTING.md). The test runs on your pull request and posts the score.

## Known limits

- The samples are small. A win here means "did best on these files", not "best at everything".
- Defaults only. A tool may do better once tuned, and its maintainers are welcome to [show us how](CONTRIBUTING.md).
- Everything runs on two processor cores with no graphics card.
- A tool that isn't listed hasn't been tested. It hasn't failed.

There are no sponsors, affiliate links or paid places. [MIT](LICENSE) licensed.
