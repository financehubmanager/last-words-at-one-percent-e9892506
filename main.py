#!/usr/bin/env python3
"""Last Words at One Percent (new edition) — make.fun entry.

Writes one fixed line — the last words of a phone at 1% battery —
to /output/entry.txt. Python stdlib only. No network, no clock, no
randomness, no environment input: the output is byte-identical on
every run.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = "1%. I am dying mid-call with your mother. She thinks you hung up on her. Merry Christmas."


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify the write landed intact: a truncated or corrupted entry
    # would silently fail the bounty gates, so fail loudly instead.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit(
            f"entry mismatch: wrote {len(written)} chars, "
            f"expected {len(ENTRY)}"
        )
    if not 1 <= len(written) <= 200 or not written.strip():
        raise SystemExit("entry fails gate: must be 1-200 non-blank chars")


if __name__ == "__main__":
    main()
