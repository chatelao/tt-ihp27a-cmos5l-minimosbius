#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Convert Kang single-output mag/ota_n.mag into TNT dual-output mag/ota_n_tnt.mag.

Removes the internal LV inverter (XM7/XM8 at x >= 11900) and its two metal3
wires, exposes ctrl_mode[0] (switch x2) and ctrl_mode[1] (switch x3), renames
out -> outm, and exposes internal outb (y = 6071..6129) as port outp.
"""

from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def convert(src: Path, dst: Path) -> None:
    lines = src.read_text().splitlines()
    out: list[str] = []
    cur = None
    removed = 0

    for line in lines:
        if line.startswith("<< ") and line.endswith(" >>"):
            cur = line[3:-3]
            out.append(line)
            continue

        if line.startswith("rect ") and cur:
            x0, y0, x1, y1 = map(int, line.split()[1:5])
            # 1. Remove LV inverter feedback wire (x2 ctrl <- inverter output)
            if cur == "metal3" and 1465 <= y0 <= 1535 and 8400 <= x0 <= 12350 and x1 >= 12200:
                removed += 1
                continue
            # 2. Remove LV inverter input stub (x3 ctrl -> inverter input)
            if cur == "metal3" and 655 <= y0 <= 720 and 11400 <= x0 <= 11500 and x1 >= 12100:
                removed += 1
                continue
            # 3. Trim long power rails that only fed the removed inverter (keep x <= 11950)
            # Keep top VAPWR rail and its corner via2 at y < 100 intact.
            if x0 >= 11900 and 100 <= y0 < 1600 and cur != "metal3":
                removed += 1
                continue
            if cur == "metal3" and 100 <= y0 and y1 < 1600 and x0 >= 11900:
                removed += 1
                continue
            if cur == "metal3" and x1 == 12500 and y0 in (478, 528) and y1 - y0 == 10:
                out.append(f"rect {x0} {y0} 12180 {y1}")
                continue
            if cur == "metal3" and x1 == 12500 and y0 in (870, 920) and y1 - y0 == 10:
                out.append(f"rect {x0} {y0} 12440 {y1}")
                continue
            out.append(line)
            continue

        # 4. Update ports in << labels >>
        if line.startswith("rlabel ") and line.endswith(" ctrl_diode"):
            out.append(line.replace(" ctrl_diode", " ctrl_mode[1]"))
            continue
        if line.startswith("rlabel ") and line.endswith(" out"):
            out.append(line.replace(" out", " outm"))
            continue
        if line.startswith("port 10 nsew analog output"):
            out.append(line)
            # Add outp (internal outb metal2 rail y=6071..6129) and ctrl_mode[0] (switch x2)
            out.append("rlabel metal2 602 6272 658 6328 0 outp")
            out.append("port 11 nsew analog output")
            out.append("rlabel metal1 8398 666 8480 710 0 ctrl_mode[0]")
            out.append("port 12 nsew signal input")
            continue

        out.append(line)

    dst.write_text("\n".join(out) + "\n")
    print(f"Wrote {dst} (removed {removed} inverter rects)")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--src", type=Path, default=ROOT / "mag" / "ota_n.mag")
    ap.add_argument("--dst", type=Path, default=ROOT / "mag" / "ota_n_tnt.mag")
    args = ap.parse_args()
    convert(args.src, args.dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
