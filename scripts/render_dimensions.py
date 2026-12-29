#!/usr/bin/env python3
"""Render a single dimensioned orthographic sheet from print-ready STLs.

Generates ``renders/dimensions.png`` for a model directory with clear overall
dimensions (mm) taken directly from the STL geometry. Two modes:

1. Automatic (default) -- pass a model directory or one or more STL paths:
   one shaded orthographic panel per STL with X / Y / Z extent callouts plus a
   summary table. Example::

       /opt/cad-venv/bin/python scripts/render_dimensions.py models/my-part

2. Curated -- drop ``dimensions.json`` in the model directory to define custom
   multi-part assemblies, projection planes, dimension lines, angle arcs, and
   notes. See ``models/dryer-lint-vacuum-attachment/dimensions.json`` for a
   worked example. Example::

       /opt/cad-venv/bin/python scripts/render_dimensions.py models/dryer-lint-vacuum-attachment

The script only reads STLs; it never writes or edits mesh geometry.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.patches import Arc, FancyArrowPatch
import numpy as np
import trimesh

# Palette matched to scripts/render_views.py ("Tomorrow" blue on light sheet)
BG = "#F5F7FA"
HEADER_BG = "#1E293B"
INK = "#1E293B"
MUTED = "#526071"
DIM = "#C2410C"  # high-contrast orange for dimension lines
DIM_FILL = "#FFF7ED"
PANEL_BG = "#FFFFFF"
BASE_RGB = np.array([0.22, 0.48, 0.78])

PROJECTIONS = {
    # name: (horizontal axis index, vertical axis index, depth axis index)
    "XZ": (0, 2, 1),
    "YZ": (1, 2, 0),
    "XY": (0, 1, 2),
}


def load_mesh(path: Path) -> trimesh.Trimesh:
    loaded = trimesh.load(str(path), force="mesh")
    if isinstance(loaded, trimesh.Scene):
        loaded = trimesh.util.concatenate(list(loaded.geometry.values()))
    if not isinstance(loaded, trimesh.Trimesh):
        raise ValueError(f"Expected a Trimesh from {path}")
    return loaded


def transform_mesh(
    mesh: trimesh.Trimesh,
    translate: list[float] | tuple[float, float, float] = (0.0, 0.0, 0.0),
    rot_y_deg: float = 0.0,
    rot_x_deg: float = 0.0,
    rot_z_deg: float = 0.0,
) -> trimesh.Trimesh:
    out = mesh.copy()
    if rot_y_deg:
        out.apply_transform(trimesh.transformations.rotation_matrix(math.radians(rot_y_deg), [0, 1, 0]))
    if rot_x_deg:
        out.apply_transform(trimesh.transformations.rotation_matrix(math.radians(rot_x_deg), [1, 0, 0]))
    if rot_z_deg:
        out.apply_transform(trimesh.transformations.rotation_matrix(math.radians(rot_z_deg), [0, 0, 1]))
    out.apply_translation(np.asarray(translate, dtype=np.float64))
    return out


def simplify_mesh(mesh: trimesh.Trimesh, max_faces: int = 14000) -> trimesh.Trimesh:
    if len(mesh.faces) <= max_faces:
        return mesh
    try:
        return mesh.simplify_quadric_decimation(face_count=max_faces)
    except Exception:
        return mesh


def shaded_triangles(
    mesh: trimesh.Trimesh,
    projection: str,
    light_dir: tuple[float, float, float] = (0.42, -0.52, 0.74),
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return (2D triangle vertices, depth per face, RGB colors) for orthographic projection."""
    h_idx, v_idx, d_idx = PROJECTIONS[projection]
    verts = np.asarray(mesh.vertices, dtype=np.float64)
    faces = np.asarray(mesh.faces, dtype=np.int64)
    normals = np.asarray(mesh.face_normals, dtype=np.float64)

    key = np.asarray(light_dir, dtype=np.float64)
    key /= np.linalg.norm(key)
    fill = np.array([-0.5, 0.3, 0.45])
    fill /= np.linalg.norm(fill)
    intensity = np.clip(
        0.42 + 0.48 * np.clip(normals @ key, 0.0, 1.0) + 0.16 * np.clip(normals @ fill, 0.0, 1.0),
        0.30,
        1.0,
    )
    colors = np.clip(intensity[:, None] * BASE_RGB[None, :], 0.0, 1.0)

    tris = verts[faces][:, :, [h_idx, v_idx]]
    depth = verts[faces][:, :, d_idx].mean(axis=1)
    # Painter's algorithm: far faces first (camera on +depth axis looking toward origin).
    order = np.argsort(depth)
    return tris[order], depth[order], colors[order]


