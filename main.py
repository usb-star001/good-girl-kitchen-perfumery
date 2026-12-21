"""Writes the entry recipe for the make.fun bounty
"Good Girl, Inspired: A Kitchen Perfumery Recipe".

The grader runs this program and reads /output/entry.txt.
The recipe must be at most 1000 characters, use only the public
Good Girl notes (almond, coffee, tuberose, jasmine sambac,
tonka bean, cacao, vanilla), give grams per ingredient, beginner
mixing/maceration steps, a curing time, and patch-test safety.

Revision note: proportions rebalanced after an adversarial review —
almond/coffee now lead the opening (4g each), tuberose/jasmine hold
the heart, tonka leads a heavier base; 100g batch so the smallest
dose is 2g, with per-layer tare checks.
"""

RECIPE = """Almond-Coffee Lead, Tuberose Heart — Good Girl-inspired, 100g
Original, not proprietary. Kitchen scale, dark 150ml bottle; fragrance oils named for each note below, fresh pipette each.
TOP 8g: almond 4g, coffee 4g.
HEART 5g: tuberose 3g, jasmine sambac 2g.
BASE 7g: tonka bean 3g, cacao 2g, vanilla 2g.
Perfumer's alcohol 80g. Check: 8+5+7+80 = 100g (20%).
1) Tare bottle. Base (7g), tare; heart (5g), tare; top (8g). Each layer checks itself.
2) Add alcohol to 100g. Cap, shake 30 seconds, label name/date; keep from flames.
3) Macerate 14 days dark, shake daily; rest 2 days.
Paper-test day 7/14: day 7 almond-coffee loud; day 14 tuberose over cacao-tonka. Sharp? Rest 7 days; never add water.
Patch test: 1 drop inside elbow, wait 24h; skip if it itches/reddens or nut-allergic. Almond = fragrance oil, never bitter-almond oil. Off eyes/broken skin.
Wear 2 sprays once the day-14 strip holds cacao at 6h; expect 5-7h. Almond-coffee opens, tuberose holds the heart, tonka-cacao closes."""

NOTES = ("almond", "coffee", "tuberose", "jasmine sambac",
         "tonka bean", "cacao", "vanilla")
OILS_G = {"almond": 4, "coffee": 4, "tuberose": 3, "jasmine sambac": 2,
          "tonka bean": 3, "cacao": 2, "vanilla": 2}
ALCOHOL_G = 80
LAYERS_G = {"top": 8, "heart": 5, "base": 7}


def check(recipe: str) -> None:
    """Fail loudly if the recipe ever breaks the bounty's form rules."""
    assert recipe.strip(), "recipe must not be blank"
    assert len(recipe) <= 1000, "gate allows at most 1000 characters"
    assert len(recipe.encode("utf-8")) <= 1000, "keep bytes under 1000 too"
    low = recipe.lower()
    for note in NOTES:
        assert note in low, f"missing public note: {note}"
    assert sum(OILS_G.values()) == 20, "oils must total 20g"
    assert sum(OILS_G.values()) + ALCOHOL_G == 100, "grams must sum to 100g"
    assert sum(LAYERS_G.values()) == 20, "layers must sum to the 20g of oils"
    assert OILS_G["almond"] + OILS_G["coffee"] == LAYERS_G["top"]
    assert OILS_G["tuberose"] + OILS_G["jasmine sambac"] == LAYERS_G["heart"]
    base = OILS_G["tonka bean"] + OILS_G["cacao"] + OILS_G["vanilla"]
    assert base == LAYERS_G["base"]
    assert "macerate 14 days" in low, "curing time missing"
    assert "patch test" in low, "patch-test safety missing"
    assert "24h" in low, "patch-test wait missing"


def main() -> None:
    check(RECIPE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
