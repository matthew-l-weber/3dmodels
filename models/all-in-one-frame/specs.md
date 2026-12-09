# all-in-one-frame — Engineering Specifications

## Reference Inputs
- **Originals**: `all_in_one_frame.scad` (canonical 105 mm, migrated here), `all_in_one_frame-weber.scad` + `.stl` (half-height test variant), `all_in_one_frame_foundation.scad` + `honeycomb.scad` (foundation variant, unbuilt) — all in `reference/`
- **Photos**: `photos/reference_original_weber.png` (render of the weber STL; no photo of the canonical 105 mm build exists)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PETG (hive strength + heat); PLA acceptable for test fits
- **Design**: Faithful migration, zero geometry changes — 105 x 105 frame with grooved top bar, tabbed ends, spacers, grooved side bars with corner braces. Standing orientation (owner's proven process).

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Overall (X x Y x Z) | 117 x 34 x 105 | +/- 0.3 | Tabs set X; spacers set Y; bars set Z |
| Frame opening | 105 wide, 105 tall | +/- 0.3 | `frame_width/height` |
| Bar width / thickness | 23 / 3 | +/- 0.2 | Top + side bars |
| Frame spacing | 34 | +/- 0.2 | Spacer blocks 3 x 34 x 10 |
| End tabs | 6 long, 8 notch | +/- 0.2 | Grooved both ends |
| Groove fins | 3 deep x 3 wide | +/- 0.2 | Top + both side bars, full length |
| Top notch | r 12 | +/- 0.2 | Through front top slab (confirm intent) |
| Corner braces | 10 size hulls | +/- 0.3 | Top + bottom, both groove lines |

## Owner Flags (confirm — carried over unverified from originals)
- Apidea compatibility unconfirmed (source asks "Apidea compatible?"); verify 105 x 105 + 34 spacing against hardware.
- Weber variant (height 50, single-fin groove, no bottom corners) NOT merged — say if it supersedes this.
- Foundation variant (honeycomb sheet) preserved unbuilt — slow CGAL job, migrate on request.
- Commented 3/4-depth alternate params (177 tall) preserved, not validated.
- Large r12 top notch + standing print need supports (~20% overhang measured on weber STL).

## Printability & Design Constraints
- Orientation: standing as modeled (feet at Z = 0.0 mm) with SUPPORTS under tabs, spacers, groove fins
- Minimum wall: 3.0 mm bars (>= 1.2)
- Slicer starting point: 0.2 mm layers, 3-4 walls, 20% infill, supports on, brim on tall feet

## Verification Checklist
- [x] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded)
- [x] Multi-angle render sheet inspected (no canonical photo; compare weber render for family resemblance)
- [ ] Owner dimension check (Apidea fit, groove/tab clearances, notch intent)
