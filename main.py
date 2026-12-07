#!/usr/bin/env python3
"""Write the Friday-ship entry line to /output/entry.txt."""

LINE = "It's just a one-line change, the tests pass, and I'll be online all weekend anyway \u2014 famous last words, but this time I mean them."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back and assert the exact output, so a bad write is caught at once.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt does not match the required line"


if __name__ == "__main__":
    main()
