# Speech to text on a laptop

Turn a recording into text on an ordinary computer with no graphics card and no internet.

- **For accuracy: [Whisper](https://github.com/openai/whisper).** Nothing below 96% (its weakest: words right with background noise). The next best, sherpa-onnx, got 93.4% on words right with background noise, against 96%.
- **For speed with at least 90% of words right: [Moonshine Voice](https://github.com/moonshine-ai/moonshine).** 1.77 s per file, the fastest that met the bar.

Tested 28 December 2026. [Compare the outputs side by side](https://divij-bhoj.github.io/actuallyworks/speech-to-text/), or read the [raw files](outputs) and the [full log](https://github.com/Divij-Bhoj/actuallyworks/actions/runs/52279531344).

## Scores

| Tool | Version (log) | Stars | Words right in clear audio | Words right with background noise | Seconds |
|---|---|--:|--:|--:|--:|
| [Whisper](https://github.com/openai/whisper) | [20250625](outputs/whisper/_log.txt) | 117k | 97% | 96% | 44.5 |
| [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | [2.0.4](outputs/sherpa-onnx/_log.txt) | 17k | 97% | 93.4% | 3.6 |
| [Moonshine Voice](https://github.com/moonshine-ai/moonshine) | [0.1.6](outputs/moonshine/_log.txt) | 12k | 93.4% | 91.9% | 1.8 |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | [1.2.1](outputs/faster-whisper/_log.txt) | 28k | 94.4% | 89.4% | 8.5 |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | [1.9.6](outputs/whisper.cpp/_log.txt) | 57k | 93.9% | 87.9% | 2.8 |
| [Vosk](https://github.com/alphacep/vosk-api) | [0.3.45](outputs/vosk/_log.txt) | 15k | 84.3% | 70.7% | 2.0 |
| [PocketSphinx](https://github.com/cmusphinx/pocketsphinx) | [5.1.1](outputs/pocketsphinx/_log.txt) | 4.4k |  |  | failed on every input |

– means the tool doesn't offer this. It is not a failure.

- **Words right in clear audio:** 100% minus wrong, missing and extra words.
- **Words right with background noise:** The same clips with a loud fan-like noise.

## What broke

**Moonshine Voice**: Repeats the last word when there is noise. ([whole file](outputs/moonshine/clip07-noisy.txt))

```text
...ech because of brain damage are nevertheless able to assess sincerity accurately. Accurately
```

**Vosk**: Hears short words wrong, which can turn a sentence around: "are nevertheless" became "or nevertheless". ([whole file](outputs/vosk/clip07-noisy.txt))

```text
...who are unable to understand speech because of brain damage or nevertheless able to assess sincerity accurately
```


## How some tools were run

- **Whisper:** Model: turbo, its command's default.
- **sherpa-onnx:** It has many models and no default. Used here: NVIDIA's Parakeet TDT 0.6b v2 (int8), from the project's own model page.
- **Moonshine Voice:** Model: its default for English.
- **faster-whisper:** Model: small with int8, the setting its own processor benchmark uses. Run with PyAV 18, as its README advises (faster-whisper issue 1794).
- **whisper.cpp:** Model: base.en, the one in its quick start.
- **Vosk:** Model: small-en-us, its command's default.
- **PocketSphinx:** Model: the one it ships with.

## What went in

Ten English clips of 6 to 14 seconds from FLEURS, a public set of read sentences by many speakers (Google, CC BY 4.0), each once as recorded and once with loud background noise added.

## Limits

- Read sentences in English. Conversation, accents outside the set, other languages and long recordings aren't covered.
- Each tool ran the model its own quick start uses, or the nearest one that suits a laptop. A bigger model is usually more accurate and slower, so this compares what you get by following the instructions, not the engines.
- Models may have been trained on public speech like this. Nobody outside can check.
- Seconds are per clip and include loading the model each time. A long recording would only pay that once.

## Not tested

- **[Transformers.js](https://github.com/huggingface/transformers.js):** A general library for running models in JavaScript, not a speech tool.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py speech-to-text
```

Add a tool's name to run only that one, such as `python3 run.py speech-to-text whisper`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
