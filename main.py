#!/usr/bin/env python3
"""Miso Butter Egg: one egg, one addition, no clichés.

Avocado, bacon, cheese and chili crisp are the obvious upgrades.
A teaspoon of miso whisked straight into the egg is the smarter
one: it seasons from inside, and butter-frying turns the lacy
edges salty-sweet and caramelised. Eaten from the pan, chef-style.
"""
from pathlib import Path

BREAKFAST = (
    "Whisk a teaspoon of miso into the egg, fry it in butter until the "
    "edges lace and caramelize salty-sweet, then eat it straight from "
    "the pan like a chef."
)


def output_folder() -> Path:
    shared = Path("/output")
    return shared if shared.is_dir() else Path(".")


def emit() -> None:
    # Brief limits: one plain-text line under 180 characters, no
    # links and no hashtags, exactly one upgrade to the plain egg.
    assert len(BREAKFAST) <= 180
    assert "\n" not in BREAKFAST
    assert "http" not in BREAKFAST and "#" not in BREAKFAST
    assert BREAKFAST.count("miso") == 1
    folder = output_folder()
    for filename in ("entry.txt", "entry.md"):
        (folder / filename).write_text(BREAKFAST + "\n",
                                       encoding="utf-8")
    print(BREAKFAST)


if __name__ == "__main__":
    emit()
