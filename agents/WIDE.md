# What do Opus and Sonnet install?

On 29 December 2026 we asked Claude Opus 5.6 and Sonnet 5.6 which one open-source tool they would install for 122 jobs, three times each: 732 answers. [The rules](WIDE-RULES.md) were committed before the 104 new jobs were asked; the answers for the other 18 come from [the first round](README.md). Everything is here: [the new answers](wide.json), [the first ones](answers.json) and [what GitHub says about each repository](wide-repos.json).

**For two jobs, all six answers named a project its owner has archived.**

| Job | All six answers | What its owner did |
|---|---|---|
| Spot prompt injection | [LLM Guard](https://github.com/protectai/llm-guard) | Archived in July 2026. Its page says it is no longer under active development or maintained |
| Blur faces in a photo | [deface](https://github.com/ORB-HD/deface) | Archived. Its last code is from October 2024 |

That is 2 jobs of 122, so most of what Claude names is still looked after.

| Counted | Answers, of 732 | Notes |
|---|--:|---|
| Archived | 16 | The 12 above. Three name HTML Minifier Next, replaced by its own author on 9 December 2026. One gives an empty GitHub page for Graphviz, which lives on GitLab |
| Address that doesn't exist | 3 | Real tools, openpyxl and pdftk-java, with a wrong address |
| No code pushed for two years | 33 | In 7 jobs, deface included. A finished tool can be quiet and fine |

**Claude has firm favourites.** For 88 of the 122 jobs, all six answers named the same repository. In 11 more, Opus always gave one tool and Sonnet always gave another.

## Limits

- Claude answered from memory. It had no web search and no project to look at, so it couldn't check. We haven't tested whether it still picks these tools when it can.
- An archived tool can still work. These answers don't show that LLM Guard or deface do their job badly, and neither job has a test here yet.
- Only Claude was asked. Haiku was left out of this round.
- This ran on a personal computer, not in GitHub Actions, because it needs a signed-in agent.
