"""Write the late-excuse entry to the output directory.

Reads entry.txt next to this script and copies it verbatim to
$MAKEFUN_OUTPUT_DIR/entry.txt (defaults to ./output/entry.txt).
Standard library only.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    text = source.read_text(encoding="utf-8").strip()
    if not text or len(text) > 199:
        raise SystemExit("entry.txt must be 1-199 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.txt")


if __name__ == "__main__":
    main()
