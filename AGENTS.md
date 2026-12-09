# 3D STL & Parametric CAD Steering Rules

## Core Principle: Parametric Code + Visual Verification Loop
1. **Never generate raw `.stl` triangle coordinates directly.** Always author parametric CAD scripts (`OpenSCAD` `.scad` by default to match this repo's workflow, or `Build123d` Python when STEP/fillets are needed) and compile/export binary `.stl` (plus `.3mf` or `.step`).
2. **Modifying Tinkercad / existing STLs**: Never hand-edit mesh triangles. Keep Tinkercad exports cleanly validated and wrap them in an `OpenSCAD` script using `import("path/to/file.stl", convexity=10);` (or `trimesh` + `manifold3d` in Python) to add mounting brackets, boolean cutouts, or axis scaling.
3. **Closed-loop verification is mandatory** before declaring any model ready to print:
   - Run `scripts/stl_validate.py` (must report `printable: true`, watertight, manifold, and within build volume).
   - Run `scripts/render_views.py` to generate a 4-angle PNG contact sheet (`isometric`, `top`, `front`, `right`) plus a side-by-side `*_compare.png` against `photos/` (enabled by default; pass `--no-compare` to opt out), and **visually inspect the rendered image** against the user's photos and `specs.md`.
   - Fix any floating geometry, misaligned holes, Z-fighting, or steep overhangs and re-verify.

## Execution Environment (Devcontainer)
- **Always run CAD builds, mesh validation, rendering, and `make test` inside the devcontainer** (`.devcontainer/`), which provides `openscad`, `admesh`, `xvfb`, and `/opt/cad-venv/bin/python` (`build123d`, `trimesh`, `manifold3d`, `matplotlib`, `Pillow`).
- When your shell is on the host rather than inside the container (i.e., `/opt/cad-venv/bin/python` is not present locally), prefix commands with:
  ```bash
  devcontainer exec --workspace-folder . <command>
  ```
  For example: `devcontainer exec --workspace-folder . make test`, `devcontainer exec --workspace-folder . make scad FILE=models/<part-name>/design.scad`, or `devcontainer exec --workspace-folder . make cad FILE=models/<part-name>/design.py`. If the container is not running yet, start it with `devcontainer up --workspace-folder .`.
- Host-only `make test` runs skip `TestContainerRoundTrip` and must not be treated as full verification.

## Target Printer & FDM Baseline (Creality Ender 3 v2)
- **Build volume**: `220 x 220 x 250 mm` (profile in `.devcontainer/config/printer-ender3v2.env`).
- **Nozzle**: `0.4 mm` standard (`>= 1.2 mm` minimum structural wall / 3 perimeters).
- **Clearances**: `+0.30 mm` slip fit, `+0.15 mm` press fit, `+0.20 mm` thread/rail clearance.
- **Orientation**: Place the largest flat face at `Z = 0.0 mm`. Keep unsupported overhangs `<= 45 deg` (use chamfers/teardrops on horizontal holes).

## Repository Layout & Conventions
- **Preserve legacy root files**: Do not move or overwrite existing `.scad`, `.stl`, `.3mf`, or `.gcode` files at the repository root unless explicitly requested.
- **New models** belong in `models/<part-name>/` (scaffold with `make new NAME=<part-name> [CAD=openscad|build123d]`):
  - `README.md` — Model overview with markdown links to all files, AI provenance, and resource references
  - `reference/` — Untouched originals (`original-<part-name>.stl`) when migrating an existing STL
  - `photos/` — Reference pictures (ideally with ruler/calipers in frame)
  - `specs.md` — Measured dimensions, tolerances, material, and print orientation
  - `design.py` or `design.scad` — Parametric CAD source (all key dimensions as top-level variables in mm)
  - `renders/` — Multi-angle PNG previews and `*_sheet.png`
  - `build/` — Exported `.stl`, `.step`, and `.3mf` outputs
- For full step-by-step intake, photo-to-CAD translation, and visual critique instructions, load the `cad-to-stl` skill in `.agents/skills/cad-to-stl/SKILL.md`.

## Code Map
- `tests` — automated tests
