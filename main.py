#!/usr/bin/env python3
"""Write the entry explaining why every variable is now data2."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Standardized every variable to data2: naming entropy is down 100%, "
    "data is deprecated, data3 was scope creep, and shadowing is "
    "deterministic because Python executes top to bottom."
)
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    default = Path("/output")
    if default.is_dir():
        return default / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> int:
    validate(ENTRY)
    payload = ENTRY + "\n"
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(payload, encoding="utf-8", newline="\n")
    beside = Path(__file__).resolve().parent / "entry.txt"
    if beside != target.resolve():
        beside.write_text(payload, encoding="utf-8", newline="\n")
    if beside.read_text(encoding="utf-8") != payload:
        raise RuntimeError("read-back verification failed for entry.txt")
    sys.stdout.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
