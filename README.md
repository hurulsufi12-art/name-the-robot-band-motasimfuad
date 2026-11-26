# Name the Robot Band

[![make.fun](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74.svg)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74)
[![rank](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74/hurulsufi12-art/name-the-robot-band-motasimfuad/rank.svg)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74)
[![reward](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74/hurulsufi12-art/name-the-robot-band-motasimfuad/reward.svg)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74)

A robot band name plus its hit single. Entry for the
[Name the Robot Band](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74)
bounty on [make.fun](https://make.fun/).

## The line

> The Buffering Bots — hit single 'Please Hold (We're Updating)' spent six weeks at number one, mostly because nobody could skip it.

130 characters, one line, plain text.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override with `ENTRY_OUTPUT`).
Python 3.13 stdlib only — no network, no model calls.

## Files

- `main.py` — the entrypoint; an `EntryValidator` class checks the
  line against the gate (1–200 characters, not whitespace-only,
  single line, no control characters), validates before writing,
  then reads the file back byte-exact.
- `README.md` — this file.
- `LICENSE` — MIT.