def mesh_projection_data(
    mesh: trimesh.Trimesh,
    projection: str,
    max_faces: int = 14000,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, tuple[float, float, float, float]]:
    """Return (tris, depth, colors, xy_bounds) for one mesh without drawing."""
    display = simplify_mesh(mesh, max_faces=max_faces)
    tris, depth, colors = shaded_triangles(display, projection)
    full = np.asarray(mesh.vertices, dtype=np.float64)
    h_idx, v_idx, _ = PROJECTIONS[projection]
    bounds = (
        float(full[:, h_idx].min()),
        float(full[:, h_idx].max()),
        float(full[:, v_idx].min()),
        float(full[:, v_idx].max()),
    )
    return tris, depth, colors, bounds


def draw_projection_data(ax: Any, chunks: list[tuple[np.ndarray, np.ndarray, np.ndarray]]) -> None:
    """Draw one or more meshes with a single global painter's-algorithm sort."""
    if not chunks:
        return
    tris = np.vstack([c[0] for c in chunks])
    depth = np.concatenate([c[1] for c in chunks])
    colors = np.vstack([c[2] for c in chunks])
    global_order = np.argsort(depth)
    ax.add_collection(
        PolyCollection(tris[global_order], facecolors=colors[global_order], edgecolors="none", closed=True, zorder=3)
    )


def label_box(ax: Any, x: float, y: float, text: str, color: str = INK, size: float = 9.0) -> None:
    ax.text(
        x,
        y,
        text,
        fontsize=size,
        fontweight="bold",
        color=color,
        ha="left",
        va="center",
        bbox=dict(boxstyle="round,pad=0.22", facecolor=BG, edgecolor="none", alpha=0.92),
        zorder=20,
    )


def dim_linear(
    ax: Any,
    p1: tuple[float, float],
    p2: tuple[float, float],
    offset: float,
    label: str,
    *,
    extension: bool = True,
    side: str = "auto",
    fontsize: float = 9.5,
    rotation: float | None = None,
) -> None:
    """Draw a dimension line parallel to p1->p2, displaced perpendicularly by ``offset``.

    Positive offset shifts to the left of the p1->p2 direction; negative to the right.
    """
    a = np.array(p1, dtype=np.float64)
    b = np.array(p2, dtype=np.float64)
    vec = b - a
    length = np.linalg.norm(vec)
    if length < 1e-6:
        return
    t = vec / length
    n = np.array([-t[1], t[0]])
    if side == "left" and offset < 0:
        offset = abs(offset)
    elif side == "right" and offset > 0:
        offset = -abs(offset)
    a2 = a + n * offset
    b2 = b + n * offset

    if extension:
        ext_len = abs(offset) + 4.0
        for src, dst in ((a, a2), (b, b2)):
            unit = (dst - src) / max(np.linalg.norm(dst - src), 1e-6)
            ax.plot(
                [src[0] + unit[0] * 2.0, src[0] + unit[0] * ext_len],
                [src[1] + unit[1] * 2.0, src[1] + unit[1] * ext_len],
                color=DIM,
                linewidth=0.8,
                alpha=0.75,
                zorder=12,
            )

    arrow = FancyArrowPatch(
        a2,
        b2,
        arrowstyle="<|-|>",
        mutation_scale=10,
        linewidth=1.35,
        color=DIM,
        shrinkA=0,
        shrinkB=0,
        zorder=14,
    )
    ax.add_patch(arrow)

    mid = (a2 + b2) * 0.5
    angle = math.degrees(math.atan2(t[1], t[0]))
    if angle > 90:
        angle -= 180
    if angle < -90:
        angle += 180
    if rotation is not None:
        angle = float(rotation)
    # Keep labels readable above near-horizontal lines, right of steep lines
    text_offset = n * (3.0 if offset >= 0 else -3.0)
    ax.text(
        mid[0] + text_offset[0],
        mid[1] + text_offset[1],
        label,
        fontsize=fontsize,
        fontweight="bold",
        color="#9A3412",
        rotation=angle if abs(angle) < 70 else 0,
        rotation_mode="anchor",
        ha="center",
        va="center" if abs(angle) >= 70 else ("bottom" if offset >= 0 else "top"),
        bbox=dict(boxstyle="round,pad=0.18", facecolor=DIM_FILL, edgecolor=DIM, linewidth=0.5, alpha=0.96),
        zorder=18,
    )


