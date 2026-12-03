#!/usr/bin/env python3
"""The artwork is entry.png beside this file: a one-page newspaper front
page summing up Thursday 3 December 2026 in six stories (Kim visits
Tianjin as his first state visit to China ends; Bougainville's
independence bid rejected by PNG parliament; India's delimitation bill
moves to the Rajya Sabha; Oxford names 'slopaganda' Word of the Year;
ISRO's GSLV-F18 launches NVS-03; India-New Zealand Test drawn 0-0).
Standard library only, no network, deterministic: the same bytes are
written on every run.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The gate reads exactly the bytes written: refuse a partial copy.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("entry.png copy incomplete")


if __name__ == "__main__":
    main()
