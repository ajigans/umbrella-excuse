"""Writes one line in the umbrella's own voice, at most 280 characters."""

import os

LINE = ("I didn't vanish, I retired: thirty storms, two broken ribs, "
        "and you still opened me indoors like a curse was a feature.")


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 280, "the entry must fit the 280-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
