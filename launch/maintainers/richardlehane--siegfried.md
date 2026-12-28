To: https://github.com/richardlehane/siegfried

Subject: Siegfried in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. Siegfried is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Tell what kind of file this is** (version 1.11.9): pictures, sound, video 14/17, documents and archives 12/15, text and code 4/14, misleading files 10/12.

How we ran it: `sf -json "$IN" | jq '[.files[] | {key:(.filename | split("/") | last), value:([.matches[].mime] | map(select(. != "")) | first)}] | from_entries' > "$OUT"`

Note: Made for archives and libraries. It uses the UK National Archives' list of formats.

To repeat it: `python3 run.py file-type siegfried`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/file-type

If this isn't how Siegfried should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making Siegfried.
