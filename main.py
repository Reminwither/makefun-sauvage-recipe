#!/usr/bin/env python3
"""Write the make.fun bounty entry text to entry.txt.

The entry text is written verbatim (649 characters, no trailing newline) to
entry.txt inside the output directory. The output directory is taken from the
MAKEFUN_OUTPUT_DIR environment variable, defaulting to /output.
"""

import os

ENTRY_LINES = [
    "Sauvage at Home \u2014 DIY Eau de Toilette, 30 ml (~20%)",
    "Oils (6.0 g): Calabrian bergamot 2.0 g, lavender 1.2 g, Sichuan pepper CO2 0.4 g, star anise 0.3 g, ambroxan 0.6 g, vanilla absolute 1.5 g.",
    "Blend base first: dissolve ambroxan and vanilla in 24 ml perfumer's alcohol (95%). Add lavender, pepper and anise (heart), then bergamot (top). Stir, seal in amber glass.",
    "Macerate 4 weeks in a cool dark place, shaking weekly; chill-filter through a coffee filter.",
    "Use: 1\u20132 sprays on skin. Patch-test 24 h first. Bergamot is phototoxic \u2014 never apply before sun. Keep away from flame, store upright away from light. Do not ingest; keep from children and pets.",
]

ENTRY_TEXT = "\n".join(ENTRY_LINES)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    print("Wrote %d characters to %s" % (len(ENTRY_TEXT), output_path))


if __name__ == "__main__":
    main()
