#!/usr/bin/env python3
"""One egg upgraded with a single addition: miso, butter-fried.

Cliches avoided: avocado, bacon, cheese, hot sauce, truffle, chili
crisp. One addition only (a teaspoon of miso whisked in) and one
trick (fry in butter until the edges lace and caramelize salty-
sweet). Plain text, no URLs or hashtags, 151 of 180 characters.
"""
import os

TEXT = (
    "Whisk a teaspoon of miso into the egg, fry it in butter until the "
    "edges lace and caramelize salty-sweet, then eat it straight from "
    "the pan like a chef."
)


def main() -> None:
    assert len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT
    assert "http" not in TEXT and "#" not in TEXT
    assert "miso" in TEXT and "egg" in TEXT
    out_dir = "/output" if os.path.isdir("/output") else "."
    for name in ("entry.txt", "entry.md"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
