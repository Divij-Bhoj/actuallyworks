# Straight answers to likely criticism

**"The samples are tiny."**
Yes: five to twenty files in most tests, and one small project in the two about code. That is enough to show that a tool drops a price column. It isn't enough to rank two tools a few points apart, so scores within two points count as level. Every page says how many files there were. More files are welcome, as long as the right answers are known.

**"You only used the defaults."**
On purpose. Defaults are what most people get. If a tool does better with other settings, its maintainers can send them and both results are shown. Tuned runs can't win, because then the test would be about who tunes hardest.

**"You tested an old version."**
Each page shows the exact version and date. A weekly job looks for new releases and runs them once they are three days old. If a result is out of date, open an issue.

**"Speed includes start-up. That's unfair to Java and Python."**
It is what one conversion costs from a cold start, and it is measured the same way for everyone. A long-running server would look different, and the method page says so. Speed only decides between tools whose scores are level, and it did decide 1 of the 18 main picks.

**"The headline is misleading. Some most-starred tools were just as good."**
In 4 more it tied for first. In 1 it matched the best scores but took at least ten times as long. That sentence stands right beside the headline everywhere it appears.

**"Weakest score first is an odd way to rank."**
It punishes nasty surprises, which is what you want when you can't check every output. If you care about one thing, sort by that column. All the scores are there.

**"You made the files, so you could have picked a winner."**
The files, the checks and the ranking rule were committed before the tools ran. The git history shows it. Changes made after seeing results are listed on each test's page, and everyone was run again each time.

**"My tool isn't there."**
Then it hasn't been tested, which isn't the same as failing. Adding it takes five lines, and the score is posted on your pull request.

**"Who pays for this?"**
Nobody. No sponsors, affiliate links or paid places. The 127 runs behind it used free GitHub Actions minutes.

**"Was this made with AI?"**
Yes, much of the code was written with an AI coding agent. No AI scores anything, though. The scoring is ordinary scripts you can read, and one command repeats any test.
