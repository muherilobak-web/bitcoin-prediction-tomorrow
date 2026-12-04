# Bitcoin Prediction Price Tomorrow — make.fun entry
#
# Forecast: BTC closes Sunday 6 Dec 2026 at $52,850.
#
# Reasoning (from the strategy brief, verified 4 Dec 2026 ~04:50 UTC):
# the NSA quantum-encryption warning triggered over $2.64B of
# liquidations, flushing BTC from a $59,696 close (1 Dec) to a $50,730
# low. Exchange inflows of 67,848 BTC (~$3.58B) show holders still
# moving coins to sell, so the bounce stalls at the shallow 23.6%
# Fibonacci retracement of the $8,966 flush: $50,730 + 0.236 x $8,966
# = $52,846, rounded to $52,850 — well below the broken support at
# $57,300, now resistance. Invalidated by a daily close above $57,300
# or below $49,500; both sides are stated in the entry text below
# (revised 4 Dec 2026 per supervisor: downside clause added).
#
# This program is fully deterministic: no network, no file reads, no
# environment variables, no randomness. It writes one fixed text to
# /output/entry.txt every run.

import os

ENTRY_TEXT = (
    "Bitcoin closes Sunday 6 Dec at $52,850. The NSA quantum warning "
    "triggered $2.64B liquidations, flushing BTC $59,696 to $50,730; "
    "$3.58B of exchange inflows cap the bounce at the shallow 23.6% "
    "retracement. Wrong if a daily close tops $57,300 or falls below $49,500."
)


def main():
    text = ENTRY_TEXT.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError(
            "entry text must be 1-280 characters, got %d" % len(text)
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
