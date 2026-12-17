"""Entry for make.fun bounty: Two Hours Late, One Perfect Excuse.

Writes one short text message (under 25 words) to the boss after waking up
two hours late, to entry.txt in the output directory.
"""

import os
from pathlib import Path

LULLABY_EXCUSE = "Boss, my 7 a.m. alarm identified as a lullaby; "
COFFEE_REPARATIONS = "I'm awake, dressed, and bringing coffee as reparations."

PARTS = (LULLABY_EXCUSE, COFFEE_REPARATIONS)


def build_entry_text() -> str:
    """Assemble the boss text from excuse and reparations."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
