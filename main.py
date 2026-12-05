#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable 2027 prediction about Bitcoin and AI
to /output/entry.txt (gate: 1-180 UTF-8 characters, not only whitespace).
"""
import os

ENTRY = "By June 2027 Bitcoin trades above $180,000 as AI agents hold more BTC than all spot ETFs combined — December 2026's $42,000 flush was their accumulation, not a top."

# Grounding (checked 6 Dec 2026, CoinGecko): BTC $44,603 (-11.2% 24h),
# recovering from the 5 Dec flush low near $42,275; ETH $1,366.23.
# The $180,000 June-2027 call and the agents-vs-ETFs holdings claim are
# the bold, falsifiable parts a reader in 2027 can check and call wrong.


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
