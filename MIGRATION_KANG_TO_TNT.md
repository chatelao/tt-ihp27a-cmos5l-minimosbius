# Migration Plan: Kang Bitstream (`tt_um_mosbius`, 196-bit) → TNT Bitstream (`tt_um_tnt_mosbius`, 192-bit)

> **Status:** Reviewed & revised draft for **Neon** signoff — **no implementation started.**
> **Target Executor:** Gemini Hydrogen (once approved).
> **Scope:** `tt-ihp27a-cmos5l-minimosbius` (`ihp-sg13cmos5l`, `2x2` `pgvaa`), its `CMOS5L` chip profile & tooling in `mini-mosbius-configurator`, and pinout/reset documentation in `tt-minimosbius-wing`.

---

## 1. Executive Summary

`tt-ihp27a-cmos5l-minimosbius` was ported from Sky130 (`ttsky25b-minimosbius`) using Andrew Kang's **196-bit** configuration architecture (`kang_bits.py`: 167 matrix switches, 29 device-setting bits, switched external pins `cfg_bus_ext[1..5]`, 12 A-side rail taps, single-output OTA, chain reset on `ui_in[2]`). Meanwhile, `mini-mosbius-configurator` (`DEFAULT_CHIP = TNT`) and the GF180 port (`GF180` in [`mosbius/chips/__init__.py`](../mini-mosbius-configurator/mosbius/chips/__init__.py)) standardize on TNT's **192-bit** architecture (`tnt_bits.py`: 162 matrix switches, 30 device-setting bits, direct-bonded external pins, 6 disjoint rail taps, dual-output OTA with 2-bit mode, chain reset on `rst_n`).

Because the switch matrix topology, row-to-bit ordering, external pin access model, and OTA pinout differ between Kang and TNT, **a direct bit-to-bit remap of a Kang hex bitstream into a TNT bitstream is not possible in general**. Migration requires:

1. **Chip-side redesign (`tt-ihp27a-cmos5l-minimosbius`):** Implement the 192-bit TNT register map, direct-bonded `ua[1..5]` / `ua[0]=ibias` pinout, 6-switch `cfg_bus_pwr`, dual-output `ota_n` (removing the internal LV inverter rather than adding switches), `rst_n` chain reset, and updated xschem testbenches + Magic layout.
2. **Configurator-side retargeting (`mini-mosbius-configurator`):** Switch `CMOS5L` from `kang_bits` / `KANG` to `tnt_bits` / `TNT`, refactor `tools/build_cmos5l_device_library.py` for TNT's `BondedPins` + 150 crosspoint switches, and re-extract `cmos5l_device_library.spice` and `_CMOS5L_BUS_WIRE_CAP`.
3. **Circuit-level retargeting:** Re-route existing examples/designs from their schematic/netlist via `--project` rather than translating raw hex bitstreams.

---

## 2. Exact Architecture Delta (`KANG` / Current `CMOS5L` vs. `TNT`)

Verified directly against `mini-mosbius-configurator/mosbius/chips/{kang_bits.py,tnt_bits.py,__init__.py}`, `mosbius/data/{mosbius,cmos5l,gf180}_device_library.spice`, and `tt-ihp27a-cmos5l-minimosbius/{info.yaml,src/project.v,xschem/ota_n.sch,mag/tt_um_mosbius.mag}`.

