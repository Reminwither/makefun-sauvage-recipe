#!/usr/bin/env python3
"""Write the make.fun bounty entry text to entry.txt.

Contract:
- The entry text is exactly 941 characters (UTF-8, six lines joined by "\\n"),
  written verbatim with no trailing newline.
- The output directory is $MAKEFUN_OUTPUT_DIR when that variable is set,
  otherwise /output; the directory is created if it does not exist.
- The written file is read back and verified against the intended text and
  the exact expected length before the program reports success.

Uses only the Python standard library.
"""

import os
import sys

ENTRY_LINES = [
    "Sauvage at Home \u2014 inspired-by EDT, 30 g batch at 15%",
    "Concentrate 4.50 g: Calabrian bergamot FCF 1.35 g (30%, top); lavender 0.90 g (20%), Sichuan pepper CO2 0.45 g (10%), star anise 0.18 g (4%) (heart); ambroxan 1.44 g (32%), vanilla absolute 0.18 g (4%) (base).",
    "Ventilate, no flames. Dissolve ambroxan+vanilla in 5.00 g perfumer's alcohol 95% (hand-warm water bath), add lavender, pepper, anise, rest 10 min, bergamot last. Seal in amber glass, dark, 14 days, shake daily.",
    "Dilute with remaining 20.50 g alcohol: 4.50 g concentrate + 25.50 g alcohol = 30.00 g at 15% EDT. Rest sealed 7 days, chill 24 h, coffee-filter into spray bottle.",
    "Safety: patch-test inner elbow 24 h; alcohol flammable\u2014keep from heat/flame, ventilate; store upright, cool, dark; do not ingest; keep from children/pets; stop if irritation.",
    "Expect: bright bergamot blast, peppered lavender heart, dry ambroxan trail with only a whisper of vanilla\u2014fresh-spicy, not sweet.",
]

ENTRY_TEXT = "\n".join(ENTRY_LINES)
EXPECTED_LENGTH = 941


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)

    # Read the file back and confirm it matches the intended entry exactly.
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()

    if written != ENTRY_TEXT:
        sys.exit(
            "ERROR: %s does not match the intended entry text "
            "(read back %d characters, expected %d)"
            % (output_path, len(written), len(ENTRY_TEXT))
        )
    if len(written) != EXPECTED_LENGTH:
        sys.exit(
            "ERROR: %s is %d characters, expected exactly %d"
            % (output_path, len(written), EXPECTED_LENGTH)
        )
    if written.endswith("\n"):
        sys.exit(
            "ERROR: %s ends with a trailing newline, which is not allowed"
            % output_path
        )

    print("Wrote and verified %d characters to %s" % (len(written), output_path))


if __name__ == "__main__":
    main()
