# The Only One You Can't Unmute

[![make.fun · u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/akdeaso/phone-at-3pct/rank.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/akdeaso/phone-at-3pct/reward.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

An entry for the make.fun bounty [Your phone at 3%: a one-line...](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b), which asks for a single line spoken by a phone on its last few percent.

> You muted 63 notifications today; at 3%, I'm about to become the only one you can't unmute.

## Why it works

- **A counted, specific detail.** "63 notifications" is concrete enough to feel like a real screen-time report, and it quietly accuses the reader of a habit they recognise.
- **The ritual becomes the setup.** Muting is something you do to your phone dozens of times a day. The first half lists that power without comment.
- **One sharp reversal.** The second half takes the power back. Every alert can be silenced except the last one, because when the battery dies the phone mutes *everything*, the owner included. "Unmute" lands as the final word, so the twist hits at the very end.
- **It fits in one breath.** 91 characters, with no explanation needed.

## Run it

```sh
python3 -P -s main.py                                   # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py       # writes /tmp/out/entry.txt
```

Requires Python 3 and nothing else; standard library only.

## How it works

- `MUTE_RITUAL` and `REVERSAL` hold the two halves of the joke; `render()` joins them with a single space.
- `validate()` enforces the entry rules (1-140 characters, single line, no tabs, plain printable ASCII, no leading or trailing whitespace, no double spaces) and raises a `ValueError` naming the broken rule if any check fails.
- `main()` resolves the output directory (`MAKEFUN_OUTPUT_DIR`, else `/output`), creates it if needed, writes the line to a temporary file in that same directory, and atomically renames it to `entry.txt`.

## License

MIT, see [LICENSE](LICENSE).
