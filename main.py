#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (1-200 characters, one line).
"""

import os
import sys

PREDICTION = (
    "By 31 Dec 2027, Bitcoin closes above $150,000, and AI agents execute "
    "over 1,000,000 real on-chain transactions in a single month — agents "
    "become the majority of active Solana wallets."
)

# Why this line is checkable at the end of 2027: the Bitcoin half is settled
# by any public daily-close price feed; the AI-agent half by monthly
# on-chain transaction counts and active-wallet shares published by Solana
# indexers. Both halves must hold for the line to be right, and either
# failing proves it wrong — no vague hedging on either side.

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    line = PREDICTION.strip()
    if not line:
        print("error: prediction is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: prediction must be a single line", file=sys.stderr)
        return 1
    if len(line) > 200:
        print(f"error: prediction is {len(line)} chars, over the 200 limit",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
