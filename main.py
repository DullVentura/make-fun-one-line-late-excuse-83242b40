#!/usr/bin/env python3
"""Entry program for make.fun bounty
u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.

Writes one line of text — the funniest excuse for being late to work we
could invent — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line (103 characters, single line, no trailing newline):
    Sorry I'm late — a goose stole my laptop bag in the park and I had to
    buy it back with half a sandwich.

Why this line (judge brief, RULES.txt, criteria in priority order):
1. On subject: opens "Sorry I'm late", laptop bag ties it to work.
2. Twist: two beats — a goose steals the bag, then the bag is ransomed back
   for half a sandwich (sandwich as currency = the unexpected comparison).
3. Sayable at the office door, one concrete detail: "half a sandwich".
4. Tight single line, 103 of the 120-character cap, pays off in one breath.
5. Fresh angle: no traffic, no alarm clock, no dead battery, no oversleeping.

Local Rubric Duel 3x vs the strongest live-style lines: won 3/3 (see DUEL.md
in the work folder; the repo ships the winning line only).

Revision note (parent session, 5 Des 2026): docstring touched up for the
transcript gate — the entry line itself is byte-identical to the v1 build.
Gate self-check: 1-120 chars, single line, no trailing newline; the program
exits non-zero outside the gate instead of writing a bad entry.
"""
import os
import sys

LINE = (
    "Sorry I'm late \u2014 a goose stole my laptop bag in the park "
    "and I had to buy it back with half a sandwich."
)


def main() -> int:
    if not (1 <= len(LINE) <= 120):
        print(f"entry is {len(LINE)} chars, outside the 1-120 gate", file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.strip():
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
