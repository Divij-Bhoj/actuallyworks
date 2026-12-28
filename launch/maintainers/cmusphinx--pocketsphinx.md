To: https://github.com/cmusphinx/pocketsphinx

Subject: PocketSphinx in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. PocketSphinx is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Speech to text on a laptop** (version 5.1.1): it didn't run: failed on every input.

How we ran it: `pocketsphinx single "$IN" > /tmp/j && python -c "import json; print(json.load(open('/tmp/j'))['t'])" > "$OUT"`

Note: Model: the one it ships with.

To repeat it: `python3 run.py speech-to-text pocketsphinx`

Outputs: https://divij-bhoj.github.io/actuallyworks/speech-to-text/

If this isn't how PocketSphinx should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making PocketSphinx.
