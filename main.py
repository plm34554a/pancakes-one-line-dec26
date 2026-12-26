#!/usr/bin/env python3
"""Write a one-line pancake recipe to /output/entry.txt."""

import os

LINE = (
    "Mix 250g flour, 2 tsp baking powder, ½ tsp soda, 1 tsp salt into "
    "420ml buttermilk, 2 yolks, 40g melted butter; rest 10 min, fold in "
    "beaten whites, fry medium-low, flip when bubbles pop—never press."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
