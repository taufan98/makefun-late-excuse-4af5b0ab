#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes a single original excuse (101 characters, one line) to
/output/entry.txt for the make.fun competition
u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.
"""

import os

EXCUSE = "Sorry I'm late \u2014 my GPS rerouted me through a parade, a wedding, and a goose uprising, in that order."


def main() -> None:
    # Gate: one line, 1-200 characters, not only whitespace.
    assert 1 <= len(EXCUSE) <= 200, "excuse must be 1-200 characters"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be a single line"
    assert EXCUSE.strip(), "excuse must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
