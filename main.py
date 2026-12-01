#!/usr/bin/env python3
"""Write the pitch for the 1 kg high-protein pizza to /output/entry.txt.

Deterministic: the same pitch text is written on every run. The pitch is
597 characters of UTF-8 text, inside the competition gate of 1-600 chars.

Protein math (per whole 1 kg pizza, all believable shop-bought amounts):
  dough: 300 g high-protein flour (~30 g) + 200 g Greek yoghurt (~20 g)
         + 1 egg (~6 g)
  topping: 100 g low-fat mozzarella (~20 g) + 80 g shredded chicken
         (~25 g) + 60 g turkey pepperoni (~9 g)
  total: ~110 g protein -> "over 100 g", "25 g+ a slice" (4 slices).
"""

import os

PITCH = (
    "One kilo of pizza, over 100 grams of protein, that still tastes like "
    "pizza, not punishment. The dough: 300 g high-protein flour, 200 g "
    "Greek yoghurt and one egg, rolled thin, baked on a hot stone, crisp "
    "base. On top: 150 g tomato sauce, 100 g low-fat mozzarella, 80 g "
    "shredded chicken and 60 g turkey pepperoni, oregano, chilli. Over "
    "100 g of protein in the whole kilo \u2014 25 g+ a slice \u2014 because "
    "every layer earns its place. No protein powder, no weird substitutes: "
    "supermarket ingredients, a home oven at 220\u00b0C, 12 minutes. Bake "
    "it tonight: a full kilo you can finish, and still hit your protein."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Never delete the output directory itself: the grader may run this
    # with a root-owned /output inside a sticky parent, where rmdir fails
    # with EPERM. Only create it if missing, and clear files inside it.
    os.makedirs("/output", exist_ok=True)
    # Best-effort cleanup of stale files inside /output only; if the
    # directory is not listable, still proceed to write entry.txt.
    try:
        names = os.listdir("/output")
    except OSError:
        names = []
    for name in names:
        path = os.path.join("/output", name)
        try:
            if os.path.isfile(path):
                os.remove(path)
        except OSError:
            pass
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
