#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun entry.

Writes a single short DIY perfume recipe to /output/entry.txt.
Deterministic: the same fixed text on every run.
"""
import os
import shutil
from pathlib import Path

ENTRY = """SAUVAGE AT HOME — 50 ml EDP, 20%
TOP: Calabrian bergamot 60 drops. HEART: lavender 50, Sichuan pepper 20, star anise 15. BASE: ambroxan (10% solution) 35, vanilla absolute 20. Total 200 drops = 10 ml concentrate (1 drop = 0.05 ml).
Why it works: pepper sparks the lavender, star anise bridges sweet to spice, ambroxan gives the mineral-musky drydown.
1. Into a 10 ml amber vial add base first, then heart, then top. Swirl 30 seconds.
2. Macerate 14 days in a dark cupboard at 18-22 C, swirling daily.
3. Pour into 40 ml perfumer's alcohol (96%) in a 50 ml bottle. Shake 1 minute.
4. Rest 7 more days, chill 24 h, filter through coffee paper.
SAFETY: patch-test 1 drop on your inner forearm, wait 24 h. Alcohol is flammable: no flames, mix away from heat, ventilate the room. Store in dark glass, cool, away from children. Bergamot is phototoxic: use bergaptene-free oil, and no sun on sprayed skin for 12 h."""


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Clear only the entries inside /output, never /output itself.
    # Best effort: an item owned by someone else must not kill the run.
    for item in out_dir.iterdir():
        try:
            if item.is_dir() and not item.is_symlink():
                shutil.rmtree(item)
            else:
                item.unlink()
        except OSError:
            continue
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
