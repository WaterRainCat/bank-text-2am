#!/usr/bin/env python3
"""Write the winning 2 A.M. bank-text one-liner to the output file.

The competition gate requires /output/entry.txt to be UTF-8 text holding a
single line of 1-179 characters. When MAKEFUN_OUTPUT_DIR is set, the entry
is written to entry.txt inside that directory instead (used for local
testing); otherwise it goes to /output/entry.txt.

Standard library only. Deterministic: the same line is written every run.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "2:09 AM ALERT: $88.00 to eBay for 'haunted doll (slightly used)'. "
    "Balance $31.05. It's me, your account \u2014 if she moves, "
    "I'm closing myself."
)

MAX_CHARS = 179


def validate(text: str) -> None:
    """Raise ValueError unless text satisfies the entry gate.

    Beyond the gate itself (single line, 1-179 characters), this rejects
    blank text, leading/trailing whitespace, and any control characters,
    so the file on disk is exactly the line a judge should read.
    """
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for char in text:
        if ord(char) < 0x20 or ord(char) == 0x7F:
            raise ValueError(
                f"entry contains a control character: U+{ord(char):04X}"
            )


def output_path() -> Path:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")

    # Read back and confirm what landed on disk matches the entry exactly
    # (ignoring the single trailing newline we wrote).
    written = path.read_text(encoding="utf-8")
    if written.rstrip("\n") != ENTRY:
        raise ValueError("read-back check failed: file content differs")
    validate(written.rstrip("\n"))

    print(f"Wrote {len(ENTRY)} characters to {path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
