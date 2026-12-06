"""Entry for make.fun bounty: The Worst Sentence in a Code Review.

Writes one line (128 characters) to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import hashlib
import pathlib

LINE = "I approved your 2,000-line payments PR without reading it \u2014 the only comment was 'trust me', and the demo starts in ten minutes."

OUTPUT = pathlib.Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")
    data = OUTPUT.read_bytes()
    print(f"wrote {OUTPUT} ({len(data)} bytes)")
    print(f"sha256 {hashlib.sha256(data).hexdigest()}")
    print(f"chars {len(LINE)}")


if __name__ == "__main__":
    main()
