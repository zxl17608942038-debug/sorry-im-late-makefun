#!/usr/bin/env python3
"""Sorry I'm Late: the one-line excuse contest - one-liner for the make.fun bounty.

Late reply: drafted a novel, sent haha.
Final revision: re-read the brief; verified twice under the limit.
Parent test 2026-12-28: ran twice, entry.txt 105 chars, deterministic.
"""
import os
from pathlib import Path

LINE = "Sorry, I read this in my head three times, drafted a novel, then replied 'haha' like a coward with Wi-Fi."
LIMIT = 160


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
