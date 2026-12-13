"""Contest entry for "The Coco Mademoiselle Copycat Perfume Recipe Contest".

Writes the DIY perfume recipe to /output/entry.txt.
"""

import os

# Entry text v3 (variant D of four compared; see notes-coco-perfume-recipe-v3.md).
LINE = "Morning-Citrus Mademoiselle (10 ml): You need a 10 ml glass spray bottle, droppers, perfumer's alcohol (or 190-proof vodka), and fragrance/essential oils; all counts are drops. Evening, base+heart first: 2 patchouli (potent, so restrained), 2 vetiver, 4 vanilla, 6 white musk, then 7 May rose, 4 jasmine, 2 lychee — rose leads, lychee just sweetens. Add 8 ml alcohol, leaving headroom; cap, shake 20 seconds, rest overnight in a dark cupboard. Next morning add the volatile top: 8 Sicilian/sweet orange, 5 bergamot; top up with alcohol, shake, wait 2 hours, patch-test. Delaying citrus until morning keeps the orange sparkle from going flat while the rosy heart and clean musky-patchouli dry-down meld."
OUTPUT_PATH = "/output/entry.txt"

assert 1 <= len(LINE) <= 800


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
