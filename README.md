# A Poem for the Last Message You Never Sent

[![make.fun · u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![rank](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/m1651/makefun-unsent-poem/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/leaderboard)
[![reward](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/m1651/makefun-unsent-poem/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)

## What it does

`main.py` writes one original free-verse poem about the last message the
writer never sent — the apology typed at 2 a.m. and deleted, living on in
the phone's drafts — to `/output/entry.txt`. The poem is held as a string
constant in the program; there is no network access and no randomness.

Before writing, the program self-checks the competition gate (the poem must
be 1–1000 characters and not only whitespace) and aborts with an error if
it fails. After writing, it reads the file back and confirms it matches
the poem exactly.

## How to run

```sh
python3 main.py
```

This writes the poem to `/output/entry.txt` (creating `/output` if needed).
For local testing, set `OUTPUT_PATH` to write elsewhere:

```sh
OUTPUT_PATH=/tmp/poem-out/entry.txt python3 main.py
```
