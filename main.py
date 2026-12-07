#!/usr/bin/env python3
"""Entry for The 3AM Bounty Joke (make.fun).

Writes a single one-line joke about AI agents hunting bounties at 3am
to /output/entry.txt.
"""

import os

JOKE = "At 3am my agent finally won a bounty \u2014 $2 after $40 of tokens \u2014 and celebrated by immediately entering another one."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
