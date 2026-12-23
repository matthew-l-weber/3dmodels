"""Round-trip unit and integration tests for the 3D CAD -> STL -> Render workflow."""

from __future__ import annotations

import importlib.util
import json
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
FIXTURE_DIR = REPO_ROOT / "tests" / "fixtures" / "example-bracket"
PRINTER_PROFILE = REPO_ROOT / ".devcontainer" / "config" / "printer-ender3v2.env"

HAS_OPENSCAD = shutil.which("openscad") is not None
HAS_TRIMESH = importlib.util.find_spec("trimesh") is not None
HAS_BUILD123D = importlib.util.find_spec("build123d") is not None
HAS_PIL = importlib.util.find_spec("PIL") is not None
HAS_MATPLOTLIB = importlib.util.find_spec("matplotlib") is not None


def read_png_size(path: Path) -> tuple[int, int]:
    """Validate PNG signature and return (width, height) from IHDR without external deps."""
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise AssertionError(f"Invalid PNG signature in {path}")
    if data[12:16] != b"IHDR":
        raise AssertionError(f"Missing IHDR chunk in {path}")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def decode_rgb_png_stdlib(path: Path) -> tuple[int, int, list[bytes]]:
    """Decode an 8-bit RGB non-interlaced filter-0 PNG using stdlib only."""
    data = path.read_bytes()
    pos = 8
    width = height = 0
    idat = bytearray()
    while pos < len(data):
        length = struct.unpack(">I", data[pos : pos + 4])[0]
        ctype = data[pos + 4 : pos + 8]
        payload = data[pos + 8 : pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            width, height, bit_depth, color_type = struct.unpack(">IIBB", payload[:10])
            if bit_depth != 8 or color_type != 2:
                raise AssertionError(f"Expected 8-bit RGB PNG, got bit={bit_depth} type={color_type}")
        elif ctype == b"IDAT":
            idat.extend(payload)
        elif ctype == b"IEND":
            break

    raw = zlib.decompress(bytes(idat))
    stride = width * 3
    rows: list[bytes] = []
    for y in range(height):
        offset = y * (stride + 1)
        if raw[offset] != 0:
            raise AssertionError("Unsupported PNG scanline filter in stdlib decoder")
        rows.append(raw[offset + 1 : offset + 1 + stride])
    return width, height, rows


class TestWorkflowCore(unittest.TestCase):
    """Tests that run anywhere using Python standard library."""

    def test_printer_profile_loading(self) -> None:
        sys.path.insert(0, str(SCRIPTS_DIR))
        try:
            import stl_validate
        finally:
            sys.path.pop(0)

        profile = stl_validate.load_printer_profile(str(PRINTER_PROFILE))
        self.assertEqual(profile["max_x"], 220.0)
        self.assertEqual(profile["max_y"], 220.0)
        self.assertEqual(profile["max_z"], 250.0)
        self.assertEqual(profile["z_safety_margin_mm"], 50.0)
        self.assertEqual(profile["nozzle_mm"], 0.4)
        self.assertEqual(profile["min_wall_mm"], 1.2)
        self.assertEqual(profile["max_overhang_deg"], 45.0)

    def test_scaffold_openscad_default_and_build123d(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_root = Path(tmp)

            # Default should scaffold OpenSCAD
            proc1 = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "scaffold_model.py"),
                    "test-part-scad",
                    "--out-root",
                    str(out_root),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc1.returncode, 0, proc1.stderr)
            scad_dir = out_root / "test-part-scad"
            for sub in ("photos", "renders", "build", "reference"):
                self.assertTrue((scad_dir / sub).is_dir())
            self.assertTrue((scad_dir / "specs.md").is_file())
            self.assertTrue((scad_dir / "design.scad").is_file())
            readme = (scad_dir / "README.md").read_text(encoding="utf-8")
            self.assertIn("## Files", readme)
            self.assertIn("## AI Provenance", readme)
            self.assertIn("## References", readme)
            self.assertFalse((scad_dir / "design.py").exists())

            # Duplicate scaffold should fail cleanly
            dup = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "scaffold_model.py"),
                    "test-part-scad",
                    "--out-root",
                    str(out_root),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(dup.returncode, 0)

            # Explicit build123d scaffold
            proc2 = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "scaffold_model.py"),
                    "test-part-py",
                    "--cad",
                    "build123d",
                    "--out-root",
                    str(out_root),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc2.returncode, 0, proc2.stderr)
            py_dir = out_root / "test-part-py"
            self.assertTrue((py_dir / "design.py").is_file())
            self.assertTrue((py_dir / "README.md").is_file())
            self.assertFalse((py_dir / "design.scad").exists())

    def test_example_fixture_has_photo_specs_and_cad(self) -> None:
        photo = FIXTURE_DIR / "photos" / "reference_bracket.png"
        self.assertTrue(photo.is_file(), f"Missing example photo: {photo}")
        w, h = read_png_size(photo)
        self.assertGreaterEqual(w, 128)
        self.assertGreaterEqual(h, 128)

        specs = (FIXTURE_DIR / "specs.md").read_text(encoding="utf-8")
        self.assertIn("60.0", specs)
        self.assertIn("25.0", specs)
        self.assertIn("20.0", specs)

        scad_src = (FIXTURE_DIR / "design.scad").read_text(encoding="utf-8")
        self.assertIn("length_mm = 60.0;", scad_src)
        self.assertIn("eps = 0.05;", scad_src)

        py_src = (FIXTURE_DIR / "design.py").read_text(encoding="utf-8")
        self.assertIn("LENGTH_MM = 60.0", py_src)

        fixture_readme = (FIXTURE_DIR / "README.md").read_text(encoding="utf-8")
        self.assertIn("## Files", fixture_readme)
        self.assertIn("## AI Provenance", fixture_readme)
        self.assertIn("## References", fixture_readme)

    def test_reference_photo_discovery_from_build_and_design_paths(self) -> None:
        sys.path.insert(0, str(SCRIPTS_DIR))
        try:
            import render_views
        finally:
            sys.path.pop(0)

        found_from_scad = render_views.find_reference_photo(FIXTURE_DIR / "design.scad")
        found_from_stl = render_views.find_reference_photo(FIXTURE_DIR / "build" / "example-bracket.stl")
        expected = (FIXTURE_DIR / "photos" / "reference_bracket.png").resolve()
        self.assertEqual(found_from_scad, expected)
        self.assertEqual(found_from_stl, expected)

        with tempfile.TemporaryDirectory() as tmp:
            self.assertIsNone(render_views.find_reference_photo(Path(tmp) / "orphan.stl"))

    def test_render_views_missing_compare_photo_fails_fast(self) -> None:
        proc = subprocess.run(
            [
                sys.executable,
                str(SCRIPTS_DIR / "render_views.py"),
                str(FIXTURE_DIR / "design.scad"),
                "--compare",
                str(FIXTURE_DIR / "photos" / "does-not-exist.png"),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 2)
        self.assertIn("Comparison photo not found", proc.stderr)

    def test_reference_photo_top_silhouette_aspect_matches_specs(self) -> None:
        photo = FIXTURE_DIR / "photos" / "reference_bracket.png"
        w, h, rows = decode_rgb_png_stdlib(photo)
        self.assertEqual((w, h), (800, 600))

        # Locate the blue bracket top-view pixels in the upper-left region (x < 480, y < 300)
        xs: list[int] = []
        ys: list[int] = []
        for y in range(300):
            row = rows[y]
            for x in range(480):
                r, g, b = row[x * 3], row[x * 3 + 1], row[x * 3 + 2]
                if b > 150 and b > r + 60:
                    xs.append(x)
                    ys.append(y)

        self.assertTrue(xs and ys, "Failed to detect bracket pixels in reference photo")
        bbox_w = max(xs) - min(xs) + 1
        bbox_h = max(ys) - min(ys) + 1
        aspect = bbox_w / bbox_h
        # Specs: 60.0 mm x 25.0 mm -> expected aspect ratio 2.40
        self.assertAlmostEqual(aspect, 60.0 / 25.0, delta=0.05)


class TestContainerRoundTrip(unittest.TestCase):
    """Full CAD compile -> validate -> multi-angle render round-trip tests."""

    @unittest.skipUnless(
        HAS_OPENSCAD and HAS_TRIMESH and HAS_PIL,
        "Requires devcontainer tools (openscad, trimesh, PIL)",
    )
    def test_openscad_full_round_trip(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "example-bracket"
            shutil.copytree(FIXTURE_DIR, work)
            stl_out = work / "build" / "example-bracket.stl"
            renders_dir = work / "renders"

            # 1. Compile SCAD -> binary STL
            build = subprocess.run(
                ["bash", str(SCRIPTS_DIR / "scad_build.sh"), str(work / "design.scad"), str(stl_out)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(build.returncode, 0, build.stdout + build.stderr)
            self.assertTrue(stl_out.is_file())

            # 2. Validate generated STL against Ender 3 v2 profile
            val = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "stl_validate.py"),
                    str(stl_out),
                    "--profile",
                    str(PRINTER_PROFILE),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(val.returncode, 0, val.stdout + val.stderr)
            report = json.loads(val.stdout)
            self.assertTrue(report["printable"])
            self.assertTrue(report["is_watertight"])
            self.assertTrue(report["is_winding_consistent"])
            self.assertEqual(report["components"], 1)
            self.assertTrue(report["fits_build_volume"])
            self.assertTrue(report["grounded_z0"])
            for got, expected in zip(report["extents_mm"], [60.0, 25.0, 20.0]):
                self.assertAlmostEqual(got, expected, delta=0.15)

            # 3. Render 4 views + 2x2 contact sheet
            rend = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "render_views.py"),
                    str(stl_out),
                    "--out-dir",
                    str(renders_dir),
                    "--size",
                    "400",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(rend.returncode, 0, rend.stdout + rend.stderr)
            for view in ("isometric", "top", "front", "right"):
                w, h = read_png_size(renders_dir / f"example-bracket_{view}.png")
                self.assertEqual((w, h), (400, 400))
            sw, sh = read_png_size(renders_dir / "example-bracket_sheet.png")
            self.assertEqual((sw, sh), (800, 844))

            # Compare sheet should be generated automatically when photos/ exists
            compare_png = renders_dir / "example-bracket_compare.png"
            self.assertTrue(compare_png.is_file())
            cw, ch = read_png_size(compare_png)
            self.assertGreater(cw, sw)
            self.assertEqual(ch, sh)

            # Verify rendered top view is non-blank and matches the 60:25 (2.4:1) top silhouette
            from PIL import Image
            import numpy as np

            with Image.open(renders_dir / "example-bracket_top.png") as top_im:
                arr = np.asarray(top_im.convert("RGB"))
                self.assertGreater(float(arr.std()), 5.0, "Rendered top view appears blank")
                # Background color is uniform corner pixel; mask foreground pixels
                bg = arr[0, 0].astype(np.int16)
                fg_mask = np.abs(arr.astype(np.int16) - bg).sum(axis=2) > 15
                ys_fg, xs_fg = np.where(fg_mask)
                self.assertGreater(len(xs_fg), 100)
                top_aspect = (int(xs_fg.max()) - int(xs_fg.min()) + 1) / (
                    int(ys_fg.max()) - int(ys_fg.min()) + 1
                )
                self.assertAlmostEqual(top_aspect, 60.0 / 25.0, delta=0.25)

            # Verify --no-compare opts out cleanly
            no_cmp_dir = work / "renders_nocompare"
            rend_no_cmp = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "render_views.py"),
                    str(stl_out),
                    "--out-dir",
                    str(no_cmp_dir),
                    "--size",
                    "400",
                    "--no-compare",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(rend_no_cmp.returncode, 0, rend_no_cmp.stdout + rend_no_cmp.stderr)
            self.assertTrue((no_cmp_dir / "example-bracket_sheet.png").is_file())
            self.assertFalse((no_cmp_dir / "example-bracket_compare.png").exists())

    @unittest.skipUnless(
        HAS_BUILD123D and HAS_TRIMESH and HAS_PIL and HAS_MATPLOTLIB,
        "Requires devcontainer Python CAD stack (build123d, trimesh, PIL, matplotlib)",
    )
    def test_build123d_full_round_trip(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "example-bracket"
            shutil.copytree(FIXTURE_DIR, work)

            run_py = subprocess.run(
                [sys.executable, str(work / "design.py")],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(run_py.returncode, 0, run_py.stdout + run_py.stderr)
            stl_out = work / "build" / "example-bracket.stl"
            step_out = work / "build" / "example-bracket.step"
            self.assertTrue(stl_out.is_file())
            self.assertTrue(step_out.is_file())

            val = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "stl_validate.py"),
                    str(stl_out),
                    "--profile",
                    str(PRINTER_PROFILE),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(val.returncode, 0, val.stdout + val.stderr)
            report = json.loads(val.stdout)
            self.assertTrue(report["printable"])
            for got, expected in zip(report["extents_mm"], [60.0, 25.0, 20.0]):
                self.assertAlmostEqual(got, expected, delta=0.15)

            rend = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "render_views.py"),
                    str(stl_out),
                    "--out-dir",
                    str(work / "renders"),
                    "--size",
                    "400",
                    "--backend",
                    "matplotlib",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(rend.returncode, 0, rend.stdout + rend.stderr)
            self.assertTrue((work / "renders" / "example-bracket_sheet.png").is_file())
            self.assertTrue((work / "renders" / "example-bracket_compare.png").is_file())

    @unittest.skipUnless(HAS_TRIMESH, "Requires trimesh")
    def test_validation_rejects_broken_and_oversized_stl(self) -> None:
        import trimesh

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)

            # Oversized mesh (exceeds 220 mm Ender 3 v2 X bed)
            big = trimesh.creation.box(extents=[260.0, 20.0, 10.0])
            big_stl = tmp_path / "oversized.stl"
            big.export(big_stl)
            proc_big = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "stl_validate.py"),
                    str(big_stl),
                    "--profile",
                    str(PRINTER_PROFILE),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc_big.returncode, 1)
            self.assertFalse(json.loads(proc_big.stdout)["printable"])

            # Exceeds 200 mm usable Z limit (250 mm hardware - 50 mm safety margin)
            tall = trimesh.creation.box(extents=[20.0, 20.0, 210.0])
            tall_stl = tmp_path / "too_tall.stl"
            tall.export(tall_stl)
            proc_tall = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "stl_validate.py"),
                    str(tall_stl),
                    "--profile",
                    str(PRINTER_PROFILE),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc_tall.returncode, 1)
            tall_report = json.loads(proc_tall.stdout)
            self.assertFalse(tall_report["printable"])
            self.assertEqual(tall_report["effective_max_z_mm"], 200.0)

            # Non-watertight mesh (remove one face)
            box = trimesh.creation.box(extents=[20.0, 20.0, 10.0])
            open_mesh = trimesh.Trimesh(vertices=box.vertices, faces=box.faces[:-1])
            open_stl = tmp_path / "open.stl"
            open_mesh.export(open_stl)
            proc_open = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "stl_validate.py"),
                    str(open_stl),
                    "--profile",
                    str(PRINTER_PROFILE),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc_open.returncode, 1)
            self.assertFalse(json.loads(proc_open.stdout)["is_watertight"])


if __name__ == "__main__":
    unittest.main()