def dim_angle(
    ax: Any,
    center: tuple[float, float],
    radius: float,
    theta1: float,
    theta2: float,
    label: str,
) -> None:
    ax.add_patch(
        Arc(
            center,
            2 * radius,
            2 * radius,
            angle=0,
            theta1=theta1,
            theta2=theta2,
            color=DIM,
            linewidth=1.4,
            zorder=15,
        )
    )
    mid = math.radians(0.5 * (theta1 + theta2))
    ax.text(
        center[0] + (radius + 5.0) * math.cos(mid),
        center[1] + (radius + 5.0) * math.sin(mid),
        label,
        fontsize=9.5,
        fontweight="bold",
        color="#9A3412",
        ha="center",
        va="center",
        bbox=dict(boxstyle="round,pad=0.18", facecolor=DIM_FILL, edgecolor=DIM, linewidth=0.5),
        zorder=18,
    )


def note(ax: Any, p: tuple[float, float], text: str, ha: str = "left") -> None:
    ax.annotate(
        text,
        xy=p,
        xytext=(10 if ha == "left" else -10, 8),
        textcoords="offset points",
        fontsize=8.8,
        color=MUTED,
        ha=ha,
        va="bottom",
        arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=0.8),
        bbox=dict(boxstyle="round,pad=0.18", facecolor=BG, edgecolor="none", alpha=0.9),
        zorder=16,
    )


def draw_section(ax: Any, mesh: trimesh.Trimesh, z: float) -> tuple[float, float, float, float]:
    """Draw a horizontal XY cross-section at ``z`` (shaded annulus, outer + inner loops)."""
    from matplotlib.patches import Polygon as MplPolygon
    from matplotlib.path import Path as MplPath

    sec = mesh.section(plane_origin=[0.0, 0.0, z], plane_normal=[0.0, 0.0, 1.0])
    if sec is None:
        raise ValueError(f"No cross-section at z={z}")
    loops: list[np.ndarray] = []
    for poly3 in sec.discrete:
        pts = np.asarray(poly3[:, :2], dtype=np.float64)
        if len(pts) >= 4:
            loops.append(pts)
    loops.sort(key=lambda p: abs(np.linalg.norm(p[0] - p.mean(0))), reverse=False)
    # Largest loop first via bounding area
    loops.sort(key=lambda p: float(np.ptp(p[:, 0]) * np.ptp(p[:, 1])), reverse=True)
    outer = loops[0]
    if len(loops) > 1:
        # Build compound path with inner hole (even-odd fill rule)
        verts: list[tuple[float, float]] = []
        codes: list[int] = []
        for loop in loops:
            verts.extend(map(tuple, loop))
            verts.append(tuple(loop[0]))
            codes.append(MplPath.MOVETO)
            codes.extend([MplPath.LINETO] * len(loop))
        path = MplPath(verts, codes)
        ax.add_patch(
            matplotlib.patches.PathPatch(
                path,
                facecolor=tuple(BASE_RGB * 0.92),
                edgecolor=INK,
                linewidth=0.8,
                fill=True,
                zorder=5,
            )
        )
    else:
        ax.add_patch(
            MplPolygon(outer, closed=True, facecolor=tuple(BASE_RGB * 0.92), edgecolor=INK, linewidth=0.8, zorder=5)
        )
    pts_all = np.vstack(loops)
    return (
        float(pts_all[:, 0].min()),
        float(pts_all[:, 0].max()),
        float(pts_all[:, 1].min()),
        float(pts_all[:, 1].max()),
    )


