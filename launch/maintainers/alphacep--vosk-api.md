To: https://github.com/alphacep/vosk-api

Subject: Vosk in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. Vosk is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Speech to text on a laptop** (version 0.3.45): words right in clear audio 85.4%, words right with background noise 71.2%.

How we ran it: `vosk-transcriber -i "$IN" -o "$OUT"`

Note: Model: small-en-us, its command's default.

To repeat it: `python3 run.py speech-to-text vosk`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/speech-to-text

If this isn't how Vosk should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making Vosk.
