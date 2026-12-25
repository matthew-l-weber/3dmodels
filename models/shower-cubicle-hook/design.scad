// Parametric OpenSCAD wrapper for Glass Shower Cubicle Two-Sided Hook (Thingiverse #4868025)
// Re-orients the 6/8/10/12/14/16 mm hooks onto their 20.0 mm flat side at Z = 0.0 mm.
// Units: millimeters

$fn = 64;

// Variant selector: "all", "6mm", "8mm", "10mm", "12mm", "14mm", "16mm"
variant = "all";

// Each original STL has X in [-w/2, w/2], Y in [0, 20], Z in [-56, 0].
// rotate([90, 0, 0]) maps Y -> +Z (0..20) and Z -> -Y (0..56).
module hook_size(w, fname) {
    translate([w / 2, 0, 0])
        rotate([90, 0, 0])
            import(fname, convexity = 10);
}

if (variant == "6mm") {
    hook_size(52.0, "reference/Glass_shower_cubicle_two-sided_hook_6mm.stl");
} else if (variant == "8mm") {
    hook_size(54.0, "reference/Glass_shower_cubicle_two-sided_hook_8mm.stl");
} else if (variant == "10mm") {
    hook_size(56.0, "reference/Glass_shower_cubicle_two-sided_hook_10mm.stl");
} else if (variant == "12mm") {
    hook_size(58.0, "reference/Glass_shower_cubicle_two-sided_hook_12mm.stl");
} else if (variant == "14mm") {
    hook_size(60.0, "reference/Glass_shower_cubicle_two-sided_hook_14mm.stl");
} else if (variant == "16mm") {
    hook_size(62.0, "reference/Glass_shower_cubicle_two-sided_hook_16mm.stl");
} else {
    // Full 6-size set in a 3x2 grid (~190 x 122 x 20 mm)
    hook_size(52.0, "reference/Glass_shower_cubicle_two-sided_hook_6mm.stl");
    translate([62.0, 0, 0])
        hook_size(54.0, "reference/Glass_shower_cubicle_two-sided_hook_8mm.stl");
    translate([126.0, 0, 0])
        hook_size(56.0, "reference/Glass_shower_cubicle_two-sided_hook_10mm.stl");

    translate([0, 66.0, 0])
        hook_size(58.0, "reference/Glass_shower_cubicle_two-sided_hook_12mm.stl");
    translate([68.0, 66.0, 0])
        hook_size(60.0, "reference/Glass_shower_cubicle_two-sided_hook_14mm.stl");
    translate([138.0, 66.0, 0])
        hook_size(62.0, "reference/Glass_shower_cubicle_two-sided_hook_16mm.stl");
}
