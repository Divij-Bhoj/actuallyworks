To: https://github.com/openai/whisper

Subject: Whisper in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. Whisper is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Speech to text on a laptop** (version 20250625): words right in clear audio 98%, words right with background noise 97%. It is the pick for accuracy.

How we ran it: `whisper "$IN" --output_format txt --output_dir "$FRESH" && cp "$FRESH/$CASE.txt" "$OUT" || cp "$FRESH"/*.txt "$OUT"`

Note: Model: turbo, its command's default.

To repeat it: `python3 run.py speech-to-text whisper`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/speech-to-text

If this isn't how Whisper should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

If you'd like a badge, this one links to the test page and changes if the pick does:

`[![actuallyworks](https://raw.githubusercontent.com/Divij-Bhoj/actuallyworks/main/images/badges/speech-to-text--accurate.svg)](https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/speech-to-text)`

Thank you for making Whisper.
