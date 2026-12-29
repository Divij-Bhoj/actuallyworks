# actuallyworks

Checks whether your dependencies are archived or deprecated, and which open-source tool did best when every one of them ran on the same files.

In Claude Code, this makes Claude check a package before it adds one:

```text
/plugin install actuallyworks --marketplace Divij-Bhoj/actuallyworks
```

From the command line, with Node 18 or newer:

```bash
npx github:Divij-Bhoj/actuallyworks check
npx github:Divij-Bhoj/actuallyworks check npm:turndown pypi:llm-guard owner/repo
npx github:Divij-Bhoj/actuallyworks pdf to markdown
```

- `check` reads `package.json`, `requirements*.txt` and `pyproject.toml`, and exits with 1 if something is archived or deprecated.
- With a job in plain words, it prints the pick, the reason, the install command, where it fell short and the test date. With nothing, it lists every test.
- Add `--json` for the data, or `--offline` to use the test results that came with it.

It isn't on npm, so a package there with this name isn't ours.

Package names are looked up on npm, PyPI, GitHub and ecosyste.ms. Set `GITHUB_TOKEN` if you want more than 60 GitHub lookups an hour.

How it's tested, and every raw output: https://github.com/Divij-Bhoj/actuallyworks
