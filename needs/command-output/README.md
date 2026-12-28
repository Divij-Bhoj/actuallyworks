[All tests](../../README.md) / [AI and coding agents](../../README.md#ai-and-coding-agents)

# Shorter command output for coding agents

Cut the tokens in test, build and log output before a coding agent reads it, without losing the line that matters.

- **For saving tokens while keeping at least 38 of 40 facts: [Headroom](https://github.com/headroomlabs-ai/headroom).** 31.9% tokens saved. The next best, Tokenfold, got 9.8%.
- **For keeping the most facts: [LeanCTX](https://github.com/yvgude/lean-ctx).** 100% planted facts kept. The next best, Headroom, got 95%.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/command-output/) on the website.

## Scores

| Tool | Version (log) | Stars | Planted facts kept | Tokens saved | Seconds |
|---|---|--:|--:|--:|--:|
| [Headroom](https://github.com/headroomlabs-ai/headroom) | [0.46.0](outputs/headroom/_log.txt) | 83k | 38/40 | 31.9% | 0.62 |
| [Tokenfold](https://github.com/snchimata/tokenfold) | [0.7.0](outputs/tokenfold/_log.txt) | 927 | 38/40 | 9.8% | 0.20 |
| [LeanCTX](https://github.com/yvgude/lean-ctx) | [3.12.30](outputs/lean-ctx/_log.txt) | 4.1k | 40/40 | 7.9% | 0.23 |
| [LogStrip](https://github.com/mrwogu/logstrip) | [2.0.0](outputs/logstrip/_log.txt) | 8 | 28/40 | 58.6% | 0.12 |
| [rtk](https://github.com/rtk-ai/rtk) | [1.4.0](outputs/rtk/_log.txt) | 91k | 35/40 | 32.1% | 0.03 |
| [tokf](https://github.com/mpecan/tokf) | [0.2.55](outputs/tokf/_log.txt) | 206 | 29/40 | 45.7% | 0.02 |
| [chop](https://github.com/AgusRdz/chop) | [1.39.6](outputs/chop/_log.txt) | 50 | 37/40 | 13.9% | 0.03 |
| [ztk](https://github.com/codejunkie99/ztk) | [0.3.1](outputs/ztk/_log.txt) | 216 | 24/40 | 39.2% | 0.01 |

– means the tool doesn't offer this. It is not a failure.

- **Planted facts kept:** Error codes, line numbers and names still visible in the output.
- **Tokens saved:** Share of tokens removed, averaged over the eight outputs so that one long log doesn't decide it.

## Compare the outputs

The same file, `docker-logs`, from every tool. [What went in](inputs/docker-logs).

- [Headroom](outputs/headroom/docker-logs.txt)
- [Tokenfold](outputs/tokenfold/docker-logs.txt)
- [LeanCTX](outputs/lean-ctx/docker-logs.txt)
- [LogStrip](outputs/logstrip/docker-logs.txt)
- [rtk](outputs/rtk/docker-logs.txt)
- [tokf](outputs/tokf/docker-logs.txt)
- [chop](outputs/chop/docker-logs.txt)
- [ztk](outputs/ztk/docker-logs.txt)

## What broke

**rtk**: Reads only the last 100 lines of the container log, so the five problems further up are reported as 0 errors. ([whole file](outputs/rtk/docker-logs.txt))

```text
[docker] Logs for api:
Log Summary
   [error] 0 errors (0 unique)
   [warn] 0 warnings (0 unique)
   [info] 100 info messages
```

**ztk**: This build failed with two compiler errors, which cargo writes to stderr. This is the whole output. ([whole file](outputs/ztk/cargo-build.txt))

```text
cargo build: ok
```

**ztk**: The same happens with make: the last line is the link command, and the linker error after it is gone. ([whole file](outputs/ztk/make.txt))

```text
gcc -o player main.o mod_audio.o mod_video.o mod_input.o mod_net.o mod_store.o mod_ui.o
```


## How some tools were run

- **Headroom:** Used as a library, with the output passed in as a tool message, as its quick start shows.
- **LeanCTX:** It refuses commands that aren't on its list. docker had to be allowed first, with the command its own message gives.
- **LogStrip:** Made for logs only, as its README says. The git diff in this test isn't its job, and it returned nothing for it.

## What went in

Eight recorded command outputs (pytest, cargo test, cargo build, tsc, npm test, docker logs, git diff, make), each with five planted facts such as an error code or a line number.

## Limits

- Eight outputs of a few hundred lines. Longer logs save more.
- A stand-in command replays the recording, so a tool that asks the real command for a different format gets the recorded one. git is the real git.
- Several tools keep the full output on disk and tell the agent how to fetch it. A fact that needs a second command counts as not kept here.
- Tokens are counted with OpenAI's public o200k_base tokenizer. Other models count a little differently.

## Changes made after seeing results

- 28 December 2026: the first run repeated every command three times. ztk answers a repeat with '(unchanged)', so it was scored on the wrong text, and LeanCTX refused docker until it was allowed. Both were faults in how the test ran them. They were fixed after those outputs were read, and everyone was run again. The scoring didn't change.
- 28 December 2026: LeanCTX leaves output alone when it is written straight to a file, which is how it was first captured. Every wrapped command now goes through a pipe, as it would to an agent, and everyone was run again.

## Not tested

- **Tools that change how a model writes:** Their effect can't be measured without paid model runs.
- **RTK pipelines, Headroom proxy, LeanCTX memory:** Extra features that need a live agent session. Only the shrinking of command output is compared here.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py command-output
```

Add a tool's name to run only that one, such as `python3 run.py command-output headroom`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
