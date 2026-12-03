"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one complete 10-minute, high-protein breakfast recipe to
/output/entry.txt (or to the path given as the first argument).
Python 3.13 standard library only, no network, fully deterministic.
"""

import os
import sys

RECIPE = """Golden Pan Scramble on Toast

Serves 1 - 10 minutes - about 28 g protein per serving

Ingredients
- 2 large eggs
- 1 slice of bread
- 1 small handful of frozen mixed veg (about 80 g)
- 2 tbsp Greek yogurt
- 1 tbsp grated cheese
- 1 tsp butter or oil
- Salt, pepper and a pinch of paprika

Steps
1. Pop the bread in the toaster. Melt the butter in a pan over medium heat.
2. Tip in the frozen veg and cook for 2 minutes, stirring, until hot and thawed.
3. Beat the eggs with the yogurt, salt, pepper and paprika in a mug.
4. Pour the egg mix over the veg. Stir gently for about 2 minutes until just set and creamy - take it off the heat while it is still a little soft.
5. Spoon the scramble onto the toast, scatter the cheese over the top and eat straight away.

Protein: about 28 g per serving - 2 eggs ~12 g, yogurt ~5 g, cheese ~4 g, bread ~4 g, veg ~3 g.
"""


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
