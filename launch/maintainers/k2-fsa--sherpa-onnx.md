To: https://github.com/k2-fsa/sherpa-onnx

Subject: sherpa-onnx in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. sherpa-onnx is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Speech to text on a laptop** (version 2.0.4): words right in clear audio 99%, words right with background noise 95.5%.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/speech-to-text/need.yml)

Note: It has many models and no default. Used here: NVIDIA's Parakeet TDT 0.6b v2 (int8), the first English-only model for whole recordings in its README. That choice was made before any tool ran.

To repeat it: `python3 run.py speech-to-text sherpa-onnx`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/speech-to-text

If this isn't how sherpa-onnx should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making sherpa-onnx.
