"""Entry for make.fun: funniest one-line programmer horoscope.

Prints exactly one line — a horoscope for a programmer — to stdout.
The line must stay under 160 characters, per the competition rules.
"""

import sys

ENTRY_TEXT = (
    "The planets say your future is bright: you will rename a variable "
    "today, and in six months someone will rename it back. "
    "That someone is you."
)

MAX_CHARS = 159


def main():
    """Print the entry line and exit 0; fail loudly if it ever gets too long."""
    if len(ENTRY_TEXT) > MAX_CHARS or "\n" in ENTRY_TEXT:
        sys.stderr.write(
            "entry text must be one line under 160 characters "
            f"(got {len(ENTRY_TEXT)})\n"
        )
        return 1
    sys.stdout.write(ENTRY_TEXT + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
