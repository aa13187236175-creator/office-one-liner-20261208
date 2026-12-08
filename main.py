#!/usr/bin/env python3
"""Write one joke about office life to /output/entry.txt.

Deterministic: the same bytes on every run. No network, no randomness.

Gate: the sealed scorer wants /output/entry.txt as UTF-8 text of 1 to
280 characters, not only white space; this line is 170 characters.
"""

import os

LINE = (
    "Our standup is 15 minutes long, 45 minutes over, and still ends with "
    "“let’s take this offline” — the only thing we’ve ever shipped on time is "
    "the invite for the next one."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
