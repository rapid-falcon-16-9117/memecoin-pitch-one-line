"""One-line memecoin pitch entry for make.fun.

Writes the final pitch (one sentence, 90-160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when the variable
is unset). Standard library only.
"""

import os
from pathlib import Path

PITCH = (
    "WENLAMBO guarantees a Lamborghini in every holder's driveway "
    "by 2030, assuming your driveway fits a Hot Wheels."
)


def main() -> None:
    # Self-check against the competition gate: one sentence, 1-160 chars.
    if not 1 <= len(PITCH) <= 160:
        raise ValueError(f"Pitch is {len(PITCH)} characters; must be 1-160.")
    if PITCH.count(".") != 1 or not PITCH.endswith("."):
        raise ValueError("Pitch must be exactly one sentence.")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(PITCH + "\n", encoding="utf-8")
    print(f"Wrote {entry_path} ({len(PITCH)} characters)")


if __name__ == "__main__":
    main()
