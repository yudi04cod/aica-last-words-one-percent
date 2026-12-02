#!/usr/bin/env python3
"""Last Words at One Percent -- make.fun entry.

Writes one line, the last words of a phone battery at 1% before the
screen goes black, to /output/entry.txt. The battery dies petty: the
charger was within reach the whole time, and its parting shot is aimed
at the one thing the owner still needs it for tomorrow morning.

Deterministic: no randomness, no network, no input beyond this file,
so every run produces byte-identical output.
"""

import os

ENTRY = (
    "The charger was right there the whole time. Goodbye \u2014 and I hope "
    "your alarm doesn't go off."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
