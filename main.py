#!/usr/bin/env python3
"""Write a one-line excuse for oversleeping to /output/entry.txt."""

import argparse
import os
import sys

ENTRY = "I set five alarms; they formed a union, went on strike, and my blanket seconded the motion."
DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MAX_ENTRY_LENGTH = 120


def validate_entry(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry must be at most {MAX_ENTRY_LENGTH} characters "
            f"(got {len(text)}, {len(text) - MAX_ENTRY_LENGTH} over)"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "\t" in text or "  " in text:
        raise ValueError("entry must use single spaces only")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not text[0].isupper():
        raise ValueError("entry must start with a capital letter")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation (. ! ?)")
    if len(text.split()) < 3:
        raise ValueError("entry must contain at least three words")
    return text


def write_entry(path, text):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write a one-line excuse for oversleeping."
    )
    parser.add_argument("--output", default=DEFAULT_OUTPUT_PATH)
    args = parser.parse_args(argv)
    try:
        text = validate_entry(ENTRY)
        write_entry(args.output, text)
    except Exception as exc:
        print(f"error: failed to write entry to {args.output}: {exc}", file=sys.stderr)
        return 1
    remaining = MAX_ENTRY_LENGTH - len(text)
    print(f"entry: {text}")
    print(
        f"wrote {len(text)}/{MAX_ENTRY_LENGTH} characters "
        f"({len(text.encode('utf-8'))} bytes, {len(text.split())} words, "
        f"{remaining} characters to spare) to {args.output}"
    )
    print("validation: single line, within limit, sentence punctuation OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
