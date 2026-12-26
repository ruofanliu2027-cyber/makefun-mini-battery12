#!/usr/bin/env python3
"""Write a one-line excuse from a phone battery that died at 12 percent."""

import os

LINE = "I didn't die at 12% — I retired early. Your brightness was a hostile work environment."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
