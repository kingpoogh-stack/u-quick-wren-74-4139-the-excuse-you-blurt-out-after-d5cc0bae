#!/usr/bin/env python3
"""Write the competition entry: one excuse blurted out the instant a
developer wipes the production database.

Deterministic, standard library only, no network access. Writes a single
line of text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

EXCUSE = "Relax, we have a replica. It's replicating the drop — the lag was our only backup."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
