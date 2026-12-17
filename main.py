"""Luxury vanilla-coffee room scent recipe."""
import os
from pathlib import Path

ENTRY = (
    "Vanilla-Coffee Room Scent\n"
    "You need: 250 ml water, 1 1/2 tbsp ground coffee, 1 1/2 tsp vanilla "
    "extract, 1 tsp brown sugar, 1 cinnamon stick, 1 strip orange peel, "
    "1 crushed cardamom pod.\n"
    "1. Add all to a small saucepan; bring just to a simmer, never a "
    "rolling boil.\n"
    "2. Lowest heat for 20 minutes; top up with 50 ml hot water if it halves.\n"
    "3. Pour into a heatproof bowl in the room; re-simmer 5 minutes when "
    "it fades.\n"
    "Scent: a hotel-lobby latte - dark coffee softened by vanilla, warm "
    "spice and a bright orange lift. Room scent only; never on skin."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
