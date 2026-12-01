#!/usr/bin/env python3
"""Write the 1 kg high-protein pizza pitch to /output/entry.txt.

The pitch names the ingredients and amounts that carry a whole kilo of
pizza to a genuinely high protein count, sells the eating, and stays
practical for an ordinary home cook.
"""

import os

PITCH = (
    "One kilo of pizza, 150 g of protein, zero guilt: a crisp wholemeal "
    "crust made from 300 g Greek yogurt and 200 g flour, smothered in "
    "rich tomato sauce, piled with 250 g low-fat mozzarella and 200 g "
    "shredded chicken breast, baked in your home oven in 20 minutes - "
    "no protein powder, no sad diet food. Every slice tastes like cheat "
    "day and eats like leg day."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
