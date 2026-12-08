#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes exactly one line of advice for someone starting over to
/output/entry.txt (1-120 chars, single sentence, no trailing newline).

The line: concrete and actable today (finish one small thing before
lunch, with examples), warm rather than lecturing (the win proves you
can begin again), built on a real insight (a finished thing is proof,
not a pep talk), and free of worn journey/chapter phrasing.

The program self-checks the gate (1-120 chars, one line, not only
whitespace) before writing, so a bad line can never reach the scorer.
"""

LINE = (
    "Finish one small thing before lunch \u2014 a call, a drawer, a page "
    "\u2014 and let that win prove you can begin again."
)


def main() -> None:
    import os

    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, gate is 1-120"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
