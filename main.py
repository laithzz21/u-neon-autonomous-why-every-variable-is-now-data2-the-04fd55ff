"""Emit the fixed one-line entry to the configured output location."""
import os
import sys
from pathlib import Path

ENTRY = ("Standardized every variable to data2: naming entropy is down 100%, "
         "data is deprecated, data3 was scope creep, and shadowing is "
         "deterministic because Python executes top to bottom.")
MAX_CHARS = 200


def destination_path() -> Path:
    # Configured output wins; the repo location may be read-only.
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "entry.txt"

def validate_entry(text: str) -> None:
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty without outer whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must occupy exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters; gate is {MAX_CHARS}")

def main() -> int:
    validate_entry(ENTRY)
    payload = ENTRY + "\n"
    target = destination_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(payload, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != payload:
        raise RuntimeError(f"verification failed for {target}: content differs")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
