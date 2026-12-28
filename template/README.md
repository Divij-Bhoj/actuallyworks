# Add a test

This folder is a small test that works. Copy it, change it to fit your job, and open a pull request. GitHub runs every tool for you, so you don't have to install any of them.

You need some Python for the checker, and to know what a right answer looks like. A small test takes an afternoon.

## 1. Pick a job

Take one from [the wanted list](../WANTED.md), or [suggest your own](https://github.com/Divij-Bhoj/actuallyworks/issues/new?template=build-a-test.yml). Say in the issue that you're building it, so nobody does it twice.

A job makes a good test when:

- a script can tell whether the answer is right
- it runs on an ordinary computer, with no account and no internet
- at least five open-source projects do it

## 2. Copy the folder

```bash
cp -r template needs/your-test
rm needs/your-test/README.md
```

The page for your test is written from its results, so you don't write one.

## 3. Make the files

`make_inputs.py` writes the files every tool gets, and `truth.json` with the right answers. Make them yourself, or use openly licensed material and name the source. Never use private or personal data.

- Include the awkward cases people really meet. A test every tool passes helps nobody.
- Keep each file under 200 KB. If that can't be done, set `inputs: generated`, and they're made again for each run.

## 4. Write the check

`check.py` compares each answer with the truth and counts what's right.

- Score facts: words, numbers, cells, pixels. Never taste.
- Accept every right answer. If two spellings are both correct, both count.
- `self_test` has to pass a perfect answer and fail a broken one. No tool runs until it does.

## 5. List the tools

Fill in `need.yml`. Every line has a comment.

- Use the command from each tool's own documentation, with its default settings.
- Include the most-starred tool for the job, even if you expect it to do badly.
- Choose the measures and jobs **before** you see any scores.

## 6. Try it

```bash
pip install -r runner/requirements.txt
python3 needs/your-test/make_inputs.py
python3 needs/your-test/check.py
python3 runner/validate.py your-test
```

The last one tells you in plain words what's missing. If you have Docker, `python3 run.py your-test` runs the tools too. You can skip that, because the pull request does it.

## 7. Open a pull request

Commit your folder with its `inputs`, and delete the job's line from `wanted.yml`. The scores appear on the pull request.

Then open a few of the answers yourself, the best and the worst. Most unfair tests are found this way. If you change the check after seeing scores, say so under `changes:` in `need.yml`.

Once it's merged, everything is run again and your test joins the front page, with your name on its own page.

Stuck? Open the pull request anyway and say where.
