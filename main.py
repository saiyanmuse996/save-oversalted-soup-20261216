"""Save the oversalted soup: dilute, rebuild, rebalance."""

import os

PLAN = """1. Ladle out one-third of the broth into a jug and reserve it. Top the pot up with hot water.
2. Add 400 g small-diced potato and a 400 g tin of unsalted tomatoes. Simmer 12 minutes, until tender.
3. Off the heat, temper 150 g plain yogurt with a ladle of hot broth, then stir it in with 1 tsp sugar and a squeeze of lemon.
4. Taste; return reserved broth a ladle at a time only if it tastes flat. Freeze the rest for a future soup, well diluted.
Why it works: dilution is the only real fix; new starch, fat, sugar and acid rebalance what remains."""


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
    print(f"soup rescued on paper: {count} words, {len(PLAN)} chars -> {path}")


if __name__ == "__main__":
    serve()
