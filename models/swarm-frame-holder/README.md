# swarm-frame-holder

A two-piece, Swarm Reacher–style Langstroth frame holder for standard US **3/4"-5 ACME** painter's/broom extension poles. It drops onto a wooden top bar (27 mm) or bottom bar (19 mm), clamps it with an M6 wing/thumbscrew held in a captive nut pocket, and uses a 4 mm cross-pin above the bar to join the two halves and stop a heavy, bee-laden frame from tipping out. A 10 mm comb relief gap splits the floor ledges so drawn comb passes cleanly below the bar, and a reinforced Ø31 mm socket with an M4 anti-rotation set-screw hole keeps the holder from unscrewing on a 12–24 ft pole. Print in **PETG or ASA** (not PLA) for summer heat and sun.

## Files
- [specs.md](./specs.md) — dimensions, clearances, ACME thread basis, assembly and print orientation
- [design.scad](./design.scad) — back body + integrated 3/4"-5 ACME socket (parametric OpenSCAD, Customizer-annotated)
- [design_front_jaw.scad](./design_front_jaw.scad) — front cheek/ledge with captive M6 nut pocket and cross-pin hole
- [design_test_ring.scad](./design_test_ring.scad) — 15 mm ACME thread test coupon (print first to dial in pole fit)
- [saddle_params.scad](./saddle_params.scad), [acme_thread.scad](./acme_thread.scad) — shared parameters and single-start helical female ACME bore generator
- [assembly_check.py](./assembly_check.py) — assembled interference check (helical bore/pitch, roof closure, bars, comb, cross-pin) via `trimesh` + `manifold3d`
- [photos/](./photos/) — reference photos of the commercial SwarmReacher™
- [renders/](./renders/) — multi-angle contact sheets and photo comparisons (`design_compare.png`, `design_front_jaw_compare.png`)
- [build/](./build/) — exported `.stl` and `.3mf` for all three parts

## Verified Results
| STL | Bounding dimensions (X × Y × Z mm) | Validation |
| --- | --- | --- |
| [build/design.stl](./build/design.stl) | `34.00 × 80.95 × 53.45` | `printable: true`, 1 component, watertight, manifold, Z=0 grounded (274.6 mm²), 18.3% overhang >45° (steep helical ACME flanks; 45° roof/gussets) |
| [build/design_front_jaw.stl](./build/design_front_jaw.stl) | `34.00 × 74.00 × 17.40` | `printable: true`, 1 component, watertight, manifold, Z=0 grounded (2396.8 mm²), 0.99% overhang >45° |
| [build/design_test_ring.stl](./build/design_test_ring.stl) | `31.00 × 27.00 × 15.00` | `printable: true`, 1 component, watertight, manifold, Z=0 grounded (260.5 mm²), 25.3% overhang >45° (helical ACME flanks; through bore) |

Assembly interference verified (`assembly_check.py`, exit 0): 0.0 mm³ overlap between the two printed parts, a 27 × 19 mm wooden top bar, a 19 mm bottom bar, an 8 mm comb sheet in the 10 mm relief gap, and the 4 mm cross-pin seated flush at the back cheek; bore radius varies helically from 7.28 to 10.08 mm, repeats at the 5.08 mm pitch, and the conical roof closes at Z = 35.58 mm.

**Recommended Ender 3 v2 slicer settings**:
- **Orientation**: as exported (`design.stl` on socket rim, `design_front_jaw.stl` flat on cheek, `design_test_ring.stl` on rim)
- **Material**: PETG (preferred) or ASA; 0.20 mm layer height
- **Walls / Perimeters**: 4–5 (`1.6–2.0 mm`) on the socket; 4 on the jaw; 100% infill in the socket collar (slicer modifier) and 30–40% Gyroid elsewhere
- **Supports**: none required (brim recommended for the socket rim and test ring); the steep internal helical flanks are the only >45° faces and print as short ~0.7 mm axial steps
- **Hardware**: M6 × 30 wing/thumb screw + M6 hex nut (or heat-set insert), 4 mm × 48 mm dowel/rod + R-clip for the pin (insert from the front; seats flush at back), M4 × 10 set screw for the anti-rotation lock

## AI Provenance
- Designed with: OpenCode (Hy4.1 flash Free) with the `cad-to-stl` workflow skill
- Date: 2026-12-28

## References
- **SwarmReacher™ product & photos** — bCatch, Inc., https://www.swarmreacher.com/ (site footer: "©2022 by bCatch, Inc"); product page https://www.swarmreacher.com/product-page (404 at time of capture). Reference images downloaded from `https://static.wixstatic.com/media/` (original filenames `c41e2a_244697c9dfc840cf8b670913029e099e~mv2.jpg`, `c41e2a_88e0756203c44ef4b0e024bb3ac5da86~mv2.jpg`, `c41e2a_9f108aa200674892b972f40d75d78f57~mv2.jpg`, `c41e2a_8b99effc57ca45829917eda4a38243af~mv2.png`, `c41e2a_e9a0e5778fa3438b9d3ed58351efcc47~mv2.jpg`). License: not stated on the source page; retained for design reference only, no geometry imported.
- **HillCo Buzz — Swarm Reacher** — https://www.hillco.buzz/products/swarm-reacher (product description accessed via search snippet; live fetch rate-limited). License: not stated; used for product/design context only.
- **Thingiverse #6351629, "Christmas Light Hanger for broom or painter pole"** — https://www.thingiverse.com/thing:6351629, and its underlying thread reference **#84774, "Broom and Paint Handle Threads 3/4\"x5" by halley**, https://www.thingiverse.com/thing:84774, verbatim license: "CC BY". Thread standard only; no STL/SCAD geometry imported.
- **Loftsmith, "Painter's pole thread size: 3/4-5 Acme Size and Fit"** — By the Loftsmith team, updated 11 November 2026, https://loftsmith.com/guides/painters-pole-thread-size (basic 3/4-5 ACME dimensions, Class 2G limits, 0.30 mm radial play / 0.60 mm diametral clearance for printed sockets, upright-socket orientation). License: not stated on page; numerical reference only.
- **Dependable Acme, "Internal and External Thread Dimensions"** — https://www.dependableacme.com/internal-and-external-thread-dimensions/ (Class 2G thread limits). License: not stated on page.
- **Mr. LongArm FAQ** — https://mrlongarm.com/frequently-asked-questions/ ("standard US 3/4 inch, 5 threads per inch"). License: not stated on page.
- **Max-Gain Systems, "Painter's Pole Male Attachment (Stainless Steel)"** — https://mgs4u.com/product/painters-pole-male-attachment-stainless-steel/ ("standard 3/4 x 5 ACME painter's pole thread"). License: not stated on page.
