# Contributing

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
- `run` is the default command from the project's documentation. `$IN` is the input file and `$OUT` is where the answer goes. For a library, use `py:` or `js:` with a few lines of code.
- If it downloads a model on first use, add `warm:` with the name of one input file.

We can't take tools that need an account, a paid service, a script piped into a shell, or a security setting turned off.

## Show a better setup

If your tool does better with other settings, add a second entry with `tuned: true` and a `note:` that says what's different. It is shown beside the default. It can't win, because the test is about what people get when they follow the documentation.

If the default command we use isn't the one your documentation recommends, that's our mistake. Change `run` and say where it's documented.

## Tell us a check is wrong

Open an issue with the tool, the file and the line. If the check is at fault, we fix it, score everyone again, and note the change on the test's page.

## Ask for a new test

[Open a request](https://github.com/Divij-Bhoj/actuallyworks/issues/new?template=request-a-test.yml). A good test has a right answer a script can check, runs on an ordinary computer, and has at least five open-source tools to compare.

## Run it yourself

```bash
python3 run.py <test> <tool>
```

You need Docker and Python 3. Pages marked as generated are written by `scripts/build.py`, so change the source instead.
