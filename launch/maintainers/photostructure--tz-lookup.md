To: https://github.com/photostructure/tz-lookup

Subject: tz-lookup in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. tz-lookup is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Find the time zone of a place** (version 11.8.0): large cities 20/20, border towns 20/22, islands and coasts 16/18, local exceptions 10/12.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/time-zone/need.yml)

Note: Its README says it trades accuracy near borders for a very small size.

To repeat it: `python3 run.py time-zone tz-lookup`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/time-zone

If this isn't how tz-lookup should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making tz-lookup.
