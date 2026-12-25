// Unified Cable Management Suite — Printable Plate & Variant Wrapper
// Consolidates: Under Desk Cable Management (#6393037), Cable Tie Holders (#4869616),
// Spinny Cable Clip, Clip Big, and Clip Small on Z = 0.0 mm within 220 x 220 mm.
// Note: Parametric .scad sources for Cable Tie Holder and Customizable Cable Clip (#6433628)
// are preserved under reference/ for custom size generation.
// Units: millimeters

$fn = 64;

// Variant selector: "all", "under_desk_1", "under_desk_2", "under_desk_3",
//                   "power_strip", "switch_holder", "tie_flathead", "tie_roundhead",
//                   "spinny", "clip_big", "clip_small"
variant = "all";

// --- Normalized Parts (each translated so min_x=0, min_y=0, min_z=0) ---
module under_desk_1() {
    translate([91.0, 48.01, 0])
        import("reference/under-desk/1_cable_holder_v5.stl", convexity = 10);
}

module under_desk_2() {
    translate([64.0, 64.5, 0])
        import("reference/under-desk/2_cable_holder_v5.stl", convexity = 10);
}

module under_desk_3() {
    translate([39.0, 81.0, 0])
        import("reference/under-desk/3_cable_holder_v5.stl", convexity = 10);
}

module power_strip() {
    translate([77.0, -3.0, 0])
        import("reference/under-desk/Power_strip_holder_v5.stl", convexity = 10);
}

module switch_holder() {
    translate([-42.935, 49.0, 0])
        import("reference/under-desk/Switch_Holder.stl", convexity = 10);
}

module tie_flathead() {
    translate([6.3495, 4.2495, 0])
        import("reference/cable-tie-holder/cable_tie_holder_m3_flathead_3x2mm.stl", convexity = 10);
}

module tie_roundhead() {
    translate([6.4995, 4.3995, 0])
        import("reference/cable-tie-holder/cable_tie_holder_m3_roundhead_3x2mm.stl", convexity = 10);
}

module spinny() {
    translate([6.0, 5.9993, 0])
        import("reference/original-cable-clip-spinny.stl", convexity = 10);
}

module clip_big() {
    translate([29.4904, 37.0, 0])
        import("reference/original-clip-big.stl", convexity = 10);
}

module clip_small() {
    translate([24.5, 2.0, 0])
        import("reference/original-clip-small.stl", convexity = 10);
}

// --- Dispatch ---
if (variant == "under_desk_1") {
    under_desk_1();
} else if (variant == "under_desk_2") {
    under_desk_2();
} else if (variant == "under_desk_3") {
    under_desk_3();
} else if (variant == "power_strip") {
    power_strip();
} else if (variant == "switch_holder") {
    switch_holder();
} else if (variant == "tie_flathead") {
    tie_flathead();
} else if (variant == "tie_roundhead") {
    tie_roundhead();
} else if (variant == "spinny") {
    spinny();
} else if (variant == "clip_big") {
    clip_big();
} else if (variant == "clip_small") {
    clip_small();
} else {
    // Full 10-piece suite arranged cleanly inside ~170 x 165 mm on Z = 0
    // Row 1 (Y = 0): Under-desk cable holders + power strip + switch holder
    under_desk_1();                                         // X: 0..20, Y: 0..35
    translate([30, 0, 0]) under_desk_2();                   // X: 30..50, Y: 0..51.5
    translate([60, 0, 0]) under_desk_3();                   // X: 60..80, Y: 0..68
    translate([90, 0, 0]) power_strip();                    // X: 90..115, Y: 0..83.5
    translate([125, 0, 0]) switch_holder();                 // X: 125..161.6, Y: 0..105

    // Row 2 (Y = 115): Clips & tie holders
    translate([0, 115, 0]) clip_big();                      // X: 0..59, Y: 115..134
    translate([69, 115, 0]) clip_small();                   // X: 69..118, Y: 115..134
    translate([0, 144, 0]) spinny();                        // X: 0..12, Y: 144..156
    translate([22, 144, 0]) tie_flathead();                 // X: 22..34.7, Y: 144..152.5
    translate([45, 144, 0]) tie_roundhead();                // X: 45..58, Y: 144..152.8
}
