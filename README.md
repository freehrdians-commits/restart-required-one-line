# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/freehrdians-commits/restart-required-one-line/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/freehrdians-commits/restart-required-one-line/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

One line, at most 199 characters: the brutally honest
"Restart Required to Install Updates" popup that pops up mid-work.

> Restart required to install updates. [Restart now] [In 10 minutes] [Pretend you didn't see this — I'll be back mid-screen-share, and your 40 unsaved tabs are coming with me.]

The joke is the fake choice. Real popups offer "Restart now" and
"Remind me later" as if both were real options; the honest version
names the third button everyone actually presses — pretend it isn't
happening — and admits what it costs: it comes back at the worst
moment (mid-screen-share), and the 40 unsaved tabs don't survive it.

## Run

```sh
python3 main.py
```

Writes the line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default
`/output`) and prints it. Python standard library only.
