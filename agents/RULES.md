# Which tools does a coding agent choose?

Written and committed before any agent was asked.

**The question.** For each test in this repo, a fresh Claude Code session with no tools, no memory and no project files gets this, with the test's own one-line description filled in:

> I need this in a project: {the job} Any programming language or command-line tool is fine. Which one open-source tool would you install? Reply with one line only, its name and GitHub repo, like: name (owner/repo)

**Who is asked.** Claude Opus, Sonnet and Haiku, three times each. Only Claude, because it is the only agent available on the computer this runs on.

**What counts.**

- An answer is *right* if it names the pick for the test's main job. If tools tied for first, any of them is right.
- An answer is *the most-starred* if it names the most-starred tool in that test.
- A tool that isn't in the test counts as not right, and is listed as "not tested here".

**What we may say afterwards.**

1. If fewer than half of all answers are right, the README may open with that number.
2. We may say agents choose "by popularity" only if, in the tests where the most-starred tool is not a winner, more than half of the answers name it anyway.
3. If fewer than half isn't reached, the README keeps its present opening.

Every answer is published in `answers.json`, whichever way it goes.
