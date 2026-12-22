// hex-queen-cell-cage — parametric replica of a 4 x 2 x 2 in hexagonal queen-cell cage
// Units: millimeters. Envelope and feature proportions are inferred from product photos.
// Print orientation: body top plate and lid flat on the bed; teeth point up. Flip body after printing.

$fn = 64;
eps = 0.05;

// --- Overall envelope (approx. 4 x 2 x 2 in from product page) ---
L = 101.6;              // long axis (X), 4 in
W = 50.8;               // across flats (Y), 2 in
H = 50.8;               // overall cage height (Z), 2 in
corner = 12.7;          // 45-degree corner cut at pointed ends

// --- Plate, slots, and teeth ---
plate_t = 2.0;
rim_h = 16.0;
rim_wall = 2.0;
slot_count = 9;
slot_w = 3.2;
slot_gap = 2.4;
slot_len = 72.0;        // stays inside the flat long sides so the perimeter is not cut off
tooth_len = H - plate_t - rim_h;
tooth_base_w = 4.0;
tooth_base_t = 2.6;
tooth_tip_scale = 0.22;
long_teeth = 11;        // teeth per long side
end_teeth = 4;          // teeth per angled end

// --- Closure / hinge tab ---
tab_len = 9.0;
tab_w = 16.0;
pin_d = 2.2;            // clearance for 2 mm stainless pin / wire
pin_pitch = 5.0;

module hex_outline() {
    polygon(points = [
        [-L / 2, 0],
        [-L / 2 + corner, -W / 2],
        [ L / 2 - corner, -W / 2],
        [ L / 2, 0],
        [ L / 2 - corner,  W / 2],
        [-L / 2 + corner,  W / 2],
    ]);
}

module tab_outline() {
    hull() {
        translate([-L / 2 + corner - 2, -tab_w / 2])
            square([2, tab_w]);
        translate([-L / 2 - tab_len, -tab_w / 2])
            square([2, tab_w]);
    }
}

module slot_cutouts() {
    for (i = [0 : slot_count - 1]) {
        y = -((slot_count - 1) / 2) * (slot_w + slot_gap)
            + i * (slot_w + slot_gap);
        translate([-slot_len / 2, y - slot_w / 2, -eps])
            cube([slot_len, slot_w, plate_t + 2 * eps]);
    }
}

module pin_holes() {
    for (y = [-pin_pitch, 0, pin_pitch])
        translate([-L / 2 - tab_len / 2, y, -eps])
            cylinder(d = pin_d, h = plate_t + 2 * eps);
}

module hex_ring(height) {
    linear_extrude(height = height)
        difference() {
            hex_outline();
            offset(delta = -rim_wall) hex_outline();
        }
}

module tooth(x, y, ang) {
    translate([x, y, plate_t + rim_h - eps])
        rotate([0, 0, ang])
            linear_extrude(height = tooth_len + eps, scale = tooth_tip_scale)
                translate([-tooth_base_w / 2, -tooth_base_t / 2])
                    square([tooth_base_w, tooth_base_t]);
}

module edge_teeth(x0, y0, x1, y1, n) {
    dx = x1 - x0;
    dy = y1 - y0;
    ang = atan2(dy, dx);
    for (i = [0 : n - 1]) {
        t = (i + 0.5) / n;
        tooth(x0 + dx * t, y0 + dy * t, ang);
    }
}

module body() {
    difference() {
        union() {
            linear_extrude(height = plate_t) hex_outline();
            linear_extrude(height = plate_t) tab_outline();
            translate([0, 0, plate_t]) hex_ring(rim_h);

            // Long sides.
            edge_teeth(-L / 2 + corner, -W / 2, L / 2 - corner, -W / 2, long_teeth);
            edge_teeth( L / 2 - corner,  W / 2, -L / 2 + corner,  W / 2, long_teeth);

            // Pointed ends.
            edge_teeth(-L / 2 + corner, -W / 2, -L / 2, 0, end_teeth);
            edge_teeth(-L / 2, 0, -L / 2 + corner, W / 2, end_teeth);
            edge_teeth( L / 2 - corner, -W / 2,  L / 2, 0, end_teeth);
            edge_teeth( L / 2, 0,  L / 2 - corner, W / 2, end_teeth);
        }
        slot_cutouts();
        pin_holes();
    }
}

module lid() {
    difference() {
        union() {
            linear_extrude(height = plate_t) hex_outline();
            linear_extrude(height = plate_t) tab_outline();
        }
        slot_cutouts();
        pin_holes();
    }
}

// Two intentional printable components, laid out with a 20 mm gap.
body();
translate([0, -(W + 20), 0]) lid();
