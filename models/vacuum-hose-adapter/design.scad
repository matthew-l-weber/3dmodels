// Parametric OpenSCAD wrapper for Vacuum Hose Adapters
// Grounds and arranges both vacuum_hose_adapter_r-2 revisions on Z = 0.0 mm.
// Units: millimeters

$fn = 64;

// Variant selector: "all", "20251130", "20251201"
variant = "all";

module adapter_20251130() {
    import("reference/original-hose-adapter-20251130.stl", convexity = 10);
}

module adapter_20251201() {
    import("reference/original-hose-adapter-20251201.stl", convexity = 10);
}

if (variant == "20251130") {
    adapter_20251130();
} else if (variant == "20251201") {
    adapter_20251201();
} else {
    translate([-25.0, 0, 0]) adapter_20251130();
    translate([25.0, 0, 0]) adapter_20251201();
}
