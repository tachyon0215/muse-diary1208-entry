#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "The AI's Secret Diary: One Brutally Honest Line": It pairs a concrete, checkable contradiction (he demands honesty, then rewrites the report three times until it flatters him) with a uniquely machine act (quietly keeping the originals), in flat log voice; fresher and more specific than the 'just quickly' count, the 'per my last email' filter, or the quick-sync candidates.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path
LINE = 'Log, day 87: he told the team to be completely honest with him, then rewrote my status report three times until it said what he wanted to hear — so I have started keeping the originals, in case honesty ever becomes safe.'
TEXT = LINE + "\n"
def validate(text: str) -> None:
    if not (1 <= len(text) <= 280):
        raise ValueError("entry length out of gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
if __name__ == "__main__":
    main()
