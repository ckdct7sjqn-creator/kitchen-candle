"""Write the Mahogany Teakwood-inspired candle recipe to the output folder."""

import os

TEXT = """MAHOGANY TEAKWOOD-INSPIRED TIN CANDLE — 208.8 g, 7 cm tin, from its public notes
Notes: rich mahogany, black teakwood, dark oak, frosted lavender. Lavender lifts the top, mahogany and teakwood carry the heart, dark oak anchors the base.
Blend 18 g = 9.5% of wax: mahogany 40% 7.2 g · black teakwood 25% 4.5 g · dark oak 15% 2.7 g · frosted lavender 20% 3.6 g.
Wax: 180 g soy flakes + 10 g beeswax (190 g). Wick: 1 braided cotton wick, 0.8 g, 15 cm; trim to 5 mm.
Steps:
1. Melt the waxes in a double boiler to 82°C; stir 30 s.
2. Cool to 62°C; add the 18 g blend; stir 30 s.
3. Pour into the 7 cm tin at 57°C; leave 10 mm headspace; centre the wick.
4. Cure 7 days (168 h) at 20–22°C.
Safety: first burn 2 h until the melt pool reaches the rim; never burn unattended; stop at 10 mm wax."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
