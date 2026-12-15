# SPDX-License-Identifier: MIT
"""Write the one-line late excuse for the make.fun competition."""

from pathlib import Path

LINE = (
    "At 8:06 a pigeon eyed my croissant like a tax auditor, "
    "and nobody walks out mid-audit."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text, "entry must not be only whitespace"
    assert "\n" not in text, "entry must be one line"
    output = Path("/output/entry.txt")
    try:
        if output.parent.is_dir():
            output.write_text(text, encoding="utf-8")
            return
    except OSError:
        pass
    Path("entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
