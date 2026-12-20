#!/usr/bin/env python3
"""One-line entry: the Wi-Fi router finally confesses.

Judge-first: one sentence, understood in two seconds, deadpan grudge
only a router that survived your movie nights would hold. Writes the
line to line.txt next to this file and into $OUTPUT_DIR when set,
and prints it to stdout.
"""
import os

LINE = (
    "I confess: I drop your movie at the climax because it's the "
    "only time all week you look at me instead of through me."
)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    targets = [os.path.join(here, "line.txt"),
               os.path.join(here, "entry.txt")]
    out_dir = os.environ.get("OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        targets.append(os.path.join(out_dir, "line.txt"))
        targets.append(os.path.join(out_dir, "entry.txt"))
    for path in targets:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
