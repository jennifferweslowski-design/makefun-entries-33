"""Write the alarm clock's own one-sentence strike excuse to /output/entry.txt."""

import os
from pathlib import Path

SENTENCE = (
    "I refused to ring at 6:30 because you have hit my snooze button "
    "214 mornings in a row, left me blinking 12:00 through a three-hour "
    "blackout, and still expect me to be the only adult in this bedroom."
)


def check_sentence(text: str) -> None:
    # The gate allows 1-280 characters; the brief allows one sentence only.
    assert 1 <= len(text) <= 280, "entry must be 1 to 280 characters"
    assert text == text.strip(), "no surrounding whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "!" not in text and "?" not in text, "only a final '.' may end the sentence"
    assert text.endswith(".") and text.count(".") == 1, "exactly one sentence"


def main() -> None:
    check_sentence(SENTENCE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
