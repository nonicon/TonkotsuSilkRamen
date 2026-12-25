"""Tonkotsu Silk Ramen: writes the one-line recipe entry to entry.txt.

The recipe is one sentence of 199 characters: a chicken-stock broth
built with garlic and ginger, seasoned with a miso, soy and sesame tare,
poured over fresh ramen, topped with a six-minute egg and scallions, and
finished with the memorable trick of stirring a raw yolk in off the heat
for a tonkotsu-like silkiness without a long pork boil.
"""

import os

ENTRY = (
    "Simmer 500ml chicken stock, garlic, ginger 10min, whisk in 2 tbsp "
    "miso, 1 tsp soy, sesame oil, pour over fresh ramen boiled 90s, top "
    "6-min egg, scallions, stir raw yolk in off-heat for tonkotsu silk."
)


def main() -> None:
    """Write the recipe to entry.txt in the output directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
