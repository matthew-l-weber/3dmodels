// Parametric OpenSCAD wrapper for Vinyl Siding Clip & Hook Set
// Grounds and arranges siding_clip_v1, siding_clip_v2, and vinyl_siding_hook_hanger
// cleanly on Z = 0.0 mm as a printable set or individual variants.
// Units: millimeters

$fn = 64;

// Variant selector: "all", "clip_v1", "clip_v2", "hook_hanger"
variant = "all";
part_gap = 10.0;

module siding_clip_v1() {
    // Bounds: [-12.8889, 1.0, 0.0] .. [-1.1111, 29.0, 15.0]
    translate([12.888875, -1.0, 0.0])
        import("reference/original-siding-clip-v1.stl", convexity = 10);
}

module siding_clip_v2() {
    // Bounds: [1.1111, 1.0, 0.0] .. [12.8889, 29.0, 15.0]
    translate([-1.111125, -1.0, 0.0])
        import("reference/original-siding-clip-v2.stl", convexity = 10);
}

module vinyl_siding_hook_hanger() {
    // Bounds: [-46.001, -6.001, 0.0] .. [-21.999, 8.0, 8.001]
    translate([46.0009995, 6.0009999, 0.0])
        import("reference/original-vinyl-siding-hook-hanger.stl", convexity = 10);
}

if (variant == "clip_v1") {
    siding_clip_v1();
} else if (variant == "clip_v2") {
    siding_clip_v2();
} else if (variant == "hook_hanger") {
    vinyl_siding_hook_hanger();
} else {
    // Full 3-piece set arranged cleanly on Z = 0
    siding_clip_v1();
    translate([11.78 + part_gap, 0, 0])
        siding_clip_v2();
    translate([2 * (11.78 + part_gap), 0, 0])
        vinyl_siding_hook_hanger();
}
