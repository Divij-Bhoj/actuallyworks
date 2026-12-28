# How it's tested

## The files

Every tool in a test gets the same files. We make them ourselves, or build them from openly licensed material, so the right answer is known before anything runs. The script that makes them is `make_inputs.py` in each test's folder.

## The run

- Each tool gets a job and a container of its own on GitHub's servers: two processor cores, no graphics card, 6 or 7 GB of memory.
- It comes from an official package registry or the project's own releases, at a pinned version.
- It runs the default command from its own documentation. If something else was needed, the test page says so.
- Models are fetched during install. Then the network is cut, and the tool runs with no secrets and a time limit.
- "Seconds" is the typical time for one file, including starting up and loading models. It isn't a fair guide to a long-running server.

## The score

- `check.py` scores facts: words, table cells, line numbers, pixels. Nobody judges taste, and no AI is asked.
- Before any tool runs, the checker has to pass a perfect answer and fail a broken one. If it doesn't, the run stops.
- "–" means a tool doesn't offer something. That isn't counted as a failure, but the tool can't win a job that needs it.
- The checks were committed before the tools ran. Where a check changed after we saw results, the test page says what changed and why, and everyone was scored again.

## The pick

There is no overall score. Each test has one or more jobs, and each job has a pick.

1. For most jobs, the pick is the tool whose **weakest** score is best. If those are level, the second weakest decides, and so on. A tool that is perfect at four things and hopeless at a fifth is a nasty surprise.
2. Scores within 2 points of each other count as level (1 point for speech accuracy).
3. If tools are still level, one that is at least ten times as fast as the next wins. Otherwise the answer is "no clear winner". The bar is that high because each tool runs on its own machine, and machines differ: the same tool has taken 2.6 times longer from one run to the next, so two equal tools could look nearly 7 times apart.
4. Nobody wins with a zero.
5. Runs with special settings are shown beside the default and marked "tuned". They can't win.

The rule is code: [runner/rank.py](runner/rank.py).

## The headline

"The most-starred tool won X of Y tests" looks at each test's first job only. The most-starred tool is the one with the most GitHub stars among those we ran. A tie doesn't count as a win, and neither does matching the winner's scores more slowly. Both are reported next to the number.

## Keeping it current

Every week a job looks for new versions, runs the tools that changed, and commits the scores. If the pick changes, that becomes a [release](https://github.com/Divij-Bhoj/actuallyworks/releases), so watching the repo for releases tells you.

## What this can't tell you

- How a tool does on your files. The samples are small, clean and mostly English.
- How it does once tuned, on a graphics card, or on thousands of files.
- Whether a project is well run, secure or likely to last.

## Who decides

Anyone can add a tool or a test. The measures and jobs are chosen before any scores are seen, later changes are listed on the test's page, and nobody approves results for a tool they work on. The rule above is the same for every test, whoever wrote it.

If a test is unfair to your project, [say so](CONTRIBUTING.md). Showing that a check is wrong is the most useful thing you can send.
