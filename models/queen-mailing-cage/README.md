# queen-mailing-cage

> Printable interpretation of the Dadant M00656 3-hole wooden (Benton) queen mailing cage: a small drilled block with three chambers (queen + attendants + candy), printed lattice lid in place of wire screen, and printed plug in place of the cork. Status: **ready to print** — validated watertight/manifold and visually verified.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric OpenSCAD source (all dimensions in mm)
- [photos/](./photos/) — reference pictures (empty: vendor page blocked image downloads, drop photos here)
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## Verified Results
- Bounding dimensions (X x Y x Z mm): 204.4 x 25.0 x 20.0 (body 89 x 25 x 20 + lid + plug side by side)
- Validation: `printable: true`, watertight, manifold (manifold3d NoError), Z=0 grounded, 3 intentional components, 0.1% overhang
- Outputs: [build/design.stl](./build/design.stl), [build/design.3mf](./build/design.3mf)
- Sheet: [renders/design_sheet.png](./renders/design_sheet.png)

## Print Settings (Ender 3 v2 starting point)
- Material PETG (apiary heat/outdoor resistance), 0.2 mm layers, 3 walls, 20% infill
- No supports (teardrop bores, in-plane lattice); brim on the thin lid; all parts flat on Z=0

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-09

## References
- Product: [Dadant M00656 Queen Mailing Cages, CTN/100](https://www.dadant.com/catalog/m00656-queen-mailing-cages-c-100) — "Wood Mailing Cages with screen and corks (Without Candy)". Page is bot-blocked (HTTP 403), so no vendor images or datasheet dims could be pulled directly.
- [Smithsonian queen cage NPM_1991.0414.1](https://www.si.edu/object/queen-honeybee-cage:npm_1991.0414.1) — wood/metal/cork cage, 3/4 x 3-1/2 x 1 in (19.1 x 88.9 x 25.4 mm).
- [Beeline Woodenware queen mailing cage](https://beelinewoodenware.com/product/queen-mailing-cage/) — "Standard wooden, 3-hole queen cage with screen and corks", 3 x 1 x 1 in.
- [Dave Cushman queen cages](http://www.dave-cushman.net/bee/queencages.html) — 3-hole Benton cage, 75 x 25 x 16 mm.
- [MSU Extension beginning beekeeping](https://extension.msstate.edu/publications/beginning-beekeeping-mississippi) — three-hole Benton mailing cage with candy for queen + attendants.
- Seeley & Morse 1977 (via Zenodo PDF) — "standard queen mailing cage (3.2 x 10 x 1.6 cm)".
- Local reference STLs measured in-devcontainer (trimesh bounding boxes, all watertight):
  - `queen cage 1.0.STL` — 25.4 x 17.7 x 50.8 mm, barred cage (slot/bar language reference)
  - `queen cage 1.0 female text spike.STL` — 25.4 x 12.7 x 65.8 mm
  - `queencellcage_v3.stl` — 56.4 x 36.2 x 24.1 mm, push-in spiked cell cage
  - `DurchlaufKäfig-v2.stl` + lid — 62.4 x 20.4 x 57.4 mm transit cage (slotted-grate reference)
