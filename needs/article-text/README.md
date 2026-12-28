# Article text from a web page

Get the article from a web page, all of it, without the menus, ads, comments and cookie notices.

- **For the whole article and nothing else: [defuddle](https://github.com/kepano/defuddle).** Nothing below 85.7% (its weakest: clutter left out). The next best, goose3, got 90.8% on article sentences kept.

Tested 28 December 2026. [Compare the outputs side by side](https://divij-bhoj.github.io/actuallyworks/article-text/), or read the [raw files](outputs) and the [full log](https://github.com/Divij-Bhoj/actuallyworks/actions/runs/52277209727).

## Scores

| Tool | Version | Stars | Article sentences kept | Clutter left out | Pages with no mistake | Seconds |
|---|---|--:|--:|--:|--:|--:|
| [defuddle](https://github.com/kepano/defuddle) | 0.19.13 | 11k | 87/87 | 84/98 | 4/8 | 0.20 |
| [goose3](https://github.com/goose3/goose3) | 3.1.22 | 916 | 79/87 | 85/98 | 4/8 | 0.13 |
| [newspaper3k](https://github.com/codelucas/newspaper) | 0.2.8 | 15k | 80/87 | 76/98 | 2/8 | 0.30 |
| [trafilatura](https://github.com/adbar/trafilatura) | 2.4.0 | 7.4k | 85/87 | 74/98 | 2/8 | 0.20 |
| [newspaper4k](https://github.com/AndyTheFactory/newspaper4k) | 0.9.6.1 | 1.2k | 66/87 | 80/98 | 4/8 | 0.43 |
| [readability-lxml](https://github.com/buriy/python-readability) | 0.9 | 2.9k | 87/87 | 73/98 | 2/8 | 0.11 |
| [Mozilla Readability](https://github.com/mozilla/readability) | 0.6.0 | 12k | 84/87 | 69/98 | 2/8 | 0.38 |
| [jusText](https://github.com/miso-belica/jusText) | 5.1.1 | 836 | 61/87 | 59/98 | 2/8 | 0.08 |

– means the tool doesn't offer this. It is not a failure.

- **Article sentences kept:** Whole sentences of the article that came through.
- **Clutter left out:** Menu, ad, comment and footer sentences that did not.
- **Pages with no mistake:** Every article sentence in, every clutter sentence out.

## What broke

**newspaper3k**: The newsletter box, cookie notice and footer come through with the article. ([whole file](outputs/newspaper3k/interview.txt))

```text
Get our best stories in your inbox every morning.

Closing a loop is the only way to learn how wrong you have been. The work began by accident, when a friend dropped a compass down a shaft and asked her to help find it...

Closing a loop is the only way to learn how wrong you have been. The work began by accident, when a friend dropped a compass down a shaft and asked her to help find it...

```

**defuddle**: The best tool here isn't perfect either. An advert in the middle of the Spanish page is kept. ([whole file](outputs/defuddle/spanish.txt))

```text
<article><p>La biblioteca municipal abrirá también los domingos a partir de marzo. El cambio responde a una petición firmada por más de dos mil vecinos. Durante el pri...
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