| Dimension | Kang / Current `CMOS5L` | TNT (Target) | Delta / Impact |
|---|---|---|---|
| **Shift-register length** | **196 bits** (49 hex chars) | **192 bits** (48 hex chars) | **−4 DFF/AND stages** |
| **Matrix switches (`mosbius_asw_3v3`)** | **167** (144 crosspoint + 6 short + 12 rail + 5 ext) | **162** (150 crosspoint + 6 short + 6 rail + 0 ext) | **−5 matrix switches** (`167 − 5 − 6 + 6 = 162`) |
| **Device-setting bits** | **29** | **30** | **+1 bit** (`ctrl_otan_mode[1:0]` vs. `ctrl_otan_diode`) |
| **Analog pad connection** | `SwitchedPins`: `cfg_bus_ext[1..5]` (5 switches) onto `bus_A[1..5]` | `BondedPins`: direct metal, **0 switches** | Removes 5 series switches (~100–132 Ω each) from analog I/O |
| **`ua[5:0]` pinout** | `ua[0..4]` = `bus1..bus5` (`A1..A5`), `ua[5]` = `ibias` | `ua[0]` = `ibias`, `ua[1]=A1`, `ua[2]=A3`, `ua[3]=A5`, `ua[4]=B2`, `ua[5]=B4` | `info.yaml`, `docs/info.md`, and Wing `J13` patch assignment change |
| **Power-rail switches** | **12 switches**: `cfga_vapwr[1..6]` + `cfga_vgnd[1..6]` (all on side A) | **6 switches**: `cfg_bus_pwr[1..6]` (`VAPWR`: `B1, A4, B6`; `VGND`: `A2, B5, A6`) | **−6 switches**; loses arbitrary rail tapping on any A row |
| **`bus_A` / `bus_B` role partition** | All external pins & rail taps on side A; side B requires `cfg_bus_short` | Pinned `{A1,A3,A5,B2,B4}`, `VAPWR` `{B1,A4,B6}`, `VGND` `{A2,B5,A6}`, free `{B3}` | Disjoint: external probes never compete with rail taps |
| **`cfg_bus_short[1..6]`** | Bits `52, 60, 61, 179, 187, 195` (scattered) | Bits `0, 1, 2, 3, 4, 5` (col 0, rows `1,4,2,5,3,6`) | Same 6 switches, contiguous in col 0 |
| **Shared crosspoint row availability** | **20** `(xpt, bus)` pairs reach rows `1..6`; **6** diff-pair/OTA inputs (`dpn_in*`, `dpp_in*`, `otan_in*`) reach **rows `1..3` only** | Identical row reachability (`20 × 6 + 6 × 3 = 138` switches) | No change to which rows shared crosspoints can reach |
| **Bit order within 6-row columns** | Sequential: row `1,2,3,4,5,6` → offset `0,1,2,3,4,5` | Interleaved: row `1,2,3,4,5,6` → offset `0,2,4,1,3,5` (i.e. bit order `[1,4,2,5,3,6]`); `ab` cols (`18,72,90`) split even→A `1..3`, odd→B `1..3` | Column control wiring must follow TNT's interleaved order |
| **OTA matrix terminals** | Single output `xpt_otan_out` on **bus A** (`rows 1..6`) | **Dual output**: `xpt_otan_outp` on **bus A** (`rows 1..6`) + `xpt_otan_outm` on **bus B** (`rows 1..6`) | **+6 switches** (`outp` added on A; `outm` moves to B) |
| **OTA internal topology & mode bits** | `ctrl_otan_diode` (1 bit: `105`) + internal LV inverter (`XM7`/`XM8`) driving **2** existing switches `x2`/`x3` | `ctrl_otan_mode[1:0]` (2 bits: `190, 191`) driving `x2`/`x3` **directly** (no LV inverter) | **Removes `XM7`/`XM8`**, exposes internal `outb` as `outp`; **0 new internal switches** |
| **Chain reset** | `reset_via="ui2"` (`ui_in[2]` resets shift reg; TT `rst_n` unused) | `reset_via="project"` (TT `rst_n` resets shift reg) | Frees `ui_in[2]`; matches TT harness convention |
| **Shift-register physical layout** | 26 mixed columns (`2×len6 + 8×len7 + 16×len8`) at `y = 28800`; settings scattered across bits `6..194` | `0..155` matrix (`26 × shift_reg_len6`) + **36-bit contiguous tail** (`156..191`) | Uniform `len6` matrix columns + new physical home for 36 tail bits |

### 2.1 OTA Internal Topology & Mode Truth Table (`ota_n`)

In both Kang (`cmos5l_device_library.spice`) and TNT (`mosbius_device_library.spice` / `gf180_device_library.spice`), `XM1` is **permanently diode-connected** (`drain = gate = outp` / `outb`), while `XM2`'s gate (`gate` / `out_gate`) is switched by **two** existing `mosbius_asw_3v3` instances (`x2` between `outp`↔`gate`, `x3` between `outm`↔`gate`):

