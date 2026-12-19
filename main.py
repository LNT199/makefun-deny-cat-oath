#!/usr/bin/env python3
"""Write the cat oath picture to /output/entry.png."""

import shutil
from pathlib import Path


MAX_BYTES = 1024 * 1024  # 1 MiB limit for the judged picture


def main() -> None:
    source = Path(__file__).resolve().parent / "oath-on-tuna.jpg"
    destination = Path("/output/entry.png")
    if not source.is_file():
        raise SystemExit(f"Missing picture beside main.py: {source}")
    size = source.stat().st_size
    if size == 0 or size > MAX_BYTES:
        raise SystemExit(f"Picture must be between 1 byte and 1 MiB, got {size} bytes")
    with source.open("rb") as handle:
        header = handle.read(3)
    if header[:2] != b"\xff\xd8" and header != b"\x89PN":
        raise SystemExit("Picture must contain JPEG or PNG data")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    written = destination.stat().st_size
    if written != size:
        raise SystemExit(f"Copy mismatch: source {size} bytes, wrote {written} bytes")
    print(f"Cat oath ready: wrote {destination} ({written} bytes)")


if __name__ == "__main__":
    main()
