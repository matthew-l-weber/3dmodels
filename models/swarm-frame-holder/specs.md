# swarm-frame-holder — Engineering Specifications

## Reference Inputs
- **Commercial reference**: SwarmReacher™ (bCatch, Inc.) — green U-channel frame-bar clamp on a standard 3/4"-5 ACME extension pole, orange thumb screw through one cheek, cylindrical pole socket centered on the back cheek. Reference photos saved locally in `photos/` (`swarmreacher_frame_mounted.jpg`, `swarmreacher_front_cheek.jpg`, `swarmreacher_bottom_pole_collar.jpg`, `swarmreacher_swarm_in_tree.jpg`, `swarmreacher_ballooning_cluster.png`).
- **Photo-derived proportions**: green cheek ≈ 70–74 mm along the top bar × ~30–36 mm tall; pole socket boss ≈ Ø30 mm centered on the back cheek; orange wing/thumb screw centered on the cheek face. Langstroth frame width 482.6 mm used as scale reference in `photos/swarmreacher_frame_mounted.jpg`.
- **Pole thread**: standard US painter's / broom pole **3/4"-5 ACME** (19.05 mm major, 5.08 mm pitch, 29° included angle, right-hand) — *not* ASME 3/4-6 ACME.
- **Frame bars**: Langstroth wooden top bar 1-1/16 in (27.0 mm) wide × 3/4 in (19.05 mm) tall; wooden bottom bar ~19 mm; one-piece plastic frames similar.
- **Target Printer**: Creality Ender 3 v2 (220 × 220 × 250 mm; 200 mm usable max Z with 50 mm safety margin, 0.4 mm nozzle).
- **Material**: PETG or ASA (summer heat in a vehicle / direct sun softens PLA).

## Design Dimensions (mm)
| Feature | Value (mm) | Tolerance / Clearance | Notes |
| --- | --- | --- | --- |
| U-slot inner width (`slot_w`) | 28.8 | +1.8 mm over 27 mm wooden top bar; +9.8 mm over 19 mm bottom bar | Drop-in for top or bottom bar; M6 thumbscrew takes up the slack |
| U-slot depth (`slot_depth`) | 28.0 | 9 mm above a 19 mm bar | Room for propolis + 4 mm cross-pin above the bar |
| Saddle length (`saddle_len`) | 74.0 | ±0.3 | Along the frame bar (matches ~70–74 mm commercial cheek) |
| Cheek thickness (`cheek_t`) | 8.0 | ±0.2 (`7.5–10.0` range) | Holds captive M6 nut (5.5 mm pocket + 2.5 mm shoulder); asserted `cheek_t - nut_depth >= 1.2` |
| Floor ledge thickness (`floor_t`) | 6.0 | ±0.2 | Supports the bar on both sides of the comb |
| Comb relief gap (`comb_gap`) | 10.0 | +1 mm/side over an 8 mm comb section | Central split in the floor so comb/wax passes freely below the bar |
| Cross-pin hole (`pin_d`) | 4.2 | +0.2 over 4 mm dowel | At X = 24 mm, 5 mm above the bar top; joins the two halves and stops tipping |
| Clamp screw | M6 × 30 wing/thumb screw | Ø6.5 mm through-hole; 10.4 AF × 5.5 mm captive nut pocket | Adjustable travel clamps 19 mm bottom bars and 27 mm top bars |
| Pole socket outer Ø | 31.0 (`socket_r_out = 15.5`) | ~5.5 mm radial wall over thread root | Reinforcement collar resists sideways torque on a 12–24 ft pole |
| Female ACME thread | 3/4"-5, `thread_h = 25.0` | `acme_clearance_d = 0.60` mm diametral (0.30 mm radial) | True single-start right-hand helical sweep at 5.08 mm pitch; ~4.9 engaged turns; Class 2G nut basis (major 19.56+, minor 13.97+) |
| Socket roof | 45° conical ceiling, `roof_h = 10.58` | Apex at Z = 35.58 (`socket_h = 36` default) | Closes helical bore without a flat bridge; `design.scad` asserts `thread_h + roof_h <= socket_h - 0.2` |
| Socket lead-in | 1.0 × 45° outer + inner chamfer | — | Easy hand-start on the pole tip |
| Anti-rotation lock | Ø3.4 mm radial hole at Z = 9 mm | M4 × 10 set screw (or tie wire) | Prevents the holder unscrewing mid-air |
| QMP lure eyelet | Ø5.0 mm through-hole | — | On +Y cheek end for zip-tie / QMP lure |
| 45° support gussets | Y = 12..37 mm, Z = 11..36 mm | 45° slope | Support the back cheek overhang beyond the socket with no supports |

## Assembly & Printability & Design Constraints
- **Two-piece strength orientation**:
  - `design.scad` (back body + integrated ACME socket) prints **socket upright on Z = 0** — true right-hand helical thread, 45° conical roof closes the bore (apex Z = 35.58), 45° gussets support cheek ends, continuous XY perimeter loops wrap the U-arm cross-section. 18.3% of non-bed faces exceed 45° (steep internal ACME flanks plus borderline 45° gusset undersides); the short ~0.7 mm axial flank steps print without supports.
  - `design_front_jaw.scad` prints **flat on its outer cheek face (Z = 0)** — vertical floor ledge, vertical pin/screw holes, 0% problematic overhang (0.99% reported), no supports.
  - `design_test_ring.scad` is a 15 mm tall **through-bored** coupon using the **exact same** `acme_bore_cutter()`, helical phase and `acme_clearance_d`; print first and tune ±0.10 mm to your pole.
- **Minimum wall thickness**: ≥ 5 mm on the socket collar, 6–8 mm on cheeks/ledges (well above the 1.2 mm / 3-perimeter minimum).
- **Bed contact**: `design.stl` 274.6 mm² (socket rim — use a brim), `design_front_jaw.stl` 2396.8 mm², `design_test_ring.stl` 260.5 mm².
- **Assembly**: insert an M6 hex nut into the front jaw's outer hex pocket (or press in an M6 heat-set insert), place the two halves on opposite sides of the frame top bar, slide in the 4 mm × 48 mm retaining pin above the bar to join them, then tighten the M6 wing screw until the bar is clamped against the back cheek. Screw the pole into the socket and lock with the M4 set screw. Insert the pin **from the front** — it seats flush at the back cheek face because the socket collar sits directly below the pin axis and blocks any back protrusion (the 3.2 mm spare length goes to the front R-clip side).
- **Verified zero interference**: back body, front jaw, 27 × 19 mm top bar, bottom bar (19 mm), 8 mm comb sheet in the 10 mm relief gap, and flush-seated cross-pin all have 0.0 mm³ overlap in assembled position (reproduce with `assembly_check.py`).

## Verification Checklist
- [x] `stl_validate.py` passes for all 3 STLs (`printable: true`, watertight, manifold, 1 component, fits 220×220×200 mm, Z = 0 grounded)
- [x] Multi-angle render sheets and `renders/design_compare.png` / `renders/design_front_jaw_compare.png` visually inspected against `photos/`
- [x] Assembled interference check against wooden top bar, bottom bar, comb sheet, cross-pin, helical bore pitch, and roof closure (`assembly_check.py`, exit 0)
- [ ] Print `build/design_test_ring.stl` first and dial in `acme_clearance_d` for your actual pole tip
