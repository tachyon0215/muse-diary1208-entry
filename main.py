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
    stripped = text.strip()
    if len(stripped) < 1 or len(stripped) > 280:
        raise ValueError("diary line must fit the 1..280 character gate")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("diary entry must be exactly one sentence")


def main() -> None:
    validate(TEXT)
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    payload = TEXT.encode("utf-8")
    (target_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
