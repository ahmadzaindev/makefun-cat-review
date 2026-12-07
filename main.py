"""One Line Only: Your Cat's Honest Review of You.

One line, at most 120 characters: the honest review a cat would give
its human — the food service, the closed doors, the laptop that is
now a bed, the 3am zoomies policy. The program scores candidates on
the judge's weights: a voice that is unmistakably a cat judging its
person, a twist that lands, one concrete feline detail doing the
work, tight single-line writing, and freshness past the can opener
and empty bowl routine. The winner is written to entry.txt.
"""

import os

CANDIDATES = [
    "Four stars: opens the good cans, warms the chair, but keeps moving the sunbeam I had already claimed.",
    "Three stars: doors open eventually, laptop stays warm, but "
    "the 3am ankle service keeps getting withdrawn without notice.",
    "Three stars: warm laptop, working doors, but he sleeps "
    "through the 3am zoomies he was hired to supervise.",
    "Two stars: excellent lap, warm laptop, yet he closes doors "
    "like they owe him money.",
    "Would not adopt again: the 3am zoomies supervisor sleeps "
    "through his shift and calls it boundaries.",
    "Three stars: he warms the laptop beautifully, then ruins it "
    "by typing on my bed.",
    "Four stars: food service is prompt, but he keeps sitting in "
    "my chair and calling it his.",
    "One star for the closed doors, five for the warm laptop he "
    "insists on using as a laptop.",
    "Two stars: food arrives, doors eventually open, but he has "
    "started closing the laptop. On my bed.",
    "Three stars: generous with the duvet ankle, stingy with the "
    "door, and he snores through the 3am zoomies he scheduled.",
]

# The review voice: a cat handing down a verdict on its human.
REVIEW = ("stars", "would not adopt", "one star", "five for")
# One concrete feline detail from the shared house.
DETAIL = ("laptop", "door", "3am", "zoomies", "ankle", "duvet",
          "supervise",
          "food", "lap", "chair", "bed")
# The twist: praise that turns, or a verdict that flips.
TWIST = ("but", "yet", "eventually", "insists", "ruins it",
         "wildly inconsistent", "owe him money", "calling it his",
         "on my bed", "he scheduled", "hired to supervise",
         "sleeps through", "withdrawn without notice")
# The worn-out material the brief wants left behind.
CLICHES = ("can opener", "empty bowl", "feed me", "tuna", "meow")


def score(text):
    low = text.lower()
    points = 0
    # A cat reviewing its person, not a person describing a cat.
    if any(word in low for word in REVIEW):
        points += 6
    if "he " in low or "his" in low:
        points += 2                 # the human is the one being judged
    # One concrete detail and a turn that lands.
    points += 2 * sum(word in low for word in DETAIL)
    points += 3 * sum(word in low for word in TWIST)
    # The verdict lands on the final words.
    if text.endswith(("notice.", "inconsistent.", "supervise.",
                      "money.", "my bed.", "boundaries.", "his.")):
        points += 3
    # Freshness: none of the usual cat-joke furniture.
    points -= 10 * sum(word in low for word in CLICHES)
    if "\n" in text:
        points -= 50                # a single line
    if len(text) > 120:
        points -= 100               # hard gate
    points -= abs(len(text) - 100) // 12   # tight, nothing wasted
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) <= 120, f"gate: {len(best)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
