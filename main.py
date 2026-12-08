#!/usr/bin/env python3
"""Write one line of advice for someone starting over to /output/entry.txt."""

import os

LINE = "Today, do one small, kind thing for the person you're becoming \u2014 and let that be enough."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
