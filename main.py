"""Funniest Error Message for Real Life Wins entry.

One deadpan HTTP error for an everyday household mystery: the junk
drawer, whose dead batteries and mystery keys will not explain
themselves. The code is a real one (451 Unavailable for Legal
Reasons) and it feeds the punchline, which lands on the last word:
the suspects refuse to testify. The program validates the line
against the competition caps before writing it, so a bad edit
fails loudly instead of quietly scoring zero at the gate.
"""

import os
import sys

LINE = (
    "Error 451 Unavailable for Legal Reasons: the dead batteries "
    "and mystery keys in the junk drawer refuse to testify."
)


def validate(line):
    """Check the gate caps: 1-180 chars, one sentence, 25 words max."""
    if not 1 <= len(line) <= 180:
        raise ValueError("line must be 1 to 180 characters")
    if line != line.strip() or "  " in line or "\t" in line or "\n" in line:
        raise ValueError("line must be one clean single line")
    if len(line.split()) > 25:
        raise ValueError("line must be at most 25 words")
    enders = [ch for ch in line if ch in ".!?"]
    if enders != ["."] or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if "Error 451" not in line:
        raise ValueError("line must carry its realistic error code")
    return line


def write_entry(line):
    """Write to /output/entry.txt, falling back to ./entry.txt."""
    candidates = []
    if os.path.isdir("/output"):
        candidates.append("/output/entry.txt")
    candidates.append(os.path.join(os.getcwd(), "entry.txt"))
    last_error = None
    for path in candidates:
        try:
            with open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write(line)
            return path
        except OSError as exc:
            last_error = exc
    raise last_error


def main():
    line = validate(LINE)
    path = write_entry(line)
    print(f"wrote {len(line)} chars, {len(line.split())} words to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
