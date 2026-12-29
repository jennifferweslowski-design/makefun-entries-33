"""CSV column count, exactly as the brief's scanner defines it.

Reads the only file in /input (<id>.in) and writes /output/<id>.out:
one decimal integer per input line, in order, each followed by LF.

Scanner rules (to the letter):
- A line ends at LF and nowhere else; never use splitlines().
- A double-quote toggles the in-quotes flag, except that a double-quote
  immediately followed by another double-quote while inside quotes
  consumes both as one literal quote and leaves the flag on.
- A comma while the flag is off ends a field; field count is the
  number of outside-quote commas plus one. An empty line has 1 field.
- The flag resets at the start of every line.
"""

import os
from pathlib import Path


def count_fields(line: str) -> int:
    # Fast path: with no double-quote anywhere, every comma is a boundary.
    if '"' not in line:
        return line.count(",") + 1
    commas = 0
    in_quotes = False
    i = 0
    n = len(line)
    while i < n:
        ch = line[i]
        if ch == '"':
            if in_quotes and i + 1 < n and line[i + 1] == '"':
                i += 2
                continue
            in_quotes = not in_quotes
        elif ch == "," and not in_quotes:
            commas += 1
        i += 1
    return commas + 1


def iter_lines(src: Path):
    # Stream the input line by line instead of loading the whole file.
    # Binary iteration splits only on LF, which matches the brief exactly:
    # a trailing LF ends the last line with no extra empty line after it,
    # and a final line without LF is still yielded once.
    with src.open("rb") as handle:
        for raw in handle:
            if raw.endswith(b"\n"):
                raw = raw[:-1]
            yield raw.decode("utf-8")


def main() -> None:
    in_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    inputs = sorted(p for p in in_dir.iterdir() if p.is_file())
    if not inputs:
        return
    src = inputs[0]
    stem = src.name[:-3] if src.name.endswith(".in") else src.stem
    out_dir.mkdir(parents=True, exist_ok=True)
    with (out_dir / f"{stem}.out").open("wb") as out_handle:
        for line in iter_lines(src):
            value = str(count_fields(line)) + "\n"
            out_handle.write(value.encode("utf-8"))


if __name__ == "__main__":
    main()
