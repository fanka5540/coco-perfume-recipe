"""Citrus-last perfume entry for the make.fun recipe contest.

The program writes one DIY recipe, at most 800 characters, to
/output/entry.txt. Base notes rest first, florals join on day
three, and the volatile citrus goes in last so the opening
stays bright over a clean musky patchouli dry-down.
"""

import os

RECIPE = (
    "Mademoiselle, Citrus-Last (10 ml): Need a 10 ml glass spray, "
    "dropper, perfumer's alcohol (or 190-proof vodka) and "
    "fragrance/essential oils; counts are drops. Day 1, base "
    "first: 2 patchouli, 2 vetiver, 4 vanilla, 6 white musk in "
    "6 ml alcohol; cap and rest 48 hours so the earthy base "
    "softens before it can bully the flowers. Day 3 add 7 May "
    "rose and 4 jasmine, rest 24 hours. Day 4 add the sparkle "
    "last: 8 Sicilian/sweet orange, 5 bergamot, 2 lychee, top "
    "up with alcohol, shake 20 seconds, rest overnight in a "
    "dark cupboard, patch-test. Adding citrus last keeps the "
    "orange opening bright, rose stays the heart, and "
    "patchouli-musk dries down clean instead of muddy."
)
DESTINATION = "/output/entry.txt"


def emit(text, destination=DESTINATION):
    folder = os.path.dirname(destination)
    os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def run():
    assert 1 <= len(RECIPE) <= 800, "recipe over the 800 cap"
    emit(RECIPE)


if __name__ == "__main__":
    run()
