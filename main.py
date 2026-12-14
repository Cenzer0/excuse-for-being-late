"""One Line: The Funniest Excuse for Being Late — entry.

Writes a single-line excuse to entry.txt inside $MAKEFUN_OUTPUT_DIR
(default /output). Deterministic, standard library only.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late; I was held hostage in my own driveway by a "
    "neighbor whose 'quick question' had a sequel."
)


def main() -> None:
    # Gate: one line of UTF-8 text, 1 to 200 characters, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, limit is 200"
    assert LINE.strip(), "entry must not be only whitespace"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
