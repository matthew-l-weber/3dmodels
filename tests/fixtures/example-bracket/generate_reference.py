#!/usr/bin/env python3
"""Generate the metric-scale reference_bracket.png image using Python stdlib only."""

from __future__ import annotations

import struct
import zlib
from pathlib import Path

W, H = 800, 600


def build_image() -> bytearray:
    buf = bytearray(W * H * 3)

    def set_px(x: int, y: int, color: tuple[int, int, int]) -> None:
        if 0 <= x < W and 0 <= y < H:
            idx = (y * W + x) * 3
            buf[idx : idx + 3] = bytes(color)

    def fill_rect(x0: int, y0: int, x1: int, y1: int, color: tuple[int, int, int]) -> None:
        for y in range(max(0, y0), min(H, y1)):
            row_start = y * W * 3
            for x in range(max(0, x0), min(W, x1)):
                idx = row_start + x * 3
                buf[idx : idx + 3] = bytes(color)

    def draw_line(x0: int, y0: int, x1: int, y1: int, color: tuple[int, int, int], thickness: int = 1) -> None:
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        r = thickness // 2
        for i in range(steps + 1):
            t = i / steps
            x = round(x0 + (x1 - x0) * t)
            y = round(y0 + (y1 - y0) * t)
            for dy in range(-r, r + 1):
                for dx in range(-r, r + 1):
                    set_px(x + dx, y + dy, color)

    def fill_circle(cx: int, cy: int, rad: float, color: tuple[int, int, int]) -> None:
        r2 = rad * rad
        ir = int(rad) + 1
        for dy in range(-ir, ir + 1):
            for dx in range(-ir, ir + 1):
                if dx * dx + dy * dy <= r2:
                    set_px(cx + dx, cy + dy, color)

    def fill_triangle(
        p0: tuple[float, float],
        p1: tuple[float, float],
        p2: tuple[float, float],
        color: tuple[int, int, int],
    ) -> None:
        min_x = max(0, int(min(p0[0], p1[0], p2[0])))
        max_x = min(W - 1, int(max(p0[0], p1[0], p2[0])) + 1)
        min_y = max(0, int(min(p0[1], p1[1], p2[1])))
        max_y = min(H - 1, int(max(p0[1], p1[1], p2[1])) + 1)

        def edge(a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> float:
            return (c[0] - a[0]) * (b[1] - a[1]) - (c[1] - a[1]) * (b[0] - a[0])

        area = edge(p0, p1, p2)
        if abs(area) < 1e-6:
            return
        for y in range(min_y, max_y + 1):
            for x in range(min_x, max_x + 1):
                p = (x + 0.5, y + 0.5)
                w0 = edge(p1, p2, p)
                w1 = edge(p2, p0, p)
                w2 = edge(p0, p1, p)
                if (area > 0 and w0 >= 0 and w1 >= 0 and w2 >= 0) or (
                    area < 0 and w0 <= 0 and w1 <= 0 and w2 <= 0
                ):
                    set_px(x, y, color)

    scale = 6  # 6 px = 1 mm
    bg = (30, 38, 46)
    grid_minor = (42, 53, 64)
    grid_major = (58, 74, 90)
    fill_rect(0, 0, W, H, bg)

    for x in range(0, W, scale * 5):
        draw_line(x, 0, x, H - 1, grid_major if x % (scale * 10) == 0 else grid_minor)
    for y in range(0, H, scale * 5):
        draw_line(0, y, W - 1, y, grid_major if y % (scale * 10) == 0 else grid_minor)

    blue_base = (56, 128, 196)
    blue_light = (92, 166, 232)
    blue_dark = (36, 86, 138)
    outline = (18, 42, 70)

    # Top view: 60 mm x 25 mm bracket
    ox, oy = 72, 120
    bw, bh = 60 * scale, 25 * scale
    wall_px = 3 * scale
    gusset_px = 8 * scale

    fill_rect(ox + 6, oy + 6, ox + bw + 6, oy + bh + 6, (18, 22, 27))
    fill_rect(ox, oy, ox + bw, oy + bh, blue_base)
    fill_rect(ox, oy, ox + bw, oy + wall_px, blue_light)
    fill_rect(ox, oy + wall_px, ox + wall_px, oy + wall_px + gusset_px, blue_light)
    fill_rect(ox + bw - wall_px, oy + wall_px, ox + bw, oy + wall_px + gusset_px, blue_light)
    draw_line(ox, oy, ox + bw, oy, outline, 2)
    draw_line(ox, oy + bh, ox + bw, oy + bh, outline, 2)
    draw_line(ox, oy, ox, oy + bh, outline, 2)
    draw_line(ox + bw, oy, ox + bw, oy + bh, outline, 2)
    draw_line(ox, oy + wall_px, ox + bw, oy + wall_px, outline, 1)

    cx_mid = ox + bw // 2
    hole_y = oy + 14 * scale
    for sx in (-1, 1):
        hx = cx_mid + sx * 18 * scale
        fill_circle(hx, hole_y, 2.25 * scale + 2, outline)
        fill_circle(hx, hole_y, 2.25 * scale, bg)

    # Metric ruler (0..80 mm) below top view
    rx, ry = ox, oy + bh + 36
    rw, rh = 80 * scale, 56
    fill_rect(rx + 4, ry + 4, rx + rw + 4, ry + rh + 4, (16, 20, 24))
    fill_rect(rx, ry, rx + rw, ry + rh, (198, 204, 210))
    draw_line(rx, ry, rx + rw, ry, (120, 128, 136), 2)
    draw_line(rx, ry + rh, rx + rw, ry + rh, (120, 128, 136), 2)
    for mm in range(0, 81):
        tx = rx + mm * scale
        tick_h = 26 if mm % 10 == 0 else (18 if mm % 5 == 0 else 10)
        draw_line(tx, ry, tx, ry + tick_h, (30, 35, 42), 2 if mm % 10 == 0 else 1)

    # Side profile: 25 mm depth x 20 mm height + 45 deg gusset
    sx0, sy_base = 520, 270
    sw, sh = 25 * scale, 20 * scale
    fill_rect(sx0 + 5, sy_base - wall_px + 5, sx0 + sw + 5, sy_base + 5, (18, 22, 27))
    fill_rect(sx0 + 5, sy_base - sh + 5, sx0 + wall_px + 5, sy_base + 5, (18, 22, 27))
    fill_rect(sx0, sy_base - wall_px, sx0 + sw, sy_base, blue_base)
    fill_rect(sx0, sy_base - sh, sx0 + wall_px, sy_base, blue_light)
    fill_triangle(
        (sx0 + wall_px, sy_base - wall_px),
        (sx0 + wall_px + gusset_px, sy_base - wall_px),
        (sx0 + wall_px, sy_base - wall_px - gusset_px),
        blue_dark,
    )
    draw_line(sx0, sy_base, sx0 + sw, sy_base, outline, 2)
    draw_line(sx0, sy_base - sh, sx0, sy_base, outline, 2)
    draw_line(sx0, sy_base - sh, sx0 + wall_px, sy_base - sh, outline, 2)
    draw_line(sx0 + wall_px, sy_base - sh, sx0 + wall_px, sy_base - wall_px, outline, 2)
    draw_line(sx0 + wall_px, sy_base - wall_px, sx0 + sw, sy_base - wall_px, outline, 2)
    draw_line(sx0 + sw, sy_base - wall_px, sx0 + sw, sy_base, outline, 2)

    # Isometric inset in lower-right (true L-bracket faces, back-to-front painter's order)
    ix, iy = 540, 495
    dx_u, dy_u = 3.0, -1.5
    dx_v, dy_v = 2.6, 1.5
    length_m, depth_m, height_m, wall_m = 44.0, 22.0, 18.0, 3.0

    def iso(u: float, v: float, z: float) -> tuple[float, float]:
        return (ix + u * dx_u + v * dx_v, iy + u * dy_u + v * dy_v - z * 3.4)

    # Top of horizontal base
    fill_triangle(iso(0, wall_m, wall_m), iso(length_m, wall_m, wall_m), iso(length_m, depth_m, wall_m), blue_base)
    fill_triangle(iso(0, wall_m, wall_m), iso(length_m, depth_m, wall_m), iso(0, depth_m, wall_m), blue_base)
    # Front face of horizontal base
    fill_triangle(iso(0, depth_m, 0), iso(length_m, depth_m, 0), iso(length_m, depth_m, wall_m), blue_dark)
    fill_triangle(iso(0, depth_m, 0), iso(length_m, depth_m, wall_m), iso(0, depth_m, wall_m), blue_dark)
    # Left end cap of L-bracket (base + vertical wall)
    fill_triangle(iso(0, 0, 0), iso(0, depth_m, 0), iso(0, depth_m, wall_m), blue_dark)
    fill_triangle(iso(0, 0, 0), iso(0, depth_m, wall_m), iso(0, 0, wall_m), blue_dark)
    fill_triangle(iso(0, 0, wall_m), iso(0, wall_m, wall_m), iso(0, wall_m, height_m), blue_dark)
    fill_triangle(iso(0, 0, wall_m), iso(0, wall_m, height_m), iso(0, 0, height_m), blue_dark)
    # Front face of vertical wall
    fill_triangle(iso(0, wall_m, wall_m), iso(length_m, wall_m, wall_m), iso(length_m, wall_m, height_m), blue_light)
    fill_triangle(iso(0, wall_m, wall_m), iso(length_m, wall_m, height_m), iso(0, wall_m, height_m), blue_light)
    # Top face of vertical wall
    fill_triangle(iso(0, 0, height_m), iso(length_m, 0, height_m), iso(length_m, wall_m, height_m), blue_base)
    fill_triangle(iso(0, 0, height_m), iso(length_m, wall_m, height_m), iso(0, wall_m, height_m), blue_base)
    return buf


def write_png(path: Path, width: int, height: int, rgb: bytearray) -> None:
    raw = bytearray()
    stride = width * 3
    for y in range(height):
        raw.append(0)
        raw.extend(rgb[y * stride : (y + 1) * stride])

    def chunk(tag: bytes, data: bytes) -> bytes:
        return (
            struct.pack(">I", len(data))
            + tag
            + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        )

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw), 6)) + chunk(b"IEND", b"")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(png)


if __name__ == "__main__":
    out_path = Path(__file__).resolve().parent / "photos" / "reference_bracket.png"
    write_png(out_path, W, H, build_image())
    print(f"Wrote {out_path} ({out_path.stat().st_size} bytes)")
