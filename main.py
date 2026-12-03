from pathlib import Path


RECIPE = """Brown-butter banana cake, nutty and damp.
1 lb (454 g) each: flour; butter, browned; caster sugar; eggs (9); very ripe bananas. Plus 120 g sour cream, 2 tsp soda, 1 tsp powder, 1 tsp salt, 2 tsp vanilla.
1 Heat oven 170C/340F. Line a 2 lb loaf tin.
2 Brown butter 4 min until amber and nutty; cool 5 min until just warm.
3 Whisk butter, sugar, eggs, vanilla 2 min; fold in banana and sour cream.
4 Stir in flour, soda, powder, salt; stop at first streak-free spoonful, ~20 sec.
5 Bake 55-60 min; done when a skewer is clean and the top springs back. Cool 10 min. Custardy crumb, caramel edges, banana-toffee.
Variations: (1) Drizzle miso-caramel over the cooled loaf. (2) Fold in 100 g toasted pecans and a sugar streusel top.
Tips: (1) Moist crumb: sour cream tenderises the crumb and keeps it damp 3 days — use the full 120 g. (2) Even rise: cool brown butter until just warm — hot butter cooks the eggs. (3) Banana flavour: freeze ripe bananas, thaw, use the dark juice; twice the banana taste."""


def validate_recipe():
    assert 1 <= len(RECIPE) <= 1000
    for marker in (
        "454 g",
        "flour",
        "butter",
        "sugar",
        "eggs",
        "bananas",
        "Variations:",
        "Tips:",
        "170C/340F",
        "55-60 min",
        "1 lb (454 g) each",
    ):
        assert marker in RECIPE


if __name__ == "__main__":
    validate_recipe()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(len(RECIPE))
