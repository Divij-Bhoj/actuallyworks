# The data

Plain JSON files, free to use, no key needed. They change only when a test is run again.

| Address | What it holds |
|---|---|
| [`/api/index.json`](https://divij-bhoj.github.io/actuallyworks/api/index.json) | Every test: the pick, why, and how the most-starred tool did |
| `/api/<need>.json`, such as [`/api/pdf-to-markdown.json`](https://divij-bhoj.github.io/actuallyworks/api/pdf-to-markdown.json) | One test in full: every tool, version, score, known failure and limit |
| [`/feed.xml`](https://divij-bhoj.github.io/actuallyworks/feed.xml) | A feed entry each time a pick changes |
| `/badges/<need>--<job>.svg` | The badge for a job's current pick |

All addresses start with `https://divij-bhoj.github.io/actuallyworks`.

## index.json

- `version`: 1. It only goes up if a field below is removed or changes meaning. New fields can appear at any time.
- `updated`: the date of the newest test.
- `headline`: `won`, `tied` and `slower` out of `of` tests, for the most-starred tool, and the same in words as `text`.
- `needs`: a list with `need` (the id), `title`, `short`, `search` words, `tested` date, `tools_run`, `page` and `json`.
  - `use`: the pick's `id`, `name`, `install`, `repo` and `stars`, or `null` when there is no clear winner. Then `tied` lists the ids that were too close to separate.
  - `because`: the reason, in words.
  - `most_starred`: `tool`, `stars`, `won`, `tied`, `slower` (matched the winner's scores but took longer) and `how` it did.

## One test

- `jobs`: `winner`, `tied` and `because` for each job. The first is the main one.
- `measures`: what was scored. `limits` and `changes`: read these before quoting a number.
- `tools`: best first for the main job.
  - `scores`: `value` out of `of` for each measure, or `null` when the tool doesn't offer it.
  - `falls_short`: what it got wrong here, worst first. `does_not_offer`: what it doesn't try to do.
  - `status`: `ok`, or what stopped it. `seconds`: the typical time for one file, including start-up.
  - `tuned`: a run with non-default settings, shown for comparison. It can't win.
  - `version`, `install`, `tested` and `log`, the link to the run.
