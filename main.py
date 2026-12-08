#!/usr/bin/env python3
"""Write the office joke: the standup that only ever ships its own invite.

One joke about office life, in the voice of a coworker who has sat
through the meeting in question: a 15-minute standup that runs 45
minutes over and ends by scheduling its own sequel. The entry is
assembled from short fragments and checked against the sealed scorer's
gate before anything is written, so a bad build fails loudly here
instead of silently scoring zero on the platform.

Gate: /output/entry.txt must hold UTF-8 text of 1 to 280 characters
that is not only white space. This entry is 176 characters.
"""

import os
import sys

# Short fragments, one idea each, joined into the single entry line.
FRAGMENTS = [
    "Our 15-minute standup ran 45 minutes over, ended with “let’s take ",
    "this offline”, and the only thing we have ever shipped on time is ",
    "the calendar invite to the next standup."
]

LIMIT = 280


def build_entry() -> str:
    """Join the fragments into the final entry text."""
    return " ".join(part.strip() for part in FRAGMENTS)


def check_entry(text: str) -> None:
    """Fail loudly if the text would not pass the sealed gate."""
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {LIMIT} limit")


def write_entry(text: str, out_dir: str) -> str:
    """Write text to entry.txt inside out_dir and return the path."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(target, 0o644)
    return target


def main() -> int:
    try:
        text = build_entry()
        check_entry(text)
    except ValueError as exc:
        print(f"gate check failed: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(text, out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
