"""Write one funny Monday-morning excuse line to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: Monday hid my alarm, locked my keys in the fridge, "
    "and drank my patience straight from the carton."
)


def check_line(text: str) -> None:
    # The gate allows 1-160 characters on a single line.
    assert 1 <= len(text) <= 160, "line must be 1 to 160 characters"
    assert "\n" not in text and text == text.strip(), "one clean line"
    # The brief's disaster is the missing alarm, so the line must name it.
    assert "alarm" in text.lower(), "line must mention the alarm"


def main() -> None:
    check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
