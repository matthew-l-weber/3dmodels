#!/usr/bin/env python3
"""Validate STL meshes for watertightness, manifoldness, and Ender 3 v2 printability."""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
from pathlib import Path
from typing import Any


def load_printer_profile(profile_path: str | None) -> dict[str, float]:
    """Load printer limits from an env file or return Ender 3 v2 defaults."""
    defaults = {
        "max_x": 220.0,
        "max_y": 220.0,
        "max_z": 250.0,
        "nozzle_mm": 0.4,
        "min_wall_mm": 1.2,
        "max_overhang_deg": 45.0,
    }
    if not profile_path or not Path(profile_path).is_file():
        return defaults

    mapping = {
        "BUILD_VOLUME_X": "max_x",
        "BUILD_VOLUME_Y": "max_y",
        "BUILD_VOLUME_Z": "max_z",
        "NOZZLE_DIAMETER": "nozzle_mm",
        "MIN_WALL_MM": "min_wall_mm",
        "MAX_OVERHANG_DEG": "max_overhang_deg",
    }
    for raw_line in Path(profile_path).read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key in mapping:
            try:
                defaults[mapping[key]] = float(val)
            except ValueError:
                pass
    return defaults


def check_manifold3d(vertices: Any, faces: Any) -> tuple[bool | None, str]:
    """Check strict manifoldness via manifold3d if available."""
    try:
        import manifold3d
        import numpy as np
    except ImportError:
        return None, "manifold3d not installed"

    try:
        verts_f32 = np.ascontiguousarray(vertices, dtype=np.float32)
        faces_u32 = np.ascontiguousarray(faces, dtype=np.uint32)
        try:
            m_mesh = manifold3d.Mesh(vert_properties=verts_f32, tri_verts=faces_u32)
        except TypeError:
            m_mesh = manifold3d.Mesh(vert_pos=verts_f32, tri_verts=faces_u32)
        # manifold3d raises or exposes status depending on version; build Manifold to verify
        if hasattr(m_mesh, "status"):
            status = m_mesh.status()
            if status != manifold3d.Error.NoError:
                return False, f"manifold3d status: {status}"
        manifold_obj = manifold3d.Manifold(m_mesh)
        if hasattr(manifold_obj, "status"):
            status = manifold_obj.status()
            ok = status == manifold3d.Error.NoError
            return ok, f"manifold3d status: {status}"
        return True, "NoError"
    except Exception as exc:
        return False, f"manifold3d error: {exc}"


def compute_overhang_ratio(mesh: Any, max_overhang_deg: float) -> float:
    """Return fraction of surface area (excluding bottom bed contact) exceeding overhang angle."""
    import numpy as np

    min_z = float(mesh.bounds[0][2])
    normals = mesh.face_normals
    areas = mesh.area_faces
    centers = mesh.triangles_center

    # Exclude faces resting on the build plate (within 0.05 mm of min_z and pointing down)
    on_bed = (centers[:, 2] <= min_z + 0.05) & (normals[:, 2] < -0.9)
    non_bed_area = float(np.sum(areas[~on_bed]))
    if non_bed_area <= 1e-9:
        return 0.0

    # Angle from vertical downward (0 deg = straight down, 90 deg = vertical wall).
    # An overhang of max_overhang_deg from vertical means normal_z < -sin(max_overhang_deg_from_horiz)
    # Specifically, angle from straight down (0,0,-1) is arccos(-nz).
    # Standard 45 deg overhang means surface tilts 45 deg from vertical -> -nz > cos(45 deg) = sin(45 deg).
    # In general, overhang_from_vertical = 90 - degrees(arccos(-nz)) when nz < 0.
    nz = normals[:, 2]
    threshold_nz = -math.cos(math.radians(90.0 - max_overhang_deg))
    steep_overhang = (~on_bed) & (nz < threshold_nz)
    return float(np.sum(areas[steep_overhang]) / non_bed_area)


