"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one complete 10-minute, high-protein breakfast recipe to
/output/entry.txt (or to the path given as the first argument).
Python 3.13 standard library only, no network, fully deterministic.

The recipe text is assembled from clearly-commented parts (name,
header, ingredients, steps, protein math) so any part can be
tightened without touching the rest.
"""

import os
import sys

# --- Recipe parts -------------------------------------------------------

# Catchy name: says what it is (golden scramble, on toast) in five words.
NAME = "Golden Pan Scramble on Toast"

# Header: servings, time and the honest protein figure, up front.
HEADER = "Serves 1 - 10 minutes - about 27 g protein per serving"

# Ingredients: every item with an amount; all basic-fridge staples.
# The yogurt and cheese are measured generously on purpose: 3 tbsp of
# Greek yogurt and 2 tbsp of grated cheese are what make the protein
# figure below add up honestly.
INGREDIENTS = [
    "2 large eggs",
    "1 slice of bread",
    "1 small handful of frozen mixed veg (about 80 g)",
    "3 tbsp Greek yogurt",
    "2 tbsp grated cheese",
    "1 tsp butter or oil",
    "Salt, pepper and a pinch of paprika",
]

# Steps: in the order they happen, one pan plus a toaster, 10 minutes.
# The toast goes on first so it is ready when the eggs are; the eggs
# come off the heat while still a little soft so they stay creamy.
STEPS = [
    "Pop the bread in the toaster and melt the butter in a pan over medium heat.",
    "Tip in the frozen veg and cook for 2 minutes, stirring, until hot and thawed and any water has bubbled off, so the scramble stays creamy, not watery.",
    "Beat the eggs with the yogurt, salt, pepper and paprika in a mug until smooth.",
    "Pour the egg mix over the veg and stir gently for about 2 minutes until just set and creamy - take it off the heat while it is still a little soft.",
    "Spoon the scramble onto the toast, scatter the cheese over the top so it melts, and eat straight away.",
]

# Protein math, per serving: 2 eggs ~12 g, yogurt (3 tbsp, ~45 g) ~5 g,
# cheese (2 tbsp, ~14 g) ~4 g, bread ~4 g, veg (80 g) ~2 g = ~27 g.
# Every figure is a rough, honest estimate for these amounts.
PROTEIN_LINE = (
    "Protein: about 27 g per serving - 2 eggs ~12 g, yogurt ~5 g, "
    "cheese ~4 g, bread ~4 g, veg ~2 g."
)


def build_recipe() -> str:
    """Assemble the entry text from the parts above."""
    lines = [NAME, "", HEADER, "", "Ingredients"]
    lines += ["- " + item for item in INGREDIENTS]
    lines += ["", "Steps"]
    lines += [f"{i}. {step}" for i, step in enumerate(STEPS, start=1)]
    lines += ["", PROTEIN_LINE, ""]
    return "\n".join(lines)


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(build_recipe())


if __name__ == "__main__":
    main()
