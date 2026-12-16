"""Oversalted soup: dilute first, then rebuild flavour."""
import os

STEPS = '1. Ladle out one-third of the broth into a jug and reserve it. Top the pot up with hot water.\n2. Add 400 g small-diced potato and a 400 g tin of unsalted tomatoes. Simmer 12 minutes, until tender.\n3. Off the heat, temper 150 g plain yogurt with a ladle of hot broth, then stir it in with 1 tsp sugar and a squeeze of lemon.\n4. Taste; return reserved broth a ladle at a time only if it tastes flat. Freeze the rest for a future soup, well diluted.\nWhy it works: dilution is the only real fix; new starch, fat, sugar and acid rebalance what remains.'

def emit():
    folder = "/output" if os.access("/", os.W_OK) else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder,"entry.txt"),"w",encoding="utf-8") as f:
        f.write(STEPS+"\n")
    return folder

if __name__ == "__main__":
    print(len(STEPS.split()), "words ->", emit())
