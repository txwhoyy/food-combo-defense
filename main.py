#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line, first-person defense of a weird food combo --
hot Indomie noodles with a spoonful of vanilla ice cream -- to
/output/entry.txt. The defense argues on temperature and texture:
the heat melts the cold scoop into a creamy sauce.
"""

from pathlib import Path

ENTRY = (
    "I eat my Indomie with a spoonful of vanilla ice cream, because the heat "
    "melts it into a creamy sauce that cools the chili and turns instant "
    "noodles into a dare worth taking."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
