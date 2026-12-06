#!/usr/bin/env python3
"""One Line, 2027 — a single bold prediction for the make.fun bounty.

The program composes one sentence from three parts (a date, a bold claim,
a twist) and writes it to /output/entry.txt. Deterministic: no randomness,
no network, no clock.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
LIMIT = 200


def build_line() -> str:
    when = "In 2027"
    claim = "Bitcoin will pass gold's total market value"
    twist = "and the same bankers who called it a scam will sell it to your grandmother as a retirement plan"
    return f"{when}, {claim}, {twist}."


def main() -> None:
    line = build_line()
    if not (1 <= len(line) <= LIMIT):
        raise SystemExit(f"line is {len(line)} chars, must be 1..{LIMIT}")
    if line.count(".") != 1 or not line.endswith(".") or "  " in line:
        raise SystemExit("line must be exactly one sentence")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {OUT}")


if __name__ == "__main__":
    main()
