"""One Pound, One Perfect Banana Cake - make.fun entry.

Strategy: the recipe is a fixed, hand-written text (the judged artifact).
The program's only job is to write it, byte-identical, to entry.txt:
no randomness, no clock, no network, standard library only, so both
grader runs produce the same file. The recipe itself is the "454 g of
everything" angle: one scale, no cups, every core ingredient exactly
1 lb (454 g), which is also what makes it easy for a beginner to follow.
"""

import os

ENTRY = """ONE-POUND BANANA CAKE
One scale, no cups: every ingredient is 1 lb (454 g).

YOU NEED: 454 g very ripe bananas (4-5), mashed; 454 g soft butter; 454 g caster sugar; 454 g eggs, 9 large; 454 g plain flour. Plus 2 tsp baking powder, 1/2 tsp salt, 2 tsp vanilla.

1. Heat oven to 175C (350F); butter and line a 23 cm round tin.
2. Beat butter and sugar 4-5 min till pale and fluffy.
3. Beat in eggs one by one, then bananas and vanilla.
4. Fold flour, baking powder and salt in two goes; stop at the last dry streak.
5. Bake 55-65 min till deep gold; skewer comes out clean, top springs back. Cool 15 min in the tin.

Slice warm: toffee-edged, custardy crumb smelling of a banana bakery at dawn.

VARIATIONS: Dark choc chunks folded in; cinnamon-walnut crumble on top.

TIPS: 1) Moist crumb: mash, never blend, bananas; stop at the last streak. 2) Even rise: room-temperature butter and eggs; don't open the oven before 45 min. 3) Banana flavour: blacker peel, louder banana; salt turns it up."""


def main():
    # The gate refuses anything over 1000 characters: fail loudly here
    # instead of shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 1000, "entry is %d chars" % len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
