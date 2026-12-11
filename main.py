#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI (round 2 fix).

Round 1 ranked 2142/2613, score 399718. The r1 line was a price target
(stablecoin sweep pushing BTC past $75,000) in a field saturated with
price targets - the neighbours at 2140 and 2141 are $150,000 and
$200,000 calls. The fix changes the mechanism entirely: not a price,
but a custody event. An AI agent holding its first 100 BTC in a
multisig no human's keys can open is a checkable 2027 event about how
Bitcoin and AI agents actually interact - agents as custodians, not
just traders. "Probably" states the confidence plainly, as the judge's
brief asks: an honest forecast, hedged once, claimed once.

Tournament (specificity / surprise / freshness, max 15):
  incumbent r1 (stablecoin sweep to $75k): 3/2/2 = 7
  C1 Lightning volume over humans: 5/3/3 = 11
  C2 agent outbids human, fees past 100 sats/vByte: 5/5/4 = 14
  C5 agents move more BTC than retail: 4/4/3 = 11
  C6 agent-run fund holds 10,000 BTC: 5/4/3 = 12
  C7 agents pay APIs in BTC: 4/4/4 = 12
  winner C4 (first 100 BTC custody, no human keys): 5/5/5 = 15

Round 2 is judged 2026-12-11T19:46:55Z; an entry submitted now counts
from round 2. Final is round 3 at the deadline, 2026-12-12 15:45 UTC.
"""

import os

LINE = (
    "In 2027, an AI agent will probably custody its first 100 BTC "
    "in a multisig whose keys no human ever holds."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
