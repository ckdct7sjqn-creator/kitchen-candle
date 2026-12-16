"""Write the Mahogany Teakwood-inspired candle recipe to the output folder."""

import os

TEXT = """Mahogany Teakwood-Inspired Candle (one 200 g tin)
Wax: 180 g soy wax flakes + 10 g beeswax. Fragrance: 18 g (9% load) — mahogany 7 g, black teakwood 5 g, dark oak 3 g, frosted lavender 3 g. Wick: 1 braided cotton wick, 2.5 g (7 cm tin); for a 300 g jar use two 1.2 g wicks.
1. Melt both waxes in a double boiler at 75°C; stir until clear.
2. Cool to 60°C, add the fragrance blend, stir gently for 60 s.
3. Pour into a clean tin at 55°C, leaving 1 cm headspace; centre the wick.
4. Cure uncovered 7 days at room temperature before lighting.
Safety: never leave a burning candle unattended; trim the wick to 5 mm before each burn and stop at 1 cm of wax."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
