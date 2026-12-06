"""Contest entry for "The End Is Nigh: Funniest Doomsday Prediction".

A committed day for the end of the world, with a reason that fits it:
the last person who knows the router password retires in 2027.
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "The world ends on a Monday in 2027, when the last person who knows the Wi-Fi router password retires and takes it with them."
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
