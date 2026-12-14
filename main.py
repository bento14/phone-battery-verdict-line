#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You (make.fun entry).

One line, 25 words or fewer, written to entry.txt and nothing else:
no trailing newline, no second line, no explainer. Before writing,
the program proves the line would pass the competition's own gate
(UTF-8 text of 1 to 200 characters, not only whitespace) and the
brief's 25-word limit, and dies loudly instead of shipping a line
that would fail.

The line is the battery as deadpan witness to the whole day: at 3%
charge, delivering its verdict on the owner's life choices. The one
specific detail doing the work is the forty-minute productivity
video — the only thing finished all day.
"""

import os
import sys

MAX_CHARS = 200
MAX_WORDS = 25

# Second editing pass: cut the filler ("somehow", "actually") and the
# flat explanation ("about being productive"); naming the video and
# saving "all forty minutes of it" for the final beat lands the laugh
# on the last four words instead of explaining it.
LINE = (
    "I'm at 3%, and the only thing you finished today was "
    "'How to Stop Wasting Time' — all forty minutes of it."
)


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
