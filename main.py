"""Write the stored one-liner to the grader output directory."""
import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    text = source.read_text(encoding="utf-8")
    if not 1 <= len(text.strip()) <= 179 or "\n" in text.strip():
        raise ValueError("entry must be one line of 1-179 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    shutil.copyfile(source, target)
    if target.read_bytes() != source.read_bytes():
        raise IOError("written entry does not match stored entry")


if __name__ == "__main__":
    main()
