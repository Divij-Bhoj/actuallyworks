[All tests](../../README.md) / [Web pages](../../README.md#web-pages)

# Article text from a web page

Get the article from a web page, all of it, without the menus, ads, comments and cookie notices.

- **For the whole article and nothing else: [Defuddle](https://github.com/kepano/defuddle).** Nothing below 85.7% (its weakest: clutter left out). The next best, goose3, got 90.8% on article sentences kept, against 100%.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/article-text/) on the website.

## Scores

| Tool | Version (log) | Stars | Article sentences kept | Clutter left out | Pages with no mistake | Seconds |
|---|---|--:|--:|--:|--:|--:|
| [Defuddle](https://github.com/kepano/defuddle) | [0.19.13](outputs/defuddle/_log.txt) | 11k | 87/87 | 84/98 | 4/8 | 0.19 |
| [goose3](https://github.com/goose3/goose3) | [3.1.22](outputs/goose3/_log.txt) | 916 | 79/87 | 85/98 | 4/8 | 0.13 |
| [newspaper3k](https://github.com/codelucas/newspaper) | [0.2.8](outputs/newspaper3k/_log.txt) | 15k | 80/87 | 76/98 | 2/8 | 0.24 |
| [Trafilatura](https://github.com/adbar/trafilatura) | [2.4.0](outputs/trafilatura/_log.txt) | 7.4k | 85/87 | 74/98 | 2/8 | 0.18 |
| [newspaper4k](https://github.com/AndyTheFactory/newspaper4k) | [0.9.6.1](outputs/newspaper4k/_log.txt) | 1.2k | 66/87 | 80/98 | 4/8 | 0.37 |
| [readability-lxml](https://github.com/buriy/python-readability) | [0.9](outputs/readability-lxml/_log.txt) | 2.9k | 87/87 | 73/98 | 2/8 | 0.06 |
| [Mozilla Readability](https://github.com/mozilla/readability) | [0.6.0](outputs/readability/_log.txt) | 12k | 84/87 | 69/98 | 2/8 | 0.45 |
| [jusText](https://github.com/miso-belica/jusText) | [5.1.1](outputs/justext/_log.txt) | 836 | 61/87 | 59/98 | 2/8 | 0.07 |

– means the tool doesn't offer this. It is not a failure.

- **Article sentences kept:** Whole sentences of the article that came through.
- **Clutter left out:** Menu, ad, comment and footer sentences that did not.
- **Pages with no mistake:** Every article sentence in, every clutter sentence out.

## Compare the outputs

The same file, `news`, from every tool. [What went in](inputs/news.html).

- [Defuddle](outputs/defuddle/news.txt)
- [goose3](outputs/goose3/news.txt)
- [newspaper3k](outputs/newspaper3k/news.txt)
- [Trafilatura](outputs/trafilatura/news.txt)
- [newspaper4k](outputs/newspaper4k/news.txt)
- [readability-lxml](outputs/readability-lxml/news.txt)
- [Mozilla Readability](outputs/readability/news.txt)
- [jusText](outputs/justext/news.txt)

## What broke

**newspaper3k**: The cookie notice and footer come through with the article. ([whole file](outputs/newspaper3k/interview.txt))

```text
We use cookies to improve your experience on this site.

You can change your choices at any time in the privacy centre.

All rights reserved by the Example Media Group.
```

**Defuddle**: The best tool here isn't perfect either. An advert in the middle of the Spanish page is kept. ([whole file](outputs/defuddle/spanish.txt))

```text
...reció casi un tercio respecto a los meses anteriores.</p><p>Advertisement: save forty percent on garden furniture this weekend only.</p> <p>Sponsored: the mattress ...
```


## How some tools were run

- **newspaper3k:** The last release is from 2018. It needs one extra package (lxml_html_clean) to start on current Python.
- **jusText:** Needs to be told the language of the page, so it was.

## What went in

Eight hand-written pages built in eight different ways, from tidy HTML5 to nested unnamed boxes, line breaks instead of paragraphs, and tables for layout. One is in Spanish.

## Limits

- The pages are made up, so every sentence can be labelled. Real sites are bigger, stranger and often need JavaScript first.
- A tool that is careful on short pages may return nothing for them. That counts here, and may be what you want elsewhere.
- Seconds include starting the program.

## Changes made after seeing results

- 28 December 2026: in the first version of these pages every paragraph was one short sentence. Real articles aren't written like that, and tools that judge a paragraph by its length threw the articles away (jusText returned nothing at all). The pages were rewritten with longer articles and normal paragraphs after those results were seen, and everyone was run again. The scoring didn't change.

## Not tested

- **[Postlight Parser](https://github.com/postlight/parser):** No release since 2022.
- **[go-readability](https://github.com/go-shiori/go-readability):** The project is archived.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py article-text
```

Add a tool's name to run only that one, such as `python3 run.py article-text defuddle`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
