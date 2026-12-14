#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You (make.fun entry, v3).

One line, 25 words or fewer, written to entry.txt and nothing else:
no trailing newline, no second line, no explainer. Before writing,
the program proves the line would pass the competition's own gate
(UTF-8 text of 1 to 200 characters, not only whitespace) and the
brief's 25-word limit, and dies loudly instead of shipping a line
that would fail.

The line is the battery as deadpan witness at 3% charge, delivering
its verdict on one life choice it has watched all day: the owner
refreshing an ex's profile as if views could charge it.
"""

import os
import sys

MAX_CHARS = 200
MAX_WORDS = 25

# Second editing pass (5-pass edit, 28 -> 12 words): "down to my
# last", "still", "over and over", "somehow" and "back up" were
# filler explaining a habit "refreshing" already shows. What remains
# is premise, one recognisable habit, and the sting "charge me" —
# the battery stays literal to the last word.
LINE = "3% left, and you're refreshing your ex's profile like views charge me."


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the gate or brief, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if len(text.split()) > MAX_WORDS:
        failures.append(
            "entry is %d words, over the %d-word brief"
            % (len(text.split()), MAX_WORDS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    failures = gate_failures(LINE)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
