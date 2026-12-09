#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume.

Writes one short DIY recipe (an original 'inspired by' recreation from the
public scent notes) to /output/entry.txt. Gate: UTF-8 text of 1 to 280
characters, not only white space.
"""

import os

# Numbers after each note are drops of essential oil / absolute into
# 30 ml perfumer's alcohol (approx. 20% parfum strength). Maceration is
# the 4-week ageing step; filter before bottling. "Dilute well" is the
# safety rule: never apply the undiluted oils to skin.
ENTRY = (
    "Madam Moiselle: 30ml alcohol: top orange 2, mandarin 2, bergamot 1, "
    "orange blossom 2; heart Turkish rose 2, jasmine 2, ylang ylang 1, "
    "mimosa 1; base patchouli 1, white musk 2, vanilla 1, vetiver 1, "
    "tonka 1, opoponax 1. Age 4 wks, shake daily, filter. "
    "Patch-test; dilute well."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate self-check: 1-280 UTF-8 chars, not only whitespace.
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert text.strip(), "entry is only whitespace"
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
