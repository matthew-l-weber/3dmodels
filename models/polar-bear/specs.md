# polar-bear — Engineering Specifications

## Overview & IP Safety
An original, copyright-safe 3D-printable stylized polar bear figurine standing on all fours.
No Coca-Cola, Paramount, or third-party logos, silhouettes, scarves, bottles, or trademarks are used.
Proportions and aesthetic were derived from an original AI-generated concept turnaround sheet saved under `photos/concept-turnaround.jpg`.

## Reference Inputs
- **Concept image**: `photos/concept-turnaround.jpg` (original studio turnaround: left-side profile + front three-quarter view)
- **Target Printer**: Creality Ender 3 v2 (`220 x 220 x 250 mm`; `200 mm` usable max Z with `50 mm` safety margin, `0.4 mm` nozzle)
- **Recommended Material**: White/matte cream PLA (or PETG for outdoor/durable display)

## Target Dimensions (mm)
| Feature | Target (mm) | Notes |
| --- | --- | --- |
| Overall X (nose tip to tail tip) | ~155–160 | Nose points toward `-X` or `+X` (normalized cleanly) |
| Overall Y (width across hips/ribs) | ~66–72 (verified 77.2) | Centered on `Y = 0.0` (bilaterally symmetric); slightly chunkier than target, matches concept proportions |
| Overall Z (paw bottom to ear tips) | ~100.0 | All 4 paw soles flat-cut cleanly at `Z = 0.0 mm` |
| Back / rump peak Z | ~89–92 | Gentle polar bear arch behind shoulders |
| Belly clearance Z | ~24–28 | Smooth underside curve connecting chest to hindquarters |
| Leg / ankle diameter | >= 14 | Sturdy for clean printing and handling |
| Paw sole width / length | ~19–22 x 24–27 | Flat contact area on bed for stability |
| Ear width / thickness | >= 8 / >= 5 | Rounded with shallow inner cup, thick enough for durability |
| Tail length / diameter | ~9–12 / ~10 | Tucked downward against rump to eliminate steep overhang |

## Printability & Design Constraints
- Single watertight manifold component (`components == 1`), `manifold3d` `NoError`.
- Flat contact planes on all 4 paw soles resting exactly at `Z = 0.0 mm`.
- Smooth rounded transitions via polynomial smooth-union / smooth-subtract SDF primitives so neck, shoulders, chest, belly, hips, legs, paws, head, ears, snout, and tail blend organically.
- Minimum local feature thickness: `>= 1.2 mm` (all limbs/ears/nose are much thicker).
- **Supports**: Because this is a realistic-ish standing quadruped with a raised horizontal belly and chin, **tree/organic supports touching buildplate** are expected and recommended under the belly, chest/chin, and tail underside (we will report the exact overhang percentage from `stl_validate.py`).
- No logos, text, scarves, or detachable accessories.

## Verification Checklist
- [x] `stl_validate.py` passes (`printable: true`, watertight, consistent winding, manifold, `1` component, `Z = 0.0` grounded, fits `220 x 220 x 200 mm`) — verified 2026-12-23: 155.87 x 77.16 x 100.00 mm, 329214 tris, 9.9% overhang (supports expected)
- [x] Multi-angle renders (`renders/polar-bear_compare.png` and `renders/polar-bear_sheet.png`) visually inspected against `photos/concept-turnaround.jpg`
- [x] `models/polar-bear/README.md` and `models/README.md` updated with final verified metrics and AI provenance
