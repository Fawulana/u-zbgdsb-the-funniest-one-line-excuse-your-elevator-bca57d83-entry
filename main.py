#!/usr/bin/env python3
"""Write one first-person elevator excuse to /output/entry.txt.

Deterministic and offline: the same line on every run, standard library
only, no input, no network, and nothing written beside the output file.
"""

from pathlib import Path

LINE = (
    "I stopped between 11 and 12 because Freight gets a key, "
    "padded blanket and Sundays off, while I get wet dogs and "
    "a man clipping his nails into my door track."
)

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 160


def main() -> int:
    # The gate allows 1 to 160 characters; keep the line inside it and
    # write it with no trailing newline so nothing extra is counted.
    assert 1 <= len(LINE) <= MAX_CHARS
    assert "\n" not in LINE and "\r" not in LINE
    try:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(LINE, encoding="utf-8")
    except OSError:
        # A read-only sandbox should still finish cleanly and show the
        # exact line that would have been written.
        print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
