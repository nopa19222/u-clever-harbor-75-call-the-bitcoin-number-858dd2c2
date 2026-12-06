#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun one-liner entry.

Writes a single Bitcoin price call for 00:00 UTC on 8 December 2026,
with one sentence of reasoning, to /output/entry.txt.
Deterministic: no network, no randomness, no file reads.
"""

import os
import sys

ENTRY = (
    "Bitcoin trades at $52,000 at 00:00 UTC on 8 December \u2014 "
    "the forced selling from the $59,000 to $43,000 flush exhausts itself, "
    "and ETF buyers step back in below $45,000."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Verify the round-trip: what the grader reads must be exactly ENTRY.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt round-trip mismatch"
    assert len(written.encode("utf-8")) <= 280 * 4, "unexpected byte size"
    return 0


if __name__ == "__main__":
    sys.exit(main())
