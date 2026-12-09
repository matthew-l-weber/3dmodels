# vent — Engineering Specifications

## Reference Inputs
- **Originals**: `vent.scad` + `vent.stl` (180 mm) and `vent_small.scad` + `vent_small.stl` (130 mm) at repo root; identical except length and mount-hole diameter (see `reference/`)
- **Photos**: `photos/reference_original.png` (render of the original 180 mm STL)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PETG (outdoor apiary use); PLA acceptable
- **Design**: Faithful migration — one parametric file covers both sizes (`vent_length`, `vent_mount_d`); reoriented flat for support-free printing. Geometry otherwise byte-identical in intent to the originals.

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Plate (flat X x Y x Z) | 180 x 30 x 2 | +/- 0.2 | Original `length/height/width`; small: 130 long |
| Vent holes | d 4.0, 10 pitch, staggered | +/- 0.15 | 4 rows; edge rows form notches (preserved) |
| Mount holes (x2) | d 2.0 (std) / 2.2 (small) | +/- 0.1 | Near bottom corners of plate |
| Feet (x2) | 15 x 3 x 4 | +/- 0.2 | At quarter points |
| Back spine | 15 x 2 x (L-20), 5 deg twist | +/- 0.5 | Twist preserved UNVERIFIED (see flags) |
| Flat footprint | 180 x 30 x ~16 | — | Fits bed; small: 130 x 30 x ~16 |

## Owner Flags (confirm — carried over unverified from originals)
- Back spine has a 5-degree Z twist and spans past both feet — confirm intentional.
- Hole loop places half-holes on the plate's top edge and both ends — confirm intended as notches.
- 2 mm plate is thin — brim recommended; confirm stiff enough in use.

## Printability & Design Constraints
- Orientation: flat on the 180 x 30 face (largest flat face at Z = 0.0 mm) — vent holes print vertically, no supports
- Minimum wall: 2.0 mm plate (>= 1.2); holes d 4.0 self-supporting vertically
- Slicer starting point: 0.2 mm layers, 3 walls, 20% infill, brim, no supports
- Small variant: same gates via `openscad -D vent_length=130 -D vent_mount_d=2.2` + validate + render (see README)

## Verification Checklist
- [x] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded)
- [x] Multi-angle render sheet + compare against original render inspected
- [x] Small variant built with `-D` flags and validated
