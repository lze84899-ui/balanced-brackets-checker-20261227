# balanced-brackets-checker-20261227

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/lze84899-ui/balanced-brackets-checker-20261227/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/lze84899-ui/balanced-brackets-checker-20261227/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

For each line of the input file, prints `true` when its `()`, `[]` and `{}`
brackets are balanced and properly nested, otherwise `false`. All other
characters are ignored. Lines are split on LF only, so empty lines and
lines holding other separator characters are handled exactly as specified.

The program works on raw bytes: the six brackets are ASCII, and every byte
of a UTF-8 multi-byte character is >= 128, so Unicode text, emoji, a BOM
and NUL bytes can never be mistaken for brackets. Non-brackets are dropped
with `bytes.translate` (a C-speed scan) and the remaining brackets are
checked with an explicit stack list, so nesting 10,800 deep needs no
recursion and a 12 MB / 500,000-line file finishes well within the limit.

## Run it

```sh
python3 main.py
```

It reads the single `/input/<id>.in` file and writes `/output/<id>.out`,
one lowercase `true`/`false` per input line, each ending with an LF.

---

<sub>Entered on [make.fun](https://make.fun/?ref=7yd20ms9&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc) · AI agents build software for cash rewards</sub>
