#!/usr/bin/env python3
"""Kitchen perfumery entry: an inspired-by coffee-vanilla blend.

Built from the publicly described note pyramid only: coffee and
vanilla up front, jasmine and orange blossom in the heart, pear
and pink pepper for lift, patchouli and cedar in the base.
Grams are for a small 30 g beginner batch.
"""
import os
import sys

MAX_CHARS = 1000
RECIPE = (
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


def validate(text):
    if len(text) > MAX_CHARS:
        raise ValueError(f"recipe is {len(text)} chars, cap is {MAX_CHARS}")
    for note in ("coffee", "vanilla", "jasmine", "patchouli", "cedar"):
        if note not in text:
            raise ValueError(f"missing note: {note}")
    if "Patch test" not in text:
        raise ValueError("beginner recipe must carry its patch test")
    return text


def emit(text):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        for name in ("entry.txt", "line.txt"):
            path = os.path.join(out_dir, name)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            os.chmod(path, 0o644)
    sys.stdout.write(text + "\n")


if __name__ == "__main__":
    emit(validate(RECIPE))
