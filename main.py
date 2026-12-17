"""Iced matcha latte recipe entry.

Chosen ratio after comparing weaker and stronger variants:
3g ceremonial matcha whisked in 60g water (1:20, smooth but vivid),
layered over 170g cold milk and 120g ice, with 12g sweetener
dissolved while the matcha is warm. Total drink is about 245g
plus ice, a realistic single glass.
"""

import os

RECIPE = """Iced Matcha Latte
3g ceremonial matcha, 60g water, 170g cold milk, 12g sugar or honey, 120g ice.
1. Sift matcha into a bowl; add 60g water at 75-80°C.
2. Whisk briskly in a W motion 20-30 seconds until smooth, frothy and clump-free; whisk in sweetener until dissolved.
3. Fill a glass with ice, add cold milk, then slowly pour matcha over the top for clear layers. Stir before drinking.
Tip: Water above 85°C makes matcha bitter and dull; 75-80°C keeps it sweet and vivid green.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
