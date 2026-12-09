// queen-cage-1-0 — parametric rebuild of "queen cage 1.0.STL" (barred intro cage)
// Units: millimeters. Modeled standing; print lying on back face (see specs.md).

$fn = 64;
eps = 0.05;

// --- Body envelope: 1 x 0.5 x 2 in ---
W = 25.4;
D = 12.7;
H = 50.8;
wall = 2.0;

// --- Front/back bar pattern ---
frame_w = 3.5;                 // side frames
bar_w = 1.6;                   // 3 inner bars
slot_w = 3.4;                  // 4 slots per row (confine workers)
bar_x = [7.7, 12.7, 17.7];     // bar centers
slot_rows = [[4.0, 16.77], [19.27, 32.03], [34.53, 47.3]];  // [z0, z1]

// --- Front access door (middle row is open on +Y face) ---
door_x0 = 3.5;
door_x1 = 21.9;
door_z0 = 19.27;
door_z1 = 32.03;

// --- Side pattern: slots top/bottom sections, solid middle ---
side_frame = 2.3;
side_bar = 1.7;
side_slot = 3.2;
side_slots_y = [[2.3, 5.5], [7.2, 10.4]];
side_rows = [[4.0, 16.77], [34.53, 47.3]];

// --- Top vents (approx placement) ---
vent_x0 = 8.7;
vent_x1 = 16.7;
vent_y = [[2.5, 4.9], [7.8, 10.2]];

// --- Twin front prongs (approx shape; purpose unconfirmed) ---
prong_r = 1.5;
prong_y0 = 11.5;
prong_y1 = 17.7;
prong_x = [1.75, 23.65];
prong_z = 25.0;

module cage() {
    difference() {
        // Outer shell.
        cube([W, D, H]);
        // Interior cavity (floor + top slabs remain).
        translate([wall, wall, wall])
            cube([W - 2 * wall, D - 2 * wall, H - 2 * wall]);
        // Back face (-Y): barred slots, all 3 rows.
        for (r = slot_rows)
            for (i = [0 : 3])
                translate([frame_w + i * (slot_w + bar_w), -eps, r[0]])
                    cube([slot_w, wall + 2 * eps, r[1] - r[0]]);
        // Front face (+Y): barred bottom + top rows; middle row is the door.
        for (r = [slot_rows[0], slot_rows[2]])
            for (i = [0 : 3])
                translate([frame_w + i * (slot_w + bar_w), D - wall - eps, r[0]])
                    cube([slot_w, wall + 2 * eps, r[1] - r[0]]);
        translate([door_x0, D - wall - eps, door_z0])
            cube([door_x1 - door_x0, wall + 2 * eps, door_z1 - door_z0]);
        // Side faces (+-X): slots in top/bottom sections only.
        for (r = side_rows)
            for (s = side_slots_y) {
                translate([-eps, s[0], r[0]])
                    cube([wall + 2 * eps, s[1] - s[0], r[1] - r[0]]);
                translate([W - wall - eps, s[0], r[0]])
                    cube([wall + 2 * eps, s[1] - s[0], r[1] - r[0]]);
            }
        // Top vents.
        for (v = vent_y)
            translate([vent_x0, v[0], H - wall - eps])
                cube([vent_x1 - vent_x0, v[1] - v[0], wall + 2 * eps]);
    }
    // Twin prongs.
    for (x = prong_x)
        translate([x, (prong_y0 + prong_y1) / 2, prong_z])
            rotate([90, 0, 0])
                cylinder(r = prong_r, h = prong_y1 - prong_y0, center = true);
}

cage();
