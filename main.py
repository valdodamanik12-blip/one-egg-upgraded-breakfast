"""Write the one-egg breakfast entry to /output/entry.txt.

The task: upgrade a single plain egg into the best quick breakfast
with one smart addition or trick, in under 180 characters of plain
text. The entry below spends its one addition on chilli crisp and
its one trick on basting: the egg fries in the crisp's oil, the
white laces at the edges, and hot oil spooned over the yolk sets it
jammy instead of chalky. Salt, acid and crunch all arrive in the
same spoonful, so nothing else is needed.
"""

import os

ENTRY = (
    "Fry one egg in a spoonful of chilli crisp, basting the yolk "
    "with hot oil till lacy-edged and jammy; one spoon brings salt, "
    "heat, crunch and glossy richness."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
