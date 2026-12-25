// mini-nuc-excluder — merged parametric rebuild of the two mating-nuc excluder plates.
// Units: millimeters. Both originals are 63 x 21 x 2 plates with diagonal slots at
// ~39.5 degrees, ~4.4 mm wide, 10 mm pitch. They are one part with two patterns:
//   pattern_variant 0 = mini pattern (default, correct): 5 slots, 19.3 mm long, cropped
//                       from Bee_Queen_Excluder_20x20cm.stl (miniNucExcluder.scad).
//   pattern_variant 1 = legacy excluder pattern (as-found): 7 slots (5 full, 2 partial
//                       corner slots), middle slots 21.3 mm long (excluder.scad).
// Slot tables below are measured from the original STLs (trimesh Z-midsection loops);
// centers are in plate coordinates (X 0..63, Y 0..21, slot center Y measured from edge).
// Legacy build: openscad -D pattern_variant=1 -o build/design_legacy.stl design.scad

$fn = 96;
eps = 0.05;

/* [Pattern] */
pattern_variant = 0; // [0:1:1] 0=mini (5 slots, correct), 1=legacy excluder (7 slots, as-found)

/* [Plate] */
plate_length = 63;
plate_width = 21;
plate_thickness = 2;

/* [Slots] */
slot_width = 4.4;    // [3:0.1:6] measured 4.43 (mini) / 4.35 (legacy)
slot_angle = 39.5;   // [20:0.5:70] degrees from +X axis

// [center_x, center_y, slot_length] per slot, measured from mid-Z section loops
slots_mini = [
    [12.19, 11.20, 19.3],
    [22.20, 11.19, 19.3],
    [32.15, 11.16, 19.3],
    [42.16, 11.16, 19.3],
    [52.19, 11.20, 19.3],
];
slots_legacy = [
    [5.21, 15.35, 6.3],
    [10.20, 11.20, 19.3],
    [19.54, 10.58, 21.3],
    [29.55, 10.57, 21.3],
    [39.54, 10.58, 21.3],
    [49.50, 10.54, 21.3],
    [54.30, 6.75, 11.3],
];

module slot_cut(cx, cy, len) {
    // len is the measured outer (end-to-end) slot length; cylinder centers are
    // inset by slot_width/2 from each end (stadium/hull of two cylinders).
    dx = (len - slot_width) / 2 * cos(slot_angle);
    dy = (len - slot_width) / 2 * sin(slot_angle);
    hull() {
        translate([cx - dx, cy - dy, -eps])
            cylinder(d = slot_width, h = plate_thickness + 2 * eps);
        translate([cx + dx, cy + dy, -eps])
            cylinder(d = slot_width, h = plate_thickness + 2 * eps);
    }
}

module mini_nuc_excluder() {
    slots = pattern_variant == 1 ? slots_legacy : slots_mini;
    difference() {
        cube([plate_length, plate_width, plate_thickness]);
        for (s = slots) slot_cut(s[0], s[1], s[2]);
    }
}

mini_nuc_excluder();
