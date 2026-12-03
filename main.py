"""Doomsday prediction entry for make.fun.

Writes a single-line doomsday prediction (a specific end-of-the-world
day plus a short funny reason) to entry.txt.
"""

import os

ENTRY_TEXT = (
    # Dipilih karena Valentine + putus cinta = kecocokan hari-alasan paling
    # rapat; twist Bumi patah hati lalu berhenti berputar.
    "Monday, February 14, 2028: Earth gets dumped by the Sun on "
    "Valentine's Day and, heartbroken, simply stops spinning."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
