"""Entry for make.fun bounty: Two Hours Late, One Perfect Excuse.

Writes one short text message (under 25 words) to the boss after waking up
two hours late, to entry.txt in the output directory.
"""

import os
from pathlib import Path

EXCUSE = "Boss, my 7 a.m. alarm identified as a lullaby; "
REPARATIONS = "I'm awake, dressed, and bringing coffee as reparations."

ENTRY_TEXT = EXCUSE + REPARATIONS


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
