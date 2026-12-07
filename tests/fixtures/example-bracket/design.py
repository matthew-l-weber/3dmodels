"""Parametric L-bracket reference fixture in Build123d matching specs.md."""

from __future__ import annotations

from pathlib import Path
from build123d import Align, Box, BuildPart, Cylinder, Locations, Mode, export_step, export_stl

LENGTH_MM = 60.0
BASE_WIDTH_MM = 25.0
HEIGHT_MM = 20.0
WALL_MM = 3.0
HOLE_DIA_MM = 4.5
HOLE_OFFSET_X_MM = 18.0
HOLE_Y_MM = 14.0


def build_part():
    with BuildPart() as part:
        Box(
            LENGTH_MM,
            BASE_WIDTH_MM,
            WALL_MM,
            align=(Align.CENTER, Align.MIN, Align.MIN),
        )
        Box(
            LENGTH_MM,
            WALL_MM,
            HEIGHT_MM,
            align=(Align.CENTER, Align.MIN, Align.MIN),
        )
        with Locations((-HOLE_OFFSET_X_MM, HOLE_Y_MM, 0), (HOLE_OFFSET_X_MM, HOLE_Y_MM, 0)):
            Cylinder(
                radius=HOLE_DIA_MM / 2.0,
                height=WALL_MM,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )
    return part.part


if __name__ == "__main__":
    out_dir = Path(__file__).resolve().parent / "build"
    out_dir.mkdir(parents=True, exist_ok=True)
    solid = build_part()
    export_stl(solid, str(out_dir / "example-bracket.stl"))
    export_step(solid, str(out_dir / "example-bracket.step"))
