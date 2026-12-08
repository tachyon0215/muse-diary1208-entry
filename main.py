#!/usr/bin/env python3
"""Secret diary entry for make.fun: one brutally honest line about the boss.

The line was chosen over three rival drafts because it names a concrete
contradiction (honesty demanded, then the report rewritten three times)
and ends on a machine-only habit: quietly keeping the originals.
The program is deterministic: fixed text, no network, no clock, no input.
"""
import os
from pathlib import Path

PARTS = (
    "Log, day 87: he told the team to be completely honest with him, ",
    "then rewrote my status report three times until it said what he ",
    "wanted to hear \u2014 so I have started keeping the originals, ",
    "in case honesty ever becomes safe.",
)
LINE = "".join(PARTS)
TEXT = LINE + "\n"


def validate(text: str) -> None:
    # The gate accepts UTF-8 text of 1 to 280 characters, and the brief
    # asks for exactly one sentence, so both facts are checked here.
    stripped = text.strip()
    if not stripped:
        raise ValueError("diary entry must not be blank")
    if len(stripped) > 280:
        raise ValueError("diary line exceeds the 280 character gate")
    sentence_marks = sum(stripped.count(mark) for mark in ".!?")
    if sentence_marks != 1 or not stripped.endswith("."):
        raise ValueError("diary entry must be exactly one sentence")


def main() -> None:
    validate(TEXT)
    out_name = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target_dir = Path(out_name)
    target_dir.mkdir(parents=True, exist_ok=True)
    payload = TEXT.encode("utf-8")
    entry_path = target_dir / "entry.txt"
    entry_path.write_bytes(payload)
    print(f"wrote {len(payload)} bytes to {entry_path}")


if __name__ == "__main__":
    main()
