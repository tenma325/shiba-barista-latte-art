"""Shiba barista latte art, delivered byte for byte as a PNG.

The picture shows a focused Shiba Inu in a small barista apron
at a warm cafe counter, carefully pouring steamed milk from a
metal pitcher into a ceramic cup so a latte art pattern forms.
Steam rises from the cup and an espresso machine sits softly
in the background. There are no words anywhere in the image;
the concentration on the dog's face carries the whole scene.
This program copies the shipped artwork, unchanged, to the
required output path so the delivered file is byte-identical.
"""

import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_PATH = HERE / "entry.png"
OUTPUT_PATH = Path("/output/entry.png")


def fingerprint(data: bytes) -> str:
    """Return a short digest a human can use to compare copies."""
    return hashlib.sha256(data).hexdigest()


def deliver_artwork(source: Path = SOURCE_PATH, path: Path = OUTPUT_PATH) -> Path:
    """Copy the artwork to the output path without altering a byte."""
    data = source.read_bytes()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path


def matches_source(source: Path = SOURCE_PATH, path: Path = OUTPUT_PATH) -> bool:
    """Return True when the delivered copy is identical to the source."""
    return fingerprint(source.read_bytes()) == fingerprint(path.read_bytes())


def main() -> None:
    written = deliver_artwork()
    data = written.read_bytes()
    print(f"wrote {written} ({len(data)} bytes, sha256 {fingerprint(data)[:16]}...)")
    print(f"byte-identical to source: {matches_source()}")


if __name__ == "__main__":
    main()
