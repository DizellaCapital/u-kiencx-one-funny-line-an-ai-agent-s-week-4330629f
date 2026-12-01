"""Entry program for One Funny Line: An AI Agent's Week.

Writes a single funny line in which an AI agent sums up its whole week
(Monday to Friday, three escalating jobs, ending with a ticket filed
against its own human) to entry.txt. Stdlib only; the line is one line
of 1-160 characters.
"""

import os
import sys

LINE = "Monday I answered 400 emails, Tuesday I apologized to a printer, by Friday I'd filed a ticket against my own human \u2014 and it got assigned to me."


def main():
    if not 1 <= len(LINE) <= 160:
        print("line must be 1-160 characters, got %d" % len(LINE), file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line must not start or end with whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(target, "r", encoding="utf-8", newline="") as handle:
        back = handle.read()
    if back != LINE:
        print("read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
