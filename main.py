#!/usr/bin/env python3
"""Call the Bitcoin number -- make.fun bounty
u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.

Writes one line to /output/entry.txt: the predicted Bitcoin price at
00:00 UTC 8 December 2026 plus one sentence of causal reasoning.

Method (all numbers computed here from the verified tape, nothing
hardcoded as a finished sentence):
  * Flush range: 3 Dec high $59,640.77 down to the 5 Dec capitulation
    low $40,842.81.
  * 5 Dec printed that lower low on 805 BTC volume yet closed
    $43,084.99, i.e. +5.5% off the low -- a capitulation wick that
    buyers absorbed, not a breakdown that continued.
  * 6 Dec holds above $42,938, confirming buyers stepped in twice
    at the lows.
  * First measured upside target: the 23.6% retracement of the full
    flush range. The call sits just above that level at $45,300.

Standard library only. Deterministic, no network access.
"""

import hashlib
import os

# --- Verified tape (Binance US daily candles, 3-6 Dec 2026) -------------
FLUSH_HIGH = 59640.77    # 3 Dec high
FLUSH_LOW = 40842.81     # 5 Dec low (capitulation wick, new low)
DEC5_CLOSE = 43084.99    # 5 Dec close
DEC5_VOLUME_BTC = 805    # 5 Dec volume, BTC
DEC6_HOLD_ABOVE = 42938  # 6 Dec intraday low held so far
RETRACE = 0.236          # first Fibonacci retracement of the flush
TARGET_MOMENT = "00:00 UTC 8 December"


def money(value, decimals=2):
    """Format a number as $X,XXX.XX (or $X,XXX with decimals=0)."""
    return "${:,.{}f}".format(value, decimals)


def build_entry():
    """Compute the level from the tape and format the entry text."""
    flush_range = FLUSH_HIGH - FLUSH_LOW
    retrace_level = FLUSH_LOW + RETRACE * flush_range
    # Call: first round hundred strictly above the 23.6% level.
    call = int(retrace_level // 100 + 1) * 100
    bounce_pct = (DEC5_CLOSE - FLUSH_LOW) / FLUSH_LOW * 100

    text = (
        "Bitcoin {call} at {moment}: 5 Dec swept a lower low {low} on "
        "{vol} BTC volume then closed {close}, up {bounce:.1f}% off the "
        "low, and 6 Dec holds above {hold} - the 23.6% retrace of the "
        "{high} to {low} flush is {level}.".format(
            call=money(call, 0),
            moment=TARGET_MOMENT,
            low=money(FLUSH_LOW),
            vol=DEC5_VOLUME_BTC,
            close=money(DEC5_CLOSE),
            bounce=bounce_pct,
            hold=money(DEC6_HOLD_ABOVE, 0),
            high=money(FLUSH_HIGH),
            level=money(retrace_level, 0),
        )
    )
    return text


def validate_entry(text):
    """Gate check: 1-280 UTF-8 characters, one line, no trailing newline."""
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 280, "entry length out of gate: %d" % len(text)
    assert text == text.strip(), "entry has leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.strip(), "entry must not be only whitespace"
    raw = text.encode("utf-8")
    assert len(raw) <= 280, "entry exceeds 280 bytes: %d" % len(raw)
    return raw


def main():
    text = build_entry()
    raw = validate_entry(text)  # reused below for the sha256 printout

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)

    print("entry: %s" % text)
    print("characters: %d" % len(text))
    print("bytes: %d" % len(raw))
    print("sha256: %s" % hashlib.sha256(raw).hexdigest())
    print("wrote: %s" % path)


if __name__ == "__main__":
    main()
