To: https://github.com/SYSTRAN/faster-whisper

Subject: faster-whisper in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. faster-whisper is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Speech to text on a laptop** (version 1.2.1): words right in clear audio 95.5%, words right with background noise 90.4%.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/speech-to-text/need.yml)

Note: Model: small with int8, the setting its own processor benchmark uses. Run with PyAV 18, as its README advises (faster-whisper issue 1794).

To repeat it: `python3 run.py speech-to-text faster-whisper`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/speech-to-text

If this isn't how faster-whisper should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making faster-whisper.
