# The data

Everything is in one JSON file, free to use, no key needed:

https://raw.githubusercontent.com/Divij-Bhoj/actuallyworks/main/cli/data.json

It has two parts: `index`, a summary of every test, and `needs`, each test in full under its id, such as `needs["pdf-to-markdown"]`. It changes only when a test is run again. To hear when a pick changes, watch this repo's releases or [their feed](https://github.com/Divij-Bhoj/actuallyworks/releases.atom).

The badge that names a job's current pick is `images/badges/<need>--<job>.svg`.

## index

- `version`: 1. It only goes up if a field below is removed or changes meaning. New fields can appear at any time.
- `updated`: the date of the newest test.
- `headline`: `won`, `tied` and `slower` out of `of` tests, for the most-starred tool, and the same in words as `text`.
- `areas`: each area's `id`, `title` and how many tests are still `wanted`.
- `needs`: a list with `need` (the id), `title`, `short`, `search` words, `area`, `tested` date, `tools_run` and `page`.
  - `use`: the pick's `id`, `name`, `install`, `repo` and `stars`, or `null` when there is no clear winner. Then `tied` lists the ids that were too close to separate.
  - `because`: the reason, in words.
  - `most_starred`: `tool`, `stars`, `won`, `tied`, `slower` (matched the best scores but took longer) and `how` it did.

## needs

- `jobs`: `winner`, `tied` and `because` for each job. The first is the main one.
- `measures`: what was scored. `limits` and `changes`: read these before quoting a number.
- `tools`: best first for the main job.
  - `scores`: `value` out of `of` for each measure, or `null` when the tool doesn't offer it.
  - `falls_short`: what it got wrong here, worst first. `does_not_offer`: what it doesn't try to do.
  - `status`: `ok`, or what stopped it. `seconds`: the typical time for one file, including start-up.
  - `tuned`: a run with non-default settings, shown for comparison. It can't win.
  - `version`, `install`, `tested` and `log`, the link to the run.
