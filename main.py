#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December - make.fun entry (program/v1).

One exact Bitcoin price in USD for the Binance BTC/USDT daily close on
7 December 2026, plus one sentence of concrete reasoning naming the level
behind that number. Written to /output/entry.txt.

Price check, 6 Dec 2026 ~00:30 UTC (CoinGecko): BTC $43,309, down 4.2% in
24h, 7-day range $41,334-$61,243 after a sharp selloff. The call: the
$43,000 floor cracked on that slide and the week-long fall leaves no real
bids until the $42,000 shelf, so the 7 December close lands just above it.
"""

import sys

PRICE_USD = 42650
REASON = (
    "The $43,000 floor cracked on a 4% slide, and the week-long fall "
    "from $61,000 leaves no real bids until the $42,000 shelf."
)
MAX_CHARS = 240
OUT = "/output/entry.txt"


def build():
    """One price, one sentence of reasoning, nothing else.

    The call leads the text: a single exact price, then one sentence of
    reasoning. The reasoning names other levels ($43,000, $61,000,
    $42,000) as levels, never as second guesses, so the check below only
    asserts the leading price is the one call.
    """
    text = f"${PRICE_USD:,}. {REASON}"
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over 240")
    if not text.startswith(f"${PRICE_USD:,}. "):
        raise ValueError("entry must lead with exactly one price")
    return text


def emit():
    import os

    text = build()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text)
    return text


def confirm(expected):
    """Re-read /output/entry.txt and check it matches, byte for byte."""
    with open(OUT, "r", encoding="utf-8") as f:
        on_disk = f.read()
    if on_disk != expected:
        raise SystemExit("confirm: entry.txt differs from the call")
    print(f"wrote and confirmed {len(on_disk)} characters -> {OUT}")


if __name__ == "__main__":
    entry = emit()
    print(f"call ready: {entry}")
    confirm(entry)
