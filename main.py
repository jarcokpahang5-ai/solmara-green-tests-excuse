#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest.

Writes one funny excuse line for why all tests are green but nothing works.
Pure Python 3 standard library, deterministic, no network, fully self-contained.
"""

import os

LINE = "The tests are green because they only cover the code I wrote \u2014 users keep running the code I forgot to write."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
