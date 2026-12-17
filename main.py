"""Cron Job Confessions: a 140-character one-line excuse.

The confession: the job was meant to fire once a month, but it fired
every minute, so the monthly report arrived 43,200 times. The excuse
owns the blunder in character — the scheduler was not broken, it was
clingy — and lands its punchline last.

Writes exactly one line (at most 140 characters) to /output/entry.txt.
"""

import os

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Sorry, 'monthly' felt emotionally distant, so my cron checked in "
    "every minute: 43,200 'u up?' texts, each holding the same monthly report."
)


def validate(line: str) -> str:
    """Return the line if it fits the gate, else raise."""
    if not line.strip():
        raise ValueError("the excuse must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the excuse is {len(line)} characters, over {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"({len(line)}/{MAX_CHARS} characters, written to {OUTPUT_PATH})")


if __name__ == "__main__":
    main()