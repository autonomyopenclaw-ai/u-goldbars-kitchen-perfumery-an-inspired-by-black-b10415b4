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
        "Black Opium Inspired DIY Perfume (~30 ml)\n"
        "Ingredients: black coffee absolute 10 g, vanilla bean extract 6 g, "
        "jasmine absolute 2 g, orange blossom water 2 g, pear essence 2 g, "
        "pink pepper tincture 1 g, patchouli oil 1 g, cedarwood oil 1 g, "
        "perfumer's alcohol 5 g.\n"
        "Steps: Combine coffee and vanilla first; let rest 30 min. Add jasmine, "
        "orange blossom and pear; stir. Blend in pink pepper, patchouli and "
        "cedar; top with alcohol. Shake well.\n"
        "Macerate 4 weeks in a dark bottle, shaking every few days; cure 1 "
        "more week before use.\n"
        "Patch test: dab a drop on inner wrist, wait 24 h; wash off if any "
        "redness or irritation appears. Keep away from eyes and flame."
    )


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_recipe())


if __name__ == "__main__":
    main()
