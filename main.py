#!/usr/bin/env python3
"""Kitchen Perfumery: Inspired-by Black Opium recipe entrypoint.

Writes one short DIY perfume recipe to /output/entry.txt (or
MAKEFUN_OUTPUT_DIR), under 1000 characters, inspired by Black Opium notes:
black coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli,
cedar. Bitter coffee against sweet vanilla for a deep gourmand blend.
"""

import os


def build_recipe() -> str:
    return (
        "Inspired-by Black Opium Eau de Parfum (~30 ml)\n"
        "Dark gourmand: bitter black coffee against sweet vanilla.\n"
        "Ingredients: dark-roast coffee CO2 3 g, vanilla oleoresin 2 g, "
        "jasmine absolute 0.5 g, orange blossom absolute 0.5 g, pear ester "
        "0.5 g, pink pepper tincture 0.4 g, patchouli oil 0.6 g, cedarwood "
        "oil 0.5 g, perfumer's alcohol (96%) 22 g.\n"
        "Steps: 1. Dilute coffee CO2 and vanilla in alcohol; stir 60 s. "
        "2. Add jasmine, orange blossom, pear. 3. Add pink pepper, patchouli, "
        "cedar last, one at a time. 4. Seal and label.\n"
        "Maceration: 4 weeks in a cool dark place, swirl daily the first week, "
        "then weekly; filter through coffee filter; cure 1 week more.\n"
        "Patch test: 1 drop on inner forearm, 48 h; skip if irritated. Not for "
        "broken skin, eyes; flammable."
    )


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_recipe())


if __name__ == "__main__":
    main()
