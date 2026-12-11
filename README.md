# It Works on My Machine: One Line Excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/ilhamramadan28/make-fun-it-works/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/ilhamramadan28/make-fun-it-works/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

One line, at most 200 characters: the excuse that comes right after
"it works on my machine" when it very clearly does not work anywhere else.

## The line

> because at 3 a.m. Sarah from support clicked the button twice and the one env var I never documented was still pointing at localhost.

133 characters. It names the exact hour (3 a.m.), the exact person
watching (Sarah from support), and the exact things that differed
(the double click, and the undocumented env var still pointing at
localhost) — humour, specificity and relatability in one read.

## How it works

`main.py` (pure Python standard library, no network) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), asserting the
sealed gate: UTF-8 text of 1 to 200 characters, not only whitespace.

---

https://make.fun/?ref=wa8qfxzr
