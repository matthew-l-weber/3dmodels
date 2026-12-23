#!/usr/bin/env python3
"""Render standardized multi-angle PNG previews and a 2x2 contact sheet from SCAD or STL files."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Iterable

# OpenSCAD --camera format: translate_x,y,z,rot_x,rot_y,rot_z,dist (used with --autocenter --viewall)
OPENSCAD_VIEWS_4 = {
    "isometric": "0,0,0,55,0,35,0",
    "top": "0,0,0,0,0,0,0",
    "front": "0,0,0,90,0,0,0",
    "right": "0,0,0,90,0,90,0",
}

OPENSCAD_VIEWS_6 = {
    "isometric": "0,0,0,55,0,35,0",
    "top": "0,0,0,0,0,0,0",
    "front": "0,0,0,90,0,0,0",
    "back": "0,0,0,90,0,180,0",
    "left": "0,0,0,90,0,-90,0",
    "right": "0,0,0,90,0,90,0",
}

MATPLOTLIB_VIEWS_4 = {
    "isometric": (30, -55),
    "top": (90, -90),
    "front": (0, -90),
    "right": (0, 0),
}

MATPLOTLIB_VIEWS_6 = {
    "isometric": (26, -50),
    "top": (90, -90),
    "front": (0, -90),
    "back": (0, 90),
    "left": (0, 180),
    "right": (0, 0),
}


def has_openscad_headless() -> bool:
    return shutil.which("openscad") is not None


def render_with_openscad(
    input_path: Path,
    out_dir: Path,
    img_size: int,
    num_views: int = 4,
) -> list[tuple[str, Path]]:
    """Render 4 or 6 views using OpenSCAD (and xvfb-run when headless)."""
    is_stl = input_path.suffix.lower() == ".stl"
    scad_source = input_path
    tmp_dir_obj: tempfile.TemporaryDirectory[str] | None = None
    views_map = OPENSCAD_VIEWS_6 if num_views == 6 else OPENSCAD_VIEWS_4

    if is_stl:
        tmp_dir_obj = tempfile.TemporaryDirectory()
        scad_source = Path(tmp_dir_obj.name) / "view_stl.scad"
        resolved = str(input_path.resolve()).replace("\\", "/")
        scad_source.write_text(f'import("{resolved}", convexity=10);\n', encoding="utf-8")

    outputs: list[tuple[str, Path]] = []
    xvfb = shutil.which("xvfb-run")
    try:
        for view_name, camera in views_map.items():
            png_path = out_dir / f"{input_path.stem}_{view_name}.png"
            cmd = [
                "openscad",
                "--autocenter",
                "--viewall",
                "--render",
                f"--imgsize={img_size},{img_size}",
                f"--camera={camera}",
                "--colorscheme=Tomorrow",
                "-o",
                str(png_path),
                str(scad_source),
            ]
            if xvfb:
                cmd = [xvfb, "-a", "-s", "-screen 0 1024x1024x24"] + cmd
            proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
            if proc.returncode != 0 or not png_path.is_file():
                raise RuntimeError(
                    f"OpenSCAD render failed for {view_name}: {proc.stderr.strip() or proc.stdout.strip()}"
                )
            outputs.append((view_name, png_path))
    finally:
        if tmp_dir_obj is not None:
            tmp_dir_obj.cleanup()

    return outputs


def render_stl_matplotlib(
    stl_path: Path,
    out_dir: Path,
    img_size: int,
    num_views: int = 4,
) -> tuple[list[tuple[str, Path]], str]:
    """Render 4 or 6 views using trimesh + matplotlib 3D shaded polygons (no OpenGL required)."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    import numpy as np
    import trimesh

    loaded = trimesh.load(str(stl_path), force="mesh")
    mesh = (
        trimesh.util.concatenate(list(loaded.geometry.values()))
        if isinstance(loaded, trimesh.Scene)
        else loaded
    )

    verts = mesh.vertices
    faces = mesh.faces
    normals_draw = mesh.face_normals
    # Keep preview closed/hole-free: prefer real decimation when very high-poly instead of dropping faces
    max_faces_target = 30000
    if len(faces) > max_faces_target:
        try:
            simplified = mesh.simplify_quadric_decimation(face_count=max_faces_target)
            verts = simplified.vertices
            faces = simplified.faces
            normals_draw = simplified.face_normals
        except Exception:
            pass
    faces_draw = faces

    bounds = mesh.bounds
    center = (bounds[0] + bounds[1]) / 2.0
    max_span = float(max(mesh.extents)) * 0.6 or 1.0
    ext = mesh.extents
    dim_label = f"{ext[0]:.2f} x {ext[1]:.2f} x {ext[2]:.2f} mm"

    # Soft directional studio shading (great for smooth organic contours)
    key_dir = np.array([0.42, -0.52, 0.74])
    key_dir /= np.linalg.norm(key_dir)
    fill_dir = np.array([-0.5, 0.3, 0.45])
    fill_dir /= np.linalg.norm(fill_dir)
    key = np.clip(np.dot(normals_draw, key_dir), 0.0, 1.0)
    fill = np.clip(np.dot(normals_draw, fill_dir), 0.0, 1.0)
    intensity = np.clip(0.28 + 0.58 * key + 0.22 * fill, 0.18, 1.0)
    base_rgb = np.array([0.36, 0.60, 0.84])
    face_colors = intensity[:, None] * base_rgb[None, :]

    dpi = 100
    fig_in = img_size / dpi
    outputs: list[tuple[str, Path]] = []
    views_map = MATPLOTLIB_VIEWS_6 if num_views == 6 else MATPLOTLIB_VIEWS_4

    for view_name, (elev, azim) in views_map.items():
        png_path = out_dir / f"{stl_path.stem}_{view_name}.png"
        fig = plt.figure(figsize=(fig_in, fig_in), dpi=dpi)
        ax = fig.add_subplot(111, projection="3d")
        edge_alpha = 0.0 if len(faces_draw) > 4000 else 0.15
        poly = Poly3DCollection(
            verts[faces_draw],
            facecolors=face_colors,
            edgecolors=(0.12, 0.18, 0.25, edge_alpha),
            linewidths=0.15 if edge_alpha > 0 else 0.0,
        )
        ax.add_collection3d(poly)
        ax.set_xlim(center[0] - max_span, center[0] + max_span)
        ax.set_ylim(center[1] - max_span, center[1] + max_span)
        ax.set_zlim(center[2] - max_span, center[2] + max_span)
        ax.set_box_aspect([1, 1, 1])
        ax.view_init(elev=elev, azim=azim)
        ax.set_xlabel("X (mm)")
        ax.set_ylabel("Y (mm)")
        ax.set_zlabel("Z (mm)")
        ax.set_title(f"{view_name.upper()} | {dim_label}", fontsize=11, pad=8)
        plt.tight_layout()
        fig.savefig(png_path, dpi=dpi)
        plt.close(fig)
        outputs.append((view_name, png_path))

    return outputs, dim_label


