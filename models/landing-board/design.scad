// landing-board — faithful migration of landingboard.scad (full) + landingboard_noBottom.scad.
// Units: millimeters. Variants differ in roof width, cutout, and bottom board; one file covers both.
// Originals modeled upright (plate in Y-Z); reoriented FLAT so holes print vertically.
// noBottom variant: openscad -D board_variant=1 (see README).

$fn = 64;
eps = 0.05;

board_variant = 0;   // 0 = full (bottom board, 25 roof), 1 = noBottom (no board, 30 roof)

// --- Variant-resolved parameters (from the two original .scad files) ---
lb_width = 2;
lb_height = 60;
lb_length = 150;
cutout_w = board_variant == 0 ? 18 : 21;
cutout_y = board_variant == 0 ? 18 : 20;
roof_w = board_variant == 0 ? 25 : 30;
has_bottom = board_variant == 0;
bar_w = board_variant == 0 ? 25 : 30;

module landing_upright() {
    difference() {
        cube([lb_width, lb_height, lb_length], center = true);
        translate([0, cutout_y, 0]) cube([4, cutout_w, 80], center = true);
        translate([0, -15, 70]) rotate([0, 90, 0]) cylinder(d = 4, h = 6, center = true);
        translate([0, -15, -70]) rotate([0, 90, 0]) cylinder(d = 4, h = 6, center = true);
        translate([0, 15, -70]) rotate([0, 90, 0]) cylinder(d = 4, h = 6, center = true);
        translate([0, 15, 70]) rotate([0, 90, 0]) cylinder(d = 4, h = 6, center = true);
    }

    translate([0, -20, 0]) rotate([-5, 0, 0]) cube([roof_w, 2, 60]);
    translate([0, -18, 1]) rotate([-175, 0, 0]) cube([roof_w, 2, 61]);
    if (has_bottom)
        translate([0, 27, -50]) rotate([0, 0, 2]) cube([30, 3, 100]);
    translate([0, -18, -3]) cube([bar_w, 4, 4]);
}

// Flat print orientation: plate face down, roof up, holes vertical.
translate([lb_length / 2, 31, lb_width / 2])
    rotate([0, -90, 0])
        landing_upright();
