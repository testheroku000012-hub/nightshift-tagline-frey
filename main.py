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
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {target}")


if __name__ == "__main__":
    main()
