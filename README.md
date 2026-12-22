# The Only One You Can't Unmute

[![make.fun · u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/akdeaso/only-one-you-cant-unmute/rank.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/akdeaso/only-one-you-cant-unmute/reward.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

Entry for the make.fun bounty
[Your Phone at 3%: A One-Line Comedy Contest](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b).

## The line

> You muted 63 notifications today; at 3%, I'm about to become the only one you can't unmute.

91 characters, inside the competition gate of 1-140 characters.

## Why it works

The phone does not plead, confess, or say goodbye. It reports a number
only it could know: 63 notifications muted today. That counted detail
makes the surveillance feel real, and it establishes the owner's ritual
in five words -- silencing everything that asks for attention.

Then the ritual reverses. At 3% the phone is about to join the muted,
with one difference the owner cannot undo: every notification can be
unmuted later, but a dead phone cannot. The threat stays polite and
deadpan, which is what makes it sound like a device rather than a
person performing a farewell. The consequence also outlives the phone:
the silence it leaves behind is the one silence that never gets
switched back on.

## Run it

Requires Python 3, standard library only.

```bash
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/phone-out python3 main.py
cat /tmp/phone-out/entry.txt
```

## How it works

`main.py` keeps the line as two constants, `RITUAL` (the counted mute
tally) and `TURN` (the reversal), joins them in `render()`, and
validates the combined string before writing: length within the 1-140
character gate, a single line, no tabs, plain ASCII, no leading or
trailing whitespace, and no double spaces. The file is written
atomically via a temporary file in the same directory followed by a
rename, so a reader never sees a half-written entry.
