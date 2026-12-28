"""Takes ten clips from FLEURS (Google, CC BY 4.0) and makes a noisy copy of each. Nothing here is committed: the audio is fetched for each run.

The clips aren't hand-picked. They are the first ten sentences, in order of sentence number, that are 6 to 14 seconds long and contain
no digits, number words or hyphens, because "1990" against "nineteen ninety" would test spelling, not hearing."""
import csv, hashlib, io, json, pathlib, re, shutil, tarfile, urllib.request, wave
import numpy as np
out = pathlib.Path(__file__).parent / "inputs-generated"; shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
REV = "70bb2e84b976b7e960aa89f1c648e09c59f894dd"; URL = f"https://huggingface.co/datasets/google/fleurs/resolve/{REV}/data/en_us/"
get = lambda p: urllib.request.urlopen(urllib.request.Request(URL + p, headers={"User-Agent": "actuallyworks"}), timeout=300)
NUM = r"\b(zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\w+teen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion|first|second|third|\w+th|percent|mr|dr|st)\b"
rows = [r for r in csv.reader(io.TextIOWrapper(get("test.tsv"), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)]
want, seen = {}, set()
for r in sorted(rows, key=lambda r: (int(r[0]), r[1])):
    sec = int(r[5]) / 16000
    if r[0] in seen or not 6 <= sec <= 14 or re.search(r"\d|-|–", r[2]) or re.search(NUM, r[3]): continue
    seen.add(r[0]); want[r[1]] = r[3]
    if len(want) == 10: break
clips = {}
with tarfile.open(fileobj=get("audio/test.tar.gz"), mode="r|gz") as t:
    for m in t:
        n = pathlib.PurePosixPath(m.name).name
        if m.isfile() and n in want: clips[n] = t.extractfile(m).read()
        if len(clips) == len(want): break


def samples(b):   # the files hold 32-bit floats, which not every tool reads, so everyone gets plain 16-bit
    i = b.index(b"fmt ") + 8; kind = int.from_bytes(b[i:i + 2], "little"); bits = int.from_bytes(b[i + 14:i + 16], "little"); j = b.index(b"data"); n = int.from_bytes(b[j + 4:j + 8], "little"); d = b[j + 8:j + 8 + n]
    return np.frombuffer(d, "<f4" if kind in (3, 65534) and bits == 32 else "<i2").astype(float) / (1 if bits == 32 else 32768)


def write(name, x):
    with wave.open(str(out / name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(16000); w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


rng = np.random.default_rng(5); truth = {}
for k, (n, text) in enumerate(want.items(), 1):
    x = samples(clips[n]); x = x / max(abs(x).max(), 1e-6) * 0.7; write(f"clip{k:02d}-quiet.wav", x)
    f = np.fft.rfft(rng.normal(size=len(x))); f[1:] /= np.arange(1, len(f)) ** 0.5; pink = np.fft.irfft(f, len(x)); hum = 0.4 * np.sin(2 * np.pi * 120 * np.arange(len(x)) / 16000) * pink.std()
    noise = pink + hum; noise *= np.sqrt((x**2).mean() / (noise**2).mean() / 10 ** (8 / 10)); y = x + noise   # 8 dB: a fan or a car, close by
    write(f"clip{k:02d}-noisy.wav", y / max(abs(y).max(), 1e-6) * 0.7); truth[f"clip{k:02d}"] = text
(out / "truth.json").write_text(json.dumps({"text": truth, "source": {k: hashlib.sha256(v).hexdigest() for k, v in clips.items()}}, indent=1))
