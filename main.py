#!/usr/bin/env python3
"""Write the home-recipe entry text (stdlib only, deterministic)."""
import os
import sys

RECIPE = """540 AT HOME — original inspired-by dupe (not house formula). 10g, 18%.
Buy: Perfumer's Apprentice-type aroma chemicals, 96% perfumer's alcohol, amber bottle, 0.01g scale.
CONCENTRATE 100 drops (~5g), top→base: jasmine abs. 10% 5, Safraleine 1% in DPG 6 (saffron), ethyl maltol 10% in DPG 10 (sugar), Hedione 18, Iso E Super 34 (amberwood), ambroxan 10% in DPG 16, Cetalox 10% 2 (ambergris), fir balsam abs. 10% 4, cedarwood Atlas 4, oakmoss abs. 10% 1. Sum=100.
MIX oakmoss→jasmine; swirl 60s, rest 7d dark, shake daily.
DILUTE 1.8g concentrate+8.2g alcohol. Macerate 4wk dark/cool; shake daily wk1, weekly after. Settled: saffron not medicinal, amber-sugar drydown ≥6h on blotter. Cloudy? Chill 24h, filter once.
WEAR patch-test 24h; 2 sprays max, neck/chest. Store dark 15–22°C, use ≤12mo.
SAFETY/FAIL obey IFRA certs; oakmoss ≈0.02% (≤0.1% cap). Medicinal? Next: Safraleine 3, Iso E 37. Flat/sweet? Swap 3 ethyl-maltol drops→ambroxan. Weak wk2? Wait; cap 20%. Never wear concentrate neat."""

def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE + "\n"
    if not (1 <= len(text) <= 1000):
        print(f"entry.txt would be {len(text)} chars, gate is 1-1000", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
