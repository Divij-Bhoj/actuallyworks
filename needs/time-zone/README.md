[All tests](../../README.md) / [Maps and places](../../README.md#maps-and-places)

# Find the time zone of a place

Turn a latitude and longitude into the time zone people there keep, with no network.

- **For anywhere on land: no clear winner** between timezonefinder, geo-tz, tzfpy. 3 tools were too close to separate. Timeshape did as well but took at least ten times as long.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/time-zone/) on the website.

## Scores

| Tool | Version (log) | Stars | Large cities | Border towns | Islands and coasts | Local exceptions | Seconds |
|---|---|--:|--:|--:|--:|--:|--:|
| [geo-tz](https://github.com/evansiroky/node-geo-tz) | [8.1.11](outputs/geo-tz/_log.txt) | 461 | 20/20 | 22/22 | 18/18 | 12/12 | 0.07 |
| [tzfpy](https://github.com/ringsaturn/tzfpy) | [2.2.0](outputs/tzfpy/_log.txt) | 143 | 20/20 | 22/22 | 18/18 | 12/12 | 0.08 |
| [timezonefinder](https://github.com/jannikmi/timezonefinder) | [9.2.0](outputs/timezonefinder/_log.txt) | 541 | 20/20 | 22/22 | 18/18 | 12/12 | 0.25 |
| [Timeshape](https://github.com/RomanIakovlev/timeshape) | [2026f.30](outputs/timeshape/_log.txt) | 206 | 20/20 | 22/22 | 18/18 | 12/12 | 2.1 |
| [tz-lookup](https://github.com/photostructure/tz-lookup) | [11.8.0](outputs/tz-lookup/_log.txt) | 178 | 20/20 | 20/22 | 16/18 | 10/12 | 0.03 |

– means the tool doesn't offer this. It is not a failure.

- **Large cities:** Right time for 20 cities.
- **Border towns:** Right time on both sides of 11 time borders, some only a river apart.
- **Islands and coasts:** Right time on 18 islands and shores.
- **Local exceptions:** Right time in 12 places that differ from the land around them, such as the Hopi and Navajo lands in Arizona.

## Compare the outputs

The same file, `exceptions`, from every tool. [What went in](inputs/exceptions.json).

- [geo-tz](outputs/geo-tz/exceptions.json)
- [tzfpy](outputs/tzfpy/exceptions.json)
- [timezonefinder](outputs/timezonefinder/exceptions.json)
- [Timeshape](outputs/timeshape/exceptions.json)
- [tz-lookup](outputs/tz-lookup/exceptions.json)

## What broke

**tz-lookup**: The second line is Tornio, a town in Finland. It gets the time of Sweden, across the river, which is an hour off. ([whole file](outputs/tz-lookup/borders.json))

```text
 "Europe/Stockholm",
 "Europe/Stockholm",
```


## How some tools were run

- **tzfpy:** The Python form of tzf, which also comes for Go and Rust.
- **tz-lookup:** Its README says it trades accuracy near borders for a very small size.

## What went in

72 real places as coordinates: 20 large cities, 11 pairs of towns on either side of a time border, 18 islands and coasts, and 12 places that keep a different time from the land around them.

## Limits

- Places where the time itself is disputed are left out.
- An answer counts when its clocks agree with the right ones all through 2027, whatever name it uses. History before that isn't tested, and some tools give up older differences to stay small.
- Seconds include starting the program and loading its map.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py time-zone
```

Add a tool's name to run only that one, such as `python3 run.py time-zone geo-tz`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
