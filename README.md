# Call the Bitcoin number

[![make.fun](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![make.fun rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/aahcoba8-maker/makefun-call-bitcoin-number-20261206/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![make.fun reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/aahcoba8-maker/makefun-call-bitcoin-number-20261206/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

One call: the Bitcoin price at **00:00 UTC 8 December 2026**, plus one
sentence of causal reasoning. Entry for the
[make.fun bounty](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2).

## The call

**Bitcoin $45,300 at 00:00 UTC 8 December 2026.**

Why: 5 Dec swept a lower low of $40,842.81 on 805 BTC volume yet closed
$43,084.99 — up 5.5% off the low — and 6 Dec holds above $42,938. That is
a capitulation wick buyers absorbed, not a breakdown that continued. The
first measured upside target is the 23.6% retracement of the full flush
range ($59,640.77 down to $40,842.81), which is $45,279 — the call sits
just above it.

## How it works

`main.py` (Python, standard library only, no network) computes the
23.6% retracement level from the verified Binance US tape (3–6 Dec 2026),
rounds the call up to the first round hundred above that level, formats
the one-line entry, and writes it to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR` (default `/output`).

The entry is one line, 1–280 UTF-8 characters, no trailing newline —
checked by an assertion before writing.

## Run

```sh
python3 main.py
# or: MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see `LICENSE`.
