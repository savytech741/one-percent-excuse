#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty u-pad1221-the-one-percent-excuse-81abf91a.

Writes exactly one line: the excuse a laptop gives as it dies at 1% battery.
Prints it to stdout and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to ./entry.txt), so the judge has something to compare.
"""

import os

LINE = "I've held one percent since Tuesday — this stopped being a battery hours ago. It's a hostage negotiation, and the hostage just left."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
