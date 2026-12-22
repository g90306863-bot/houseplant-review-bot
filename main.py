import os
from pathlib import Path


ENTRY = "Your guest watered me once and earned a spot bonus; you watered me after the leaves resigned, which is below expectations."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
