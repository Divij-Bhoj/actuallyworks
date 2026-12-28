[All tests](../../README.md) / [Diagrams and design](../../README.md#diagrams-and-design)

# Colour source code

Turn source code into HTML with the comments, strings, keywords and numbers marked, without being fooled by a quote inside a comment.

- **For marking code correctly: [Shiki](https://github.com/shikijs/shiki).** Full marks on every check. The next best, Chroma, got 97.9% on keywords and numbers, against 100%.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/highlight-code/) on the website.

## Scores

| Tool | Version (log) | Stars | Comments | Text in quotes | Keywords and numbers | Names left alone | Seconds |
|---|---|--:|--:|--:|--:|--:|--:|
| [Shiki](https://github.com/shikijs/shiki) | [4.8.2](outputs/shiki/_log.txt) | 14k | 22/22 | 33/33 | 94/94 | 36/36 | 0.31 |
| [Chroma](https://github.com/alecthomas/chroma) | [3.1.1](outputs/chroma/_log.txt) | 5.1k | 22/22 | 33/33 | 92/94 | 36/36 | 0.01 |
| [Pygments](https://github.com/pygments/pygments) | [2.21.1](outputs/pygments/_log.txt) | 2.2k | 22/22 | 33/33 | 94/94 | 35/36 | 0.06 |
| [starry-night](https://github.com/wooorm/starry-night) | [3.12.0](outputs/starry-night/_log.txt) | 1.8k | 22/22 | 32/33 | 92/94 | 36/36 | 0.52 |
| [Prism](https://github.com/PrismJS/prism) | [1.30.0](outputs/prism/_log.txt) | 13k | 22/22 | 32/33 | 92/94 | 35/36 | 0.04 |
| [highlight.js](https://github.com/highlightjs/highlight.js) | [11.13.0](outputs/highlight.js/_log.txt) | 25k | 22/22 | 32/33 | 93/94 | 35/36 | 0.14 |

– means the tool doesn't offer this. It is not a failure.

- **Comments:** Every character of the comment is marked as a comment, and nothing less.
- **Text in quotes:** Strings, raw strings, text blocks and regular expressions marked as text to the very end.
- **Keywords and numbers:** Words such as return and numbers such as 0xFF marked as what they are.
- **Names left alone:** Names such as class_name, and names inside a string's placeholders, aren't marked as keywords or text.

## Compare the outputs

The same file, `javascript`, from every tool. [What went in](inputs/javascript.txt).

- [Shiki](outputs/shiki/javascript.html)
- [Chroma](outputs/chroma/javascript.html)
- [Pygments](outputs/pygments/javascript.html)
- [starry-night](outputs/starry-night/javascript.html)
- [Prism](outputs/prism/javascript.html)
- [highlight.js](outputs/highlight.js/javascript.html)

## What broke

**Prism**: The quoted address inside a CSS selector isn't marked as text. ([whole file](outputs/prism/css.html))

```text
<span class="token selector">.important > a[href^="https://"]</span> <span class="token punctuation">{</span>
```


## How some tools were run

- **Shiki:** Shiki writes colours, not labels. Its own explanation of each piece is used, which is what its colours are chosen from.
- **starry-night:** An open version of the highlighter GitHub uses. It gives numbers and other constants the same label, so its constants count as numbers here.

## What went in

Ten short programs, in Python, JavaScript, TypeScript, Rust, Go, Java, SQL, Bash, CSS and HTML. They are full of awkward spots: quotes inside comments, comment signs inside links, code inside strings, and names that contain a keyword.

## Limits

- Ten languages out of the hundreds these tools know, and one short program in each.
- It checks the labels a tool gives, not how a theme looks. A tool can label a name in more detail than we ask, and that isn't scored.
- Only clear cases are marked. Built-in types and functions are left out, because tools fairly disagree on them.
- Seconds include starting the program, for one short file.

## Changes made after seeing results

- 28 December 2026: the first check read Chroma's wrapper label as a comment, and marked a few things tools fairly disagree on, such as the letters in front of a raw string. Those were taken out or fixed, and everyone was scored again.

## Not tested

- **[sugar-high](https://github.com/huozhi/sugar-high):** Made for JavaScript, with a few other languages. The test uses ten.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py highlight-code
```

Add a tool's name to run only that one, such as `python3 run.py highlight-code shiki`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
