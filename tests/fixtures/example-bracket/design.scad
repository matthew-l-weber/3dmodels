// Parametric L-bracket reference fixture for workflow round-trip testing
// Units: millimeters

$fn = 48;
eps = 0.05;

length_mm = 60.0;
base_width_mm = 25.0;
height_mm = 20.0;
wall_mm = 3.0;
hole_dia_mm = 4.5;
hole_offset_x_mm = 18.0;
hole_y_mm = 14.0;
gusset_size_mm = 8.0;

module gusset(thickness) {
    linear_extrude(height = thickness)
        polygon(points = [
            [0, 0],
            [gusset_size_mm, 0],
            [0, gusset_size_mm]
        ]);
}

module example_bracket() {
    difference() {
        union() {
            // Horizontal base plate resting at Z = 0
            translate([-length_mm / 2, 0, 0])
                cube([length_mm, base_width_mm, wall_mm]);

            // Vertical rear flange at Y = 0..wall_mm
            translate([-length_mm / 2, 0, 0])
                cube([length_mm, wall_mm, height_mm]);

            // Left and right 45-degree stiffening gussets
            translate([-length_mm / 2, wall_mm, wall_mm])
                rotate([90, 0, 90])
                    gusset(wall_mm);

            translate([length_mm / 2 - wall_mm, wall_mm, wall_mm])
                rotate([90, 0, 90])
                    gusset(wall_mm);
        }

        // Two M4 mounting holes through the horizontal base
        for (sx = [-1, 1]) {
            translate([sx * hole_offset_x_mm, hole_y_mm, -eps])
                cylinder(d = hole_dia_mm, h = wall_mm + 2 * eps);
        }
    }
}

example_bracket();
