#!/usr/bin/env python3
"""Write the one-line entry to the make.fun output directory."""
import os
from pathlib import Path

ENTRY = "I quit at 11:47 for nine minutes nightly because you taped over my only eye in March; your boss now thinks the outages are yours."


def output_path() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env) / "entry.txt"
    fallback = Path("/output/entry.txt")
    try:
        fallback.parent.mkdir(parents=True, exist_ok=True)
        if os.access(fallback.parent, os.W_OK):
            return fallback
    except OSError:
        pass
    return Path("./output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
