# queen-cell-cage

> Import wrap of the loose `queencellcage_v3.stl` (Printables download): a 56 x 36 x 24 mm push-in spiked queen cell protector. Byte-identical except Z grounding (original floats 1.27 mm). Status: **ready** — built, validated, and visually verified.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — OpenSCAD `import()` wrap, grounded at Z=0
- [reference/original-queencellcage-v3.stl](./reference/original-queencellcage-v3.stl) — untouched original STL
- [source zip](<./reference/Queen Cell Cage for Honey Bees - 4825072.zip>) — third-party download bundle
- [photos/](./photos/) — render of the original STL used as reference
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## Verified Results
- Bounding dimensions (X x Y x Z mm): 56.388 x 36.195 x 24.13
- Validation: PASS (`printable: true`, watertight, manifold, Z=0 grounded, 4.63 cm^3, 10,312 tris)

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-09

## References
- Original at repo root: `queencellcage_v3.stl` (from `Queen Cell Cage for Honey Bees - 4825072.zip` (zip kept in `reference/`); watertight, 10,312 tris, 4.63 cm^3) — "Queen Cell Cage for Honey Bees by KendallIckes on Thingiverse: https://www.thingiverse.com/thing:4825072"; License: Creative Commons Attribution (bundle `LICENSE.txt` in the preserved zip)
- Third-party download: wrapped, not rebuilt
