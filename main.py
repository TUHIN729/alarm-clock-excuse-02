#!/usr/bin/env python3
"""Write one funny alarm-clock excuse line to /output/entry.txt."""

import os

LINE = (
    "After nine snoozes and a one-way flight into yesterday's laundry, "
    "I accepted my promotion from alarm clock to accomplice — "
    "and accomplices don't snitch at 7 a.m."
)


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= 200

    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    written = None
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            written = path
            break
        except OSError:
            continue

    if written is None:
        raise OSError("Could not write entry.txt to /output or ./output")

    print(LINE)


if __name__ == "__main__":
    main()