def panel_title(ax: Any, title: str, subtitle: str = "") -> None:
    full = title + (f"\n{subtitle}" if subtitle else "")
    ax.set_title(full, loc="left", fontsize=11.5, fontweight="bold", color=INK, pad=10, linespacing=1.35)


def setup_axis(ax: Any, xlim: tuple[float, float], ylim: tuple[float, float], projection: str) -> None:
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal", adjustable="box")
    ax.set_facecolor(PANEL_BG)
    ax.grid(True, color="#E2E8F0", linewidth=0.6, zorder=0)
    ax.set_axisbelow(True)
    h_label, v_label = {"XZ": ("X", "Z"), "YZ": ("Y", "Z"), "XY": ("X", "Y")}[projection]
    ax.set_xlabel(f"{h_label} (mm)", fontsize=8.5, color=MUTED)
    ax.set_ylabel(f"{v_label} (mm)", fontsize=8.5, color=MUTED)
    ax.tick_params(labelsize=8, colors=MUTED, length=3)


def build_auto_spec(model_dir: Path, stl_paths: list[Path]) -> dict[str, Any]:
    """Build a default spec: one shaded panel + X/Y/Z extents per STL."""
    slug = model_dir.name
    panels = []
    rows = []
    for stl in stl_paths:
        mesh = load_mesh(stl)
        ext = np.asarray(mesh.extents, dtype=np.float64)
        # Pick the projection showing the two longest axes
        pair = sorted(range(3), key=lambda i: -ext[i])[:2]
        h, v = sorted(pair)
        projection = {0: {1: "XY", 2: "XZ"}, 1: {2: "YZ"}}[h][v]
        h_idx, v_idx, _ = PROJECTIONS[projection]
        rem = 3 - h - v
        pad_h = max(ext[h] * 0.22, 14.0)
        pad_v = max(ext[v] * 0.22, 14.0)
        off_h = -max(pad_h * 0.45, 7.0)
        off_v = max(pad_v * 0.45, 7.0)
        panels.append(
            {
                "title": stl.name,
                "projection": projection,
                "parts": [{"file": str(stl.relative_to(model_dir))}],
                "pad_x": pad_h,
                "pad_y": pad_v,
                "dimensions": [
                    {
                        "type": "linear",
                        "p1": [float(mesh.bounds[0][h_idx]), float(mesh.bounds[0][v_idx])],
                        "p2": [float(mesh.bounds[1][h_idx]), float(mesh.bounds[0][v_idx])],
                        "offset": off_h,
                        "label": f"{ext[h]:.2f} mm ({ext[h] / 25.4:.2f} in)",
                        "fontsize": 8.5,
                    },
                    {
                        "type": "linear",
                        "p1": [float(mesh.bounds[0][h_idx]), float(mesh.bounds[0][v_idx])],
                        "p2": [float(mesh.bounds[0][h_idx]), float(mesh.bounds[1][v_idx])],
                        "offset": off_v,
                        "label": f"{ext[v]:.2f} mm ({ext[v] / 25.4:.2f} in)",
                        "fontsize": 8.5,
                        "rotation": 90,
                    },
                ],
                "notes": [
                    {
                        "box": [float(mesh.bounds[0][h_idx]), float(mesh.bounds[1][v_idx]) + pad_v * 0.35],
                        "text": f"{'XYZ'[rem]} depth: {ext[rem]:.2f} mm ({ext[rem] / 25.4:.2f} in)",
                        "fontsize": 8.2,
                    }
                ],
            }
        )
        rows.append([stl.name, f"{ext[0]:.2f}", f"{ext[1]:.2f}", f"{ext[2]:.2f}", f"{ext[2] / 25.4:.2f}"])
    return {
        "title": f"{slug} — General Dimensions",
        "subtitle": "Orthographic projections from build/*.stl · bounding dimensions in mm",
        "panels": panels,
        "table": {"headers": ["STL", "X (mm)", "Y (mm)", "Z (mm)", "Z (in)"], "rows": rows},
    }


