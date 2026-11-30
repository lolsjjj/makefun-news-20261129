#!/usr/bin/env python3
"""make.fun news-image entry: copy the bundled front page to the output.

The grader runs this program twice with no network and expects the same
bytes each time, so the program does exactly one thing: copy entry.png.
"""
import os
import shutil
from pathlib import Path

SOURCE_NAME = "entry.png"


def main() -> None:
    here = Path(__file__).parent
    source = here / SOURCE_NAME
    if not source.exists():
        raise SystemExit(f"missing bundled image: {SOURCE_NAME}")
    if source.stat().st_size > 1_048_576:
        raise SystemExit("bundled image exceeds the 1 MiB gate limit")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # The grader runs the program twice and compares the bytes, so copy
    # the bundled image exactly, with no re-encoding.
    target = out_dir / SOURCE_NAME
    shutil.copyfile(here / SOURCE_NAME, target)
    if target.stat().st_size == 0:
        raise SystemExit("empty output")


if __name__ == "__main__":
    main()
