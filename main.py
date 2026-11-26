#!/usr/bin/env python3
"""Funniest Lost Sock Status Update — make.fun bounty entry.

Writes one original status update (111 chars, within the 120-char cap)
in the voice of a lost sock to /output/entry.txt, and prints the same
line to stdout. Deterministic: two runs produce identical bytes.
Standard library only; no network, no reads, no cwd dependence.
"""

from pathlib import Path

LINE = (
    "Day 3 in the couch cushions. The loose change thinks I'm their king. "
    "I didn't ask for this. I just wanted feet."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the file's characters (1-120).
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
