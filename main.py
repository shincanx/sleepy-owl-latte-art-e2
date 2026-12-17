"""Sleepy Owl Latte Art entry.

Copies the bundled entry.png (a tiny sleepy owl barista pouring steamed
milk into an oversized ceramic mug, revealing a hilariously crooked,
floppy foam heart) to the make.fun output directory.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not source.is_file():
        raise FileNotFoundError(f"bundled image missing: {source}")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
