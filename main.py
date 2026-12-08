"""The GPS Has No Idea Where You Are — make.fun entry.

Writes one funny line to /output/entry.txt: the GPS announces, with total
confidence, that the driver has arrived — at a cornfield.
Python 3.13 standard library only. No network, no input, no randomness.
"""

import os

LINE = (
    "You have arrived at your destination. Unfortunately, your destination "
    "is a cornfield, and I have never been more confident about anything "
    "in my life."
)


def entry_text():
    """The one line the GPS says, exactly as it is written to the file."""
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
