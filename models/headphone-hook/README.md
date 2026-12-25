# headphone-hook

> Import wrap of Thingiverse 5224165 "Headphone hook for easy mounting" (Zarnor): a U-channel trough hook (70.09 x 44.03 x 30 mm) with as-modeled mounting holes, translated to the positive octant only. Status: **ready** — built, validated, and visually verified against the author render.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation, owner flags
- [design.scad](./design.scad) — OpenSCAD `import()` wrap (`x_shift`/`y_shift` octant translation)
- [reference/](./reference/) — untouched original STL plus the source bundle zip (`Headphone hook for easy mounting - 5224165.zip`: STL, author render, README/LICENSE)
- [photos/](./photos/) — author render `headphone_hook2.1.png` from the source bundle
- [renders/](./renders/) — multi-angle previews, contact sheet, and comparison vs author photo
- [build/](./build/) — exported `.stl` / `.3mf`

## Verified Results
- Bounding dimensions (X x Y x Z mm): 70.09 x 44.03 x 30.0
- Validation: PASS (`printable: true`, watertight, manifold, Z=0 grounded, 1 component, 460 tris, 22.65 cm³, 0.69% overhang) — wrap output is cleaner than the original (NOT watertight, stray degenerate component dropped on import/export)
- Outputs: [build/design.stl](./build/design.stl), [build/design.3mf](./build/design.3mf)
- Sheet: [renders/design_compare.png](./renders/design_compare.png) (vs author render)

## AI Provenance
- Designed with: Muse Ember 1.1 Free (OpenCode)
- Date: 2026-12-25

## References
- Original: `headphone_hook2.1.stl` from "Headphone hook for easy mounting by Zarnor on Thingiverse: https://www.thingiverse.com/thing:5224165" (bundle README/LICENSE kept in `reference/` zip) — License: Creative Commons Attribution (bundle `LICENSE.txt`: "created by Thingiverse user Zarnor, and is licensed under Creative Commons - Attribution")
- Third-party download: wrapped, not rebuilt
