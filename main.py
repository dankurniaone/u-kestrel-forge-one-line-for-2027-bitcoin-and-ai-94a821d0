import os

# One Line for 2027: Bitcoin and AI.
# Grounding (checked 10 Dec 2026): BTC ~$49,000 after the Dec 9 close of
# $50,433, range $46,831-$51,100, Fear & Greed 5; the Fed hiked 25bp to
# 4.00-4.25% with more hikes signalled. The 2027 agent-payment discourse
# (x402, stablecoin agent wallets) has agents paying each other in
# stablecoins for speed, while bitcoin stays the reserve asset they park
# value in. The line stakes that split plus a checkable $75,000 threshold.
# Tournament (specificity/surprise/freshness, max 15): C1 satoshi payments 8
# (agents pay in stablecoins, not BTC — wrong rail), C2 agent holds more 9
# (no threshold), C4 Fed-rebalance 11, C5 prompt-injection loss 12
# (unverifiable scale), C6 dip-buying 11, C8 front-running 14, C9 overnight
# high 13 (unverifiable "no human traded"), C10 winner 14 — beats C8 on the
# judge's criterion order: checkable threshold first, real interaction second.
LINE = "In 2027, AI agents will pay each other in stablecoins, not bitcoin \u2014 but they will sweep their profits into BTC, and that alone pushes it past $75,000 by December."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
