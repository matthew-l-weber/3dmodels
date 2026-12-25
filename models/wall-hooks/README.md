# wall-hooks

> Repair-wrap of Thingiverse 34688 "Pair of wall hooks" (billmi): two identical 1" x 2" J-hooks on counterbored #6-screw mounting plates (pair: 62.586 x 50.8 x 46.037 mm), seam-stitched to watertight without changing the surface. Status: **ready** — built, validated, and visually verified.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation, owner flags
- [design.py](./design.py) — `trimesh` + `manifold3d` repair-wrap (stitches the unstitched arm/base rim seam; deterministic rebuild)
- [reference/](./reference/) — untouched original STL plus bundle `README.txt`/`LICENSE.txt`
- [photos/](./photos/) — empty (Thingiverse page is Cloudflare-blocked and the bundle ships no images)
- [renders/](./renders/) — multi-angle previews and contact sheets for the pair and the single hook
- [build/](./build/) — exported `.stl` files

## Verified Results
- Bounding dimensions (X x Y x Z mm): pair 62.586 x 50.8 x 46.037; single 25.4 x 50.8 x 46.037
- Validation: PASS (`printable: true`, watertight, manifold, Z=0 grounded, 0.0% overhang) — pair 1824 tris / 27.572 cm³ (2 intentional components); single 912 tris / 13.786 cm³. Original was NOT watertight/manifold; repair is 15 coplanar rim splits per hook (895 -> 912 tris) with identical vertices, surface, and volume
- Outputs: [build/wall-hooks.stl](./build/wall-hooks.stl), [build/wall-hook-single.stl](./build/wall-hook-single.stl)
- Sheets: [renders/wall-hooks_sheet.png](./renders/wall-hooks_sheet.png), [renders/wall-hook-single_sheet.png](./renders/wall-hook-single_sheet.png)
- Slicer starting point: 0.2 mm layers, 4+ walls, 30%+ infill, no supports, PETG recommended (layer lines run across the loaded arm)

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-25

## References
- Original: `files/WallHook.stl` from "Pair of wall hooks by billmi on Thingiverse: https://www.thingiverse.com/thing:34688" (`eval/Pair of wall hooks - 34688.zip`) — License: CC-BY-NC-SA (bundle `LICENSE.txt`: "created by Thingiverse user billmi, and is licensed under Creative Commons - Attribution - Non-Commercial - Share Alike")
- Author description (via search mirror; thing page blocked): "hooks, for hanging stuff on the wall. i printed them to get the clutter of my headphones and headset/mic off my desk."
- Third-party download: seam-repaired, not rebuilt
