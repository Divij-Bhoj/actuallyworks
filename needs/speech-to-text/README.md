[All tests](../../README.md) / [Audio and video](../../README.md#audio-and-video)

# Speech to text on a laptop

Turn a recording into text on an ordinary computer with no graphics card and no internet.

- **For accuracy: [Whisper](https://github.com/openai/whisper).** Nothing below 97% (its weakest: words right with background noise). The next best, sherpa-onnx, got 95.5% on words right with background noise, against 97%.
- **For speed with at least 90% of words right: no clear winner** between whisper.cpp, faster-whisper, sherpa-onnx, Moonshine Voice. 4 tools were too close to separate.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/speech-to-text/) on the website.

## Scores

| Tool | Version (log) | Stars | Words right in clear audio | Words right with background noise | Seconds |
|---|---|--:|--:|--:|--:|
| [Whisper](https://github.com/openai/whisper) | [20250625](outputs/whisper/_log.txt) | 117k | 98% | 97% | 40.5 |
| [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | [2.0.4](outputs/sherpa-onnx/_log.txt) | 17k | 99% | 95.5% | 1.6 |
| [Moonshine Voice](https://github.com/moonshine-ai/moonshine) | [0.1.6](outputs/moonshine/_log.txt) | 12k | 94.4% | 92.9% | 3.7 |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | [1.2.1](outputs/faster-whisper/_log.txt) | 28k | 95.5% | 90.4% | 6.3 |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | [1.9.6](outputs/whisper.cpp/_log.txt) | 57k | 94.9% | 88.9% | 3.0 |
| [Vosk](https://github.com/alphacep/vosk-api) | [0.3.45](outputs/vosk/_log.txt) | 15k | 85.4% | 71.2% | 1.8 |
| [PocketSphinx](https://github.com/cmusphinx/pocketsphinx) | [5.1.1](outputs/pocketsphinx/_log.txt) | 4.4k | 62.1% | 18.2% | 2.0 |

– means the tool doesn't offer this. It is not a failure.

- **Words right in clear audio:** 100% minus wrong, missing and extra words.
- **Words right with background noise:** The same clips with a loud fan-like noise.

## Compare the outputs

The same file, `clip07-noisy`, from every tool. The clip isn't stored here, but the test rebuilds it.

- [Whisper](outputs/whisper/clip07-noisy.txt)
- [sherpa-onnx](outputs/sherpa-onnx/clip07-noisy.txt)
- [Moonshine Voice](outputs/moonshine/clip07-noisy.txt)
- [faster-whisper](outputs/faster-whisper/clip07-noisy.txt)
- [whisper.cpp](outputs/whisper.cpp/clip07-noisy.txt)
- [Vosk](outputs/vosk/clip07-noisy.txt)
- [PocketSphinx](outputs/pocketsphinx/clip07-noisy.txt)

## What broke

**PocketSphinx**: Loses the meaning once there is noise: "understand speech" became "understand beach". ([whole file](outputs/pocketsphinx/clip07-noisy.txt))

```text
...e president's speech and again how people who are unable to understand beach because of brain damage or nevertheless able to assess sincere the back
```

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
- **sherpa-onnx:** It has many models and no default. Used here: NVIDIA's Parakeet TDT 0.6b v2 (int8), the first English-only model for whole recordings in its README. That choice was made before any tool ran.
- **Moonshine Voice:** Model: its default for English.
- **faster-whisper:** Model: small with int8, the setting its own processor benchmark uses. Run with PyAV 18, as its README advises (faster-whisper issue 1794).
- **whisper.cpp:** Model: base.en, the one in its quick start.
- **Vosk:** Model: small-en-us, its command's default.
- **PocketSphinx:** Model: the one it ships with. Run as in its own example, examples/simple.py.

## What went in

Ten English clips of 6 to 14 seconds from FLEURS, a public set of read sentences by many speakers (Google, CC BY 4.0), each once as recorded and once with loud background noise added.

## Limits

- Read sentences in English. Conversation, accents outside the set, other languages and long recordings aren't covered.
- Each tool ran the model its own quick start uses, or the nearest one that suits a laptop. A bigger model is usually more accurate and slower, so this compares what you get by following the instructions, not the engines.
- Models may have been trained on public speech like this. Nobody outside can check.
- Seconds are per clip and include loading the model each time. A long recording would only pay that once.

## Changes made after seeing results

- 28 December 2026: Moonshine Voice was first the pick for speed. Speed now settles a draw only at ten times as fast, because the same tool can take 2.6 times longer on another of GitHub's machines.
- 28 December 2026: The first scores counted "dragonflies", "can not" and "cesium" as mistakes, because the reference text has "dragon flies", "cannot" and "caesium". Those are spelling, not hearing, so they are free now. Everyone was run again.

## Not tested

- **[Transformers.js](https://github.com/huggingface/transformers.js):** A general library for running models in JavaScript, not a speech tool.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py speech-to-text
```

Add a tool's name to run only that one, such as `python3 run.py speech-to-text whisper`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
