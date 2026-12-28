# Contributing

The goal is a test for every everyday job that open-source tools do. Nobody can build that alone, so pick whatever fits the time you have.

| Time | What helps |
|---|---|
| 1 minute | Vote 👍 on [the tests you want](https://github.com/Divij-Bhoj/actuallyworks/issues?q=is%3Aopen+label%3A%22test+request%22) |
| 5 minutes | [Suggest a test](https://github.com/Divij-Bhoj/actuallyworks/issues/new?template=request-a-test.yml), or [report a result that looks wrong](https://github.com/Divij-Bhoj/actuallyworks/issues/new?template=something-is-wrong.yml) |
| 15 minutes | [Add a tool](#add-a-tool) to a test |
| An afternoon | [Build a new test](template/README.md) from [the wanted list](WANTED.md) |

## Add a tool

Add five lines to `needs/<test>/need.yml`:

```yaml
  - id: my-tool
    repo: someone/my-tool
    from: pypi:my-tool
    version: 1.2.3
    run: my-tool "$IN" -o "$OUT"
```

Open a pull request. The tool runs in a container and its score is posted on the pull request.

- `from` is the official source: `pypi:`, `npm:`, `crates:`, `apt:` or `github:` followed by part of the release file's name.
- `run` is the default command from the project's documentation. `$IN` is the input file and `$OUT` is where the answer goes. For a library, use `py:` or `js:` with a few lines of code, where `IN` and `OUT` hold the two file names as plain text: `open(OUT, "w").write(convert(open(IN).read()))`.
- If it downloads a model on first use, add `warm:` with the name of one input file.

We can't take tools that need an account, a paid service, a script piped into a shell, or a security setting turned off.

## Build a new test

Follow [the guide](template/README.md). It comes with a small working test to copy.

## If you work on one of the tools

You're welcome here, and you know your tool best. Say so in the pull request, and someone else decides whether it's merged.

- If the default command we use isn't the one your documentation recommends, that's our mistake. Change `run` and say where it's documented.
- If your tool does better with other settings, add a second entry with `tuned: true` and a `note:` that says what's different. It is shown beside the default. It can't win, because the test is about what people get when they follow the documentation.

## Tell us a check is wrong

Open an issue with the tool, the file and the line. If the check is at fault, we fix it, score everyone again, and note the change on the test's page.

## What gets merged

- The files, the check and the jobs are decided before the scores are seen. Later changes are listed on the test's page.
- Nobody approves results for a tool they work on.
- No sponsors, affiliate links or paid places, ever.

## Run it yourself

```bash
python3 run.py <test> <tool>
```

You need Docker and Python 3. Pages marked as generated are written by `scripts/build.py`. You don't need to run it: they're rebuilt after a merge.