def render_stl_pyrender(
    stl_path: Path,
    out_dir: Path,
    img_size: int,
    num_views: int = 4,
) -> tuple[list[tuple[str, Path]], str]:
    """Render smooth studio-lit views via pyrender + OSMesa (ideal for organic figurines)."""
    import math
    import os

    os.environ.setdefault("PYOPENGL_PLATFORM", "osmesa")
    import numpy as np
    from PIL import Image
    import pyrender
    import trimesh

    loaded = trimesh.load(str(stl_path), force="mesh")
    mesh = (
        trimesh.util.concatenate(list(loaded.geometry.values()))
        if isinstance(loaded, trimesh.Scene)
        else loaded
    )
    ext = mesh.extents
    dim_label = f"{ext[0]:.2f} x {ext[1]:.2f} x {ext[2]:.2f} mm"
    center = (mesh.bounds[0] + mesh.bounds[1]) / 2.0
    radius = float(np.linalg.norm(ext)) * 0.55 or 1.0

    # Clone centered mesh for camera framing
    centered = mesh.copy()
    centered.apply_translation(-center)

    material = pyrender.MetallicRoughnessMaterial(
        baseColorFactor=[0.84, 0.87, 0.90, 1.0],
        metallicFactor=0.05,
        roughnessFactor=0.58,
    )
    pr_mesh = pyrender.Mesh.from_trimesh(centered, material=material, smooth=True)
    scene = pyrender.Scene(bg_color=[0.95, 0.96, 0.98, 1.0], ambient_light=[0.32, 0.34, 0.38])
    scene.add(pr_mesh)

    yfov = math.radians(34.0)
    dist = radius / math.sin(yfov / 2.0) * 1.05
    camera = pyrender.PerspectiveCamera(yfov=yfov, aspectRatio=1.0)
    cam_node = scene.add(camera)

    # Key + rim directional lights
    key_light = pyrender.DirectionalLight(color=[1.0, 0.98, 0.95], intensity=3.0)
    fill_light = pyrender.DirectionalLight(color=[0.82, 0.90, 1.0], intensity=1.4)
    key_node = scene.add(key_light)
    fill_node = scene.add(fill_light)

    def _look_at(eye: np.ndarray, target: np.ndarray, up: np.ndarray) -> np.ndarray:
        z_axis = eye - target
        z_axis /= np.linalg.norm(z_axis)
        x_axis = np.cross(up, z_axis)
        if np.linalg.norm(x_axis) < 1e-6:
            x_axis = np.array([1.0, 0.0, 0.0])
        x_axis /= np.linalg.norm(x_axis)
        y_axis = np.cross(z_axis, x_axis)
        mat = np.eye(4)
        mat[:3, 0] = x_axis
        mat[:3, 1] = y_axis
        mat[:3, 2] = z_axis
        mat[:3, 3] = eye
        return mat

    views_map = MATPLOTLIB_VIEWS_6 if num_views == 6 else MATPLOTLIB_VIEWS_4
    renderer = pyrender.OffscreenRenderer(viewport_width=img_size, viewport_height=img_size)
    outputs: list[tuple[str, Path]] = []
    try:
        for view_name, (elev_deg, azim_deg) in views_map.items():
            elev = math.radians(elev_deg)
            azim = math.radians(azim_deg)
            eye = dist * np.array([
                math.cos(elev) * math.cos(azim),
                math.cos(elev) * math.sin(azim),
                math.sin(elev),
            ])
            up = np.array([0.0, 1.0, 0.0]) if abs(elev_deg) > 85 else np.array([0.0, 0.0, 1.0])
            pose = _look_at(eye, np.zeros(3), up)
            scene.set_pose(cam_node, pose)
            # Attach key/fill lights slightly offset from camera so every angle is well lit
            scene.set_pose(
                key_node,
                _look_at(
                    eye + dist * np.array([0.35, -0.25, 0.45]),
                    np.zeros(3),
                    np.array([0.0, 0.0, 1.0]) if abs(elev_deg) <= 85 else np.array([0.0, 1.0, 0.0]),
                ),
            )
            scene.set_pose(
                fill_node,
                _look_at(
                    eye + dist * np.array([-0.45, 0.25, -0.1]),
                    np.zeros(3),
                    np.array([0.0, 0.0, 1.0]) if abs(elev_deg) <= 85 else np.array([0.0, 1.0, 0.0]),
                ),
            )
            color, _ = renderer.render(scene)
            png_path = out_dir / f"{stl_path.stem}_{view_name}.png"
            Image.fromarray(color).save(png_path)
            outputs.append((view_name, png_path))
    finally:
        renderer.delete()

    return outputs, dim_label


