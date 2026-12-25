// Parametric OpenSCAD wrapper for Vacuum Crevice Tip
// Splits the 250 mm (20251130) or 207 mm (20240316) tip at Z = 130.0 mm so both halves
// fit comfortably within the Ender 3 v2 200 mm usable Z limit without supports.
// Units: millimeters

$fn = 64;

// Variant selector: "20251130_split", "20240316_split"
variant = "20251130_split";
split_z = 130.0;

module split_crevice_tip(fname) {
    // Lower half (Z = 0 .. split_z)
    translate([-26.0, 0, 0])
        intersection() {
            import(fname, convexity = 10);
            translate([-50, -50, 0]) cube([100, 100, split_z]);
        }

    // Upper half (Z = split_z .. top, dropped to Z = 0)
    translate([26.0, 0, 0])
        translate([0, 0, -split_z])
            intersection() {
                import(fname, convexity = 10);
                translate([-50, -50, split_z]) cube([100, 100, 150]);
            }
}

if (variant == "20240316_split") {
    split_crevice_tip("reference/original-crevice-tip-20240316.stl");
} else {
    split_crevice_tip("reference/original-crevice-tip-20251130.stl");
}
