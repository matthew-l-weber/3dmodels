// patch — faithful migration of patch.scad (perforated patch plate).
// Units: millimeters. Original modeled upright (plate in Y-Z); reoriented FLAT
// (100 x 40 x 1) so holes print vertically with no supports.

$fn = 64;
eps = 0.05;

patch_length = 100;
patch_width = 1;
patch_height = 40;
patch_hole_d = 5;
patch_pitch = 10;

module patch_upright() {
    difference() {
        cube([patch_width, patch_height, patch_length], center = true);

        for (i = [0 : (patch_length / patch_pitch)]) {
            translate([0, patch_height / 2, patch_length / 2 - i * patch_pitch])
                rotate([0, 90, 0]) cylinder(d = patch_hole_d, h = 6, center = true);
            translate([0, patch_height / 2 - 10, patch_length / 2 - i * patch_pitch])
                rotate([0, 90, 0]) cylinder(d = patch_hole_d, h = 6, center = true);
            translate([0, patch_height / 2 - 5, patch_length / 2 - 5 - i * patch_pitch])
                rotate([0, 90, 0]) cylinder(d = patch_hole_d, h = 6, center = true);
            translate([0, patch_height / 2 - 15, patch_length / 2 - 5 - i * patch_pitch])
                rotate([0, 90, 0]) cylinder(d = patch_hole_d, h = 6, center = true);
            translate([0, patch_height / 2 - 20, patch_length / 2 - i * patch_pitch])
                rotate([0, 90, 0]) cylinder(d = patch_hole_d, h = 6, center = true);
            translate([0, patch_height / 2 - 25, patch_length / 2 - 5 - i * patch_pitch])
                rotate([0, 90, 0]) cylinder(d = patch_hole_d, h = 6, center = true);
            translate([0, patch_height / 2 - 30, patch_length / 2 - i * patch_pitch])
                rotate([0, 90, 0]) cylinder(d = patch_hole_d, h = 6, center = true);
            translate([0, patch_height / 2 - 35, patch_length / 2 - 5 - i * patch_pitch])
                rotate([0, 90, 0]) cylinder(d = patch_hole_d, h = 6, center = true);
            translate([0, patch_height / 2 - 40, patch_length / 2 - i * patch_pitch])
                rotate([0, 90, 0]) cylinder(d = patch_hole_d, h = 6, center = true);
        }
    }
}

// Flat print orientation: plate face down, holes vertical.
translate([patch_length / 2, patch_height / 2, patch_width / 2])
    rotate([0, -90, 0])
        patch_upright();
