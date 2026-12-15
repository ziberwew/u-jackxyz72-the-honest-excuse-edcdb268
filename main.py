#!/usr/bin/env python3
"""The Honest Excuse: write the one-line excuse to /output/entry.txt.

Stdlib only, no network, no writes outside the output directory, so the
sandbox grade run (python3 -P -s /bot/main.py, repo read-only) cannot fail
on a missing dependency or a read-only path.
"""
import os

# The line was picked by five internal tournament rounds under the
# bounty's published judge brief (boss-acceptable first, then funny,
# honest, relatable, one line). The winning mechanism: doing twice the
# work to avoid asking one small question. It is kept short on purpose:
# the ranking tie-break goes to the smaller text.
EXCUSE = (
    "Sorry it's late \u2014 I typed \"Which version?\" "
    "then deleted it and wrote both."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    print(f"wrote {path} ({len(EXCUSE)} chars)")


if __name__ == "__main__":
    main()
