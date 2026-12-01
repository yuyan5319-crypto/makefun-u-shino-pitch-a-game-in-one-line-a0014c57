"""Pitch a Game in One Line — entry program.

Writes a single original game pitch line to <MAKEFUN_OUTPUT_DIR>/entry.txt.
The line must be exactly one line of 1-140 characters.
"""

import os

PITCH = (
    "In Hired Tears, you're a mourner for hire at strangers' funerals "
    "\u2014 improvise one wrong detail and the dead sit up to correct you."
)


def main() -> None:
    line = PITCH.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("pitch must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"pitch is {len(line)} characters, must be 1-140")
    if not line.strip():
        raise ValueError("pitch must not be only whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)

    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("written entry.txt does not match the pitch")
    print(f"Wrote {len(line)} characters to {out_path}")


if __name__ == "__main__":
    main()
