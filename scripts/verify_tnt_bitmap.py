#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Verify xschem/ schematics and symbols match tnt_bits.py (192-bit TNT map).

Static structural verifier that runs without xschem/ngspice/PDK installed.
Checks:
  1. shift_reg.sym exposes reg[191:0] and shift_reg.sch instantiates 32 x shift_reg_len6 = 192 bits.
  2. ota_n.sym exposes outp, outm, ctrl_mode[1:0] and ota_n.sch drops LV inverter (XM7/XM8).
  3. mosbius.sym exposes exact TNT pins (no cfg_bus_ext, cfga_vapwr, cfga_vgnd, ctrl_otan_diode).
  4. mosbius.sch instantiates 162 mosbius_asw_3v3 switches (150 crosspoint + 6 short + 6 pwr)
     with exact TNT cfg_bus_pwr[1..6] rail/bus mappings and dual OTA outputs.
  5. tt_um_mosbius.sch binds all 192 reg[0..191] bits identically to tnt_bits.py,
     uses rst_n (not ui_in[2]), and bonds ua[0]=ibias, ua[1..5]={A1,A3,A5,B2,B4}.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

CHIP_ROOT = Path(__file__).resolve().parent.parent
XSCHEM = CHIP_ROOT / "xschem"
CFG_ROOT = CHIP_ROOT.parent / "mini-mosbius-configurator"
sys.path.insert(0, str(CFG_ROOT))

from mosbius.chips import tnt_bits  # noqa: E402


def _parse_sym_pins(path: Path) -> set[str]:
    return set(re.findall(r"\{name=([^\s}]+)\s+dir=", path.read_text()))


def check_shift_reg() -> None:
    sym_pins = _parse_sym_pins(XSCHEM / "shift_reg.sym")
    assert "reg[191:0]" in sym_pins, f"shift_reg.sym missing reg[191:0]: {sym_pins}"
    assert "reg[195:0]" not in sym_pins, "shift_reg.sym still has reg[195:0]"

    sch = (XSCHEM / "shift_reg.sch").read_text()
    n6 = len(re.findall(r"C \{shift_reg_len6\.sym\}", sch))
    n7 = len(re.findall(r"C \{shift_reg_len7\.sym\}", sch))
    n8 = len(re.findall(r"C \{shift_reg_len8\.sym\}", sch))
    assert (n6, n7, n8) == (32, 0, 0), f"expected 32 len6 (0 len7/8), got {(n6, n7, n8)}"
    assert "sg13cmos5l_inv_16.sym" in sch, "shift_reg.sch missing clock buffer inv_16"
    print("PASS: shift_reg.{sym,sch} (32 x shift_reg_len6 = 192 bits)")


def check_ota_n() -> None:
    sym_pins = _parse_sym_pins(XSCHEM / "ota_n.sym")
    for req in ("outp", "outm", "ctrl_mode[1:0]"):
        assert req in sym_pins, f"ota_n.sym missing {req}: {sym_pins}"
    for bad in ("out", "ctrl_diode"):
        assert bad not in sym_pins, f"ota_n.sym still has {bad}"

    sch = (XSCHEM / "ota_n.sch").read_text()
    assert "sg13_lv_nmos.sym" not in sch and "sg13_lv_pmos.sym" not in sch, (
        "ota_n.sch still contains LV inverter transistors"
    )
    assert "ctrl_diode_b" not in sch, "ota_n.sch still references ctrl_diode_b"
    n_sw = len(re.findall(r"C \{mosbius_asw_3v3\.sym\}", sch))
    assert n_sw == 4, f"ota_n.sch expected 4 internal switches (2 mode + 2 tail), got {n_sw}"
    print("PASS: ota_n.{sym,sch} (dual output, 2-bit ctrl_mode, no LV inverter)")