| `ctrl_otan_mode[1:0]` (`bit 191, bit 190`) | `x2` (`outp↔gate`) | `x3` (`outm↔gate`) | Resulting Mode |
|---|---|---|---|
| `2'b01` (`mode[0]=1, mode[1]=0`) | **ON** | OFF | **Normal OTA amplifier** (`outp` diode-connected mirrors into `XM2`; `outm` is high-Z gain output). Matches `Chip.ota_amplifier_bits = (("ctrl_otan_mode", 0),)`. |
| `2'b10` (`mode[0]=0, mode[1]=1`) | OFF | **ON** | **`outm` diode-connected** (`XM2` diode-connected; equivalent to Kang's `ctrl_otan_diode = 1`). |
| `2'b00` | OFF | OFF | `XM2` gate floating (unused / reset default). |
| `2'b11` | ON | ON | `outp` and `outm` shorted through `gate` (avoid in router). |

> **Key simplification for `ota_n`:** Because `x2` and `x3` already exist in `xschem/ota_n.sch` and `mag/ota_n.mag`, porting `ota_n` to TNT does **not** add any switch cells—it **deletes** the LV inverter (`XM7`, `XM8`), connects `ctrl_mode[0]`/`ctrl_mode[1]` directly to `x2`/`x3`, renames `out` → `outm`, and brings internal `outb` out as pin `outp`.

### 2.2 Complete Device-Setting & Power Bit Remap (Reference)

| Setting / Power Pin | Kang Bit(s) `[lsb, msb]` | TNT Bit(s) `[lsb, msb]` |
|---|---|---|
| `ctrl_pfeta_width` | `155, 163` | `157, 156` |
| `ctrl_pfeta_source` | `171` | `158` |
| `ctrl_pfetb_source` | `178` | `159` |
| `ctrl_pfetb_width` | `194, 186` | `161, 160` |
| `ctrl_dpp_tail` | `148, 156` | `162, 163` |
| `ctrl_mirp_b` | `129, 128` | `164, 165` |
| `ctrl_mirp_a` | `121, 120` | `166, 167` |
| `cfg_bus_pwr[4..6]` (VAPWR) | *(separate `cfga_vapwr[1..6]`, bits `54..59`)* | `168 (B1), 169 (A4), 170 (B6)` |
| `ctrl_dpp_source` | `164` | `171` |
| `cfg_bus_pwr[1..3]` (VGND) | *(separate `cfga_vgnd[1..6]`, bits `46..51`)* | `172 (A2), 173 (B5), 174 (A6)` |
| `ctrl_dpn_source` | `98` | `175` |
| `ctrl_mirn_b` | `77, 76` | `176, 177` |
| `ctrl_mirn_a` | `69, 68` | `178, 179` |
| `ctrl_dpn_tail` | `84, 91` | `180, 181` |
| `ctrl_otan_tail` | `112, 113` | `182, 183` |
| `ctrl_nfetb_width` | `44, 36` | `185, 184` |
| `ctrl_nfetb_source` | `29` | `186` |
| `ctrl_nfeta_source` | `22` | `187` |
| `ctrl_nfeta_width` | `6, 14` | `189, 188` |
| `ctrl_otan_diode` → `ctrl_otan_mode` | `105` (1-bit) | `190, 191` (2-bit) |

---

## 3. Pros & Cons Analysis

### Pros of Migrating to the TNT Bitstream

1. **Ecosystem & configurator alignment:** `DEFAULT_CHIP` (`TNT`) and `GF180` already share `tnt_bits.py`. Migrating `CMOS5L` puts IHP SG13CMOS5L, GF180MCU, and the primary Sky130 chip on one 192-bit contract—simplifying `mini-mosbius-configurator`, comparison reports, and user mental models.
2. **Lower-impedance analog I/O (`BondedPins`):** Removing the 5 `cfg_bus_ext` switches eliminates ~100–132 Ω of series `Ron` (plus switch parasitic capacitance and charge injection) from every external analog pin `ua[1..5]`.
3. **Full dual-output OTA:** Exposing both `xpt_otan_outp` (bus A) and `xpt_otan_outm` (bus B) with 2-bit `ctrl_otan_mode` removes Kang's `absent_terminals[("ota", "outp")]` restriction and matches all TNT OTA examples.
4. **Disjoint external/power bus roles & direct B-side probes:** External pins (`A1, A3, A5, B2, B4`) and rail taps (`B1, A4, B6, A2, B5, A6`) never collide, `bus_B[3]` is free, and side B gains direct external pin access (`ua[4]=B2`, `ua[5]=B4`) without spending a `cfg_bus_short`.
5. **Uniform matrix columns & simpler `ota_n`:** All 26 matrix shift-register columns collapse to uniform `shift_reg_len6` (retiring `len7`/`len8`, saving ~9 µm of vertical height per column), row 7 shrinks from 11 switches to 6 (`cfg_bus_pwr`), and `ota_n` drops its internal LV inverter.
6. **Tiny Tapeout harness consistency:** Resetting via `rst_n` (`reset_via="project"`) frees `ui_in[2]` and matches TT's standard reset convention.

### Cons & Risks of Migrating to the TNT Bitstream

1. **Reopens a signoff-clean layout without committed generator scripts:** `tt-ihp27a-cmos5l-minimosbius` *already* passes Magic GDS/LEF, KLayout DRC, Antenna DRC (fixed in `fbe4ff0`), Magic+Netgen LVS, KLayout flat LVS, TT precheck, docs check, lean C-PEX, and GitHub Actions CI. Worse, per `AUDIT.md §3.1`, the procedural layout generators (`gen_top.py`, `gen_sr_cols.py`, `gen_analog.py`, etc.) are **not committed** to the repo—re-laying out `tt_um_mosbius.mag` cleanly requires recovering or rewriting them first.
2. **New physical floorplan work for the 36-bit tail (`156..191`):** Unlike Kang (where setting bits piggybacked on `shift_reg_len7/8` above each column), TNT requires a contiguous 36-bit tail after column 25, plus re-routing all 156 matrix controls to TNT's `[1,4,2,5,3,6]` row order and all 36 tail controls to the analog blocks and row-7 `cfg_bus_pwr` switches.
3. **Modest net switch reduction (`−5` switches):** Removing 11 switches (`5` ext + `6` rail) is offset by adding 6 switches for `xpt_otan_outp`. Area savings are small and not a justification by themselves.
4. **Testbench churn in `tt-ihp27a-cmos5l-minimosbius`:** Changing `mosbius.sym` and `ota_n.sym` ports breaks all 8 `tb_mosbius_*.sch` decks plus `tb_ota_n_{cmrr,loopgain}.sch` and `tb_shift_reg.sch` (which instantiates `shift_reg_len7.sym`), requiring coordinated updates.
5. **Breaks raw bitstream compatibility with Sky130 Kang (`tt_um_mosbius`):** Hardcoded 49-hex-char Kang bitstreams will not work on a TNT-bitstream CMOS5L chip; circuits must be re-routed from schematic/netlist.
6. **Pinout / Wing & harness update:** `ua[0..5]` changes (`ibias` moves from `ua[5]` to `ua[0]`; `ua[4..5]` move to side B) and reset moves from `ui_in[2]` to `rst_n`. (`tt-minimosbius-wing` already has a 6-channel `J13` patch matrix so no PCB redesign is needed, only doc/config updates.)
7. **Loss of arbitrary A-side rail tapping:** Kang can tie any `bus_A[1..6]` to either rail; TNT fixes rail taps to `{B1,A4,B6}` (`VAPWR`) and `{A2,B5,A6}` (`VGND`).

### Recommendation

- **Migrate** if the `ttihp27a` submission schedule comfortably accommodates recovering/committing procedural layout scripts and completing a full layout → LVS → DRC/antenna → precheck → PEX cycle. The long-term electrical and ecosystem benefits (zero-`Ron` analog pads, dual-output OTA, unified 192-bit map with `TNT` and `GF180`) are well worth a one-time clean rebuild—and committing the layout generators fixes `AUDIT.md §3.1` at the same time.
- **Defer** if tapeout is imminent, because the current Kang-based `CMOS5L` layout is already signoff-clean and fully supported by `mini-mosbius-configurator`.

---

## 4. Phased Execution Plan for Gemini Hydrogen

> **Rules for Hydrogen:**
> - Execute phases strictly in order; do not start layout edits before Phase 2 simulation and bit-map verification pass.
> - Work on a dedicated branch (e.g., `migrate/tnt-192bit`) in each touched repo.
> - Preserve all SG13CMOS5L constraints (`TopMetal1` forbidden, `Metal4` power stripes `≥ 2.1 µm`, analog pins `3.0 µm`, digital pins `0.3 µm`, NMOS bulk tied to `VGND`).

### Phase 0 — Baseline Lock, Decisions & Generator Recovery
- [ ] **Resolve open decisions with user/Neon (§5):** macro naming (`tt_um_mosbius` vs. renamed), schedule gate, and whether original layout generator scripts exist outside the repo.
- [ ] Tag current signoff state in `tt-ihp27a-cmos5l-minimosbius` (e.g., `git tag cmos5l-kang-196bit-signoff`).
- [ ] Record baseline numbers from `AUDIT.md` (`Ron_max = 131.8 Ω`, `ota_n` `31.34 dB / 42.11 MHz / 86.02°`, DRC=0, antenna=0 after `fbe4ff0`, LVS=match, precheck=10/10).
- [ ] **Layout generator prerequisite (`AUDIT.md §3.1`):** Locate/import existing procedural layout scripts into `scripts/` (or plan to write clean, committed Python/Tcl generators for Phase 3—do **not** hand-edit flat `tt_um_mosbius.mag`).
- [ ] Run `pytest` in `mini-mosbius-configurator` to verify a clean baseline before changes.

### Phase 1 — Schematic, Symbol & Testbench Redesign (`tt-ihp27a-cmos5l-minimosbius`)
- [ ] **OTA (`xschem/ota_n.{sch,sym}`):**
  - Remove LV inverter `XM7`/`XM8` and internal net `ctrl_diode_b`.
  - Replace 1-bit `ctrl_diode` with 2-bit `ctrl_mode[1:0]`: wire `ctrl_mode[0]` directly to `x2` (`outp↔gate`) and `ctrl_mode[1]` directly to `x3` (`outm↔gate`).
  - Expose `outb` as output pin `outp` and rename `out` → `outm` (matching TNT `mosbius_device_library.spice` and `gf180_device_library.spice`).
- [ ] **Shift register (`xschem/shift_reg*.{sch,sym}`):**
  - Trim chain from **196** to **192** bits: `ctrl_out[0..155]` (`26 × shift_reg_len6`) + `ctrl_out[156..191]` (36-bit tail, e.g., `6 × shift_reg_len6` or block-matched lengths summing to 36).
  - Retire unused `shift_reg_len7`/`shift_reg_len8` from `shift_reg.sch` (keep or clean up consistently across `xschem/` and `mag/`).
  - Wire async reset (`rstb`) to the Tiny Tapeout `rst_n` pin instead of `ui_in[2]`.
- [ ] **Core array (`xschem/mosbius.{sch,sym}` & `xschem/tt_um_mosbius.sch`):**
  - Remove `cfg_bus_ext[5:1]` (5 switches) and `bus_A_int`/`bus_B_int` split; bond `ua[1..5]` directly to `bus_A[1], bus_A[3], bus_A[5], bus_B[2], bus_B[4]` and move `ibias` to `ua[0]`.
  - Replace `cfga_vapwr[6:1]` + `cfga_vgnd[6:1]` (12 switches) with `cfg_bus_pwr[6:1]` (6 switches: `6→B6/VAPWR`, `5→A4/VAPWR`, `4→B1/VAPWR`, `3→A6/VGND`, `2→B5/VGND`, `1→A2/VGND`).
  - Add 6 switches for `cfga_otan_outp[6:1]` (`xpt_otan_outp` ↔ `bus_A[1..6]`) and move `cfgb_otan_outm[6:1]` (`xpt_otan_outm` ↔ `bus_B[1..6]`).
  - Re-wire `tt_um_mosbius.sch` shift-register `reg[191:0]` outputs to `mosbius.sym` matching **exact** TNT bit indices—including `[1,4,2,5,3,6]` row interleaving within 6-row columns and even/odd A/B splitting in the 3 `ab` columns (`18, 72, 90`).
  - Confirm totals: **162** matrix switches (`150` crosspoint + `6` short + `6` pwr) and **192** config bits.
- [ ] **Metadata (`info.yaml`, `src/project.v`, `docs/info.md`):**
  - Update `info.yaml` pinout (`ui[2]: ""`, `ua[0]: "ibias"`, `ua[1..5]` updated to TNT bus labels) and `docs/info.md` (192 bits, 162 switches, `rst_n`, `ua[0..5]`).
  - Update `src/project.v` comments if needed (keep `(* blackbox *)` interface intact).
- [ ] **Update xschem testbenches:**
  - Update `tb_ota_n_cmrr.sch`, `tb_ota_n_loopgain.sch` (new `outp`/`outm`/`ctrl_mode[1:0]` pins), `tb_shift_reg.sch` (replace `shift_reg_len7` with `shift_reg_len6` / 192-bit chain), and all `tb_mosbius_*.sch` decks that instantiate `mosbius.sym` (at minimum `tb_mosbius_ringo.sch`, `tb_mosbius_ota_stab.sch`, `tb_mosbius_dpn_ac.sch`, `tb_mosbius_dpn_dc.sch`).

### Phase 2 — Pre-Layout Verification (`tt-ihp27a-cmos5l-minimosbius`)
- [ ] **Automated 192-bit map equivalence check (mandatory gate before layout):**
  - Netlist `tt_um_mosbius.sch` with `xschem -n` and run a verification script asserting **100% 1-to-1 equality** between every `reg[0..191]` net connection and `mini-mosbius-configurator/mosbius/chips/tnt_bits.py` (`MATRIX_BITS` + `DEVICE_SETTING_BITS`).
- [ ] **Shift-register simulation (`tb_shift_reg`):**
  - Shift 192-bit pattern MSB-first (`bit 191` first, `bit 0` last); verify `uo_out[0]` readback, async clear via `rst_n`, and `enable=0` output gating across `VDPWR ∈ {1.08, 1.2, 1.5} V`.
- [ ] **OTA simulation (`tb_ota_n_loopgain`, `tb_ota_n_cmrr`, `tb_mosbius_ota_stab`):**
  - Verify `ctrl_mode = 2'b01` (normal amplifier, `outm` high-Z gain node) and `ctrl_mode = 2'b10` (`outm` diode-connected); confirm gain/UGB/PM stay comparable to baseline.
- [ ] **Top-level functional smoke sims:** Run `tb_mosbius_ringo` and `tb_mosbius_dpn_dc` with TNT-encoded control vectors.

### Phase 3 — Physical Floorplan & Procedural Layout (`tt-ihp27a-cmos5l-minimosbius`)
Current `mag/tt_um_mosbius.mag` (`magscale 1 2`, 1 unit = `0.005 µm`, die `80832 × 62748` = `404.16 × 313.74 µm`) places 156 switches in `26 × 6` (`x = 1400..76400`, pitch `3000`; `y = 3200..21200`, pitch `3600`), 11 switches in row 7 (`y = 24800`), 26 mixed `shift_reg_len{6,7,8}` at `y = 28800`, and analog blocks at `y = 41600` and `y = 50800` (with `x = 30000..76400` at `y = 50800` largely open).

- [ ] **Commit procedural generators under `scripts/`** so the entire layout is reproducible (`AUDIT.md §3.1`).
- [ ] **`mag/ota_n.mag`:** Remove LV inverter `XM7`/`XM8`, expose `outp` (`outb`) and `outm` (`out`), and bring out `ctrl_mode[0]`/`ctrl_mode[1]` directly to `x2`/`x3`.
- [ ] **Shift register & 36-bit tail placement:**
  - Replace the 26 mixed `shift_reg_len{6,7,8}` columns at `y = 28800` with **26 × `shift_reg_len6`** (`ctrl_out[0..155]`), freeing ~`9.0 µm` of vertical height above the matrix columns.
  - Place the **36-bit tail** (`ctrl_out[156..191]`, e.g., `6 × shift_reg_len6`) contiguously after column 25 in either the freed `y ≈ 36000..41000` channel or the open `x = 30000..76400, y = 50800` band adjacent to the analog blocks, keeping clock/reset skew and routing congestion low.
  - Route async reset from the top-level `rst_n` pin (`x ≈ 33600, y = 62548`) instead of `ui_in[2]`; verify antenna protection (`sg13cmos5l_antennanp`) on `ui_in[0]`, `ui_in[1]`, `clk`, and `rst_n`.
- [ ] **Switch matrix & analog pin routing (`mag/tt_um_mosbius.mag`):**
  - Shrink row 7 (`y = 24800`) from 11 switches to **6 switches** (`cfg_bus_pwr[1..6]`) wired to `{B1,A4,B6}` (`VAPWR`) and `{A2,B5,A6}` (`VGND`).
  - Remove the 5 `cfg_bus_ext` switches and bond `ua[1..5]` directly on `Metal4`/`Metal3` to `{bus_A[1], bus_A[3], bus_A[5], bus_B[2], bus_B[4]}`; route `ua[0]` directly to `mirror_n` `ibias`.
  - Wire column 0 to `cfg_bus_short[1..6]`, wire the `xpt_otan_outp` column to `bus_A[1..6]` and `xpt_otan_outm` column to `bus_B[1..6]`, and ensure every 6-row column's control lines follow TNT's `[1,4,2,5,3,6]` bit order.
- [ ] Export fresh GDS/LEF from Magic (`0` CIF errors, `TV1 = 0`, `TM1 = 0`).

### Phase 4 — Signoff Verification (`tt-ihp27a-cmos5l-minimosbius`)
- [ ] **KLayout DRC (`ihp-sg13cmos5l.drc`, `main`):** `0` errors.
- [ ] **KLayout Antenna DRC (`antenna.drc`):** `0` violations (check `ui_in[0]`, `ui_in[1]`, `clk`, `rst_n`).
- [ ] **KLayout Density DRC (`density.drc`):** Run locally to confirm no max-density violations (`AUDIT.md §2.4`).
- [ ] **Magic + Netgen LVS:** `Circuits match uniquely.` with `0` property errors.
- [ ] **KLayout Flat LVS (`run_lvs.py`):** `0` errors, `0` warnings.
- [ ] **Tiny Tapeout Precheck (`precheck.py`):** `10/10` checks PASS.
- [ ] **Documentation check (`tt_tool.py --check-docs`):** PASS.
- [ ] **Post-layout PEX (`ngspice`):** Re-verify `mosbius_asw_3v3` `Ron`, `ota_n` gain/UGB/PM (both modes), and `tb_mosbius_ringo` (TT 27 °C mandatory; `mos_ss`/`125°C`/`1.08V`/`3.0V` and `mos_ff`/`-40°C`/`1.32V`/`3.6V` corners recommended per `AUDIT.md §2.3`).
- [ ] **Remote CI:** Verify GitHub Actions `gds`, `precheck`, `viewer`, and `docs` all pass.

### Phase 5 — Configurator & Report Retargeting (`mini-mosbius-configurator`)
- [ ] **Refactor `tools/build_cmos5l_device_library.py`** (mirroring `tools/build_gf180_device_library.py` / `mosbius_device_library.spice`):
  - Remove Kang's `rename_bus_nodes()` (`bus_A[1..5] → pad_ua1..5` and `bus_[AB]_int → bus_[AB]`), since TNT's `mosbius` subckt exposes `bus_A[6:1]` and `bus_B[6:1]` directly with no `pad_ua*` ports.
  - Update `_verify()` coupling-cap count from **`144` → `150`** (`162 − 6 short − 6 pwr = 150`) and drop the `pad_ua1..pad_ua5` port checks.
  - Re-extract `COUPLING_F` (currently `45.58f`) from the new layout if column geometry changed, then regenerate `mosbius/data/cmos5l_device_library.spice` (`--check` passes).
- [ ] **Update `CMOS5L` in `mosbius/chips/__init__.py`** (mirroring `GF180`'s TNT bindings):
  - `num_bits=tnt_bits.NUM_BITS` (`192`), `matrix_bits=tnt_bits.MATRIX_BITS`, `setting_bits=tnt_bits.DEVICE_SETTING_BITS`
  - `pins=TNT.pins`, `device_terminals=TNT.device_terminals`, `ua_index=TNT.ua_index`
  - `ibias_ua=0`, `reset_via="project"`
  - `ota_amplifier_bits=(("ctrl_otan_mode", 0),)`, `ota_setting_fields=TNT.ota_setting_fields`, `absent_terminals={}`
  - Keep `key="cmos5l"`, `macro="tt_um_mosbius_cmos5l"` (unique in `CHIP_BY_MACRO`—do **not** collide with `KANG`'s `"tt_um_mosbius"`), `vdpwr=1.2`, `pdk="ihp-sg13cmos5l"`, `bulk_follows_source=False`, `pmos_width_per_finger=5.0`.
- [ ] **Re-extract `_CMOS5L_BUS_WIRE_CAP`:** Run `tools/extract_bus_caps.py` on the new `mag/tt_um_mosbius.mag` (it automatically derives the 12 rows from `CMOS5L.pins.rows`, `cfg_bus_short`, and `cfg_bus_pwr`) and update `_CMOS5L_BUS_WIRE_CAP` in `mosbius/chips/__init__.py`.
- [ ] **Verify tests & platform report pipeline:**
  - Run `pytest` (especially `tests/test_simulate.py`, `tests/test_spice.py`, `tests/test_report.py`, `tests/test_route_sticky.py`).
  - Route all 7 examples (`inverter`, `diffamp`, `pdiffamp`, `ring`, `otabuf`, `currentsource`, `srlatch`) for `tt_um_mosbius_cmos5l` and verify `tools/report/run_platform_sim.sh cmos5l` + `extract_metrics.py` + `generate_plots.py` succeed.

### Phase 6 — Wing & Documentation Cleanup
- [ ] **`tt-minimosbius-wing`:** Confirm no PCB hardware changes are needed (`J13` 6-channel patch matrix in `hw_design.md` already handles `ua[0..5]` remapping across shuttles/PDKs), and update `hw_design.md` line 79 (which currently lists `ui_in[2]=rst_n` for mini-MOSbius) to note that TNT-bitstream chips use TT's `rst_n` while Kang chips use `ui_in[2]`.
- [ ] **`tt-ihp27a-cmos5l-minimosbius`:** Update `README.md`, `docs/info.md`, and `AUDIT.md` so no stale 196-bit / 167-switch / `cfg_bus_ext` / `ui_in[2]` reset references remain.

---

## 5. Open Decisions for Neon Signoff

1. **Macro naming across repos:** `tt-ihp27a-cmos5l-minimosbius/info.yaml` currently uses `top_module: "tt_um_mosbius"`, while `mini-mosbius-configurator` uses `macro="tt_um_mosbius_cmos5l"` (because `KANG` already owns `"tt_um_mosbius"` in `CHIP_BY_MACRO`). Should `info.yaml` stay `tt_um_mosbius` or rename to `tt_um_tnt_mosbius` / `tt_um_mosbius_cmos5l` to match the configurator and avoid confusion on `ttihp27a`?
2. **Schedule gate:** Is there enough margin before the `ttihp27a` deadline to absorb generator recovery/authoring + Phases 1–4?
3. **Layout generator recovery (`AUDIT.md §3.1`):** Are the original `gen_top.py` / `gen_sr_cols.py` / `gen_analog.py` scripts available in a local scratch folder to commit first, or should Hydrogen author fresh generators?
4. **36-bit tail placement preference:** Place the 36-bit tail (`ctrl_out[156..191]`) in the freed `y ≈ 36000..41000` channel right above the 26×`len6` columns, or in the open `x = 30000..76400, y = 50800` band beside `diff_p`/`mirror_p`?
