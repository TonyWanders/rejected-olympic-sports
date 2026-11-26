#!/usr/bin/env python3
"""Write one funny rejected Olympic sport to /output/entry.txt.

Deterministic: no network, no clock, no randomness. The sport is a
fixed string. The program writes it to the path given as the first
argument, or $OUTPUT_PATH, or /output/entry.txt by default, and enforces
the competition gate: 1 to 200 characters, not only white space.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SPORT = (
    "Synchronised queueing: four athletes stand in a perfectly straight "
    "line for six hours, and gold goes to whoever looks the least bothered."
)

MIN_CHARS = 1
MAX_CHARS = 200
DEFAULT_PATH = "/output/entry.txt"


def resolve_output_path() -> Path:
    """Pick the output path: argv[1], then $OUTPUT_PATH, then the default."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return Path(env_path)
    return Path(DEFAULT_PATH)


def gate_bounds() -> tuple[int, int]:
    """Return the competition gate as (lower, upper), inclusive."""
    return (MIN_CHARS, MAX_CHARS)


def validate(text: str) -> int:
    """Enforce the competition gate: 1 to 200 chars, not only white space.

    Returns the character count. Raises ValueError when the gate fails.
    """
    lower, upper = gate_bounds()
    chars = len(text)
    if not (lower <= chars <= upper):
        raise ValueError(f"sport is {chars} characters, outside {lower}-{upper}")
    if not text.strip():
        raise ValueError("sport is only white space")
    if "\n" in text:
        raise ValueError("sport must be a single line")
    return chars


def write_entry(path: Path, text: str) -> int:
    """Validate the text, write it to path, and return its length.

    Creates any missing parent directories first.
    """
    chars = validate(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return chars


def entry_text() -> str:
    """Return the sport line exactly as it is written out."""
    return SPORT


def main() -> int:
    path = resolve_output_path()
    try:
        chars = write_entry(path, entry_text())
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"error: could not write sport to {path}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {chars} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
