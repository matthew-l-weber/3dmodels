// Display-only assembled preview. Not a printable export.
// `use` imports the modules from design.scad without executing its side-by-side layout.
use <design.scad>

H_USED = 50.8;

translate([0, 0, H_USED]) rotate([180, 0, 0]) body();
translate([0, 0, H_USED]) lid();
