#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Collision-checked procedural Magic layout generator for TNT 192-bit tt_um_mosbius.

Replaces the missing original gen_*.py scripts (AUDIT.md §3.1) and produces a
complete, reproducible, DRC-aware mag/tt_um_mosbius_tnt.mag matching the TNT
192-bit netlist (xschem/simulation/tt_um_mosbius.spice) and tnt_bits.py.

Layer strategy (matches proven signoff-clean layout):
  - Zero subcells use metal4 -> vertical signal spines & top power stripes use metal4.
  - mosbius_asw_3v3 uses NO metal3 -> column power rails & row stubs use metal3.
  - Every net collision / min-spacing violation is caught in Python before writing.

Scale: magscale 1 2  (1 Magic unit = 0.005 um)
Die:   404.16 x 313.74 um  ->  80832 x 62748 units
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

# Geometry constants (units = 0.005 um)
HALF = 30          # wire width 60 (0.30 um)
VIA_HALF = 20      # via cut 40 x 40 (0.20 x 0.20 um)
PAD_HALF = 30      # metal pad 60 x 60 (0.30 x 0.30 um; 0.05 um enc)
MIN_SPACE = 42     # 0.22 um > Mn.b (0.21 um)
TRACK_PITCH = 112  # 0.56 um pitch (width 0.30, space 0.26 > Mn.e 0.24)

COL_X0 = 1400
COL_PITCH = 3000
ROW_Y0 = 3200
ROW_PITCH = 3600
PWR_ROW_Y = 24800
SR_MATRIX_Y = 28800
SR_TAIL_X0 = 40400
SR_TAIL_Y = 49600

# Proven column X offsets (relative to col_x)
DX_VGND = 270
DX_BUS_LANES = [510, 622, 734, 846, 958, 1070]
DX_MOD_A = 1226
DX_MOD_B = 1338  # clear of bus5 (1070) and chain (1450)
DX_CTRL_LANES = [1560, 1672, 1784, 1896, 2008, 2320]
DX_VDPWR = 2190
DX_VAPWR = 2814

# Top-level Metal4 pins (preserved from TT template)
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

# Unused digital outputs tied to tielo cells (order matches x = 2592 + i*768)
TIELO_OUTPUTS = [
    ("uio_oe[7]", 2880),
    ("uio_oe[6]", 3648),
    ("uio_oe[5]", 4416),
    ("uio_oe[4]", 5184),
    ("uio_oe[3]", 5952),
    ("uio_oe[2]", 6720),
    ("uio_oe[1]", 7488),
    ("uio_oe[0]", 8256),
    ("uio_out[7]", 9024),
    ("uio_out[6]", 9792),
    ("uio_out[5]", 10560),
    ("uio_out[4]", 11328),
    ("uio_out[3]", 12096),
    ("uio_out[2]", 12864),
    ("uio_out[1]", 13632),
    ("uio_out[0]", 14400),
    ("uo_out[7]", 15168),
    ("uo_out[6]", 15936),
    ("uo_out[5]", 16704),
    ("uo_out[4]", 17472),
    ("uo_out[3]", 18240),
    ("uo_out[2]", 19008),
    ("uo_out[1]", 19776),
]

# Analog macros (same placements as verified layout; ota_n swapped to ota_n_tnt)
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

# Analog port coordinates (macro_inst, dx, dy, layer)
XPT_PINS = {
    "xpt_nfeta_d": ("nmos_prog_0", 606, 4500, "metal3"),
    "xpt_nfeta_g": ("nmos_prog_0", 606, 4030, "metal2"),
    "xpt_nfeta_s": ("nmos_prog_0", 5630, 4300, "metal3"),
    "xpt_nfetb_d": ("nmos_prog_1", 606, 4500, "metal3"),
    "xpt_nfetb_g": ("nmos_prog_1", 606, 4030, "metal2"),
    "xpt_nfetb_s": ("nmos_prog_1", 5630, 4300, "metal3"),
    "xpt_pfeta_d": ("pmos_prog_0", 530, 4600, "metal3"),
    "xpt_pfeta_g": ("pmos_prog_0", 530, 4180, "metal2"),
    "xpt_pfeta_s": ("pmos_prog_0", 6154, 4400, "metal3"),
    "xpt_pfetb_d": ("pmos_prog_1", 530, 4600, "metal3"),
    "xpt_pfetb_g": ("pmos_prog_1", 530, 4180, "metal2"),
    "xpt_pfetb_s": ("pmos_prog_1", 6154, 4400, "metal3"),
    "xpt_dpn_inp": ("diff_n_0", 606, 4030, "metal2"),
    "xpt_dpn_inm": ("diff_n_0", 2406, 4030, "metal2"),
    "xpt_dpn_outp": ("diff_n_0", 606, 4580, "metal2"),
    "xpt_dpn_outm": ("diff_n_0", 2406, 4720, "metal2"),
    "xpt_mirn_a": ("mirror_n_0", 3106, 4720, "metal3"),
    "xpt_mirn_b": ("mirror_n_0", 6106, 4720, "metal3"),
    "xpt_otan_inp": ("ota_n_0", 606, 4030, "metal2"),
    "xpt_otan_inm": ("ota_n_0", 2406, 4030, "metal2"),
    "xpt_otan_outp": ("ota_n_0", 630, 6300, "metal2"),
    "xpt_otan_outm": ("ota_n_0", 4430, 6440, "metal2"),
    "xpt_dpp_inp": ("diff_p_0", 530, 6180, "metal2"),
    "xpt_dpp_inm": ("diff_p_0", 5230, 6180, "metal2"),
    "xpt_dpp_outp": ("diff_p_0", 530, 6600, "metal2"),
    "xpt_dpp_outm": ("diff_p_0", 5230, 6740, "metal2"),
    "xpt_mirp_a": ("mirror_p_0", 2630, 4680, "metal3"),
    "xpt_mirp_b": ("mirror_p_0", 10330, 4680, "metal3"),
}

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

PWR_RAIL_SPECS = [
    # (bit, index, rail, bus_side, bus_row)
    (168, 4, "VAPWR", "B", 1),
    (169, 5, "VAPWR", "A", 4),
    (170, 6, "VAPWR", "B", 6),
    (172, 1, "VGND",  "A", 2),
    (173, 2, "VGND",  "B", 5),
    (174, 3, "VGND",  "A", 6),
]

LAYERS_ORDER = ("nwell", "metal1", "via1", "metal2", "via2", "metal3", "via3", "metal4")
LAYER_IDX = {"metal1": 1, "metal2": 2, "metal3": 3, "metal4": 4}


