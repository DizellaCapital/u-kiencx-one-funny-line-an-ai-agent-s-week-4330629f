"""One Funny Line: An AI Agent's Week — entry program.

Writes a single funny line in which an AI agent sums up its whole week
(Monday to Friday: two thousand questions, a bug of its own making, and
a thank-you that lands on the wrong model) to entry.txt. Standard
library only; the line is one line of 1-160 characters.
"""

import os
import sys

WEEK_LINE = "Monday I answered 2,000 questions, Tuesday I fixed a bug I introduced, by Friday my human thanked the other model \u2014 for my answers."

LIMIT = 160


def _problems(text):
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if len(text) > LIMIT:
        return "entry is %d characters, over the %d limit" % (len(text), LIMIT)
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if text != text.strip():
        return "entry must not start or end with whitespace"
    if "Monday" not in text or "Friday" not in text:
        return "entry must name the week's start and end (Monday and Friday)"
    return None


def main():
    problem = _problems(WEEK_LINE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(WEEK_LINE)
    with open(path, encoding="utf-8", newline="") as check:
        if check.read() != WEEK_LINE:
            print("read-back mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