def build_contact_sheet(
    views: Iterable[tuple[str, Path]],
    sheet_path: Path,
    title: str,
) -> Path:
    """Combine 4 (2x2) or 6 (3x2) rendered PNGs into a labeled contact sheet."""
    from PIL import Image, ImageDraw

    view_list = list(views)
    opened = [(name, Image.open(path).convert("RGB")) for name, path in view_list]
    w, h = opened[0][1].size
    header_h = 44
    cols = 3 if len(opened) > 4 else 2
    rows = (len(opened) + cols - 1) // cols
    sheet = Image.new("RGB", (w * cols, h * rows + header_h), color=(245, 247, 250))
    draw = ImageDraw.Draw(sheet)
    draw.text((16, 14), title, fill=(20, 24, 31))

    for idx, (name, im) in enumerate(opened):
        px = (idx % cols) * w
        py = header_h + (idx // cols) * h
        sheet.paste(im, (px, py))
        draw.rectangle([px + 8, py + 8, px + 140, py + 34], fill=(20, 24, 31))
        draw.text((px + 16, py + 14), name.upper(), fill=(255, 255, 255))
        im.close()

    sheet.save(sheet_path)
    return sheet_path


IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def find_reference_photo(input_path: Path) -> Path | None:
    """Discover a reference image in <model>/photos/ relative to a SCAD or STL input."""
    resolved = input_path.resolve()
    candidates_dirs = [resolved.parent / "photos", resolved.parent.parent / "photos"]
    for photo_dir in candidates_dirs:
        if photo_dir.is_dir():
            matches = sorted(
                p for p in photo_dir.iterdir()
                if p.is_file() and p.suffix.lower() in IMAGE_EXTS
            )
            if matches:
                return matches[0]
    return None


def build_comparison_sheet(photo_path: Path, sheet_path: Path, compare_path: Path) -> Path:
    """Create a side-by-side image pairing the reference photo with the 2x2 rendered sheet."""
    from PIL import Image, ImageDraw, ImageOps

    with Image.open(photo_path) as ref_raw, Image.open(sheet_path) as sheet_raw:
        ref_im = ref_raw.convert("RGB")
        sheet_im = sheet_raw.convert("RGB")
        target_h = sheet_im.height
        header_h = 44
        panel_w = max(sheet_im.width // 2, 400)
        body_h = target_h - header_h

        fitted = ImageOps.contain(ref_im, (panel_w - 24, body_h - 24))
        canvas = Image.new("RGB", (panel_w + sheet_im.width, target_h), color=(235, 239, 244))
        draw = ImageDraw.Draw(canvas)

        draw.rectangle([0, 0, panel_w - 1, header_h], fill=(30, 38, 46))
        draw.text((16, 14), f"REFERENCE: {photo_path.name}", fill=(255, 255, 255))
        paste_x = (panel_w - fitted.width) // 2
        paste_y = header_h + (body_h - fitted.height) // 2
        canvas.paste(fitted, (paste_x, paste_y))
        canvas.paste(sheet_im, (panel_w, 0))
        draw.line([(panel_w, 0), (panel_w, target_h)], fill=(180, 188, 198), width=3)

        canvas.save(compare_path)
    return compare_path


def get_stl_dim_label(stl_path: Path) -> str:
    try:
        import trimesh

        loaded = trimesh.load(str(stl_path), force="mesh")
        mesh = (
            trimesh.util.concatenate(list(loaded.geometry.values()))
            if isinstance(loaded, trimesh.Scene)
            else loaded
        )
        ext = mesh.extents
        return f"{ext[0]:.2f} x {ext[1]:.2f} x {ext[2]:.2f} mm"
    except Exception:
        return stl_path.name


def main() -> int:
    parser = argparse.ArgumentParser(description="Render 4-angle PNG previews of a SCAD or STL model.")
    parser.add_argument("input", type=Path, help="Input .scad or .stl file")
    parser.add_argument("--out-dir", type=Path, default=None, help="Output directory for PNG renders")
    parser.add_argument("--size", type=int, default=800, help="Single view image size in pixels")
    parser.add_argument(
        "--views",
        type=int,
        choices=[4, 6],
        default=4,
        help="Number of views to render (4: iso/top/front/right, 6: adds back/left)",
    )
    parser.add_argument(
        "--backend",
        choices=["auto", "openscad", "matplotlib", "pyrender"],
        default="auto",
        help="Rendering backend",
    )
    parser.add_argument(
        "--compare",
        type=Path,
        default=None,
        help="Reference photo to pair side-by-side with the contact sheet (auto-detected from photos/ by default)",
    )
    parser.add_argument(
        "--no-compare",
        action="store_true",
        help="Skip generating the side-by-side reference comparison image",
    )
    args = parser.parse_args()

    if not args.input.is_file():
        print(f"ERROR: Input file not found: {args.input}", file=sys.stderr)
        return 2
    if args.compare is not None and not args.compare.is_file():
        print(f"ERROR: Comparison photo not found: {args.compare}", file=sys.stderr)
        return 2

    out_dir = args.out_dir or (args.input.parent / "renders")
    out_dir.mkdir(parents=True, exist_ok=True)

    suffix = args.input.suffix.lower()
    if suffix not in {".scad", ".stl"}:
        print(f"ERROR: Unsupported input type '{suffix}' (expected .scad or .stl)", file=sys.stderr)
        return 2

    dim_label = get_stl_dim_label(args.input) if suffix == ".stl" else args.input.name

    backend = args.backend
    if backend == "auto":
        backend = "openscad" if (suffix == ".scad" or has_openscad_headless()) else "matplotlib"

    if backend == "openscad":
        try:
            views = render_with_openscad(args.input, out_dir, args.size, num_views=args.views)
        except Exception as exc:
            if suffix == ".stl":
                print(f"WARN: OpenSCAD render failed ({exc}); falling back to matplotlib.", file=sys.stderr)
                views, dim_label = render_stl_matplotlib(args.input, out_dir, args.size, num_views=args.views)
            else:
                print(f"ERROR: {exc}", file=sys.stderr)
                return 1
    elif backend == "pyrender":
        if suffix != ".stl":
            print("ERROR: pyrender backend requires an .stl input file.", file=sys.stderr)
            return 2
        views, dim_label = render_stl_pyrender(args.input, out_dir, args.size, num_views=args.views)
    else:
        if suffix != ".stl":
            print("ERROR: matplotlib backend requires an .stl input file.", file=sys.stderr)
            return 2
        views, dim_label = render_stl_matplotlib(args.input, out_dir, args.size, num_views=args.views)

    sheet_path = out_dir / f"{args.input.stem}_sheet.png"
    build_contact_sheet(views, sheet_path, f"{args.input.name}  |  {dim_label}")
    print(f"Rendered contact sheet: {sheet_path}")
    for name, path in views:
        print(f"  {name}: {path}")

    if not args.no_compare:
        ref_photo = args.compare or find_reference_photo(args.input)
        if ref_photo is not None:
            compare_path = out_dir / f"{args.input.stem}_compare.png"
            build_comparison_sheet(ref_photo, sheet_path, compare_path)
            print(f"Rendered comparison sheet: {compare_path} (vs {ref_photo.name})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
