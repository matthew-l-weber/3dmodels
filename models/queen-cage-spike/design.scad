// queen-cage-spike — parametric "Bee Rescue" transport cage on a ground spike.
// Units: millimeters. Barred cage (2 slots + middle text bar per face), embossed
// vertical text, side door, top vent, flat triangular ground blade below.
// Prints standing as modeled; text backs onto the middle bar (no supports).

$fn = 64;
eps = 0.05;

// --- Body envelope (measured 25.4 x 12.7 footprint, floor at z=14) ---
W = 25.4;
D = 12.7;
floor_z0 = 14.0;
floor_z1 = 18.0;
H = 65.8;
wall = 2.0;

// --- Face pattern: frames + 2 wide slots + middle text bar ---
frame_w = 3.7;
slot_w = 7.0;
bar_w = 4.0;                    // 3.7+7+4+7+3.7 = 25.4
bar_x0 = 10.7;
slot_rows = [[18.0, 30.5], [33.0, 45.5], [48.0, 60.5]];

// --- Side pattern (top/bottom sections + solid middle + door on -X) ---
side_slots_y = [[2.3, 5.5], [7.2, 10.4]];
side_rows = [[18.0, 33.0], [45.5, 60.5]];
door_y0 = 2.35;
door_y1 = 10.35;
door_z0 = 35.5;
door_z1 = 43.5;

// --- Top vent (single, approx placement) ---
vent_x0 = 8.7;
vent_x1 = 16.7;
vent_y0 = 4.85;
vent_y1 = 7.85;

// --- Embossed text (approx font/size) ---
label_text = "Bee Rescue";
label_size = 4.0;  // glyphs flush with the 4 mm bar; 32 mm run fits floor..top
label_emboss = 0.8;

// --- Ground spike blade (triangle in X-Z, thin in Y at front) ---
spike_x0 = 6.35;
spike_x1 = 19.05;
spike_y0 = 10.1;
spike_y1 = 12.7;
spike_tip_z = 0.0;
spike_top_z = 15.0;   // embedded 1 mm into the floor slab

module cage_body() {
    difference() {
        // Outer shell from floor to top.
        translate([0, 0, floor_z0])
            cube([W, D, H - floor_z0]);
        // Interior cavity (floor + top slabs remain).
        translate([wall, wall, floor_z0 + wall])
            cube([W - 2 * wall, D - 2 * wall, H - floor_z0 - 2 * wall]);
        // Front/back faces: 2 slots per row, middle bar left solid.
        for (r = slot_rows)
            for (x0 = [frame_w, W - frame_w - slot_w]) {
                translate([x0, -eps, r[0]])
                    cube([slot_w, wall + 2 * eps, r[1] - r[0]]);
                translate([x0, D - wall - eps, r[0]])
                    cube([slot_w, wall + 2 * eps, r[1] - r[0]]);
            }
        // Side faces: slots in top/bottom sections.
        for (r = side_rows)
            for (s = side_slots_y) {
                translate([-eps, s[0], r[0]])
                    cube([wall + 2 * eps, s[1] - s[0], r[1] - r[0]]);
                translate([W - wall - eps, s[0], r[0]])
                    cube([wall + 2 * eps, s[1] - s[0], r[1] - r[0]]);
            }
        // Side door (-X wall, middle band).
        translate([-eps, door_y0, door_z0])
            cube([wall + 2 * eps, door_y1 - door_y0, door_z1 - door_z0]);
        // Top vent.
        translate([vent_x0, vent_y0, H - wall - eps])
            cube([vent_x1 - vent_x0, vent_y1 - vent_y0, wall + 2 * eps]);
    }
    // Embossed vertical label on the front middle bar (reads bottom-up).
    translate([W / 2, D - eps, (floor_z1 + 60.5) / 2])
        rotate([-90, 0, 0]) rotate([0, 0, -90])
            linear_extrude(height = label_emboss)
                text(label_text, size = label_size, font = "Liberation Sans:style=Bold", halign = "center", valign = "center");
    // Ground spike blade below the floor (triangle profile rotated vertical).
    translate([0, spike_y1, 0]) rotate([90, 0, 0])
        linear_extrude(height = spike_y1 - spike_y0)
            polygon([[W / 2, spike_tip_z], [spike_x1, spike_top_z], [spike_x0, spike_top_z]]);
}

cage_body();