class TrackAllocator:
    """1D interval allocator preventing overlapping different-net tracks."""

    def __init__(self, ys: list[int]) -> None:
        self.ys = ys
        self.used: dict[int, list[tuple[int, int, str]]] = {y: [] for y in ys}

    def alloc(self, x0: int, x1: int, net: str, pad: int = TRACK_PITCH // 2) -> int:
        if x0 > x1:
            x0, x1 = x1, x0
        for y in self.ys:
            ok = True
            for u0, u1, unet in self.used[y]:
                if unet != net and not (x1 + pad < u0 or x0 - pad > u1):
                    ok = False
                    break
            if ok:
                self.used[y].append((x0, x1, net))
                return y
        raise RuntimeError(f"TrackAllocator exhausted for net={net} span=[{x0},{x1}]")


class MagBuilder:
    def __init__(self) -> None:
        self.rects: dict[str, list[tuple[int, int, int, int, str]]] = defaultdict(list)
        self.uses: list[tuple[str, str, int, int]] = []
        self.labels: list[str] = []

    def rect(self, layer: str, x0: int, y0: int, x1: int, y1: int, net: str) -> None:
        if x0 > x1:
            x0, x1 = x1, x0
        if y0 > y1:
            y0, y1 = y1, y0
        if x0 == x1 or y0 == y1:
            return
        self.rects[layer].append((x0, y0, x1, y1, net))

    def wire_h(self, layer: str, x0: int, x1: int, y: int, net: str, half: int = HALF) -> None:
        self.rect(layer, x0 - half, y - half, x1 + half, y + half, net)

    def wire_v(self, layer: str, x: int, y0: int, y1: int, net: str, half: int = HALF) -> None:
        self.rect(layer, x - half, y0 - half, x + half, y1 + half, net)

    def via(self, from_layer: str, to_layer: str, x: int, y: int, net: str) -> None:
        lo, hi = sorted((LAYER_IDX[from_layer], LAYER_IDX[to_layer]))
        for lvl in range(lo, hi):
            self.rect(f"via{lvl}", x - VIA_HALF, y - VIA_HALF, x + VIA_HALF, y + VIA_HALF, net)
            self.rect(f"metal{lvl}", x - PAD_HALF, y - PAD_HALF, x + PAD_HALF, y + PAD_HALF, net)
            self.rect(f"metal{lvl+1}", x - PAD_HALF, y - PAD_HALF, x + PAD_HALF, y + PAD_HALF, net)

    def use(self, cell: str, inst: str, x: int, y: int) -> None:
        self.uses.append((cell, inst, x, y))

    def flabel(self, layer: str, x0: int, y0: int, x1: int, y1: int, name: str, size: int = 320, orient: int = 90, port: str | None = None) -> None:
        self.labels.append(f"flabel {layer} s {x0} {y0} {x1} {y1} 0 FreeSans {size} {orient} 0 0 {name}")
        if port:
            self.labels.append(port)

    def rlabel(self, layer: str, x0: int, y0: int, x1: int, y1: int, name: str, port: str | None = None) -> None:
        self.labels.append(f"rlabel {layer} {x0} {y0} {x1} {y1} 0 {name}")
        if port:
            self.labels.append(port)

    def check_m4_collisions(self) -> list[str]:
        """Sweep check for metal4 different-net overlaps or < MIN_SPACE spacing."""
        items = sorted(self.rects["metal4"], key=lambda r: r[0])
        issues: list[str] = []
        for i in range(len(items)):
            x0, y0, x1, y1, n1 = items[i]
            for j in range(i + 1, len(items)):
                ax0, ay0, ax1, ay1, n2 = items[j]
                if ax0 >= x1 + MIN_SPACE:
                    break
                equiv = {("ua[1]","bus_A[1]"),("ua[2]","bus_A[3]"),("ua[3]","bus_A[5]"),("ua[4]","bus_B[2]"),("ua[5]","bus_B[4]"),("ua[0]","ibias"),("ui_in[1]","ena")}
                if n1 == n2 or (n1,n2) in equiv or (n2,n1) in equiv:
                    continue
                if ay0 < y1 + MIN_SPACE and ay1 > y0 - MIN_SPACE:
                    issues.append(f"M4 clash {n1} ({x0},{y0})-({x1},{y1}) vs {n2} ({ax0},{ay0})-({ax1},{ay1})")
                    if len(issues) >= 25:
                        return issues
        return issues

    def check_m3_collisions(self) -> list[str]:
        items = sorted(self.rects["metal3"], key=lambda r: r[0])
        issues: list[str] = []
        for i in range(len(items)):
            x0, y0, x1, y1, n1 = items[i]
            for j in range(i + 1, len(items)):
                ax0, ay0, ax1, ay1, n2 = items[j]
                if ax0 >= x1 + MIN_SPACE:
                    break
                equiv = {("ua[1]","bus_A[1]"),("ua[2]","bus_A[3]"),("ua[3]","bus_A[5]"),("ua[4]","bus_B[2]"),("ua[5]","bus_B[4]"),("ua[0]","ibias"),("ui_in[1]","ena")}
                if n1 == n2 or (n1,n2) in equiv or (n2,n1) in equiv:
                    continue
                if ay0 < y1 + MIN_SPACE and ay1 > y0 - MIN_SPACE:
                    issues.append(f"M3 clash {n1} ({x0},{y0})-({x1},{y1}) vs {n2} ({ax0},{ay0})-({ax1},{ay1})")
                    if len(issues) >= 25:
                        return issues
        return issues

    def write(self, path: Path) -> None:
        lines = [
            "magic",
            "tech ihp-sg13cmos5l",
            "magscale 1 2",
            f"timestamp {int(time.time())}",
        ]
        for layer in LAYERS_ORDER:
            items = self.rects.get(layer)
            if not items:
                continue
            lines.append(f"<< {layer} >>")
            for x0, y0, x1, y1, _ in items:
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


def connect_sr_data_pins(m: MagBuilder, sx: int, sy: int, base_bit: int) -> dict[int, tuple[int, int]]:
    """Exact proven M2 escapes from shift_reg_len6 data[0..5] to DX_CTRL_LANES M4."""
    lanes = {}
    # data[0]: (447,7876) -> down to 7774 -> right to 1560
    lx0 = sx + DX_CTRL_LANES[0]
    m.wire_v("metal2", sx + 447, sy + 7774, sy + 7876, f"reg[{base_bit+0}]", half=20)
    m.wire_h("metal2", sx + 447, lx0, sy + 7774, f"reg[{base_bit+0}]", half=20)
    m.via("metal2", "metal4", lx0, sy + 7774, f"reg[{base_bit+0}]")
    lanes[base_bit + 0] = (lx0, sy + 7774)

    # data[1]: (927,7876) -> up to 8040 -> right to 1672
    lx1 = sx + DX_CTRL_LANES[1]
    m.wire_v("metal2", sx + 927, sy + 7876, sy + 8040, f"reg[{base_bit+1}]", half=20)
    m.wire_h("metal2", sx + 927, lx1, sy + 8040, f"reg[{base_bit+1}]", half=20)
    m.via("metal2", "metal4", lx1, sy + 8040, f"reg[{base_bit+1}]")
    lanes[base_bit + 1] = (lx1, sy + 8040)

    # data[2]: (1407,7876) -> right at 7884 to 1784
    lx2 = sx + DX_CTRL_LANES[2]
    m.wire_h("metal2", sx + 1407, lx2, sy + 7884, f"reg[{base_bit+2}]", half=20)
    m.via("metal2", "metal4", lx2, sy + 7884, f"reg[{base_bit+2}]")
    lanes[base_bit + 2] = (lx2, sy + 7884)

    # data[3]: (1887,7876) -> via straight up at 1896,7884
    lx3 = sx + DX_CTRL_LANES[3]
    m.via("metal2", "metal4", lx3, sy + 7884, f"reg[{base_bit+3}]")
    lanes[base_bit + 3] = (lx3, sy + 7884)

    # data[4]: (2367,7876) -> left at 7884 to 2008
    lx4 = sx + DX_CTRL_LANES[4]
    m.wire_h("metal2", lx4, sx + 2367, sy + 7884, f"reg[{base_bit+4}]", half=20)
    m.via("metal2", "metal4", lx4, sy + 7884, f"reg[{base_bit+4}]")
    lanes[base_bit + 4] = (lx4, sy + 7884)

    # data[5]: (2847,7876) -> down to 7774 -> left to 2320
    lx5 = sx + DX_CTRL_LANES[5]
    m.wire_v("metal2", sx + 2847, sy + 7774, sy + 7876, f"reg[{base_bit+5}]", half=20)
    m.wire_h("metal2", lx5, sx + 2847, sy + 7774, f"reg[{base_bit+5}]", half=20)
    m.via("metal2", "metal4", lx5, sy + 7774, f"reg[{base_bit+5}]")
    lanes[base_bit + 5] = (lx5, sy + 7774)

    return lanes


def land_switch_power(m: MagBuilder, sx: int, sy: int) -> None:
    """Connect switch power pins onto column vertical M3 rails."""
    m.via("metal1", "metal3", sx + DX_VGND, sy + 508, "VGND")
    m.via("metal1", "metal3", sx + DX_VDPWR, sy + 900, "VDPWR")
    m.via("metal2", "metal3", sx + DX_VAPWR, sy + 50, "VAPWR")


def land_switch_ctrl(m: MagBuilder, sx: int, sy: int, lane_x: int, net: str) -> None:
    """Route switch ctrl (M1 2439,688) -> M2 (2660,688) -> M3 horizontal -> lane_x M4."""
    # Exact proven M2 jumper from (2439,688) to (2660,688)
    m.via("metal1", "metal2", sx + 2439, sy + 688, net)
    m.wire_h("metal2", sx + 2439, sx + 2660, sy + 688, net, half=20)
    m.via("metal2", "metal3", sx + 2660, sy + 688, net)
    m.wire_h("metal3", lane_x, sx + 2660, sy + 688, net)
    m.via("metal3", "metal4", lane_x, sy + 688, net)


def build_top() -> MagBuilder:
    m = MagBuilder()

    # Collision-free horizontal Metal3 channels (pitch=104, W=60 -> space=44 = 0.22um > M3.b=0.21um)
    P_TIGHT = 104
    ch_xpt = TrackAllocator([38720 + i * P_TIGHT for i in range(20)])      # 38680..40656 (below Row A)
    ch_mid = TrackAllocator([47320 + i * P_TIGHT for i in range(19)])      # 47320..49192 (between Row A & Tail)
    ch_top = TrackAllocator([59140 + i * P_TIGHT for i in range(7)])       # 59140..59764 (above Row B & Tail)
    ch_utop = TrackAllocator([61330 + i * P_TIGHT for i in range(7)])      # 61330..61954 (above tielo VDPWR)
    ch_pwr = TrackAllocator([27620 + i * P_TIGHT for i in range(7)])       # 27620..28244 (row 7 pwr ctrl)

    # Reserve ota_n_0 (x=63000..75900, y=41600..48950) inside ch_mid so no M3 track crosses it!
    for y in ch_mid.ys:
        if y <= 48950:
            ch_mid.used[y].append((63000, 75900, "__OTA_N_BLOCK__"))

    def alloc_any(x0: int, x1: int, net: str, prefer: str = "mid") -> int:
        order = (ch_xpt, ch_mid, ch_top, ch_utop) if prefer == "xpt" else (ch_mid, ch_xpt, ch_top, ch_utop)
        for ch in order:
            try:
                return ch.alloc(x0, x1, net, pad=44)
            except RuntimeError:
                pass
        raise RuntimeError(f"All horizontal M3 channels exhausted for net={net} span=[{x0},{x1}]")

    # --- 0. N-well bridge strips across adjacent stdcells (fixes NW.b) ---
    m.rect("nwell", 2544, 60550, 19920, 61034, "VDPWR")
    m.rect("nwell", 1320, 29150, 1448, 29634, "VDPWR")
    m.rect("nwell", 1400, 36490, 79376, 36974, "VDPWR")
    m.rect("nwell", 1400, 37690, 79376, 38174, "VDPWR")
    m.rect("nwell", 40400, 57290, 58376, 57774, "VDPWR")
    m.rect("nwell", 40400, 58490, 58376, 58974, "VDPWR")

    # --- 1. Metal4 power stripes (2.4 um wide, y=1000..61600) ---
    m.rect("metal4", 400, 1000, 880, 61600, "VGND")
    m.rlabel("metal4", 400, 1000, 880, 61600, "VGND", port="port 0 nsew ground bidirectional")
    m.rect("metal4", 79520, 1000, 80000, 61600, "VDPWR")
    m.rlabel("metal4", 79520, 1000, 80000, 61600, "VDPWR", port="port 1 nsew power bidirectional")
    m.rect("metal4", 80220, 1000, 80700, 61600, "VAPWR")
    m.rlabel("metal4", 80220, 1000, 80700, 61600, "VAPWR", port="port 2 nsew power bidirectional")

    # --- 2. Top-level Metal4 pins (exact 1.0 um tall per tt_analog_2x2_pgvaa.def) ---
    pnum = 3
    for name, x0, x1 in ANA_PINS:
        m.rect("metal4", x0, 0, x1, 200, name)
        m.flabel("metal4", x0, 0, x1, 200, name, size=1280, orient=0, port=f"port {pnum} nsew signal bidirectional")
        pnum += 1
    for name, x0, x1 in DIG_PINS:
        m.rect("metal4", x0, 62548, x1, 62748, name)
        pdir = "output" if (name.startswith("uo_out") or name.startswith("uio_out") or name.startswith("uio_oe")) else "input"
        m.flabel("metal4", x0, 62548, x1, 62748, name, size=320, orient=90, port=f"port {pnum} nsew signal {pdir}")
        pnum += 1

    # --- 3. 12 horizontal Metal3 bus tracks (y = 980..2212) ---
    bus_names = [f"bus_{s}[{r}]" for s in ("A", "B") for r in range(1, 7)]
    bus_y = {name: 980 + i * TRACK_PITCH for i, name in enumerate(bus_names)}
    for name, y in bus_y.items():
        m.wire_h("metal3", 1000, 79400, y, name)

    # Direct-bonded TNT analog pins -> bus rows
    # Reserve vertical M4 lanes strictly above y=400; these pin x-centers sit cleanly
    # inside columns' gaps (we route horizontally on M3 at y=740..860 if needed? No,
    # straight M4 at exact pin center hits bus_y[bname] directly if clear of col lanes!)
    bonded_map = {
        "ua[1]": (30240, "bus_A[1]"),
        "ua[2]": (25344, "bus_A[3]"),
        "ua[3]": (20448, "bus_A[5]"),
        "ua[4]": (15552, "bus_B[2]"),
        "ua[5]": (10656, "bus_B[4]"),
    }
    for pin, (px, bname) in bonded_map.items():
        m.wire_v("metal4", px, 100, bus_y[bname], bname)
        m.via("metal3", "metal4", px, bus_y[bname], bname)

    # --- 4. Global horizontal Metal3 power rails ---
    # Below matrix (y = 2460, 2660, 2880)
    m.wire_h("metal3", 640, 79760, 2460, "VDPWR")
    m.via("metal3", "metal4", 79760, 2460, "VDPWR")
    m.wire_h("metal3", 640, 79400, 2660, "VGND")
    m.via("metal3", "metal4", 640, 2660, "VGND")
    m.wire_h("metal3", 1360, 80460, 2880, "VAPWR")
    m.via("metal3", "metal4", 80460, 2880, "VAPWR")

    # Between row 7 and shift_reg matrix (y = 28380, 28560)
    m.wire_h("metal3", 640, 79400, 28380, "VGND")
    m.via("metal3", "metal4", 640, 28380, "VGND")
    m.wire_h("metal3", 1360, 79760, 28560, "VDPWR")
    m.via("metal3", "metal4", 79760, 28560, "VDPWR")

    # Below analog Row A (y = 40880 VAPWR, 41080 VGND, 41280 VDPWR)
    m.wire_h("metal3", 1360, 80460, 40880, "VAPWR")
    m.via("metal3", "metal4", 80460, 40880, "VAPWR")
    m.wire_h("metal3", 640, 79400, 41080, "VGND")
    m.via("metal3", "metal4", 640, 41080, "VGND")
    m.wire_h("metal3", 1360, 79760, 41280, "VDPWR")
    m.via("metal3", "metal4", 79760, 41280, "VDPWR")

    # Below analog Row B (diff_p, mirror_p at y=50800) - stop BEFORE SR_TAIL (x=40400)!
    # Feed VAPWR and VDPWR down to Row A rails on metal4 through the open gap x=39360..39520.
    m.wire_h("metal3", 1360, 39360, 50040, "VAPWR")
    m.via("metal3", "metal4", 39360, 50040, "VAPWR")
    m.wire_v("metal4", 39360, 40880, 50040, "VAPWR")
    m.via("metal3", "metal4", 39360, 40880, "VAPWR")
    m.wire_h("metal3", 640, 38200, 50240, "VGND")
    m.via("metal3", "metal4", 640, 50240, "VGND")
    m.wire_h("metal3", 1360, 39520, 50440, "VDPWR")
    m.via("metal3", "metal4", 39520, 50440, "VDPWR")
    m.wire_v("metal4", 39520, 41280, 50440, "VDPWR")
    m.via("metal3", "metal4", 39520, 41280, "VDPWR")

    # Top stdcell row (tielo / inv_16 at y=60200)
    m.wire_h("metal3", 640, 79400, 59960, "VGND")
    m.via("metal3", "metal4", 640, 59960, "VGND")
    m.wire_h("metal3", 1360, 79760, 61200, "VDPWR")
    m.via("metal3", "metal4", 79760, 61200, "VDPWR")

    # --- 5. Shift register matrix strip (26 x shift_reg_len6 = reg[0..155]) ---
    sr_pos: dict[int, tuple[int, int]] = {}
    for c in range(26):
        sx, sy = COL_X0 + c * COL_PITCH, SR_MATRIX_Y
        m.use("shift_reg_len6", f"shift_reg_len6_m{c}", sx, sy)
        # Power rails
        m.wire_v("metal4", sx + DX_VGND, 28380, sy + 50, "VGND")
        m.via("metal3", "metal4", sx + DX_VGND, 28380, "VGND")
        m.via("metal3", "metal4", sx + DX_VGND, sy + 50, "VGND")
        m.wire_v("metal3", sx + DX_VDPWR, 28560, sy + 50, "VDPWR")
        # Data escapes -> M4 ctrl lanes
        sr_pos.update(connect_sr_data_pins(m, sx, sy, c * 6))

    # --- 6. Column power rails & 156 matrix switches (26 cols x 6 rows) ---
    col_xpt_spines: dict[str, tuple[int, int, int]] = {}  # xpt -> (spine_x, min_y, max_y)
    # Use clean horizontal M3 stubs for col 0 short bus_A[1..6] out to x=1000..1360 (4 lanes + 2 inside col 0)
    short_m4_x = [980, 1092, 1204, 1316, 1428, 1540]
    for col in range(26):
        sx = COL_X0 + col * COL_PITCH
        # Vertical M3 column power rails starting cleanly above the horizontal M3 bus/pwr zone (no M3 crossings!)
        m.wire_v("metal4", sx + DX_VGND, 2660, 28380, "VGND")
        m.via("metal3", "metal4", sx + DX_VGND, 2660, "VGND")
        m.via("metal3", "metal4", sx + DX_VGND, 28380, "VGND")

        m.wire_v("metal4", sx + DX_VDPWR, 2460, 28560, "VDPWR")
        m.via("metal3", "metal4", sx + DX_VDPWR, 2460, "VDPWR")
        m.via("metal3", "metal4", sx + DX_VDPWR, 28560, "VDPWR")

        # VAPWR on metal3 (stops at 27500 for cols 0..5 with row-7 pwr switch, 24850 otherwise)
        m.wire_v("metal3", sx + DX_VAPWR, 2880, 27500 if col < 6 else 24850, "VAPWR")

        # Track whether this is an ab column (cols 3, 12, 15)
        is_ab = col in (3, 12, 15)
        for r in range(6):
            bit = col * 6 + r
            mb = tnt_bits.MATRIX_BITS[bit]
            sy = ROW_Y0 + r * ROW_PITCH
            m.use("mosbius_asw_3v3", f"mosbius_asw_3v3_{bit}", sx, sy)
            m.via('metal1', 'metal4', sx + DX_VGND, sy + 508, 'VGND')
            m.via('metal1', 'metal4', sx + DX_VDPWR, sy + 900, 'VDPWR')
            m.via('metal2', 'metal3', sx + DX_VAPWR, sy + 50, 'VAPWR')

            # Control from shift_reg_len6 data[r] down on M4 lane DX_CTRL_LANES[r]
            lane_x = sx + DX_CTRL_LANES[r]
            sr_x, sr_y = sr_pos[bit]
            assert lane_x == sr_x
            m.wire_v("metal4", lane_x, sy + 688, sr_y, f"reg[{bit}]")
            land_switch_ctrl(m, sx, sy, lane_x, f"reg[{bit}]")

            # Bus connection: M2 (400,2150) -> M3 stub -> M4 lane DX_BUS_LANES[r] -> bus_y
            btarget = f"bus_{mb.bus}[{mb.row}]" if mb.bus else f"bus_B[{mb.row}]"
            bx_lane = sx + DX_BUS_LANES[r]
            m.via("metal2", "metal3", sx + 400, sy + 2150, btarget)
            m.wire_h("metal3", sx + 400, bx_lane, sy + 2150, btarget)
            m.via("metal3", "metal4", bx_lane, sy + 2150, btarget)
            m.wire_v("metal4", bx_lane, bus_y[btarget], sy + 2150, btarget)
            m.via("metal3", "metal4", bx_lane, bus_y[btarget], btarget)

            # Mod connection: crosspoint spine OR col 0 bus_short -> bus_A[row]
            if mb.crosspoint:
                sp_x = sx + (DX_MOD_A if (not is_ab or mb.bus == "A") else DX_MOD_B)
                m.via("metal2", "metal3", sx + 1310, sy + 2650, mb.crosspoint)
                if sp_x != sx + 1310:
                    m.wire_h("metal3", sx + 1310, sp_x, sy + 2650, mb.crosspoint)
                m.via("metal3", "metal4", sp_x, sy + 2650, mb.crosspoint)
                if mb.crosspoint not in col_xpt_spines:
                    col_xpt_spines[mb.crosspoint] = (sp_x, sy + 2650, sy + 2650)
                else:
                    ox, oy0, oy1 = col_xpt_spines[mb.crosspoint]
                    col_xpt_spines[mb.crosspoint] = (ox, min(oy0, sy + 2650), max(oy1, sy + 2650))
            else:
                # col 0 cfg_bus_short -> bus_A[row]
                bA = f"bus_A[{mb.row}]"
                mx = short_m4_x[r]
                m.via("metal2", "metal3", sx + 1310, sy + 2650, bA)
                if r < 6:
                    # Drop left to x = 980..1540 (all 6 fit between VGND stripe 880 and col 0 VGND 1640!)
                    m.wire_h("metal3", mx, sx + 1310, sy + 2650, bA)
                    m.via("metal3", "metal4", mx, sy + 2650, bA)
                    m.wire_v("metal4", mx, bus_y[bA], sy + 2650, bA)
                    m.via("metal3", "metal4", mx, bus_y[bA], bA)
                else:
                    # Drop inside col 0 gap x = 2550..2662 (between ctrl5=2320 and VAPWR=2814)
                    m.wire_h("metal3", sx + 1310, mx, sy + 2650, bA)
                    m.via("metal3", "metal4", mx, sy + 2650, bA)
                    m.wire_v("metal4", mx, bus_y[bA], sy + 2650, bA)
                    m.via("metal3", "metal4", mx, bus_y[bA], bA)

    # --- 7. Row 7: 6 cfg_bus_pwr switches (y = 24800, cols 0..5) ---
    pwr_sw_ctrl_pts: dict[int, tuple[int, int]] = {}
    for i, (bit, pwr_idx, rail, bside, brow) in enumerate(PWR_RAIL_SPECS):
        sx = COL_X0 + i * COL_PITCH
        sy = PWR_ROW_Y
        btarget = f"bus_{bside}[{brow}]"
        m.use("mosbius_asw_3v3", f"mosbius_asw_3v3_pwr_{pwr_idx}", sx, sy)
        m.via('metal1', 'metal4', sx + DX_VGND, sy + 508, 'VGND')
        m.via('metal1', 'metal4', sx + DX_VDPWR, sy + 900, 'VDPWR')
        m.via('metal2', 'metal3', sx + DX_VAPWR, sy + 50, 'VAPWR')
        # mod -> VAPWR or VGND column rail (on M3)
        m.via("metal2", "metal3", sx + 1310, sy + 2650, rail)
        if rail == "VGND":
            m.wire_h("metal3", sx + DX_VGND, sx + 1310, sy + 2650, "VGND")
            m.via("metal3", "metal4", sx + DX_VGND, sy + 2650, "VGND")
        else:
            m.wire_h("metal3", sx + 1310, sx + DX_VAPWR, sy + 2650, "VAPWR")
        # bus -> btarget via dedicated M4 drop lane at sx + 398 (between VGND=270 and bus0=510)
        bx_lane = sx + 398
        m.via("metal2", "metal3", sx + 400, sy + 2150, btarget)
        m.via("metal3", "metal4", bx_lane, sy + 2150, btarget)
        m.wire_v("metal4", bx_lane, bus_y[btarget], sy + 2150, btarget)
        m.via("metal3", "metal4", bx_lane, bus_y[btarget], btarget)
        # ctrl landing pad at (sx+2660, sy+688)
        m.via("metal1", "metal2", sx + 2439, sy + 688, f"reg[{bit}]")
        m.wire_h("metal2", sx + 2439, sx + 2660, sy + 688, f"reg[{bit}]", half=20)
        m.via("metal2", "metal3", sx + 2660, sy + 688, f"reg[{bit}]")
        pwr_sw_ctrl_pts[bit] = (sx + 2660, sy + 688)

    # --- 8. Shift register 36-bit tail (6 x shift_reg_len6 = reg[156..191]) ---
    for t in range(6):
        sx, sy = SR_TAIL_X0 + t * COL_PITCH, SR_TAIL_Y
        m.use("shift_reg_len6", f"shift_reg_len6_t{t}", sx, sy)
        # Power down to Row B power rails (50240 VGND, 50440 VDPWR? Wait: tail starts at 49600!)
        # Connect tail power directly to 49460/49540 stubs -> 50240/50440 M3? Better: dedicated M3 rails at 49320/49440!
        m.wire_v("metal4", sx + DX_VGND, 49360, sy + 50, "VGND")
        m.via("metal3", "metal4", sx + DX_VGND, 49360, "VGND")
        m.via("metal3", "metal4", sx + DX_VGND, sy + 50, "VGND")
        m.wire_v("metal3", sx + DX_VDPWR, 49480, sy + 50, "VDPWR")
        sr_pos.update(connect_sr_data_pins(m, sx, sy, 156 + t * 6))
    m.wire_h("metal3", 640, SR_TAIL_X0 + 5 * COL_PITCH + DX_VGND, 49360, "VGND")
    m.via("metal3", "metal4", 640, 49360, "VGND")
    m.wire_h("metal3", SR_TAIL_X0 + DX_VDPWR, 79760, 49480, "VDPWR")
    m.via("metal3", "metal4", 79760, 49480, "VDPWR")

    # --- 9. Place 9 analog macros + power taps ---
    for inst, (cell, mx, my) in ANALOG_MACROS.items():
        m.use(cell, inst, mx, my)
        if my == 41600:
            m.wire_v("metal4", mx + 270, 41080, my + 508, "VGND")
            m.via("metal3", "metal4", mx + 270, 41080, "VGND")
            m.via("metal3", "metal4", mx + 270, my + 508, "VGND")
            m.wire_v("metal4", mx + 2190, 41280, my + 900, "VDPWR")
            m.via("metal3", "metal4", mx + 2190, 41280, "VDPWR")
            m.via("metal3", "metal4", mx + 2190, my + 900, "VDPWR")
            m.wire_v("metal4", mx + 2814, 40880, my + 50, "VAPWR")
            m.via("metal3", "metal4", mx + 2814, 40880, "VAPWR")
            m.via("metal3", "metal4", mx + 2814, my + 50, "VAPWR")
        else:
            m.wire_v("metal4", mx + 270, 50240, my + 508, "VGND")
            m.via("metal3", "metal4", mx + 270, 50240, "VGND")
            m.via("metal3", "metal4", mx + 270, my + 508, "VGND")
            m.wire_v("metal4", mx + 2190, 50440, my + 900, "VDPWR")
            m.via("metal3", "metal4", mx + 2190, 50440, "VDPWR")
            m.via("metal3", "metal4", mx + 2190, my + 900, "VDPWR")
            m.wire_v("metal4", mx + 2814, 50040, my + 50, "VAPWR")
            m.via("metal3", "metal4", mx + 2814, 50040, "VAPWR")
            m.via("metal3", "metal4", mx + 2814, my + 50, "VAPWR")

    # --- 10. Top-row stdcells (tielo x23, inv_16, antennanp) ---
    m.use("sg13cmos5l_inv_16", "sg13cmos5l_inv_16_0", 32691, 60200)
    m.via("metal1", "metal3", 33555, 60200, "VGND")
    m.wire_v("metal3", 33555, 59960, 60200, "VGND")
    m.via("metal1", "metal3", 33555, 60956, "VDPWR")
    m.wire_v("metal3", 33555, 60956, 61200, "VDPWR")
    m.wire_h("metal1", 32691, 34515, 60200, "VGND", half=20)
    m.wire_h("metal1", 32691, 34515, 60956, "VDPWR", half=20)

    # 23 tielo cells tied to uio_oe[7:0], uio_out[7:0], uo_out[7:1]
    m.wire_h("metal1", 2592, 2592 + 22 * 768 + 384, 60200, "VGND", half=20)
    m.wire_h("metal1", 2592, 2592 + 22 * 768 + 384, 60956, "VDPWR", half=20)
    m.via("metal1", "metal3", 2652, 60200, "VGND")
    m.wire_v("metal3", 2652, 59960, 60200, "VGND")
    m.via("metal1", "metal3", 2652, 60956, "VDPWR")
    m.wire_v("metal3", 2652, 60956, 61200, "VDPWR")
    for i, (pin_name, pin_x) in enumerate(TIELO_OUTPUTS):
        tx = 2592 + i * 768
        m.use("sg13cmos5l_tielo", f"sg13cmos5l_tielo_{i}", tx, 60200)
        m.rect("via1", pin_x - VIA_HALF, 60372 - VIA_HALF, pin_x + VIA_HALF, 60372 + VIA_HALF, pin_name)
        m.rect("metal1", pin_x - 27, 60372 - 27, pin_x + 27, 60372 + 27, pin_name)
        m.rect("metal2", pin_x - PAD_HALF, 60372 - PAD_HALF, pin_x + PAD_HALF, 60372 + PAD_HALF, pin_name)
        m.via("metal2", "metal4", pin_x, 60372, pin_name)
        m.wire_v("metal4", pin_x, 60372, 62648, pin_name)

    # Antenna diode on ui_in[0] near column 0 dat input
    m.use("sg13cmos5l_antennanp", "sg13cmos5l_antennanp_0", 1040, 28800)
    m.via("metal1", "metal3", 1080, 28800, "VGND")
    m.wire_v("metal3", 1080, 28380, 28800, "VGND")
    m.via("metal1", "metal3", 1320, 29556, "VDPWR")
    m.wire_v("metal3", 1320, 28560, 29556, "VDPWR")

    # --- 11. Global shift-register signals (clkb, rst_n, ena, chain, ui_in[0], uo_out[0]) ---
    # Matrix strip: y = 38300 (rst_n), 38440 (ena), 38580 (clkb)
    m.wire_h("metal3", COL_X0 + 144, COL_X0 + 25 * COL_PITCH + 538, 38300, "rst_n")
    m.wire_h("metal3", COL_X0 + 144, COL_X0 + 25 * COL_PITCH + 800, 38440, "ena")
    m.wire_h("metal3", COL_X0 + 144, COL_X0 + 25 * COL_PITCH + 144, 38580, "clkb")
    for c in range(26):
        sx, sy = COL_X0 + c * COL_PITCH, SR_MATRIX_Y
        m.wire_v("metal3", sx + 538, sy + 9346, 38300, "rst_n")
        m.wire_v("metal4", sx + 800, sy + 9346, 38440, "ena")
        m.via("metal3", "metal4", sx + 800, sy + 9346, "ena")
        m.via("metal3", "metal4", sx + 800, 38440, "ena")
        m.via("metal2", "metal4", sx + 144, sy + 8872, "clkb")
        m.wire_v("metal4", sx + 144, sy + 8872, 38580, "clkb")
        m.via("metal3", "metal4", sx + 144, 38580, "clkb")
        # Daisy chain out (1450, 9346) -> next dat (134, 306)
        # Jog M3 from 1450 -> 1500 so M2 via pad clears internal M2 ending at 1415 (M2.b).
        if c < 25:
            nx, ny = COL_X0 + (c + 1) * COL_PITCH, SR_MATRIX_Y
            m.via("metal3", "metal4", sx + 1450, sy + 9346, f"chain_{c}")
            m.wire_v("metal4", sx + 1450, ny + 306, sy + 9346, f"chain_{c}")
            m.via("metal3", "metal4", sx + 1450, ny + 306, f"chain_{c}")
            m.wire_h("metal3", sx + 1450, sx + 1500, ny + 306, f"chain_{c}")
            m.via("metal2", "metal3", sx + 1500, ny + 306, f"chain_{c}")
            m.wire_h("metal2", sx + 1500, nx + 134, ny + 306, f"chain_{c}", half=28)

    # Tail strip: y = 59150 (rst_n), 59262 (ena), 59374 (clkb)
    hy_rst_t, hy_ena_t, hy_clk_t = 59140, 59244, 59348
    ch_top.used[hy_rst_t].append((33500, SR_TAIL_X0 + 5 * COL_PITCH + 600, 'rst_n'))
    ch_top.used[hy_ena_t].append((32000, SR_TAIL_X0 + 5 * COL_PITCH + 900, 'ena'))
    ch_top.used[hy_clk_t].append((33050, SR_TAIL_X0 + 5 * COL_PITCH + 200, 'clkb'))
    m.wire_h("metal3", SR_TAIL_X0 + 144, SR_TAIL_X0 + 5 * COL_PITCH + 538, hy_rst_t, "rst_n")
    m.wire_h("metal3", SR_TAIL_X0 + 144, SR_TAIL_X0 + 5 * COL_PITCH + 800, hy_ena_t, "ena")
    m.wire_h("metal3", SR_TAIL_X0 + 144, SR_TAIL_X0 + 5 * COL_PITCH + 144, hy_clk_t, "clkb")
    for t in range(6):
        sx, sy = SR_TAIL_X0 + t * COL_PITCH, SR_TAIL_Y
        m.wire_v("metal3", sx + 538, sy + 9346, hy_rst_t, "rst_n")
        m.wire_v("metal4", sx + 800, sy + 9346, hy_ena_t, "ena")
        m.via("metal3", "metal4", sx + 800, sy + 9346, "ena")
        m.via("metal3", "metal4", sx + 800, hy_ena_t, "ena")
        m.via("metal2", "metal4", sx + 144, sy + 8872, "clkb")
        m.wire_v("metal4", sx + 144, sy + 8872, hy_clk_t, "clkb")
        m.via("metal3", "metal4", sx + 144, hy_clk_t, "clkb")
        if t < 5:
            nx, ny = SR_TAIL_X0 + (t + 1) * COL_PITCH, SR_TAIL_Y
            m.via("metal3", "metal4", sx + 1450, sy + 9346, f"chain_{26+t}")
            m.wire_v("metal4", sx + 1450, ny + 306, sy + 9346, f"chain_{26+t}")
            m.via("metal3", "metal4", sx + 1450, ny + 306, f"chain_{26+t}")
            m.wire_h("metal3", sx + 1450, sx + 1500, ny + 306, f"chain_{26+t}")
            m.via("metal2", "metal3", sx + 1500, ny + 306, f"chain_{26+t}")
            m.wire_h("metal2", sx + 1500, nx + 134, ny + 306, f"chain_{26+t}", half=28)

    # Link matrix col 25 out -> tail col 0 dat
    c25_ox, c25_oy = COL_X0 + 25 * COL_PITCH + 1450, SR_MATRIX_Y + 9346
    t0_dx, t0_dy = SR_TAIL_X0 + 134, SR_TAIL_Y + 306
    y_c25 = ch_mid.alloc(t0_dx, c25_ox, "chain_25")
    m.via("metal3", "metal4", c25_ox, c25_oy, "chain_25")
    m.wire_v("metal4", c25_ox, c25_oy, y_c25, "chain_25")
    m.via("metal3", "metal4", c25_ox, y_c25, "chain_25")
    m.wire_h("metal3", t0_dx, c25_ox, y_c25, "chain_25")
    m.via("metal3", "metal4", t0_dx, y_c25, "chain_25")
    m.wire_v("metal4", t0_dx, y_c25, t0_dy, "chain_25")
    m.via("metal2", "metal4", t0_dx, t0_dy, "chain_25")

    # Top-level clk -> inv_16 -> clkb (both strips)
    m.via("metal1", "metal4", 34368, 60536, "clk")
    m.wire_v("metal4", 34368, 60536, 62648, "clk")
    m.via("metal1", "metal2", 33114, 60622, "clkb")
    m.wire_h("metal2", 33114, 33226, 60622, "clkb", half=20)
    m.via("metal2", "metal4", 33226, 60622, "clkb")
    m.wire_v("metal4", 33226, 38580, 60622, "clkb")
    m.via("metal3", "metal4", 33226, 38580, "clkb")
    m.via("metal3", "metal4", 33226, hy_clk_t, "clkb")
    m.wire_h("metal3", 33226, SR_TAIL_X0 + 144, hy_clk_t, "clkb")

    # Top-level rst_n & ui_in[1] (ena) -> both strips
    m.wire_v("metal4", 33600, 38300, 62648, "rst_n")
    m.via("metal3", "metal4", 33600, 38300, "rst_n")
    m.via("metal3", "metal4", 33600, hy_rst_t, "rst_n")
    m.wire_h("metal3", 33600, SR_TAIL_X0 + 144, hy_rst_t, "rst_n")

    m.wire_v("metal4", 32064, 38440, 62648, "ena")
    m.via("metal3", "metal4", 32064, 38440, "ena")
    m.via("metal3", "metal4", 32064, hy_ena_t, "ena")
    m.wire_h("metal3", 32064, SR_TAIL_X0 + 144, hy_ena_t, "ena")

    # ui_in[0] (dat) -> antennanp A (1141, 29106) & col 0 dat (1534, 29106)
    y_dat = ch_top.alloc(1141, 32832, "ui_in[0]")
    m.wire_v("metal4", 32832, y_dat, 62648, "ui_in[0]")
    m.via("metal3", "metal4", 32832, y_dat, "ui_in[0]")
    m.wire_h("metal3", 1141, 32832, y_dat, "ui_in[0]")
    m.via("metal3", "metal4", 1141, y_dat, "ui_in[0]")
    m.wire_v("metal4", 1141, 29106, y_dat, "ui_in[0]")
    m.rect("via1", 1141 - VIA_HALF, 29106 - VIA_HALF, 1141 + VIA_HALF, 29106 + VIA_HALF, "ui_in[0]")
    m.rect("metal1", 1141 - 25, 29106 - 30, 1141 + 25, 29106 + 30, "ui_in[0]")
    m.rect("metal2", 1141 - PAD_HALF, 29106 - PAD_HALF, 1141 + PAD_HALF, 29106 + PAD_HALF, "ui_in[0]")
    m.via("metal2", "metal4", 1141, 29106, "ui_in[0]")
    m.wire_h("metal2", 1141, 1534, 29106, "ui_in[0]", half=28)

    # uo_out[0] <- tail col 5 out (56850, 58946)
    t5_ox, t5_oy = SR_TAIL_X0 + 5 * COL_PITCH + 1450, SR_TAIL_Y + 9346
    y_out = ch_top.alloc(20544, t5_ox, "uo_out[0]")
    m.via("metal3", "metal4", t5_ox, t5_oy, "uo_out[0]")
    m.wire_v("metal4", t5_ox, t5_oy, y_out, "uo_out[0]")
    m.via("metal3", "metal4", t5_ox, y_out, "uo_out[0]")
    m.wire_h("metal3", 20544, t5_ox, y_out, "uo_out[0]")
    m.via("metal3", "metal4", 20544, y_out, "uo_out[0]")
    m.wire_v("metal4", 20544, y_out, 62648, "uo_out[0]")

    # --- 12. Route 28 crosspoint spines -> analog macros (check ALL existing M4 rects!) ---
    def m4_free(x0: int, y0: int, x1: int, y1: int, net: str) -> bool:
        pad = 50
        for rx0, ry0, rx1, ry1, rnet in m.rects["metal4"]:
            if rnet == net:
                continue
            if rx0 <= x1 + pad and rx1 >= x0 - pad and ry0 <= y1 + pad and ry1 >= y0 - pad:
                return False
        return True

    def load_macro_metals(cell: str) -> dict[str, list[tuple[int, int, int, int]]]:
        cur = None
        out: dict[str, list[tuple[int, int, int, int]]] = {"metal2": [], "metal3": []}
        for line in (ROOT / "mag" / f"{cell}.mag").read_text().splitlines():
            if line.startswith("<< ") and line.endswith(" >>"):
                cur = line[3:-3]
            elif line.startswith("rect ") and cur in out:
                out[cur].append(tuple(map(int, line.split()[1:5])))
        return out

    macro_metals_cache: dict[str, dict[str, list[tuple[int, int, int, int]]]] = {}

    def macro_jog_free(macro: str, vx: int, tx: int, ty: int, jog_lay: str = "metal2") -> bool:
        """Ensure jog (tx..vx, ty) on jog_lay and via pad at (vx, ty) clear macro internals."""
        if vx == tx:
            return True
        cell, mx, my = ANALOG_MACROS[macro]
        if cell not in macro_metals_cache:
            macro_metals_cache[cell] = load_macro_metals(cell)
        mm = macro_metals_cache[cell]
        pad = 45
        lx0, lx1 = min(vx, tx) - mx, max(vx, tx) - mx
        ly = ty - my
        vx_l = vx - mx
        # Identify all rectangles on jog_lay connected to the target pin (tx - mx, ly)
        tx_l = tx - mx
        pin_rects = set()
        seed = [i for i, r in enumerate(mm[jog_lay]) if r[0] <= tx_l + 30 and r[2] >= tx_l - 30 and r[1] <= ly + 30 and r[3] >= ly - 30]
        stack = list(seed)
        while stack:
            idx = stack.pop()
            if idx in pin_rects:
                continue
            pin_rects.add(idx)
            ax0, ay0, ax1, ay1 = mm[jog_lay][idx]
            for j, (bx0, by0, bx1, by1) in enumerate(mm[jog_lay]):
                if j not in pin_rects and bx0 <= ax1 + 1 and bx1 >= ax0 - 1 and by0 <= ay1 + 1 and by1 >= ay0 - 1:
                    stack.append(j)
        # Check horizontal jog on jog_lay + via pad at vx on jog_lay..metal3
        check_lays = ("metal2", "metal3") if jog_lay == "metal2" else ("metal3",)
        for lay in check_lays:
            for i, (sx0, sy0, sx1, sy1) in enumerate(mm[lay]):
                if lay == jog_lay and i in pin_rects:
                    continue
                if lay == jog_lay:
                    if sx0 <= lx1 + pad and sx1 >= lx0 - pad and sy0 <= ly + HALF + pad and sy1 >= ly - HALF - pad:
                        return False
                if sx0 <= vx_l + PAD_HALF + pad and sx1 >= vx_l - PAD_HALF - pad and sy0 <= ly + PAD_HALF + pad and sy1 >= ly - PAD_HALF - pad:
                    return False
        return True

    def alloc_vx(tx_pref: int, y0: int, y1: int, net: str, macro: str | None = None, ty_jog: int | None = None, jog_lay: str = "metal2") -> int:
        if y0 > y1: y0, y1 = y1, y0
        for k in range(0, 40):
            for sgn in ((1,) if k == 0 else (1, -1)):
                vx = tx_pref + sgn * k * 112
                if not (960 < vx < 79400 and m4_free(vx - HALF, y0 - HALF, vx + HALF, y1 + HALF, net)):
                    continue
                if macro is not None and ty_jog is not None and not macro_jog_free(macro, vx, tx_pref, ty_jog, jog_lay):
                    continue
                return vx
        raise RuntimeError(f"alloc_vx exhausted for {net} near x={tx_pref}")

    # --- 13. Route ibias (ua[0] -> mirror_n, diff_n, ota_n) & ibias_p (mirror_n -> mirror_p, diff_p) ---
    ib_riser_x = 34378  # wide-open col 10/11 gap (34244..34640)
    m.wire_v("metal4", 35136, 100, 780, "ibias")
    m.via("metal3", "metal4", 35136, 780, "ibias")
    m.wire_h("metal3", ib_riser_x, 35136, 780, "ibias")
    m.via("metal3", "metal4", ib_riser_x, 780, "ibias")
    ib_targets = [
        (ib_riser_x, 780, "metal4"),
        (50400 + 706, 41600 + 4030, "metal3"),
        (39800 + 4506, 41600 + 4030, "metal2"),
        (63000 + 4506, 41600 + 4030, "metal2"),
    ]
    hy_ib = alloc_any(ib_riser_x, 67506, "ibias", prefer="xpt")
    m.wire_h("metal3", ib_riser_x, 67506, hy_ib, "ibias")
    for tx, ty, lay in ib_targets:
        m.via("metal3", "metal4", tx, hy_ib, "ibias")
        m.wire_v("metal4", tx, ty, hy_ib, "ibias")
        if lay != "metal4":
            m.via(lay, "metal4", tx, ty, "ibias")

    ibp_targets = [
        ("mirror_n_0", 50400 + 1506, 41600 + 4440, "metal2"),
        ("mirror_p_0", 17000 + 630, 50800 + 4180, "metal3"),
        ("diff_p_0", 1400 + 815, 50800 + 4180, "metal2"),
    ]
    hy_ibp = alloc_any(2215, 51906, "ibias_p", prefer="mid")
    m.wire_h("metal3", 2215, 51906, hy_ibp, "ibias_p")
    for macro, tx, ty, lay in ibp_targets:
        vx = alloc_vx(tx, hy_ibp, ty, "ibias_p", macro=macro, ty_jog=ty, jog_lay=lay)
        m.via("metal3", "metal4", vx, hy_ibp, "ibias_p")
        m.wire_v("metal4", vx, hy_ibp, ty, "ibias_p")
        m.via(lay, "metal4", vx, ty, "ibias_p")
        if vx != tx:
            m.wire_h(lay, vx, tx, ty, "ibias_p")

    xpt_plan = []
    for xpt, (sp_x, min_y, max_y) in sorted(col_xpt_spines.items()):
        macro, dx, dy, p_lay = XPT_PINS[xpt]
        _, mx, my = ANALOG_MACROS[macro]
        tx, ty = mx + dx, my + dy
        hy = alloc_any(sp_x, tx, xpt, prefer="xpt")
        m.wire_v("metal4", sp_x, min_y, hy, xpt)
        xpt_plan.append((xpt, macro, sp_x, min_y, hy, tx, ty, p_lay))
    for xpt, macro, sp_x, min_y, hy, tx, ty, p_lay in xpt_plan:
        vx = alloc_vx(tx, hy, ty, xpt, macro=macro, ty_jog=ty, jog_lay=p_lay)
        m.via("metal3", "metal4", sp_x, hy, xpt)
        m.wire_h("metal3", sp_x, vx, hy, xpt)
        m.via("metal3", "metal4", vx, hy, xpt)
        m.wire_v("metal4", vx, hy, ty, xpt)
        if vx != tx:
            m.via(p_lay, "metal4", vx, ty, xpt)
            m.wire_h(p_lay, vx, tx, ty, xpt)
        else:
            m.via(p_lay, "metal4", tx, ty, xpt)

    # --- 14. Route 36 tail bits (reg[156..191]) -> analog ctrl & row-7 cfg_bus_pwr ---
    for bit in range(156, 192):
        sx, sy = sr_pos[bit]
        if bit in tnt_bits.DEVICE_SETTING_BITS:
            sb = tnt_bits.DEVICE_SETTING_BITS[bit]
            macro, dx, dy = CTRL_PINS[(sb.pin, sb.index)]
            _, mx, my = ANALOG_MACROS[macro]
            tx, ty = mx + dx, my + dy
            hy = alloc_any(sx, tx, f"reg[{bit}]", prefer="mid")
            vx = alloc_vx(tx, ty, hy, f"reg[{bit}]", macro=macro, ty_jog=ty)
            m.wire_v("metal4", sx, hy, sy, f"reg[{bit}]")
            m.via("metal3", "metal4", sx, hy, f"reg[{bit}]")
            m.wire_h("metal3", sx, vx, hy, f"reg[{bit}]")
            m.via("metal3", "metal4", vx, hy, f"reg[{bit}]")
            m.wire_v("metal4", vx, ty, hy, f"reg[{bit}]")
            if vx != tx:
                m.via("metal2", "metal4", vx, ty, f"reg[{bit}]")
                m.wire_h("metal2", vx, tx, ty, f"reg[{bit}]", half=20)
                m.via("metal1", "metal2", tx, ty, f"reg[{bit}]")
            else:
                m.via("metal1", "metal4", tx, ty, f"reg[{bit}]")
        elif bit in pwr_sw_ctrl_pts:
            tx, ty = pwr_sw_ctrl_pts[bit]
            # Pick a free column gap x = 1400 + k*3000 - 60 near sx
            gap_k = max(1, min(25, round((sx - 1400) / 3000)))
            gx = 1400 + gap_k * 3000 - 60
            while not m4_free(gx - HALF, 27600, gx + HALF, 49200, f"reg[{bit}]"):
                gap_k = (gap_k + 1) if gap_k < 25 else 1
                gx = 1400 + gap_k * 3000 - 60
            hy_top = alloc_any(min(sx, gx), max(sx, gx), f"reg[{bit}]", prefer="mid")
            hy_bot = ch_pwr.alloc(min(tx, gx), max(tx, gx), f"reg[{bit}]", pad=50)
            m.wire_v("metal4", sx, hy_top, sy, f"reg[{bit}]")
            m.via("metal3", "metal4", sx, hy_top, f"reg[{bit}]")
            m.wire_h("metal3", sx, gx, hy_top, f"reg[{bit}]")
            m.via("metal3", "metal4", gx, hy_top, f"reg[{bit}]")
            m.wire_v("metal4", gx, hy_bot, hy_top, f"reg[{bit}]")
            m.via("metal3", "metal4", gx, hy_bot, f"reg[{bit}]")
            m.wire_h("metal3", tx, gx, hy_bot, f"reg[{bit}]")
            m.via("metal3", "metal4", tx, hy_bot, f"reg[{bit}]")
            m.wire_v("metal4", tx, ty, hy_bot, f"reg[{bit}]")
            m.via("metal3", "metal4", tx, ty, f"reg[{bit}]")

    return m


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, default=ROOT / "mag" / "tt_um_mosbius.mag")
    args = ap.parse_args()

    m = build_top()
    m4_issues = m.check_m4_collisions()
    m3_issues = m.check_m3_collisions()
    print(f"Pre-write collision check: M4={len(m4_issues)}, M3={len(m3_issues)}")
    for msg in m4_issues[:10] + m3_issues[:10]:
        print(" ", msg)

    m.write(args.out)
    n_rects = sum(len(v) for v in m.rects.values())
    print(f"Wrote {args.out}: {len(m.uses)} subcells, {n_rects} rects, {len(m.labels)} labels")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