def validate_stl(
    stl_path: Path,
    profile: dict[str, float],
    allow_multi_part: bool = False,
) -> dict[str, Any]:
    """Run geometry, manifold, and printability checks on an STL file."""
    import trimesh

    loaded = trimesh.load(str(stl_path), force="mesh")
    if isinstance(loaded, trimesh.Scene):
        meshes = [g for g in loaded.geometry.values() if isinstance(g, trimesh.Trimesh)]
        if not meshes:
            raise ValueError("STL scene contains no triangle meshes")
        mesh = trimesh.util.concatenate(meshes)
    else:
        mesh = loaded

    if not isinstance(mesh, trimesh.Trimesh) or len(mesh.faces) == 0:
        raise ValueError("STL contains no faces")

    bounds_min = [round(float(x), 3) for x in mesh.bounds[0]]
    bounds_max = [round(float(x), 3) for x in mesh.bounds[1]]
    extents = [round(float(x), 3) for x in mesh.extents]

    components = mesh.split(only_watertight=False)
    manifold_ok, manifold_msg = check_manifold3d(mesh.vertices, mesh.faces)
    overhang_ratio = compute_overhang_ratio(mesh, profile["max_overhang_deg"])

    volume_mm3 = float(mesh.volume) if mesh.is_watertight else 0.0
    volume_cm3 = volume_mm3 / 1000.0
    est_pla_grams = volume_cm3 * 1.24

    fits_volume = (
        extents[0] <= profile["max_x"]
        and extents[1] <= profile["max_y"]
        and extents[2] <= profile["max_z"]
    )
    min_z = bounds_min[2]
    grounded = abs(min_z) <= 0.05

    errors: list[str] = []
    warnings: list[str] = []

    if not mesh.is_watertight:
        errors.append("Mesh is NOT watertight (open boundary edges or holes).")
    if not mesh.is_winding_consistent:
        errors.append("Mesh has inconsistent face winding / normals.")
    if mesh.is_watertight and volume_mm3 <= 0.0:
        errors.append(f"Mesh volume is non-positive ({volume_mm3:.3f} mm^3); normals may be inverted.")
    if manifold_ok is False:
        errors.append(f"Manifold check failed: {manifold_msg}")
    if not fits_volume:
        errors.append(
            f"Extents {extents} mm exceed build volume "
            f"[{profile['max_x']}, {profile['max_y']}, {profile['max_z']}] mm."
        )
    if len(components) > 1 and not allow_multi_part:
        warnings.append(
            f"Mesh has {len(components)} disconnected components; verify no floating geometry."
        )
    if not grounded:
        warnings.append(
            f"Lowest Z is {min_z:.3f} mm (expected ~0.0 mm on build plate; slicer may drop/clip)."
        )
    if min(extents) < profile["min_wall_mm"]:
        warnings.append(
            f"Smallest bounding extent ({min(extents):.3f} mm) is below recommended "
            f"min wall ({profile['min_wall_mm']:.2f} mm)."
        )
    if overhang_ratio > 0.05:
        warnings.append(
            f"{overhang_ratio * 100:.1f}% of non-bed surface exceeds "
            f"{profile['max_overhang_deg']:.0f} deg overhang; supports or reorientation may be needed."
        )

    return {
        "file": str(stl_path),
        "printable": len(errors) == 0,
        "triangles": int(len(mesh.faces)),
        "vertices": int(len(mesh.vertices)),
        "components": int(len(components)),
        "is_watertight": bool(mesh.is_watertight),
        "is_winding_consistent": bool(mesh.is_winding_consistent),
        "is_volume": bool(mesh.is_volume),
        "euler_number": int(mesh.euler_number),
        "manifold_ok": manifold_ok,
        "manifold_detail": manifold_msg,
        "bounds_min_mm": bounds_min,
        "bounds_max_mm": bounds_max,
        "extents_mm": extents,
        "fits_build_volume": fits_volume,
        "grounded_z0": grounded,
        "volume_cm3": round(volume_cm3, 3),
        "est_solid_pla_g": round(est_pla_grams, 2),
        "overhang_area_pct": round(overhang_ratio * 100.0, 2),
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate an STL file for 3D printing.")
    parser.add_argument("stl", type=Path, help="Path to STL file")
    parser.add_argument(
        "--profile",
        default=os.environ.get("PRINTER_PROFILE"),
        help="Path to printer profile .env file",
    )
    parser.add_argument(
        "--allow-multi-part",
        action="store_true",
        help="Suppress warning for multiple disconnected components",
    )
    parser.add_argument("--json", action="store_true", help="Print JSON report")
    args = parser.parse_args()

    if not args.stl.is_file():
        print(f"ERROR: STL file not found: {args.stl}", file=sys.stderr)
        return 2

    profile = load_printer_profile(args.profile)
    try:
        report = validate_stl(args.stl, profile, allow_multi_part=args.allow_multi_part)
    except Exception as exc:
        print(f"ERROR: Failed to validate {args.stl}: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        status = "PASS" if report["printable"] else "FAIL"
        print(f"[{status}] {report['file']}")
        print(
            f"  Extents (mm): {report['extents_mm'][0]} x {report['extents_mm'][1]} x {report['extents_mm'][2]} "
            f"(Z min={report['bounds_min_mm'][2]} max={report['bounds_max_mm'][2]})"
        )
        print(
            f"  Mesh: {report['triangles']} tris, {report['components']} component(s), "
            f"watertight={report['is_watertight']}, winding={report['is_winding_consistent']}, "
            f"manifold={report['manifold_ok']} ({report['manifold_detail']})"
        )
        print(
            f"  Volume: {report['volume_cm3']} cm^3 (~{report['est_solid_pla_g']} g solid PLA), "
            f"Overhangs>{profile['max_overhang_deg']:.0f}deg: {report['overhang_area_pct']}%"
        )
        for err in report["errors"]:
            print(f"  ERROR: {err}")
        for warn in report["warnings"]:
            print(f"  WARN:  {warn}")

    return 0 if report["printable"] else 1


if __name__ == "__main__":
    sys.exit(main())
