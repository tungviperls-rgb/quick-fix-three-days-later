#!/usr/bin/env python3
"""Write the one-line status entry for the make.fun competition."""

import os
import stat
from pathlib import Path

ENTRY = (
    "Quick fix complete! I asked myself for a second opinion, we unanimously "
    "chose a Rust rewrite, and three days later the CSS typo is memory-safe."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
