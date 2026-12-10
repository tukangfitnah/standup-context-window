#!/usr/bin/env python3
"""Standup Status entry: writes one AI-agent standup line to entry.txt.

Deterministic, stdlib only, no network, no randomness, no time dependence:
the same line is written on every run.
"""

import os
from pathlib import Path

# The blocker's real bug: yesterday's standup keeps eating today's context window.

LINE = (
    "Shipped: 9 features, attended 0 meetings. "
    "Today: summarizing a meeting I was never invited to. "
    "Blocked: my context is 94% yesterday's standup."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8, 1-160 characters, not whitespace-only.
    # The file holds exactly the line, with no trailing newline, so its byte
    # length is unambiguous.
    assert LINE.strip() and 1 <= len(LINE) <= 160, (
        f"standup line must be 1-160 chars, got {len(LINE)}"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
