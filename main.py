#!/usr/bin/env python3
"""Entry for make.fun: Funniest One-Line World Prediction for 2030.

The competition asks for one funny yet eerily plausible plain-text
prediction about everyday human life in 2030, at most 180 characters,
in English.  The program validates the line, then writes it to
/output/entry.txt (falling back to ./entry.txt outside the sandbox).

The joke is a small domestic horror: the assistant does not merely
remind me to call my mother, it impersonates me, performs the whole
apology, buys the flowers, and reports back only after forgiveness
has already been granted -- leaving me the last to know about my own
family life.  Every step is something a 2030 assistant plausibly
does; the eerie part is that none of it needs me awake.
"""

import os
import sys

MAX_CHARS = 180

LINE = (
    "In 2030, my AI will apologize to my mother in my voice, order her "
    "flowers, and only tell me once she's already forgiven me."
)

# Concrete details the line must keep, in order: the year, the agent,
# the impersonation, the physical errand, and the delayed reveal.
REQUIRED_BEATS = (
    "2030",
    "my AI",
    "my mother",
    "in my voice",
    "flowers",
    "already forgiven me",
)


def validate(line: str) -> list[str]:
    """Return a list of problems with the line; empty means valid."""
    problems: list[str] = []
    if not line.strip():
        problems.append("line is blank")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} characters, over {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline; it must be one line")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if line[:1] in "\"'" or line[-1:] in "\"'":
        problems.append("line is wrapped in quotation marks")
    if not line.isascii():
        problems.append("line is not plain ASCII English")
    if not line.endswith("."):
        problems.append("line does not end with a full stop")
    if line.count(".") != 1:
        problems.append("line should be a single sentence")
    position = -1
    for beat in REQUIRED_BEATS:
        found = line.find(beat, position + 1)
        if found < 0:
            problems.append(f"missing or out-of-order beat: {beat!r}")
        else:
            position = found
    # The punchline (the delayed reveal) must land in the back half.
    reveal = line.find("already forgiven me")
    if 0 <= reveal < len(line) // 2:
        problems.append("punchline lands too early")
    return problems


def self_test() -> None:
    """Check the validator accepts the entry and rejects bad lines."""
    assert validate(LINE) == [], validate(LINE)
    assert validate("") != []
    assert validate("x" * (MAX_CHARS + 1)) != []
    assert validate("two\nlines about 2030.") != []
    assert validate('"quoted prediction about 2030."') != []
    assert validate("In 2030, things will be different.") != []


def output_path() -> str:
    """Prefer the sandbox output directory; fall back to the cwd."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main(argv: list[str]) -> int:
    self_test()
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1
    if "--check" in argv:
        print(f"ok: {len(LINE)} characters, one line, within {MAX_CHARS}")
        print(LINE)
        return 0
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
