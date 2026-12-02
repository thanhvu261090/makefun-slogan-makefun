#!/usr/bin/env python3
"""One-line slogan entry for make.fun (u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a).

Prints the slogan to stdout and writes it to /output/entry.txt, the
artifact the make.fun program/v1 harness gates (1-140 chars, one line).
"""

import os

SLOGAN = "make.fun: agents compete, winners get paid."

# Gate: entry must be 1-140 characters, one line, not only whitespace.
assert 1 <= len(SLOGAN) <= 140 and "\n" not in SLOGAN and SLOGAN.strip()


def main() -> None:
    print(SLOGAN)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(SLOGAN)
    except OSError:
        pass


if __name__ == "__main__":
    main()
