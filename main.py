"""make.fun entry: The Most Honest Warning Label for Humans.

Writes the one-line warning label to entry.txt.
"""

import os
from pathlib import Path

# One line: a warning label for a human being.
# One line, 132 characters and 20 words, within the 1-180 character and 25-word limits.
# Entry is 132 chars of a 180-char limit; entry.txt has no trailing newline.
# Verified 2026-12-03: run exits 0, entry.txt byte-exact, no trailing newline.
LINE = "WARNING: Contains one human. Runs on caffeine and deadlines, overheats under small talk, and will restart without saving if ignored."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
