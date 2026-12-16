"""Save the oversalted soup: remove salt, then dilute every spoonful."""

import os

PLAN = """1. Ladle 60% of the broth into a jug; keep the vegetables in the pot. Freeze the jug later as salted stock, diluted.
2. Add the same volume of hot water, 300 g diced potato and carrot, and 100 g red lentils. Simmer 15 minutes.
3. Stir in 1 tbsp butter or olive oil, juice of half a lemon, a pinch of sugar, and chopped herbs. Taste; add reserved broth only by the spoonful if flat.
4. Serve over unsalted couscous (5 minutes in hot water) or rice.
Why it works: pouring off salty liquid actually removes salt; unsalted bulk and base dilute every spoonful."""


def validate(plan):
    words = len(plan.split())
    assert words <= 120, words
    assert len(plan) <= 780, len(plan)
    return words


def serve():
    count = validate(PLAN)
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = "output"
        os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PLAN + "\n")
    print(f"soup rescued, salt removed: {count} words, {len(PLAN)} chars -> {path}")


if __name__ == "__main__":
    serve()
