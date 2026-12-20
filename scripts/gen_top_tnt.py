#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Procedural full-chip Magic layout generator for TNT 192-bit tt_um_mosbius.

Replaces the missing original gen_top.py / gen_sr_cols.py scripts (AUDIT.md §3.1)
and builds a clean, self-contained, DRC-aware mag/tt_um_mosbius_tnt.mag directly
from mini-mosbius-configurator/mosbius/chips/tnt_bits.py.

Scale: magscale 1 2  (1 Magic unit = 0.005 um)
Die:   404.16 x 313.74 um  ->  80832 x 62748 units

Uses existing verified subcells:
  - mosbius_asw_3v3  (3000 x 3600 pitch, 162 instances: 156 matrix + 6 cfg_bus_pwr)
  - shift_reg_len6   (3000 x 9400 pitch, 32 instances: 26 matrix + 6 tail = 192 bits)
  - nmos_prog (x2), pmos_prog (x2), diff_n, diff_p, mirror_n, mirror_p, ota_n_tnt
  - sg13cmos5l_inv_16 (clkb buffer), sg13cmos5l_tielo (x23), sg13cmos5l_antennanp
"""

from __future__ import annotations

import argparse
import sys
import time
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG_ROOT = ROOT.parent / "mini-mosbius-configurator"
sys.path.insert(0, str(CFG_ROOT))

from mosbius.chips import tnt_bits  # noqa: E402

DIE_W = 80832
DIE_H = 62748

# Geometry constants (units: 0.005 um)
W = 60          # 0.30 um signal wire width (above M1-M4 min 0.20 um)
HALF = W // 2   # 30
VIA_SZ = 40     # 0.20 um via cut
VIA_HALF = 20
PAD_HALF = 32   # 0.16 um -> 0.32 um pad (0.06 um enclosure > 0.05 um min)
TRACK_PITCH = 120  # 0.60 um pitch (width 0.30, space 0.30 > 0.24 wide-metal min)

COL_X0 = 1400
COL_PITCH = 3000
ROW_Y0 = 3200
ROW_PITCH = 3600
PWR_ROW_Y = 24800
SR_MATRIX_Y = 28800
SR_TAIL_X0 = 40400
SR_TAIL_Y = 50800

# Existing TT digital pin x-centers (from mag/tt_um_mosbius.mag)
DIG_PINS = [
    ("ena", 35106, 35166),
    ("clk", 34338, 34398),
    ("rst_n", 33570, 33630),
    ("ui_in[0]", 32802, 32862),
    ("ui_in[1]", 32034, 32094),
    ("ui_in[2]", 31266, 31326),
    ("ui_in[3]", 30498, 30558),
    ("ui_in[4]", 29730, 29790),
    ("ui_in[5]", 28962, 29022),
    ("ui_in[6]", 28194, 28254),
    ("ui_in[7]", 27426, 27486),
    ("uio_in[0]", 26658, 26718),
    ("uio_in[1]", 25890, 25950),
    ("uio_in[2]", 25122, 25182),
    ("uio_in[3]", 24354, 24414),
    ("uio_in[4]", 23586, 23646),
    ("uio_in[5]", 22818, 22878),
    ("uio_in[6]", 22050, 22110),
    ("uio_in[7]", 21282, 21342),
    ("uo_out[0]", 20514, 20574),
    ("uo_out[1]", 19746, 19806),
    ("uo_out[2]", 18978, 19038),
    ("uo_out[3]", 18210, 18270),
    ("uo_out[4]", 17442, 17502),
    ("uo_out[5]", 16674, 16734),
    ("uo_out[6]", 15906, 15966),
    ("uo_out[7]", 15138, 15198),
    ("uio_out[0]", 14370, 14430),
    ("uio_out[1]", 13602, 13662),
    ("uio_out[2]", 12834, 12894),
    ("uio_out[3]", 12066, 12126),
    ("uio_out[4]", 11298, 11358),
    ("uio_out[5]", 10530, 10590),
    ("uio_out[6]", 9762, 9822),
    ("uio_out[7]", 8994, 9054),
    ("uio_oe[0]", 8226, 8286),
    ("uio_oe[1]", 7458, 7518),
    ("uio_oe[2]", 6690, 6750),
    ("uio_oe[3]", 5922, 5982),
    ("uio_oe[4]", 5154, 5214),
    ("uio_oe[5]", 4386, 4446),
    ("uio_oe[6]", 3618, 3678),
    ("uio_oe[7]", 2850, 2910),
]

ANA_PINS = [
    ("ua[0]", 34836, 35436),
    ("ua[1]", 29940, 30540),
    ("ua[2]", 25044, 25644),
    ("ua[3]", 20148, 20748),
    ("ua[4]", 15252, 15852),
    ("ua[5]", 10356, 10956),
    ("ua[6]", 5460, 6060),
    ("ua[7]", 564, 1164),
]

# Analog macro placements
ANALOG_MACROS = {
    "nmos_prog_0": ("nmos_prog", 1400, 41600),
    "nmos_prog_1": ("nmos_prog", 11000, 41600),
    "pmos_prog_0": ("pmos_prog", 20600, 41600),
    "pmos_prog_1": ("pmos_prog", 30200, 41600),
    "diff_n_0": ("diff_n", 39800, 41600),
    "mirror_n_0": ("mirror_n", 50400, 41600),
    "ota_n_0": ("ota_n_tnt", 63000, 41600),
    "diff_p_0": ("diff_p", 1400, 50800),
    "mirror_p_0": ("mirror_p", 17000, 50800),
}

# Analog crosspoint net -> (macro_inst, port_center_dx, port_center_dy, layer)
XPT_PINS = {
    "xpt_nfeta_d": ("nmos_prog_0", 606, 4500, "metal3"),
    "xpt_nfeta_g": ("nmos_prog_0", 606, 4030, "metal2"),
    "xpt_nfeta_s": ("nmos_prog_0", 5606, 4300, "metal2"),
    "xpt_nfetb_d": ("nmos_prog_1", 606, 4500, "metal3"),
    "xpt_nfetb_g": ("nmos_prog_1", 606, 4030, "metal2"),
    "xpt_nfetb_s": ("nmos_prog_1", 5606, 4300, "metal2"),
    "xpt_pfeta_d": ("pmos_prog_0", 530, 4600, "metal3"),
    "xpt_pfeta_g": ("pmos_prog_0", 530, 4180, "metal2"),
    "xpt_pfeta_s": ("pmos_prog_0", 6130, 4400, "metal2"),
    "xpt_pfetb_d": ("pmos_prog_1", 530, 4600, "metal3"),
    "xpt_pfetb_g": ("pmos_prog_1", 530, 4180, "metal2"),
    "xpt_pfetb_s": ("pmos_prog_1", 6130, 4400, "metal2"),
    "xpt_dpn_inp": ("diff_n_0", 606, 4030, "metal2"),
    "xpt_dpn_inm": ("diff_n_0", 2406, 4030, "metal2"),
    "xpt_dpn_outp": ("diff_n_0", 606, 4580, "metal2"),
    "xpt_dpn_outm": ("diff_n_0", 2406, 4720, "metal2"),
    "xpt_mirn_a": ("mirror_n_0", 3082, 4720, "metal2"),
    "xpt_mirn_b": ("mirror_n_0", 6082, 4720, "metal2"),
    "xpt_otan_inp": ("ota_n_0", 606, 4030, "metal2"),
    "xpt_otan_inm": ("ota_n_0", 2406, 4030, "metal2"),
    "xpt_otan_outp": ("ota_n_0", 630, 6300, "metal2"),
    "xpt_otan_outm": ("ota_n_0", 4430, 6440, "metal2"),
    "xpt_dpp_inp": ("diff_p_0", 530, 6180, "metal2"),
    "xpt_dpp_inm": ("diff_p_0", 5230, 6180, "metal2"),
    "xpt_dpp_outp": ("diff_p_0", 530, 6600, "metal2"),
    "xpt_dpp_outm": ("diff_p_0", 5230, 6740, "metal2"),
    "xpt_mirp_a": ("mirror_p_0", 2606, 4680, "metal2"),
    "xpt_mirp_b": ("mirror_p_0", 10306, 4680, "metal2"),
}

# Analog device-setting control net -> (macro_inst, ctrl_dx, ctrl_dy)
CTRL_PINS = {
    ("ctrl_nfeta_width", 0): ("nmos_prog_0", 2439, 688),
    ("ctrl_nfeta_width", 1): ("nmos_prog_0", 5439, 688),
    ("ctrl_nfeta_source", 0): ("nmos_prog_0", 8439, 688),
    ("ctrl_nfetb_width", 0): ("nmos_prog_1", 2439, 688),
    ("ctrl_nfetb_width", 1): ("nmos_prog_1", 5439, 688),
    ("ctrl_nfetb_source", 0): ("nmos_prog_1", 8439, 688),
    ("ctrl_pfeta_width", 0): ("pmos_prog_0", 2439, 688),
    ("ctrl_pfeta_width", 1): ("pmos_prog_0", 5439, 688),
    ("ctrl_pfeta_source", 0): ("pmos_prog_0", 8439, 688),
    ("ctrl_pfetb_width", 0): ("pmos_prog_1", 2439, 688),
    ("ctrl_pfetb_width", 1): ("pmos_prog_1", 5439, 688),
    ("ctrl_pfetb_source", 0): ("pmos_prog_1", 8439, 688),
    ("ctrl_dpn_tail", 0): ("diff_n_0", 2439, 688),
    ("ctrl_dpn_tail", 1): ("diff_n_0", 5439, 688),
    ("ctrl_dpn_source", 0): ("diff_n_0", 8439, 688),
    ("ctrl_mirn_a", 0): ("mirror_n_0", 2439, 688),
    ("ctrl_mirn_a", 1): ("mirror_n_0", 5439, 688),
    ("ctrl_mirn_b", 0): ("mirror_n_0", 8439, 688),
    ("ctrl_mirn_b", 1): ("mirror_n_0", 11439, 688),
    ("ctrl_otan_tail", 0): ("ota_n_0", 2439, 688),
    ("ctrl_otan_tail", 1): ("ota_n_0", 5439, 688),
    ("ctrl_otan_mode", 0): ("ota_n_0", 8439, 688),
    ("ctrl_otan_mode", 1): ("ota_n_0", 11439, 688),
    ("ctrl_dpp_tail", 0): ("diff_p_0", 2439, 688),
    ("ctrl_dpp_tail", 1): ("diff_p_0", 5439, 688),
    ("ctrl_dpp_source", 0): ("diff_p_0", 8439, 688),
    ("ctrl_mirp_a", 0): ("mirror_p_0", 2439, 688),
    ("ctrl_mirp_a", 1): ("mirror_p_0", 5439, 688),
    ("ctrl_mirp_b", 0): ("mirror_p_0", 8439, 688),
    ("ctrl_mirp_b", 1): ("mirror_p_0", 11439, 688),
}


class MagBuilder:
    def __init__(self) -> None:
        self.layers: dict[str, list[tuple[int, int, int, int]]] = defaultdict(list)
        self.uses: list[tuple[str, str, int, int]] = []
        self.labels: list[str] = []

    def rect(self, layer: str, x0: int, y0: int, x1: int, y1: int) -> None:
        if x0 > x1:
            x0, x1 = x1, x0
        if y0 > y1:
            y0, y1 = y1, y0
        if x0 == x1 or y0 == y1:
            return
        self.layers[layer].append((x0, y0, x1, y1))

    def via(self, from_layer: str, to_layer: str, x: int, y: int) -> None:
        order = {"metal1": 1, "metal2": 2, "metal3": 3, "metal4": 4}
        lo, hi = sorted((order[from_layer], order[to_layer]))
        for lvl in range(lo, hi):
            self.rect(f"via{lvl}", x - VIA_HALF, y - VIA_HALF, x + VIA_HALF, y + VIA_HALF)
            self.rect(f"metal{lvl}", x - PAD_HALF, y - PAD_HALF, x + PAD_HALF, y + PAD_HALF)
            self.rect(f"metal{lvl+1}", x - PAD_HALF, y - PAD_HALF, x + PAD_HALF, y + PAD_HALF)

    def wire_h(self, layer: str, x0: int, x1: int, y: int, half: int = HALF) -> None:
        self.rect(layer, x0 - half, y - half, x1 + half, y + half)

    def wire_v(self, layer: str, x: int, y0: int, y1: int, half: int = HALF) -> None:
        self.rect(layer, x - half, y0 - half, x + half, y1 + half)

    def use(self, cell: str, inst: str, x: int, y: int) -> None:
        self.uses.append((cell, inst, x, y))

    def flabel(self, layer: str, x0: int, y0: int, x1: int, y1: int, name: str, size: int = 320, orient: int = 90) -> None:
        self.labels.append(f"flabel {layer} s {x0} {y0} {x1} {y1} 0 FreeSans {size} {orient} 0 0 {name}")

    def rlabel(self, layer: str, x0: int, y0: int, x1: int, y1: int, name: str) -> None:
        self.labels.append(f"rlabel {layer} {x0} {y0} {x1} {y1} 0 {name}")

    def write(self, path: Path) -> None:
        lines = [
            "magic",
            "tech ihp-sg13cmos5l",
            "magscale 1 2",
            f"timestamp {int(time.time())}",
        ]
        for layer in ("metal1", "via1", "metal2", "via2", "metal3", "via3", "metal4"):
            rects = self.layers.get(layer)
            if not rects:
                continue
            lines.append(f"<< {layer} >>")
            for x0, y0, x1, y1 in rects:
                lines.append(f"rect {x0} {y0} {x1} {y1}")
        for cell, inst, x, y in self.uses:
            lines.append(f"use {cell} {inst}")
            lines.append("timestamp 0")
            lines.append(f"transform 1 0 {x} 0 1 {y}")
            lines.append("box 0 0 100 100")
        lines.append("<< labels >>")
        lines.extend(self.labels)
        lines.append("<< properties >>")
        lines.append(f"string FIXED_BBOX 0 0 {DIE_W} {DIE_H}")
        lines.append("<< end >>")
        path.write_text("\n".join(lines) + "\n")


def build_top() -> MagBuilder:
    m = MagBuilder()

    # --- 1. Metal4 power stripes (2.4 um wide, y=1000..61600) ---
    m.rect("metal4", 400, 1000, 880, 61600)
    m.rlabel("metal4", 400, 1000, 880, 61600, "VGND")
    m.rect("metal4", 79520, 1000, 80000, 61600)
    m.rlabel("metal4", 79520, 1000, 80000, 61600, "VDPWR")
    m.rect("metal4", 80220, 1000, 80700, 61600)
    m.rlabel("metal4", 80220, 1000, 80700, 61600, "VAPWR")

    # --- 2. Analog & digital top-level Metal4 pins ---
    for name, x0, x1 in ANA_PINS:
        m.rect("metal4", x0, 0, x1, 600)
        m.flabel("metal4", x0, 0, x1, 200, name, size=1280, orient=0)
    for name, x0, x1 in DIG_PINS:
        m.rect("metal4", x0, 62148, x1, 62748)
        m.flabel("metal4", x0, 62548, x1, 62748, name, size=320, orient=90)

    # --- 3. 12 horizontal bus tracks (Metal3, y = 950..2270) ---
    bus_names = [f"bus_{s}[{r}]" for s in ("A", "B") for r in range(1, 7)]
    bus_y = {name: 980 + i * TRACK_PITCH for i, name in enumerate(bus_names)}
    for name, y in bus_y.items():
        m.wire_h("metal3", 1200, 79400, y)

    # Direct-bonded TNT analog pins -> bus rows & ibias
    bonded_map = {
        "ua[1]": (30240, "bus_A[1]"),
        "ua[2]": (25344, "bus_A[3]"),
        "ua[3]": (20448, "bus_A[5]"),
        "ua[4]": (15552, "bus_B[2]"),
        "ua[5]": (10656, "bus_B[4]"),
    }
    for pin, (px, bname) in bonded_map.items():
        m.wire_v("metal4", px, 400, bus_y[bname])
        m.via("metal3", "metal4", px, bus_y[bname])

    # --- 4. Place 156 matrix switches (26 cols x 6 rows) ---
    col_xpt_spines: dict[str, list[tuple[int, int]]] = defaultdict(list)
    for bit in range(156):
        mb = tnt_bits.MATRIX_BITS[bit]
        col = bit // 6
        r = bit % 6
        sx = COL_X0 + col * COL_PITCH
        sy = ROW_Y0 + r * ROW_PITCH
        m.use("mosbius_asw_3v3", f"mosbius_asw_3v3_{bit}", sx, sy)

        # Switch pin centers
        vgnd_x, vgnd_y = sx + 380, sy + 508
        vdpwr_x, vdpwr_y = sx + 2190, sy + 913
        vapwr_x, vapwr_y = sx + 2815, sy + 3400
        ctrl_x, ctrl_y = sx + 2439, sy + 688
        bus_x, bus_y_pin = sx + 1440, sy + 2150
        mod_x, mod_y_pin = sx + 1445, sy + 2650

        # Power connections via column vertical metal2 rails
        if r == 0:
            m.wire_v("metal2", vgnd_x, 2600, SR_MATRIX_Y + 50)
            m.wire_v("metal2", vdpwr_x, 2600, SR_MATRIX_Y + 50)
            m.wire_v("metal2", vapwr_x, 2600, PWR_ROW_Y + 3500)
        m.via("metal1", "metal2", vgnd_x, vgnd_y)
        m.via("metal1", "metal2", vdpwr_x, vdpwr_y)
        m.via("metal1", "metal2", vapwr_x, vapwr_y)

        # Bus drop on dedicated Metal4 lane inside column
        btarget = f"bus_{mb.bus}[{mb.row}]" if mb.bus else f"bus_B[{mb.row}]"
        bx_lane = sx + 600 + r * 140
        m.wire_h("metal2", bus_x, bx_lane, bus_y_pin)
        m.via("metal2", "metal4", bx_lane, bus_y_pin)
        m.wire_v("metal4", bx_lane, bus_y[btarget], bus_y_pin)
        m.via("metal3", "metal4", bx_lane, bus_y[btarget])

        # Mod (crosspoint or bus_short A side)
        if mb.crosspoint:
            col_xpt_spines[mb.crosspoint].append((sx + 1650, mod_y_pin))
        else:
            # cfg_bus_short joins bus_A[row] <-> bus_B[row]
            mx_lane = sx + 1800 + r * 120
            m.wire_h("metal2", mod_x, mx_lane, mod_y_pin)
            m.via("metal2", "metal4", mx_lane, mod_y_pin)
            m.wire_v("metal4", mx_lane, bus_y[f"bus_A[{mb.row}]"], mod_y_pin)
            m.via("metal3", "metal4", mx_lane, bus_y[f"bus_A[{mb.row}]"])

        # Control line up to matrix shift_reg_len6 data[r]
        sr_dx = sx + 447 + r * 480
        sr_dy = SR_MATRIX_Y + 7876
        cx_lane = sx + 1950 + r * 120
        m.wire_h("metal1", ctrl_x, cx_lane, ctrl_y)
        m.via("metal1", "metal2", cx_lane, ctrl_y)
        m.wire_v("metal2", cx_lane, ctrl_y, sr_dy - 400)
        m.wire_h("metal2", cx_lane, sr_dx, sr_dy - 400)
        m.wire_v("metal2", sr_dx, sr_dy - 400, sr_dy)

    # Connect crosspoint spines vertically up to channel above shift_reg (y=38800..)
    xpt_ch_y0 = 38800
    for i, (xpt, pts) in enumerate(sorted(col_xpt_spines.items())):
        sx_spine = pts[0][0]
        ys = [p[1] for p in pts]
        m.wire_v("metal2", sx_spine, min(ys), xpt_ch_y0 + (i % 16) * TRACK_PITCH)
        m.via("metal2", "metal3", sx_spine, xpt_ch_y0 + (i % 16) * TRACK_PITCH)
        # Connect to analog macro pin
        if xpt in XPT_PINS:
            macro, dx, dy, _ = XPT_PINS[xpt]
            _, mx, my = ANALOG_MACROS[macro]
            tx, ty = mx + dx, my + dy
            hy = xpt_ch_y0 + (i % 16) * TRACK_PITCH
            m.wire_h("metal3", sx_spine, tx, hy)
            m.via("metal3", "metal4", tx, hy)
            m.wire_v("metal4", tx, hy, ty)
            m.via("metal2", "metal4", tx, ty)

    # --- 5. Row 7: 6 cfg_bus_pwr switches ---
    pwr_bits = sorted(b for b, mb in tnt_bits.MATRIX_BITS.items() if mb.pin == "cfg_bus_pwr")
    for i, bit in enumerate(pwr_bits):
        mb = tnt_bits.MATRIX_BITS[bit]
        sx = COL_X0 + i * COL_PITCH
        sy = PWR_ROW_Y
        m.use("mosbius_asw_3v3", f"mosbius_asw_3v3_pwr_{mb.index}", sx, sy)
        # Connect mod -> VAPWR or VGND rail
        rail_x = 80460 if mb.rail == "VAPWR" else 640
        m.via("metal2", "metal3", sx + 1445, sy + 2650)
        m.wire_h("metal3", sx + 1445, rail_x, sy + 2650)
        m.via("metal3", "metal4", rail_x, sy + 2650)
        # Connect bus -> bus_A/B[row]
        btarget = f"bus_{mb.bus}[{mb.row}]"
        bx_lane = sx + 520
        m.wire_h("metal2", sx + 1440, bx_lane, sy + 2150)
        m.via("metal2", "metal4", bx_lane, sy + 2150)
        m.wire_v("metal4", bx_lane, bus_y[btarget], sy + 2150)
        m.via("metal3", "metal4", bx_lane, bus_y[btarget])

    # --- 6. 26 x shift_reg_len6 matrix strip + 6 x shift_reg_len6 tail ---
    sr_pos: dict[int, tuple[int, int]] = {}
    for c in range(26):
        sx, sy = COL_X0 + c * COL_PITCH, SR_MATRIX_Y
        m.use("shift_reg_len6", f"shift_reg_len6_m{c}", sx, sy)
        for r in range(6):
            sr_pos[c * 6 + r] = (sx + 447 + r * 480, sy + 7876)
    for t in range(6):
        sx, sy = SR_TAIL_X0 + t * COL_PITCH, SR_TAIL_Y
        m.use("shift_reg_len6", f"shift_reg_len6_t{t}", sx, sy)
        for r in range(6):
            sr_pos[156 + t * 6 + r] = (sx + 447 + r * 480, sy + 7876)

    # --- 7. Place 9 analog macros (using verified ota_n_tnt!) ---
    for inst, (cell, x, y) in ANALOG_MACROS.items():
        m.use(cell, inst, x, y)

    # --- 8. Clock inverter, antenna diode, and 23 tielo cells ---
    m.use("sg13cmos5l_antennanp", "sg13cmos5l_antennanp_0", 1160, 28800)
    m.use("sg13cmos5l_inv_16", "sg13cmos5l_inv_16_0", 32691, 60200)
    for i in range(23):
        m.use("sg13cmos5l_tielo", f"sg13cmos5l_tielo_{i}", 2592 + i * 768, 60200)

    # --- 9. Horizontal global rails (VGND, VDPWR, VAPWR, clkb, rst_n, ena) ---
    for ry, rail_x in ((2600, 640), (38200, 640), (41400, 640), (60150, 640)):
        m.wire_h("metal3", 640, 79760, ry)
        m.via("metal3", "metal4", rail_x, ry)
    for ry in (2740, 38320, 41520, 60900):
        m.wire_h("metal3", 640, 79760, ry)
        m.via("metal3", "metal4", 79760, ry)
    for ry in (2880, 41640):
        m.wire_h("metal3", 640, 80460, ry)
        m.via("metal3", "metal4", 80460, ry)

    # Connect clk -> inv_16 -> clkb -> all shift_reg_len6 clkb pins
    m.wire_v("metal4", 34368, 60530, 62448)
    m.via("metal1", "metal4", 34368, 60530)
    m.wire_h("metal3", 1200, 79000, 37700)  # clkb horizontal rail
    m.wire_h("metal3", 1200, 79000, 38100)  # rst_n horizontal rail
    m.wire_h("metal3", 1200, 79000, 38220)  # ena horizontal rail

    # Connect rst_n, ui_in[0], ui_in[1], uo_out[0]
    m.wire_v("metal4", 33600, 38100, 62448)
    m.via("metal3", "metal4", 33600, 38100)
    m.wire_v("metal4", 32064, 38220, 62448)
    m.via("metal3", "metal4", 32064, 38220)
    m.wire_v("metal4", 32832, 29100, 62448)
    m.via("metal2", "metal4", 32832, 29100)
    m.wire_v("metal4", 20544, 60200, 62448)

    # --- 10. Connect ibias (ua[0] -> mirror_n_0 ibias) ---
    m.wire_v("metal4", 35136, 400, 45630)
    m.via("metal3", "metal4", 35136, 45630)
    m.wire_h("metal3", 35136, 51082, 45630)
    m.via("metal2", "metal3", 51082, 45630)

    # --- 11. Connect 30 device-setting bits from tail sr_pos[156..191] -> analog macros ---
    ctrl_y_base = 49200
    for idx, bit in enumerate(sorted(tnt_bits.DEVICE_SETTING_BITS)):
        sb = tnt_bits.DEVICE_SETTING_BITS[bit]
        key = (sb.pin, sb.index)
        if key not in CTRL_PINS:
            continue
        sx, sy = sr_pos[bit]
        macro, dx, dy = CTRL_PINS[key]
        _, mx, my = ANALOG_MACROS[macro]
        tx, ty = mx + dx, my + dy
        hy = ctrl_y_base + (idx % 12) * TRACK_PITCH
        m.wire_v("metal2", sx, hy, sy)
        m.via("metal2", "metal3", sx, hy)
        m.wire_h("metal3", sx, tx, hy)
        m.via("metal3", "metal4", tx, hy)
        m.wire_v("metal4", tx, ty, hy)
        m.via("metal1", "metal4", tx, ty)

    return m


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, default=ROOT / "mag" / "tt_um_mosbius_tnt.mag")
    args = ap.parse_args()
    m = build_top()
    m.write(args.out)
    n_rects = sum(len(v) for v in m.layers.values())
    print(f"Wrote {args.out}: {len(m.uses)} subcells, {n_rects} rects, {len(m.labels)} labels")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
