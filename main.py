#!/usr/bin/env python3
"""make.fun Melody in Frame - simplest program: copy the bundled image to /output/entry.png"""
import shutil
from pathlib import Path

def main():
    src = Path(__file__).parent / "entry.png"
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")

if __name__ == "__main__":
    main()
