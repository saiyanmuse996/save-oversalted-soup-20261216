"""Rescue oversalted soup: cut a third of the broth, bulk it unsalted."""

import os

PLAN = """1. Ladle out one-third of the broth (about 1 litre from a 3-litre pot) into a jug, keeping every vegetable in the pot.
2. Add 1 litre hot water, a drained 400 g tin of beans, 200 g frozen peas and 250 g cooked rice. Simmer 8 minutes.
3. Stir in 2 tablespoons olive oil or butter, juice of half a lemon, a pinch of sugar and chopped herbs. Taste.
4. If flat, add reserved broth a spoonful at a time; freeze the rest as seasoning stock. Serve with unsalted bread.
Why it works: removing salty broth cuts the salt itself; unsalted bulk spreads what remains through every spoonful."""


def check_limits(text):
    words = len(text.split())
    assert words <= 120, words
    assert len(text) <= 780, len(text)
    assert text.count("\n") == 4
    return words


def main():
    words = check_limits(PLAN)
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = "output"
        os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(PLAN + "\n")
    print(f"soup rescued: {words} words, {len(PLAN)} chars -> {target}")


if __name__ == "__main__":
    main()