def resolve_path(model_dir: Path, rel: str) -> Path:
    p = Path(rel)
    return p if p.is_absolute() else model_dir / p


def render_spec(spec: dict[str, Any], model_dir: Path, out_path: Path) -> None:
    panels = spec["panels"]
    n = len(panels)
    grid_shape = spec.get("grid", [2 if n >= 2 else 1, math.ceil(n / 2) if n >= 2 else 1])
    rows, cols = grid_shape[0], grid_shape[1]
    table = spec.get("table")

    fig = plt.figure(figsize=(16.0, spec.get("height_in", 11.5 if n <= 3 else 13.5)), dpi=110, facecolor=BG)
    fig.text(0.028, 0.962, spec.get("title", "General Dimensions"), fontsize=17, fontweight="bold", color=INK)
    fig.text(0.028, 0.932, spec.get("subtitle", ""), fontsize=9.5, color=MUTED)
    fig.add_artist(plt.Line2D([0.028, 0.972], [0.910, 0.910], transform=fig.transFigure, color="#CBD5E1", linewidth=1.2))

    bottom = 0.06
    if table:
        bottom = 0.215
    grid = fig.add_gridspec(rows, cols, left=0.045, right=0.975, top=0.882, bottom=bottom, wspace=0.20, hspace=0.30)

    for idx, pspec in enumerate(panels):
        cell = pspec.get("cell", [idx // cols, idx % cols, 1, 1])
        r0, c0, rspan, cspan = cell
        ax = fig.add_subplot(grid[r0 : r0 + rspan, c0 : c0 + cspan])
        projection = pspec.get("projection", "XZ")
        h_idx, v_idx, _ = PROJECTIONS[projection]

        bounds = []
        chunks: list[tuple[np.ndarray, np.ndarray, np.ndarray]] = []
        if "section" in pspec:
            sec_cfg = pspec["section"]
            mesh = load_mesh(resolve_path(model_dir, sec_cfg["file"]))
            bounds.append(draw_section(ax, mesh, float(sec_cfg["z"])))
        for part in pspec.get("parts", []):
            path = resolve_path(model_dir, part["file"])
            mesh = load_mesh(path)
            mesh = transform_mesh(
                mesh,
                translate=part.get("translate", (0, 0, 0)),
                rot_y_deg=part.get("rotY", 0),
                rot_x_deg=part.get("rotX", 0),
                rot_z_deg=part.get("rotZ", 0),
            )
            tris, depth, colors, b = mesh_projection_data(mesh, projection, max_faces=pspec.get("max_faces", 14000))
            chunks.append((tris, depth, colors))
            bounds.append(b)
        draw_projection_data(ax, chunks)

        xmin = min(b[0] for b in bounds)
        xmax = max(b[1] for b in bounds)
        ymin = min(b[2] for b in bounds)
        ymax = max(b[3] for b in bounds)
        pad_x = pspec.get("pad_x", max((xmax - xmin) * 0.28, 30.0))
        pad_y = pspec.get("pad_y", max((ymax - ymin) * 0.14, 25.0))
        xlim = pspec.get("xlim", [xmin - pad_x, xmax + pad_x])
        ylim = pspec.get("ylim", [ymin - pad_y, ymax + pad_y])
        setup_axis(ax, tuple(xlim), tuple(ylim), projection)
        panel_title(ax, pspec.get("title", f"Panel {idx + 1}"), pspec.get("subtitle", ""))

        for dim in pspec.get("dimensions", []):
            if dim.get("type", "linear") == "linear":
                dim_linear(
                    ax,
                    tuple(dim["p1"]),
                    tuple(dim["p2"]),
                    float(dim.get("offset", 14.0)),
                    dim["label"],
                    side=dim.get("side", "auto"),
                    extension=dim.get("extension", True),
                    fontsize=dim.get("fontsize", 8.8),
                    rotation=dim.get("rotation"),
                )
            elif dim["type"] == "angle":
                dim_angle(ax, tuple(dim["center"]), float(dim["radius"]), float(dim["theta1"]), float(dim["theta2"]), dim["label"])

        for ann in pspec.get("notes", []):
            if "box" in ann:
                label_box(ax, ann["box"][0], ann["box"][1], ann["text"], size=ann.get("fontsize", 8.5))
            else:
                note(ax, tuple(ann["point"]), ann["text"], ann.get("ha", "left"))

    if table:
        headers = table["headers"]
        rows_data = table["rows"]
        tbl_ax = fig.add_axes([0.04, 0.025, 0.935, bottom - 0.045])
        tbl_ax.axis("off")
        tbl = tbl_ax.table(
            cellText=rows_data,
            colLabels=headers,
            cellLoc="center",
            colLoc="center",
            loc="center",
            colWidths=[0.34] + [0.66 / max(len(headers) - 1, 1)] * (len(headers) - 1),
        )
        tbl.auto_set_font_size(False)
        tbl.set_fontsize(8.5)
        tbl.scale(1.0, 1.35)
        for (r, c), cell in tbl.get_celld().items():
            cell.set_edgecolor("#CBD5E1")
            cell.set_linewidth(0.6)
            cell.set_facecolor(HEADER_BG if r == 0 else (PANEL_BG if r % 2 else "#EEF2F7"))
            if r == 0:
                cell.get_text().set_color("white")
                cell.get_text().set_fontweight("bold")
            else:
                cell.get_text().set_color(INK)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=110, facecolor=BG)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser(description="Render a dimensioned orthographic sheet from STLs.")
    parser.add_argument(
        "target",
        type=Path,
        help="Model directory (auto-detects build/*.stl and optional dimensions.json) or an STL file",
    )
    parser.add_argument("stls", nargs="*", type=Path, help="Optional explicit STL paths")
    parser.add_argument("--out", type=Path, default=None, help="Output PNG (default: <model>/renders/dimensions.png)")
    parser.add_argument("--spec", type=Path, default=None, help="Optional JSON spec overriding auto-detection")
    args = parser.parse_args()

    target = args.target
    stl_paths: list[Path]
    if target.is_dir():
        model_dir = target
        stl_paths = sorted((model_dir / "build").glob("*.stl")) if not args.stls else list(args.stls)
    else:
        stl_paths = [target, *args.stls]
        model_dir = target.resolve().parent.parent if target.resolve().parent.name == "build" else target.resolve().parent

    if not stl_paths:
        print(f"ERROR: No STL files found (looked in {model_dir / 'build'}).", file=sys.stderr)
        return 2

    spec_path = args.spec or (model_dir / "dimensions.json")
    spec = json.loads(spec_path.read_text(encoding="utf-8")) if spec_path.is_file() else build_auto_spec(model_dir, stl_paths)
    out_path = args.out or (model_dir / "renders" / "dimensions.png")
    render_spec(spec, model_dir, out_path)
    print(f"Rendered dimensioned sheet: {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
