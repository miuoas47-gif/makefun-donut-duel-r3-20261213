#!/usr/bin/env python3
"""Donut Duel entry: writes a beginner donut recipe to entry.txt."""
import os
from pathlib import Path

RECIPE = """Brown-Butter Vanilla Donuts (8)
Dough: 250g plain flour, 35g sugar, 5g (1½ tsp) instant yeast, 4g (¾ tsp) salt, 120ml warm milk (38°C/100°F), 1 egg (50g), 40g soft butter, 1 tsp vanilla.
1. Whisk flour, sugar, yeast, salt. Add milk, egg, vanilla; mix to a shaggy dough, rest 10 min.
2. Knead 6-8 min until smooth, adding butter a bit at a time. Cover, proof 60-75 min until doubled.
3. Roll floured to 1.2cm thick; cut 8cm rounds, 3cm holes, reroll scraps once. On floured parchment squares, cover, proof 30-40 min until puffy (dent springs back slowly).
4. Heat 5cm neutral oil in heavy pot to 175°C/350°F (thermometer; hotter = raw centre). Fry 2-3 at a time, parchment down, peel off, 60-75 sec/side until deep golden; holes 30 sec/side. Drain on rack; reheat oil to 175°C between batches.
Glaze: brown 30g butter 3 min until nutty, cool 2 min. Whisk with 120g icing sugar, 2-3 tbsp milk, ½ tsp vanilla, pinch salt until thick but pourable. Dip warm tops; set 10 min. Eat today."""


def validate(text: str) -> str:
    """Guard the gate: UTF-8 text of 1-1000 characters, key facts present."""
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    for needle in ("250g", "175°C/350°F", "60-75 sec", "Glaze:", "120g icing sugar"):
        assert needle in text, f"missing required detail: {needle}"
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(RECIPE + "\n")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
