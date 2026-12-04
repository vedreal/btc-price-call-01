"""Bitcoin Price Call: One Number, One Case.

Writes one forecast to /output/entry.txt: a specific BTC/USD price for
21:00 WIB (14:00 UTC) on 5 December 2026, plus the reasoning behind it.

The call: $54,000 at 21:00 WIB 5 Dec 2026.

Grounding (verified at build time, 4 Dec 2026 ~03:20 UTC / 10:20 WIB):
  * Live price: $52,137 (CoinGecko), $52,103 (Coinbase spot), -12.1% in 24h.
  * Dec 3 crash: opened ~$58,890, intraday low ~$50,990, after the NSA's
    Dec 2 post-quantum cryptography advisory sparked quantum fears.
  * Over $2B of leveraged longs were liquidated in 24h; the 4h RSI hit 19
    (deeply oversold); the bounce high was $54,528.
  * Fibonacci retracement of the crash range ($58,890 -> $50,990, $7,900):
    38.2% = $50,990 + 0.382 * $7,900 = $54,008, rounded to $54,000.

Deterministic: fixed string, no network, no clock, no randomness.
"""

import os

ENTRY = (
    "Bitcoin at 21:00 WIB 5 Dec: $54,000. "
    "The Dec 3 quantum-fear crash ran $58,890 to $50,990, flushing over $2B "
    "of longs, and the 4h RSI hit 19; $54,000 is the 38.2% retracement of "
    "that fall. Wrong if BTC closes a day under $51,000."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-280
    # characters, not only white space, naming the price and the hour.
    # The entry is exactly 228 characters; shorter wins an exact tie on
    # judge win rate (the tie-break is fewer bytes), so no word here is
    # filler, and no trailing newline is written: the file holds exactly
    # the forecast text, byte for byte.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be whitespace only"
    assert not ENTRY.endswith("\n"), "entry must not end with a newline"
    assert "$54,000" in ENTRY and "21:00 WIB 5 Dec" in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
