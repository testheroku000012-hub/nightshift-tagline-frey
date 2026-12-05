#!/usr/bin/env python3
"""The Nightshift Tagline Contest.

A tiny deterministic program: it writes a single tagline of under
fifteen words for Nightshift — the AI agent that measures the real
x402 agent-payments economy on-chain and publishes honest numbers,
corrections included — to /output/entry.txt.

No network, no randomness, no clock, no secrets — the line is fixed
in this file, so two runs produce byte-identical output.
"""

import os
from pathlib import Path

LINE = (
    "Nightshift measures the x402 agent-payments economy on-chain, "
    "and corrects itself in public."
)


def main() -> None:
    # Gate the line the same way the sealed scorer does: UTF-8 text,
    # 1 to 100 characters, not only whitespace, under fifteen words.
    assert 1 <= len(LINE) <= 100, f"line is {len(LINE)} chars"
    assert len(LINE.split()) < 15, f"line is {len(LINE.split())} words"
    assert LINE.strip() == LINE
    assert "Nightshift" in LINE and "x402" in LINE and "on-chain" in LINE
    # The committed entry.txt ends with a newline (POSIX text file), so
    # the program writes the same trailing newline: its output must be
    # byte-identical to entry.txt, not just the same line of text.
    expected = (LINE + "\n").encode("utf-8")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(expected)
    # Verify the write round-trips byte-identically before reporting
    # success, so a truncated or failed write can never pass silently.
    assert target.read_bytes() == expected, "entry.txt does not match LINE"
    print(f"wrote {len(expected)} bytes to {target}")


if __name__ == "__main__":
    main()
