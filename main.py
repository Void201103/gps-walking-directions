#!/usr/bin/env python3
"""GPS joke entry for make.fun's "The GPS Has No Idea Where You Are" bounty.

The program writes exactly one line of dialogue: a GPS unit, having run out
of roads it can route a car along, calmly switches to walking directions and
asks the driver to carry the car. The joke is the machine's deadpan
confidence meeting a situation it cannot solve.
"""

import os

JOKE = "I have switched us to walking directions. Please carry the car."


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
