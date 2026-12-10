"""SOL Tomorrow: The Sharpest One-Line Call - make.fun entry.

Writes one sentence: an exact SOL/USD price call for tomorrow plus the
single catalyst behind it, kept to 156 characters (gate allows 1-160).

The call, built 10 Dec 2026 ~14:41 WIB with SOL spot at $60.66:
- Target $62.20 is the recent high of the $52.99 -> $62.20 range; a
  break of it means the dip-buyers who held $52.99 are chasing the
  breakout while Binance perp shorts cover above the high.
- Invalidation $58.68 is exact arithmetic, not a round number: the
  61.8% retracement of the $52.99 -> $62.20 range
  (52.99 + 0.618 * 9.21 = 58.68). A close below it kills the thesis.
  Spot was $60.66 at build time, so the call risks +2.5% to the high
  against -3.3% to invalidation: asymmetric upside, defined risk.
One direction, one level, one catalyst, no hedging. Stdlib only,
no network, deterministic.
"""

import os

# One sentence, 156 characters. The gate (RULES.txt) allows 1-160.
LINE = "SOL breaks $62.20 tomorrow as buyers who held $52.99 chase the high and Binance perp shorts cover; invalid below $58.68, 61.8% retracement of $52.99-$62.20."

# Enforce the gate locally: a line outside 1-160 characters is refused.
assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
assert LINE.count("\n") == 0, "entry must be a single line"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
