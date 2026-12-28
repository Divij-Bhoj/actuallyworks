To: https://github.com/RomanIakovlev/timeshape

Subject: Timeshape in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. Timeshape is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Find the time zone of a place** (version 2026f.30): large cities 20/20, border towns 22/22, islands and coasts 18/18, local exceptions 12/12.

How we ran it: `java -cp "/adapter/target/classes:/adapter/target/lib/*" Find "$IN" "$OUT"`

To repeat it: `python3 run.py time-zone timeshape`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/time-zone

If this isn't how Timeshape should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making Timeshape.
