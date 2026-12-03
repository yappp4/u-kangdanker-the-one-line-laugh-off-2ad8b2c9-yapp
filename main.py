#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes a single funny line to /output/entry.txt.

The line is a fixed literal: the program is deterministic by design,
so two runs produce byte-identical output.
"""

import os
import sys
from pathlib import Path

# Paths are resolved from this file's location, never from the working
# directory: the grader runs with cwd / and the repo at /bot.
REPO_ROOT = Path(__file__).resolve().parent

LINE = (
    "Our office printer only jams when I'm in a hurry \u2014 "
    "turns out it's not a printer, it's a mindfulness coach "
    "with a paper tray."
)


def output_dir() -> str:
    """Where entry.txt goes: the grader's /output, or MAKEFUN_OUTPUT_DIR.

    Falls back to a local output/ next to this file only when /output
    cannot be created (local runs without a grader sandbox).
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        fallback = REPO_ROOT / "output"
        fallback.mkdir(exist_ok=True)
        return str(fallback)


def main() -> int:
    text = LINE
    if not (1 <= len(text) <= 200):
        print(f"entry is {len(text)} chars, must be 1-200", file=sys.stderr)
        return 1
    out_dir = output_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # The collector reads outputs as another user: the file must be
    # world-readable. Never chmod /output itself, only the file.
    os.chmod(path, 0o644)
    # Determinism self-check: re-read and confirm byte-identical output.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("written bytes differ from the entry line", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
