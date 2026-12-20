# The Funniest Text Your Dog Would Send You

[![make.fun bounty](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/nidieys9-cell/dog-text-01/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/leaderboard)
[![reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/nidieys9-cell/dog-text-01/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/leaderboard)

An entry for the make.fun competition
[The Funniest Text Your Dog Would Send You](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7).
The program writes exactly one line of text (at most 160 characters)
to `/output/entry.txt`.

## The text

> I only ate the corner of your left shoe, not the right, because I'm not a monster. The right one is for emergencies.

Character count: **116** (single line, pure ASCII, no trailing newline).

## Run it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`, creating the directory
if needed, then reads the file back to verify the exact bytes.

For local testing, redirect the output:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
# or
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
