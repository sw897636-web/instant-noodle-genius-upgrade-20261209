#!/usr/bin/env python3
"""Entry for the make.fun bounty
"One Instant Noodle Pack, One Genius Upgrade"
(u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993).

Writes one sentence describing the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
One sentence, one upgrade, plain text.
"""

import os

LINE = (
    "Whisk an egg yolk with the seasoning packet and noodle water, then toss "
    "through drained noodles off the heat until it turns glossy, savory and "
    "golden, clinging to every strand."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
