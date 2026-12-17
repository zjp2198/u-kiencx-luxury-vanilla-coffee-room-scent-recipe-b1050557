#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe entry.

Writes a short English room-scent recipe to /output/entry.txt.
Balance is the point: cracked whole beans (never ground, so the
coffee stays round, not bitter), toasted rolled oats as the warm
biscuit bridge between coffee and vanilla, orange peel and a
whisper of cardamom on top, and the vanilla stirred in off the
heat so it stays creamy instead of cooking flat. Deterministic,
standard library only.
"""
import os
import sys

# Revised down from a 1,043-character first draft to fit the
# 800-character gate without losing exact quantities: ingredient
# phrases tightened, steps compressed, scent line kept vivid.
ENTRY = """Toasted-Oat Café Crème — room scent only

Ingredients: 750 ml water; 2 tbsp coffee beans, cracked not ground; ½ vanilla pod, split (or 1½ tsp extract); 1 tbsp rolled oats; 2 tsp brown sugar; 2 orange-peel strips, 5 cm, no pith; 3 bruised cardamom pods; ¼ tsp salt.

1. Toast oats in a dry pan, 2 minutes, until biscuity.
2. Add all but the vanilla; boil, then lowest simmer, lid ajar, 15 minutes.
3. Off the heat, stir in vanilla; rest 5 minutes — late vanilla stays creamy, not flat.
4. Bare simmer; top up 100 ml hot water every 30 minutes; discard after 2 hours.

Scent: espresso softened into vanilla cream over toasted-oat biscuit, orange on top, cardamom a warm whisper — a quiet pâtisserie at opening.

Room scent only: never drink it, never on skin, never leave unattended.
"""


def main() -> None:
    # Gate self-check: UTF-8 text, 1-800 characters, not blank.
    assert 1 <= len(ENTRY) <= 800 and ENTRY.strip()
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
