"""Contest entry for "The End Is Nigh: Funniest Doomsday Prediction".

A committed day for the end of the world, with a reason that fits it:
Pi Day 2029, when the universe finishes calculating pi and rounds us away.
Writes the entry line to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "The world ends on Pi Day 2029, when the universe finally finishes calculating pi, rounds the last digit up, and deletes the remainder: us."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
