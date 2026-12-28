[All tests](../../README.md) / [Security](../../README.md#security)

# Find leaked secrets in a repo

Find the keys, tokens and passwords committed to a git repo, including deleted ones, without crying wolf.

- **For scanning a repo and its history: [Gitleaks](https://github.com/gitleaks/gitleaks).** Nothing below 87.5% (its weakest: planted keys found). The next best, Betterleaks, got 83.3% on look-alikes left alone, against 95.8%.
- **For scanning current files only: [Gitleaks](https://github.com/gitleaks/gitleaks).** Nothing below 87.5% (its weakest: planted keys found). The next best, Betterleaks, got 83.3% on look-alikes left alone, against 95.8%.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/leaked-secrets/) on the website.

## Scores

| Tool | Version (log) | Stars | Planted keys found | Deleted keys found | Look-alikes left alone | Seconds |
|---|---|--:|--:|--:|--:|--:|
| [Gitleaks](https://github.com/gitleaks/gitleaks) | [8.30.1](outputs/gitleaks/_log.txt) | 32k | 21/24 | 6/6 | 23/24 | 0.54 |
| [Betterleaks](https://github.com/betterleaks/betterleaks) | [2.0.3](outputs/betterleaks/_log.txt) | 3.7k | 22/24 | 6/6 | 20/24 | 0.36 |
| [Kingfisher](https://github.com/mongodb/kingfisher) | [2.25.0](outputs/kingfisher/_log.txt) | 1.4k | 18/24 | 5/6 | 24/24 | 5.6 |
| [TruffleHog](https://github.com/trufflesecurity/trufflehog) | [3.101.0](outputs/trufflehog/_log.txt) | 30k | 16/24 | 5/6 | 23/24 | 8.7 |
| [ripsecrets](https://github.com/sirwart/ripsecrets) | [0.1.11](outputs/ripsecrets/_log.txt) | 914 | 17/24 | – | 22/24 | 0.06 |
| [secretlint](https://github.com/secretlint/secretlint) | [15.4.0](outputs/secretlint/_log.txt) | 1.5k | 15/24 | – | 24/24 | 0.11 |
| [detect-secrets](https://github.com/Yelp/detect-secrets) | [1.5.0](outputs/detect-secrets/_log.txt) | 4.7k | 20/24 | – | 18/24 | 0.42 |

– means the tool doesn't offer this. It is not a failure.

- **Planted keys found:** Fake keys in current files.
- **Deleted keys found:** Fake keys that were removed but remain in the git history.
- **Look-alikes left alone:** Harmless files that were not flagged.

## How some tools were run

- **TruffleHog:** Its strength is checking whether a key still works. That needs the network, so every finding here is "unverified".
- **ripsecrets:** Scans the current files by design, not the history.
- **secretlint:** Scans the current files by design, not the history.
- **detect-secrets:** Scans the current files by design, not the history.

## What went in

One small git repo with 24 fake keys in its files, 6 more that were deleted but are still in the history, and 24 harmless files that look a little like secrets (checksums, public keys, documentation examples).

## Limits

- The keys are fake and random. Several tools can check with the service whether a key works; with the network off, that is not tested.
- One small repo. Speed on a large history is not measured.
- A documentation example such as AKIAIOSFODNN7EXAMPLE counts as harmless, although some teams would rather hear about it.
- Key-shaped strings are masked in the published outputs.

## Not tested

- **[git-secrets](https://github.com/awslabs/git-secrets):** Has no release to pin, and out of the box it knows no patterns until you add them.
- **[Nosey Parker](https://github.com/praetorian-inc/noseyparker):** The project is archived.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py leaked-secrets
```

Add a tool's name to run only that one, such as `python3 run.py leaked-secrets gitleaks`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
