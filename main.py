"""Write the Baccarat Rouge 540 home recipe to entry.txt.

The recipe is a small inspired-by perfume blend you can mix at home. First
you build a 10 ml concentrate from the scent's public notes — saffron and
jasmine on top, amberwood and ambergris in the heart, fir balsam, cedar,
sugar cane, ambroxan and oakmoss at the base — with a drop count for every
material. The saffron is steeped in alcohol overnight before it goes in,
and the sealed concentrate rests for four weeks, shaken once a week, until
the sharp saffron edge rounds off. To wear it, 2 ml of concentrate is mixed
with 8 ml of alcohol, which makes a 20% extrait: two sprays on warm skin.
"""

import os
import shutil

TEXT = """Baccarat Rouge 540, at home — an inspired-by blend (10 ml concentrate, then dilute to 20%).

Concentrate: saffron infusion 6 drops, jasmine absolute 8 drops, ambroxan 10% dilution 12 drops, ambergris tincture 10% 6 drops, fir balsam absolute 4 drops, cedarwood Virginia 6 drops, sugar-cane absolute 3 drops, oakmoss absolute 10% 2 drops, perfumer's alcohol to 10 ml.

Method: steep the saffron in 2 ml alcohol overnight first — it should turn deep gold before it goes in. Add jasmine and ambroxan, then heart and base in the order listed, swirling between each. Top up with alcohol, cap, and macerate 4 weeks in a cool dark cupboard, shaking once a week. The sharp saffron edge rounds off around week three — that is when it has settled.

To wear: dilute 2 ml concentrate with 8 ml alcohol for a 20% extrait. Two sprays on warm skin, never rub. Store upright, away from light; it keeps a year and smells richer after a month."""

OUT = os.environ.get("MAKEFUN_OUT", "/output")


def main():
    os.makedirs(OUT, exist_ok=True)
    # Clear only the contents: the grader mounts OUT read-only and runs as
    # uid 65534, so deleting the directory itself would fail with EACCES.
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    assert TEXT.strip(), "recipe must not be empty"
    assert 1 <= len(TEXT) <= 1000, f"recipe must be 1-1000 chars, got {len(TEXT)}"

    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
