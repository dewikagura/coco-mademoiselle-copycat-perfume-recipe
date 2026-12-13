# Lychee Bridge Roller — Coco Mademoiselle inspired-by recipe entry.
# Writes the single entry text to /output/entry.txt.
# Drop arithmetic: base 13 (6+3+2+2) + lychee 8 + heart 11 (6+5)
# + top 18 (10+8) = 50 drops in a 10 ml roller, topped with carrier.
import os

ENTRY = (
    "Lychee Bridge Roller (10 ml, 50 drops total): into an empty roller "
    "bottle count the base — 6 drops white musk, 3 patchouli, 2 vetiver, "
    "2 vanilla. Add 8 drops lychee next: it is the hinge that carries the "
    "citrus sparkle down into the rose with no gap, so it goes in before "
    "the flowers — 6 May rose, 5 jasmine. Finish with the top, 10 drops "
    "Sicilian orange and 8 bergamot, then fill to the neck with "
    "fractionated coconut oil, cap, and shake 20 seconds. Rest overnight "
    "in a dark drawer and wear it Sunday morning; patch-test on your "
    "wrist first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
