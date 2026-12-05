#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry (@syukuran).

One committed BTC call (1-160 chars), written to entry.txt in
$MAKEFUN_OUTPUT_DIR, or /output when that is not set: a capitulation
squeeze to $50,200 in 36 hours as shorts get trapped.
"""
import os

LINE = (
    "BTC reclaims $46,000 today and squeezes to $50,200 in 36 hours: "
    "miner capitulation, deeply negative funding and wiped open "
    "interest trap shorts."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(f"{path}: {len(LINE)} chars")
    print(LINE)


if __name__ == "__main__":
    main()
