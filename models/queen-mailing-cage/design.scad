// queen-mailing-cage — printable 3-hole Benton mailing cage (Dadant M00656 style)
// Units: millimeters. Body + lattice screen lid + candy-port plug, side by side.

$fn = 96;
eps = 0.05;

// --- Body envelope (Benton refs: ~89 x 25 x 19-25) ---
body_l = 89.0;
body_w = 25.0;
body_h = 20.0;

// --- Wells: 3 chambers (queen / attendants / candy) ---
well_d = 18.0;
well_depth = 16.0;   // floor thickness = body_h - well_depth = 4
well_pitch = 26.0;   // center-to-center along X

// --- Inter-chamber passages (support-free teardrop slots) ---
passage_r = 3.0;
passage_len = 12.0;
passage_z = 10.0;

// --- Candy port (cork-sized teardrop bore in +X end face) ---
port_r = 7.0;
port_len = 18.0;
port_z = 9.0;

// --- Screen lid (printed lattice replaces wire cloth) ---
pocket_l = 86.0;
pocket_w = 22.0;
pocket_d = 1.5;
lid_clear = 0.3;     // slip fit per side
lid_t = 2.0;
bar_w = 1.5;         // lattice bar width
gap_w = 2.5;         // lattice gap: confines workers (pass at ~4.2+)
lid_rail = 2.0;      // solid end rails on lid

// --- Candy plug (replaces cork) ---
plug_clear = 0.15;   // press fit per side
plug_len = 10.0;
plug_flange_d = 18.0;
plug_flange_t = 2.0;

// --- Bed layout ---
gap_xy = 6.0;

lid_l = pocket_l - 2 * lid_clear;
lid_w = pocket_w - 2 * lid_clear;
n_slots = floor((lid_w - bar_w) / (bar_w + gap_w));
margin_y = (lid_w - (n_slots * (bar_w + gap_w) + bar_w)) / 2;

module teardrop_x(r, len) {
    // Horizontal-axis bore along X with 45-degree apex: no supports needed.
    apex_h = r * sqrt(2);
    hull() {
        rotate([0, 90, 0]) cylinder(r = r, h = len, center = true);
        translate([0, 0, apex_h])
            rotate([0, 90, 0]) cylinder(r = 0.5, h = len, center = true);
    }
}

module cage_body() {
    cx = body_l / 2;
    end_well_x = cx + well_pitch;
    difference() {
        cube([body_l, body_w, body_h]);
        // Three wells bored from the top.
        for (dx = [-well_pitch, 0, well_pitch])
            translate([cx + dx, body_w / 2, body_h - well_depth])
                cylinder(d = well_d, h = well_depth + eps);
        // Passages linking adjacent wells.
        for (dx = [-well_pitch / 2, well_pitch / 2])
            translate([cx + dx, body_w / 2, passage_z])
                teardrop_x(r = passage_r, len = passage_len);
        // Candy port: end face into end well.
        translate([body_l - port_len / 2 + eps, body_w / 2, port_z])
            teardrop_x(r = port_r, len = port_len);
        // Lid pocket in the top face.
        translate([(body_l - pocket_l) / 2, (body_w - pocket_w) / 2, body_h - pocket_d])
            cube([pocket_l, pocket_w, pocket_d + eps]);
    }
}

module screen_lid() {
    difference() {
        cube([lid_l, lid_w, lid_t]);
        for (i = [0 : n_slots - 1])
            translate([lid_rail, margin_y + bar_w + i * (bar_w + gap_w), -eps])
                cube([lid_l - 2 * lid_rail, gap_w, lid_t + 2 * eps]);
    }
}

module candy_plug() {
    cylinder(d = plug_flange_d, h = plug_flange_t);
    translate([0, 0, plug_flange_t])
        cylinder(d = 2 * port_r - 2 * plug_clear, h = plug_len);
}

// --- Print layout: all parts flat on the bed ---
cage_body();
translate([body_l + gap_xy, (body_w - lid_w) / 2, 0]) screen_lid();
translate([body_l + gap_xy + lid_l + gap_xy + plug_flange_d / 2, body_w / 2, 0])
    candy_plug();
