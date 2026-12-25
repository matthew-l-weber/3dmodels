// Parametric OpenSCAD wrapper for 9-Frame Bee Frame Spacer (Thingiverse #5329020 by tmonnier)
// Re-orients spacer_9_front.stl flat onto its 10.0 mm side at Z = 0.0 mm (support-free),
// and generates spacer_9_back as a clean mirror([1, 0, 0]) because the source spacer_9_back.stl
// contains corrupted 1e38 vertex coordinates.
// Units: millimeters

$fn = 64;

// Variant selector: "all", "front", "back"
variant = "all";
part_gap = 10.0;

// spacer_9_front.stl bounds: [-207.515, -10.0, -12.4622] .. [0.0, 0.0, 85.0]
// rotate([90, 0, 0]): Y (-10..0) -> Z (0..10), Z (-12.4622..85) -> -Y (-85..12.4622)
module spacer_front() {
    translate([207.515, 85.0, 10.0])
        rotate([90, 0, 0])
            import("reference/spacer_9_front.stl", convexity = 10);
}

module spacer_back() {
    translate([207.515, 0, 0])
        mirror([1, 0, 0])
            spacer_front();
}

if (variant == "front") {
    spacer_front();
} else if (variant == "back") {
    spacer_back();
} else {
    spacer_front();
    translate([0, 97.4622 + part_gap, 0])
        spacer_back();
}
