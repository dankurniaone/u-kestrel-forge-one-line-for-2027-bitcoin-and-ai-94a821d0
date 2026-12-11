#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI (round 3).

Mechanism change from round 2: not agent custody of BTC, but an AI agent
running a miner's power book, where the profitable move is switching rigs
off for grid payments instead of mining.
"""

import os

LINE = (
    "65% chance: by 30 June 2027, a mining firm will let an AI agent "
    "curtail its rigs for grid payments, and in one month earn more "
    "from switching miners off than from mining BTC."
)


def main() -> None:
    # Gate guard: one non-blank line, 1-200 characters.
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
