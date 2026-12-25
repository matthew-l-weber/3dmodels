# durchlaufkaefig

> Import wrap of the loose `DurchlaufKäfig-v2.stl` + lid (Printables download): a German transit/passage queen cage with slotted grate and cover. Byte-identical except Z grounding (both originals float below zero), laid side by side for one print. Status: **ready** — built, validated, and visually verified.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — OpenSCAD `import()` wrap, cage + lid grounded side by side
- [reference/](./reference/) — untouched originals: cage + lid STLs
- [photos/](./photos/) — renders of both original STLs used as reference
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## Verified Results
- Bounding dimensions (X x Y x Z mm): 134.399 x 20.4 x 57.356
- Validation: PASS (`printable: true`, watertight, manifold, Z=0 grounded, 2 components as modeled, 13.29 cm^3)

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-09

## References
- Originals at repo root: `DurchlaufKäfig-v2.stl` (watertight, 9,504 tris, 10.13 cm^3) + `DurchlaufKäfig-V2-Deckel.stl` (watertight, 5,416 tris, 3.16 cm^3), from `Bee queen cage - 3898490.zip` (zip kept in `reference/`) — "Bee queen cage - open for Bees - Bienen Durchlaufkäfig by HKohl on Thingiverse: https://www.thingiverse.com/thing:3898490"; License: Creative Commons Attribution-NonCommercial-ShareAlike (bundle `LICENSE.txt` in the preserved zip)
- Third-party download: wrapped, not rebuilt
