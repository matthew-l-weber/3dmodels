# dyson-v10-magnet-bumper — Engineering Specifications

## Concept
Passive magnetic bobby-pin trap that clips onto the front bumper lip of a **Dyson Cyclone V10 Torque Drive / Motorbar** cleaner head. Two identical side-printed modules straddle the center suction slider so steel pins are captured against the underside of a thin magnet-tray floor *before* they can reach the brush roll, wand, or cyclone. Pins are wiped off the tray underside (or removed with a strip of painter's tape) at cleanup.

## Reference Inputs
- **Photos**: `photos/` — **empty pending owner photo** of the V10 front lip with a ruler/caliper scale. No reference photo was used for dimensions; do not treat this model as verified-fit until the 15 mm test slice is printed and checked.
- **Design origin**: Owner's brainstorm notes with Gemini (2026-12-28), selecting Option 1 (clip-on magnetic bumper), Torque Drive / Motorbar head, scrap magnets, and parametric assumptions + test slice.
- **Target Printer**: Creality Ender 3 v2 (`220 x 220 x 200 mm` usable Z, `0.4 mm` nozzle).
- **Material**: PETG preferred (clip flex + snap durability); PLA acceptable for the test slice.

## Assumed Dimensions (mm) — VERIFY WITH CALIPERS
| Feature | Assumed (mm) | Tolerance / Clearance (mm) | Notes |
| --- | --- | --- | --- |
| Head overall width | ~250–256 (unverified) | — | From brainstorm notes only; 2 x 110 mm modules + ~36 mm center gate gap |
| Bumper lip thickness (`lip_t`) | 3.0 | 2.0–5.0 | Front-to-back, assumed clear/gray polycarbonate lip |
| Bumper lip exposed height (`lip_h`) | 9.0 | 5.0–16.0 | Vertical lip above the stock rubber bumper |
| Lip bottom above floor (`lip_floor_y`) | 2.5 | 0.5–8.0 | Stock head rides low; clip bottom sits +0.5 mm above lip bottom |
| Rear clearance behind lip | >= 7.0 | — | `jaw_depth = 7.0`; **check nothing behind the lip blocks the jaw tips** |
| Center suction slider gap | ~36 | — | Middle clearance between left/right modules; adjust module placement |

## Parametric Design (mm)
| Feature | Value (mm) | Rationale |
| --- | --- | --- |
| `module_length` | 110.0 (15.0 test slice) | Fits 220 mm bed with room to spare; print 2 copies |
| `jaw_gap` | `lip_h - jaw_interference` = 8.6 | 0.4 mm vertical snap preload for PETG; set `jaw_interference=0` for pure slip fit |
| `jaw_depth` / `jaw_t` / `front_wall_t` | 7.0 / 2.0 / 2.0 | >= 1.6 mm structural walls; 1.2 mm 45-deg lead-in chamfers on jaw mouths |
| `tray_depth` / `tray_wall_t` / `tray_wall_h` | 11.0 / 1.6 / 8.0 | Universal open trough: 9.4 x 6.8 mm cavity for assorted scrap magnets |
| `tray_floor_t` | 1.2 | 3 layers at 0.2 mm; capture surface 3.0 mm above floor (magnet seat 4.2 mm) for strong pickup |
| `wiper_t` / `wiper_tip_y` / `wiper_tip_land` | 1.8 / 0.5 / 1.2 | 45 deg upper ramp, ~39 deg lower ramp, and 1.2 mm blunt vertical tip land (3 perimeters; ~1.27 mm nominal lip thickness) |
| `clip_floor_clear` | 0.5 | Keeps clip off the floor so it does not drag or push debris away |

## Magnet & Cleanout Guidance
- **Scrap magnets are unmeasured** — the tray is intentionally oversized and open along its length. Drop in HDD curved neodymium segments, small disc/cylinder neos, or ceramic bars in any orientation.
- **Pot completely with 5-minute epoxy** (or hot glue for quick tests). No loose magnet may ever enter the Dyson wand or motor.
- **Steel keeper optional**: lay a thin strip cut from a tin can across the top of the potted magnets before epoxy to concentrate flux downward and shield the V10 electronics.
- **Cleanout**: wipe pins from the 1.2 mm tray underside, or wrap painter's tape around the tray before use and peel it off with the captured pins.
- **Carpet note**: passive pickup at 3–5 mm may not lift pins from dense pile; the leading wiper ramp agitates them upward into the capture zone.

## Printability & Design Constraints
- **Orientation**: Side-printed as exported — XY = C-clip cross-section, Z = 110 mm module length; flat `Z = 0` face on bed, continuous perimeter loops around the clip arms.
- **Overhangs**: 0% (> 45 deg); every face is parallel or perpendicular to the extrusion axis, so no supports are needed.
- **Walls**: >= 1.2 mm everywhere (1.2 mm tray floor = 3 perimeters; wiper tip has a 1.2 mm blunt vertical land).
- **Bed contact**: ~80.5 mm²; use a small slicer brim for the 110 mm tall module if adhesion is marginal.
- **Clearances**: `jaw_interference = 0.40` mm snap preload (PETG); `+0.50 mm` above lip bottom, `+0.50 mm` above floor.

## Verification Checklist
- [x] `stl_validate.py` passes for `build/design.stl` and `build/design_test_slice.stl` (watertight, manifold, 1 component, Z=0 grounded, 0% overhang)
- [x] Multi-angle render sheets visually inspected (`renders/design_sheet.png`, `renders/design_test_slice_sheet.png`) — C-clip jaws, chamfers, open magnet tray, and wiper ramp all present with no boolean artifacts
- [ ] Owner prints the 15 mm test slice and confirms lip fit / snap force / rear jaw clearance
- [ ] Owner measures V10 front lip and scrap magnets, then updates the assumed parameters in `design.scad`
