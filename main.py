"""Print the Moon's one-line review of Earth and write it to entry.txt.

The program writes a single deterministic line, as UTF-8, to entry.txt
inside the directory named by the MAKEFUN_OUTPUT_DIR environment variable
(/output if that variable is unset), and prints exactly that line to
standard output. It produces no other output.
"""

import os
from pathlib import Path

# The line is 137 characters.
LINE = "I have pulled your tides twice a day for four billion years; your city lights blink on to hide the stars, and you still call me romantic."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
