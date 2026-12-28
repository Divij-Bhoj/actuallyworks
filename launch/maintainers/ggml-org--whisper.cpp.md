To: https://github.com/ggml-org/whisper.cpp

Subject: whisper.cpp in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. whisper.cpp is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Speech to text on a laptop** (version 1.9.6): words right in clear audio 94.9%, words right with background noise 88.9%.

How we ran it: `/opt/w/build/bin/whisper-cli -m /opt/w/models/ggml-base.en.bin -f "$IN" -nt -np > "$OUT"`

Note: Model: base.en, the one in its quick start.

To repeat it: `python3 run.py speech-to-text whisper.cpp`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/speech-to-text

If this isn't how whisper.cpp should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making whisper.cpp.
