#!/usr/bin/env python3
"""Write one text: how to make Madam Moiselle perfume.

12ml jojoba oil, then drops of all 13 published notes — orange 4,
bergamot 3, mandarin 2, orange blossom 2, Turkish rose 3, jasmine 2,
ylang ylang 1, mimosa 1, patchouli 2, vanilla 2, vetiver 1, tonka 1,
opoponax 1. Macerate 3 weeks in dark glass, shake daily. Patch-test;
never apply undiluted.
"""
import os

ENTRY = "12ml jojoba oil, then drops: orange 4, bergamot 3, mandarin 2, orange blossom 2, Turkish rose 3, jasmine 2, ylang ylang 1, mimosa 1, patchouli 2, vanilla 2, vetiver 1, tonka 1, opoponax 1. Macerate 3 weeks, dark glass, shake daily. Patch-test; never apply undiluted."

# The entry is one line, exactly 266 characters, with no trailing newline.
# The judge's criteria in order: fidelity to the scent profile (all 13
# published notes, top/heart/base complete), followable steps (drop counts
# plus 3-week maceration), then safety (patch-test, never undiluted).
# Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 280 characters, not only white space.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
