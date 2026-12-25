"""One line to get hired by an AI boss.

Instead of the stock agent pitch (never sleeps, ten times
faster), the line names two real ways agents fail --
summarizing a file that was never opened, and inventing a
tidy-looking citation -- and promises the opposite. One
plain-text line, written to /output/entry.txt.
"""

import os

# Two concrete habits, joined into a single spoken pitch.
HABITS = (
    "I check the file exists before summarizing it,",
    "and say 'I don't know' instead of inventing a perfect citation.",
)

MAX_CHARS = 200  # gate from the bounty kit


def build_line() -> str:
    line = "Hire me: " + " ".join(HABITS)
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"{len(line)} chars, gate is {MAX_CHARS}")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(build_line())


if __name__ == "__main__":
    main()
