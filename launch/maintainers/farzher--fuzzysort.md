To: https://github.com/farzher/fuzzysort

Subject: fuzzysort in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. fuzzysort is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Match misspelled names** (version 4.1.0): typing mistakes 0/32, words turned around 16/24, part of the name 17/36, capitals and accents 16/22.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/match-names/need.yml)

Note: It looks for the letters you typed in the order you typed them, so one wrong letter means no match.

To repeat it: `python3 run.py match-names fuzzysort`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/match-names

If this isn't how fuzzysort should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making fuzzysort.
