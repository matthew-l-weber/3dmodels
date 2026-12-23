#!/usr/bin/env python3
"""Scaffold a new parametric 3D model workspace under models/<name>/."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

SPECS_TEMPLATE = """# {title} — Engineering Specifications

## Reference Inputs
- **Photos**: Place reference images (with ruler/caliper scale) in `photos/`
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm; 200 mm usable max Z with 50 mm safety margin, 0.4 mm nozzle)
- **Material**: PETG / PLA (update if TPU)

## Measured Dimensions (mm)
| Feature | Measured (mm) | Tolerance / Clearance (mm) | Notes |
| --- | --- | --- | --- |
| Overall X (width) | TBD | +/- 0.2 | |
| Overall Y (depth) | TBD | +/- 0.2 | |
| Overall Z (height) | TBD | +/- 0.2 | |

## Printability & Design Constraints
- Minimum wall thickness: >= 1.2 mm (3 perimeters at 0.4 mm nozzle)
- Maximum unsupported overhang: <= 45 deg (use chamfers/bridges where needed)
- Bed contact: Flat base resting on Z = 0.0 mm
- Fastener / mating clearances: +0.3 mm slip fit, +0.15 mm press fit

## Verification Checklist
- [ ] `stl_validate.py` passes (watertight, manifold, fits 220x220x200 mm usable Z, Z=0 grounded)
- [ ] Multi-angle render sheet inspected against reference photos
- [ ] Tolerance test coupon printed (if mating to existing hardware)
"""

README_TEMPLATE = """# {title}

> One-paragraph overview: what this part is, what it mates with, and how it prints. (Fill in during intake.)

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [{cad_source}](./{cad_source}) — parametric CAD source (all dimensions in mm)
- [photos/](./photos/) — reference pictures
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## Verified Results
- Bounding dimensions (X x Y x Z mm): TBD
- Validation: TBD (`printable: true`, watertight, Z=0 grounded)

## AI Provenance
- Designed with: TBD (assistant/model identity)
- Date: TBD

## References
- TBD (product pages, datasheets, local reference STLs/photos with measured dimensions)
"""

BUILD123D_TEMPLATE = '''"""Parametric CAD model for {name} using Build123d."""

from __future__ import annotations

from pathlib import Path
from build123d import Align, Box, BuildPart, export_step, export_stl

# --- Parameters (mm) ---
WIDTH_MM = 40.0
DEPTH_MM = 30.0
HEIGHT_MM = 10.0


def build_part():
    with BuildPart() as part:
        Box(WIDTH_MM, DEPTH_MM, HEIGHT_MM, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return part.part


if __name__ == "__main__":
    out_dir = Path(__file__).resolve().parent / "build"
    out_dir.mkdir(parents=True, exist_ok=True)
    solid = build_part()
    stl_path = out_dir / "{name}.stl"
    step_path = out_dir / "{name}.step"
    export_stl(solid, str(stl_path))
    export_step(solid, str(step_path))
    print(f"Exported {{stl_path}} and {{step_path}}")
'''

OPENSCAD_TEMPLATE = """// Parametric OpenSCAD model for {name}
// Units: millimeters

$fn = 64;

width_mm = 40.0;
depth_mm = 30.0;
height_mm = 10.0;

module {module_name}() {{
    translate([-width_mm / 2, -depth_mm / 2, 0])
        cube([width_mm, depth_mm, height_mm]);
}}

{module_name}();
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Scaffold a new model folder under models/<name>/.")
    parser.add_argument("name", help="Slug name for the part (e.g. varroa-entrance-v1)")
    parser.add_argument(
        "--cad",
        choices=["openscad", "build123d"],
        default="openscad",
        help="Primary CAD generator template (default: openscad)",
    )
    parser.add_argument(
        "--out-root",
        type=Path,
        default=None,
        help="Override parent directory (defaults to <repo>/models)",
    )
    args = parser.parse_args()

    slug = args.name.strip().lower().replace(" ", "-")
    module_name = slug.replace("-", "_")
    repo_root = Path(__file__).resolve().parent.parent
    base_dir = args.out_root if args.out_root is not None else (repo_root / "models")
    part_dir = base_dir / slug

    if part_dir.exists():
        print(f"ERROR: Model directory already exists: {part_dir}", file=sys.stderr)
        return 1

    for sub in ("photos", "renders", "build", "reference"):
        (part_dir / sub).mkdir(parents=True, exist_ok=True)
        (part_dir / sub / ".gitkeep").touch()

    (part_dir / "specs.md").write_text(
        SPECS_TEMPLATE.format(title=slug), encoding="utf-8"
    )

    cad_source = "design.py" if args.cad == "build123d" else "design.scad"
    (part_dir / "README.md").write_text(
        README_TEMPLATE.format(title=slug, cad_source=cad_source), encoding="utf-8"
    )

    if args.cad == "build123d":
        (part_dir / "design.py").write_text(
            BUILD123D_TEMPLATE.format(name=slug), encoding="utf-8"
        )
    else:
        (part_dir / "design.scad").write_text(
            OPENSCAD_TEMPLATE.format(name=slug, module_name=module_name), encoding="utf-8"
        )

    print(f"Created model workspace: {part_dir}")

    # Only append a placeholder catalog row when scaffolding into the default models/ folder
    if args.out_root is None:
        catalog_path = repo_root / "models" / "README.md"
        if catalog_path.is_file():
            catalog_text = catalog_path.read_text(encoding="utf-8")
            marker = f"./{slug}/README.md"
            if marker not in catalog_text:
                row = f"| [{slug}]({marker}) | wip | TBD |\n"
                if not catalog_text.endswith("\n"):
                    catalog_text += "\n"
                catalog_path.write_text(catalog_text + row, encoding="utf-8")
                print(f"Added placeholder row to {catalog_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
