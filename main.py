"""The Cat's One-Line Resignation Letter.

One line, at most 200 characters, in the cat's own voice,
written to /output/entry.txt for the pairwise AI judge.
Revised after a local run: the line is unchanged, only this note added.
"""
import os

LINE = (
    "Dear human, I resign effective immediately: the 3 AM zoomies were "
    "unpaid overtime, the red dot was never caught, and my bowl was "
    "empty for six whole minutes."
)

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
