// Parametric OpenSCAD wrapper for Gator Track Hook Set
// Re-orients the 3 reference GT hooks onto their 18.0 mm flat side at Z = 0.0 mm
// for support-free printing and maximum layer-line strength along the hook profile.
// Units: millimeters

$fn = 64;

// Variant selector: "all", "flat", "flat_half", "thick"
variant = "all";
part_gap = 12.0;

module gt_hook_flat() {
    // Bounds: [24.0, -51.5, -12.1] .. [42.0, 37.3386, 38.4373]
    // Rotate [0, 90, 0]: X -> -Z (so X_max=42 -> Z=-42), Z -> +X (Z_min=-12.1 -> X=-12.1)
    translate([12.1000004, 51.5, 42.0])
        rotate([0, 90, 0])
            import("reference/original-gt-single-hook-flat.stl", convexity = 10);
}

module gt_hook_flat_half() {
    // Bounds: [59.0, -0.9907, -11.7] .. [77.0, 37.3386, 38.4373]
    translate([11.6999998, 0.9907342, 77.0])
        rotate([0, 90, 0])
            import("reference/original-gt-single-hook-flat-half.stl", convexity = 10);
}

module gt_hook_thick() {
    // Bounds: [24.0, -51.5, -12.1] .. [42.0, 37.3386, 37.9906]
    translate([12.1000004, 51.5, 42.0])
        rotate([0, 90, 0])
            import("reference/original-gt-single-hook-thick.stl", convexity = 10);
}

if (variant == "flat") {
    gt_hook_flat();
} else if (variant == "flat_half") {
    gt_hook_flat_half();
} else if (variant == "thick") {
    gt_hook_thick();
} else {
    // Full 3-hook set arranged cleanly on Z = 0
    gt_hook_flat();
    translate([50.54 + part_gap, 0, 0])
        gt_hook_thick();
    translate([2 * (50.54 + part_gap), 0, 0])
        gt_hook_flat_half();
}
