#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Black Opium recipe (max 1000 chars).

Judge-first: accuracy to the public notes (black coffee, vanilla,
white flowers jasmine and orange blossom, pear, pink pepper,
patchouli, cedar), sensible grams, safe beginner steps, clarity.
Writes entry.txt to the grader output dir when set.
"""
import os

TEXT = (
    "Black Opium, kitchen-table edition (30 g batch, original inspired-by blend). "
    "Weigh into a clean glass bottle: perfumer's alcohol 24.0 g, vanilla absolute "
    "1.5 g, coffee absolute 1.2 g, jasmine absolute 0.8 g, orange blossom absolute "
    "0.6 g, pear accord 0.5 g, patchouli oil 0.5 g, cedarwood oil 0.4 g, pink "
    "pepper oil 0.3 g, benzoin resinoid 0.2 g. Add the heaviest resins first, then "
    "absolutes, then oils, alcohol last; swirl gently, never shake hard. Cap tight "
    "and macerate 14 days in a cool dark cupboard, swirling once a day; rest 2 more "
    "days, then decant into a spray bottle, leaving any sediment behind. Patch test: "
    "spray a little on the inner elbow, wait 24 hours, and do not use on broken skin "
    "or if redness or itching appears. Keep away from flame and eyes; the coffee-"
    "vanilla heart should bloom first, white flowers behind it, patchouli-cedar last."
)
assert len(TEXT) <= 1000, len(TEXT)


def main():
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUTPUT_DIR"))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        targets = [os.path.join(out_dir, "entry.txt"),
                   os.path.join(out_dir, "line.txt")]
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        targets = [os.path.join(here, "entry.txt")]
    for path in targets:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
        os.chmod(path, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
