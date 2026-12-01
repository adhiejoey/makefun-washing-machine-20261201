"""Copy the judged washing-machine one-liner to the output directory.

Reads entry.txt from this repository's root, checks it against the
competition gate (UTF-8 text, 1 to 280 characters, not only whitespace),
and writes it byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt
(/output/entry.txt in the grader's container).

Standard library only: os, sys, pathlib.
"""

import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
ENTRY_NAME = "entry.txt"
MIN_ENTRY_LENGTH = 1
MAX_ENTRY_LENGTH = 280


def validate_entry(text: str) -> str | None:
    """Return a specific error message when text fails the gate, else None."""
    if len(text) < MIN_ENTRY_LENGTH:
        return "entry is empty, gate needs at least 1 character"
    if len(text) > MAX_ENTRY_LENGTH:
        return (
            f"entry is {len(text)} characters, "
            f"gate allows at most {MAX_ENTRY_LENGTH}"
        )
    if not text.strip():
        return "entry is only whitespace"
    return None


def main() -> int:
    source = REPO_ROOT / ENTRY_NAME
    try:
        text = source.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"error: {ENTRY_NAME} not found next to main.py", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print(f"error: {ENTRY_NAME} is not valid UTF-8", file=sys.stderr)
        return 1

    error = validate_entry(text)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / ENTRY_NAME
    destination.write_bytes(text.encode("utf-8"))
    print(f"wrote {len(text)} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
