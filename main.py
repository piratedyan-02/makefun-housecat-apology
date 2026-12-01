#!/usr/bin/env python3
"""Write one housecat apology to /output/entry.txt.

Entry for the make.fun bounty "Sincerely Not Sorry: A Housecat's
One-Line Apology" ($2, https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a single sentence, the
apology a housecat gives after knocking a full cup of coffee onto a
keyboard, with no genuine regret anywhere in it — funny on the first
read, firmly on the cat's side, built on concrete feline logic (the
keyboard parked itself in the cat's sunbeam), and landing the joke in
the last few words.
"""

import os
from pathlib import Path

LINE = (
    "The coffee had to go \u2014 your keyboard parked itself in my "
    "sunbeam, and I don't negotiate with furniture."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
