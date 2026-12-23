# polar-bear-bank — Engineering Specifications (DRAFT, unverified)

> Research placeholder. No geometry exists yet; all values are targets inherited from [polar-bear](../polar-bear/README.md) plus bank-specific constraints.

## Overview
Hollow, original-design polar bear coin bank. Outer dimensions match the figurine; interior holds euro coins retrievable through a belly plug.

## Target Dimensions (mm)
| Feature | Target (mm) | Notes |
| --- | --- | --- |
| Overall X / Y / Z | 155.9 / 77.2 / 100.0 | Inherited from verified figurine |
| Shell wall | 2.5–3.0 | Sturdy for handling + coin weight |
| Interior void slopes | ≤45° from vertical | Support-free inner ceiling (teardrop cavity) |
| Coin slot | ~30 x 4 | Fits €2 (25.75 dia x 2.2 thick); on back with landing rim |
| Retrieval hole / plug | ~45 dia (TBD) | Belly underside, hidden, faces bed; plug = 2nd STL |
| Plug clearance | +0.30 | Friction fit; bayonet/thread TBD in testing |

## Printability & Design Constraints (targets)
- Outer shell: single watertight manifold component, flat paw soles at `Z = 0.0`.
- Tree/organic supports under belly/chin/tail as with the figurine; interior must need none.
- Plug prints separately, flat side down; no supports expected.
- No logos, text, or third-party IP.

## Verification Checklist (not started)
- [ ] `design.py` (or new source) builds shell + slot + plug hole reproducibly
- [ ] `stl_validate.py` passes on body and plug STLs
- [ ] Test print: interior ceiling clean, slot bridges cleanly, plug fits, coins drop + rattle freely
- [ ] Renders inspected; README/specs finalized; registered as ready in `models/README.md`
