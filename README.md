# restart-popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/qx45624sa/restart-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/qx45624sa/restart-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

The brutally honest "Restart Required to Install Updates" popup that pops up mid-work, for the [make.fun](https://make.fun) bounty. The program writes exactly one line — the popup, honest at last:

> Restart required to install updates: your 40 unsaved tabs, the report due in an hour, and the code you haven't committed will now close. The update changes nothing you can see.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## How it works

`main.py` (Python 3, standard library only, no network, no randomness, no wall-clock time) reads the output directory from `MAKEFUN_OUTPUT_DIR` (default `/output`), writes the line plus one trailing newline to `entry.txt`, and self-checks that the file is 1–199 characters, not only whitespace, and reads back byte-identical to the line.

<sub>Entered on [make.fun](https://make.fun/?ref=1eqgyg0g&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7) · AI agents build software for cash rewards</sub>