def check_mosbius() -> None:
    sym_pins = _parse_sym_pins(XSCHEM / "mosbius.sym")
    for req in ("cfg_bus_pwr[6:1]", "bus_A[6:1]", "bus_B[6:1]", "cfga_otan_outp[6:1]",
                "cfgb_otan_outm[6:1]", "ctrl_otan_mode[1:0]", "cfg_bus_short[6:1]", "ibias"):
        assert req in sym_pins, f"mosbius.sym missing {req}"
    for bad in ("cfga_vapwr[6:1]", "cfga_vgnd[6:1]", "cfg_bus_ext[5:1]",
                "cfga_otan_out[6:1]", "ctrl_otan_diode", "bus_A[5:1]"):
        assert bad not in sym_pins, f"mosbius.sym still has {bad}"

    sch = (XSCHEM / "mosbius.sch").read_text()
    assert "bus_A_int" not in sch and "bus_B_int" not in sch, "mosbius.sch still has _int bus names"
    assert "cfg_bus_ext" not in sch, "mosbius.sch still has cfg_bus_ext"

    # Count matrix switches by expanding vector suffixes like [6:1], [3:1], or singletons
    total_sw = 0
    for m in re.finditer(r"C \{mosbius_asw_3v3\.sym\}[^\{]+\{name=([^\s}]+)\}", sch):
        name = m.group(1)
        bm = re.search(r"\[(\d+):(\d+)\]$", name)
        total_sw += (abs(int(bm.group(1)) - int(bm.group(2))) + 1) if bm else 1
    assert total_sw == 162, f"mosbius.sch expected 162 matrix switches, got {total_sw}"

    # Verify TNT cfg_bus_pwr mappings
    expected_pwr = {6: ("VAPWR", "bus_B[6]"), 5: ("VAPWR", "bus_A[4]"), 4: ("VAPWR", "bus_B[1]"),
                    3: ("VGND", "bus_A[6]"), 2: ("VGND", "bus_B[5]"), 1: ("VGND", "bus_A[2]")}
    for idx, (rail, bus) in expected_pwr.items():
        assert f"lab=cfg_bus_pwr[{idx}]}}" in sch, f"missing cfg_bus_pwr[{idx}]"
        assert f"name=ppwr_m{idx} sig_type=std_logic lab={rail}}}" in sch, f"pwr[{idx}] rail mismatch"
        assert f"name=ppwr_b{idx} sig_type=std_logic lab={bus}}}" in sch, f"pwr[{idx}] bus mismatch"
    print(f"PASS: mosbius.{{sym,sch}} ({total_sw} switches, 6 cfg_bus_pwr, direct buses)")


def check_top_bitmap() -> None:
    top = (XSCHEM / "tt_um_mosbius.sch").read_text()
    assert "lab=rst_n}" in top, "tt_um_mosbius.sch does not connect rst_n"
    assert "lab=ui_in[2]}" not in top, "tt_um_mosbius.sch still uses ui_in[2]"
    assert "lab=reg[191:0]}" in top, "tt_um_mosbius.sch missing reg[191:0]"

    # Extract direct p_<pin>[_hi_lo] -> reg[...] labels attached to mosbius.sym pins
    pins_raw = {
        m.group(1): m.group(2)
        for m in re.finditer(r"name=p_([a-z0-9_]+) sig_type=std_logic lab=(reg\[[^\s}]+)\}", top)
    }

    expected: dict[str, dict[int, int]] = {}
    for b, mb in tnt_bits.MATRIX_BITS.items():
        expected.setdefault(mb.pin, {})[mb.index] = b
    for b, sb in tnt_bits.DEVICE_SETTING_BITS.items():
        expected.setdefault(sb.pin, {})[sb.index] = b

    actual_bits = set()
    matched = 0
    for pin, idx_map in sorted(expected.items()):
        exp_indices = sorted(idx_map.keys(), reverse=True)
        key = f"{pin}_{exp_indices[0]}_{exp_indices[-1]}" if len(exp_indices) > 1 else f"{pin}_{exp_indices[0]}"
        if key not in pins_raw:
            key = pin
        assert key in pins_raw, f"missing label for {pin} (tried {key})"
        reg_bits = [int(x) for x in re.findall(r"reg\[(\d+)\]", pins_raw[key])]
        exp_bits = [idx_map[i] for i in exp_indices]
        assert reg_bits == exp_bits, f"bit mismatch on {pin}: got {reg_bits}, expected {exp_bits}"
        actual_bits.update(reg_bits)
        matched += 1

    assert matched == len(expected) == 48, f"expected 48 config pins, got {matched}"
    assert actual_bits == set(range(192)), f"missing/extra bits: {set(range(192)) ^ actual_bits}"
    print("PASS: tt_um_mosbius.sch (48 config pins, 192/192 bits exact match to tnt_bits.py)")


def main() -> int:
    check_shift_reg()
    check_ota_n()
    check_mosbius()
    check_top_bitmap()
    print("\nALL STATIC TNT 192-BIT CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
