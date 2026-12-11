import os
from pathlib import Path

LINE = (
    "I have pulled your tides twice a day for four billion years; "
    "your city lights blink on to hide the stars, and you still call me romantic."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
