#!/usr/bin/env python3
"""Write a short, funny overslept excuse entry to a text file."""

import argparse
import os
import sys
from pathlib import Path

ENTRY = "I set five alarms; they formed a union, went on strike, and my blanket seconded the motion."
MAX_LENGTH = 120
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(entry: str) -> str:
    """Validate the entry and return it unchanged if valid."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters; maximum is {MAX_LENGTH}"
        )
    return entry


def write_entry(entry: str, output: str) -> Path:
    """Write the entry to output, creating parent directories as needed."""
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry + "\n", encoding="utf-8")
    os.chmod(path, 0o644)
    return path


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write a short overslept excuse entry."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"output file path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)

    try:
        entry = validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    path = write_entry(entry, args.output)
    print(entry)
    print(f"Wrote {len(entry)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
