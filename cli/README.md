# actuallyworks

Which open-source tool actually works? Picks for everyday jobs, from tests that run every tool on the same files.

```bash
git clone --depth 1 https://github.com/Divij-Bhoj/actuallyworks
cd actuallyworks
node cli/index.js pdf to markdown
```

It needs Node 18 or newer and nothing else. It isn't on npm, so a package there with this name isn't ours.

It prints the pick, the reason, the install command, where it fell short and the test date. `node cli/index.js` lists every test. Add `--json` for the data, or `--offline` to use the copy you cloned.

How it's tested, and every raw output: https://github.com/Divij-Bhoj/actuallyworks
