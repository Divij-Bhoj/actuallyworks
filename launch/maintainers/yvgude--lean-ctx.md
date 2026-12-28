To: https://github.com/yvgude/lean-ctx

Subject: LeanCTX in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. LeanCTX is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Shorter command output for coding agents** (version 3.12.30): planted facts kept 40/40, tokens saved 7.9%. It is the pick for keeping the most facts.

How we ran it: `(lean-ctx -c "$CMD" 2>&1 || true) | cat > "$OUT"`

Note: It refuses commands that aren't on its list. docker had to be allowed first, with the command its own message gives.

To repeat it: `python3 run.py command-output lean-ctx`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/command-output

If this isn't how LeanCTX should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

If you'd like a badge, this one links to the test page and changes if the pick does:

`[![actuallyworks](https://raw.githubusercontent.com/Divij-Bhoj/actuallyworks/main/images/badges/command-output--facts.svg)](https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/command-output)`

Thank you for making LeanCTX.
