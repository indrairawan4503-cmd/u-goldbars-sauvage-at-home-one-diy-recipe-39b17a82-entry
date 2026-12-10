#!/usr/bin/env python3
"""Sauvage at Home: one DIY recipe (variant A — drop-count EDP).

Writes the recipe to /output/entry.txt first (deterministic, byte-identical
on every run). A copy next to this file is attempted only in try/except,
because the grader may mount the repo read-only.
"""

import os

RECIPE = """SAUVAGE AT HOME — 30 ml Eau de Parfum at 20% (inspired-by, not the commercial formula)

CONCENTRATE — 120 drops total (1 ml = 20 drops; 6 ml):
Top: Calabrian bergamot 36 drops — bright citrus opening.
Heart: Sichuan pepper 18, lavender 24, star anise 6 drops — peppered lavender heart.
Base: ambroxan 24, vanilla 12 drops — amber-woody base. 36 + 48 + 36 = 120 drops.

1. In a dark glass bottle, mix base first (ambroxan, vanilla), then the heart, then bergamot last to keep the top note fresh.
2. Seal, macerate 21 days cool and dark; shake daily.
3. Add 24 ml perfumer's alcohol (96% ethanol): 6 ml concentrate + 24 ml alcohol = 30 ml at 20%. Rest 48 hours, filter through a coffee filter into a dark glass spray bottle, and label it.

SAFETY: patch test first — one diluted drop on the inner forearm; wait 24 hours. Ethanol is highly flammable: no flame, spark, or heat nearby. Mix in a ventilated room. Store cool and dark, away from children. Never spray near eyes or open flame."""


def self_check():
    """Gate pass: recipe must be 1-1000 chars and name every required note."""
    assert 1 <= len(RECIPE) <= 1000, "recipe out of gate range: %d chars" % len(RECIPE)
    for note in ("bergamot", "Sichuan pepper", "lavender", "star anise",
                 "ambroxan", "vanilla"):
        assert note in RECIPE, "missing note: %s" % note
    for safety in ("patch test", "flammable", "ventilated", "Store cool"):
        assert safety in RECIPE, "missing safety note: %s" % safety
    assert "21 days" in RECIPE and "20%" in RECIPE, "missing maceration/dilution"


def main():
    self_check()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
                  "w", encoding="utf-8", newline="\n") as f:
            f.write(RECIPE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
