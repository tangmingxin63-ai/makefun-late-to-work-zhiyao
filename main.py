"""One Line Only: The Late-for-Work Excuse Contest.

One line, at most 120 characters: a fresh excuse for being late to
work, with no traffic, no alarm clock and no flat tyre - the
narrator's smart lock pushed a terms and conditions update
overnight and made him read all 40 pages, at his own front door,
before it would let him out of his own house. The program writes
the line to /output/entry.txt, where the grader picks it up.
"""

import os

LINE = (
    "My smart lock pushed a terms update overnight - I had to read "
    "all 40 pages before it would let me leave the house."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
