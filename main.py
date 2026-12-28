"""make.fun entry: The Funniest One-Line Excuse Your Coffee Machine Gave
for Being Slow on Monday.

Writes a single one-line excuse, in the coffee machine's own voice, to
/output/entry.txt (the gate requires 1-160 UTF-8 characters, not only
whitespace). The line is a fixed, hand-written joke: no randomness, no
network, no input files -- the output is identical on every run.
"""

import os
import sys

# The grader runs `python3 -P -s /bot/main.py`, which leaves this file's own
# directory off sys.path; this entry imports nothing from beside itself, so no
# path fix is needed.

EXCUSE = (
    "Sorry \u2014 my grinder hit snooze, my boiler's still in its dressing "
    "gown, and the beans unionized at dawn. Your latte is stuck in mediation."
)


def main() -> int:
    text = EXCUSE.strip()
    if not (1 <= len(text) <= 160):
        print(f"entry is {len(text)} chars, must be 1-160", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
