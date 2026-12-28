# Post 1: command-output shrinkers, for a coding-agent community

**Where it fits:** r/ClaudeAI, r/ChatGPTCoding, or a coding-agent Discord that allows this kind of post. Check the rules first.

**Title:** I planted 40 facts in build and test logs and ran 8 "save tokens" tools on them. Some dropped the error.

Tools that shrink command output before your agent reads it are popular, and most advertise a percentage saved. I wanted to know what goes missing. I recorded eight outputs (pytest, cargo, tsc, npm test, docker logs, git diff, make), planted five facts in each, such as an error code or a line number, and checked which ones survived.

| Tool | Facts kept | Tokens saved |
|---|--:|--:|
| LeanCTX | 40/40 | 7.9% |
| Headroom | 38/40 | 31.9% |
| Tokenfold | 38/40 | 9.8% |
| chop | 37/40 | 13.9% |
| rtk | 35/40 | 32.1% |
| tokf | 29/40 | 45.7% |
| LogStrip | 28/40 | 58.6% |
| ztk | 24/40 | 39.2% |

What I'd take from it:

- A big saving is easy if you drop the error. In one case a failed `cargo build` came out as "cargo build: ok", because the errors were on stderr.
- rtk, the most-starred, kept 35 of 40. All five it lost were in one long container log, because it asks Docker for the last 100 lines. On everything else it kept them all.
- Headroom saved the most among the tools that kept at least 38 of 40.

Limits: eight recorded outputs, default settings, and it doesn't measure what an agent does with the result. The token count uses one public tokenizer.

Every raw output: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/command-output
