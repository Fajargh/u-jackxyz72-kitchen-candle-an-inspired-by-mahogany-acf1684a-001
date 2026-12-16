import os

ENTRY = """Mahogany Teakwood-inspired kitchen candle (my own blend from its public notes, not the proprietary formula)

One 70mm jar, 216g poured:
- 200g soy wax flakes
- 16g fragrance (8% load): 6g rich mahogany oil, 5g black teakwood oil, 3g dark oak oil, 2g frosted lavender oil
- Wick: 1 pre-tabbed cotton wick for a 70mm jar (CD-10/ECO-10 type, ~2g), stuck centred in the jar

1. Warm the clean jar. Melt wax in a jug in a pan of water to 75-80°C, never over direct flame.
2. Off the heat at 65°C, add all 16g oils; stir slowly 2 minutes so they bind. Keep lavender a cool whisper under the woods; add no extra.
3. At 55-60°C pour slowly down the jar side, wick held centred by a peg across the rim. Tap gently for bubbles. First burn: let the melt pool reach the edges.
4. Leave 24 hours, trim wick to 5mm, cure 7-14 days before first burn so the mahogany and teakwood throw.

Safety: burn on a heatproof surface, never unattended, and stop with 10mm of wax left.
"""

def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 980, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
