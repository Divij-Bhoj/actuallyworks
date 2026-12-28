To: https://github.com/rapidfuzz/RapidFuzz

Subject: RapidFuzz in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. RapidFuzz is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Match misspelled names** (version 4.0.1): typing mistakes 32/32, words turned around 24/24, part of the name 34/36, capitals and accents 22/22.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/match-names/need.yml)

Note: Run with its default_process helper, which its README gives for ignoring capitals and punctuation.

To repeat it: `python3 run.py match-names rapidfuzz`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/match-names

If this isn't how RapidFuzz should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making RapidFuzz.
