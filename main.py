#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single original sentence of advice for someone starting over
to /output/entry.txt. No network, no extra files, no dependencies.
"""

import os

ADVICE = (
    "Make your bed before breakfast, and let that one small finished "
    "thing be the first proof your fresh start is working."
)


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 120 characters.
    assert 1 <= len(ADVICE) <= 120, "advice must be 1-120 characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ADVICE)


if __name__ == "__main__":
    main()
