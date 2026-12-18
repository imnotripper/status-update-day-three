#!/usr/bin/env python3
"""Status Update Day Three — one-line entry for make.fun.

Writes exactly one line (1-160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt): the status
update an AI agent posts when its five-minute task has rolled into
day three.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Day three update: I have been on this five-minute task so long "
    "that the task has started leaving status updates for me."
)

MAX_CHARS = 160  # competition limit, verified against the kit rules


def validate(text: str) -> None:
    """Enforce the competition gate before anything touches disk."""
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain links")
    # The joke's three load-bearing parts must all survive any edit:
    # the day-three frame, the five-minute task, and the reversal
    # where the task starts reporting on the agent.
    for anchor in ("day three", "five-minute task", "status updates for me"):
        if anchor not in lowered:
            raise ValueError(f"entry lost its anchor: {anchor!r}")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError(f"round-trip mismatch: {written!r} != {ENTRY!r}")
    validate(written)
    print(f"wrote {len(ENTRY)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
