# Decisions

One line each, newest at the bottom. All dates are 2026.

## Setting up

- 28 Dec: The build brief stays out of this repo. It is planning notes, not part of the product.
- 28 Dec: The pick for a need is the tool whose *weakest* measure is best ("weakest first"), not the best average. It avoids a made-up overall score, and it matches what people want: no nasty surprise. The rule is in `runner/rank.py`, committed before any tool ran.
- 28 Dec: Scores within 2 points count as equal. If tools are still equal, one that is at least 1.25 times faster wins; otherwise the answer is "no clear winner".
- 28 Dec: The headline number counts a win only on each need's first job, and only an outright win. Ties are reported separately.
- 28 Dec: Every timing includes starting the program and loading its models. It is the one definition that treats a Rust binary and a Python library the same way.
- 28 Dec: Tools run as root inside the container, but with every Linux capability dropped, no network, no secrets, and limits on memory, processors and time.
- 28 Dec: Models that a tool downloads on first use are fetched during install by one throwaway run. The network is cut after that.
- 28 Dec: Python tools run on 3.12, because some candidates don't install on newer versions yet.
