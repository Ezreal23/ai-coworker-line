#!/usr/bin/env python3
"""Write the one-line entry for the AI Coworker One-Liner Sprint."""

import os
from pathlib import Path

LINE = "My AI coworker does my job in 30 seconds, then spends three hours apologizing for the tone of its commit message."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    raw = entry_path.read_bytes()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert text.endswith("\n") and not text.endswith("\n\n"), "must end with exactly one newline"
    line = text[:-1]
    assert "\n" not in line and "\r" not in line, "must be a single line"
    assert 1 <= len(line) <= 120, f"line must be 1-120 characters, got {len(line)}"
    assert line == LINE
    print(f"OK {len(line)} chars: {line}")


if __name__ == "__main__":
    main()
