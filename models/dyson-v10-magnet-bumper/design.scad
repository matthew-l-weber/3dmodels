// Parametric OpenSCAD model for a Dyson Cyclone V10 (Torque Drive / Motorbar)
// clip-on magnetic bobby-pin trap.
//
// Print orientation: side-on (XY = C-clip cross-section, Z = clip length).
// The flat Z = 0 side face rests on the bed; continuous perimeter loops wrap the
// clip arms, and every face is either parallel or perpendicular to Z (0% overhang).
//
// Two copies of the 110 mm module straddle the front suction slider on the V10
// cleaner head. Print the 15 mm test slice first to dial in the C-clip jaw fit.
//
// IMPORTANT: lip_t / lip_h / lip_floor_y are ASSUMED starting values, not caliper
// measurements. Measure the V10 front bumper lip before printing the full modules.
// Units: millimeters

$fn = 64;
eps = 0.05;

/* [Assumed V10 head - VERIFY WITH CALIPERS] */
lip_t = 3.0;        // [2.0:0.2:5.0] Front-to-back thickness of bumper lip
lip_h = 9.0;        // [5.0:0.5:16.0] Vertical exposed height of bumper lip
lip_floor_y = 2.5;  // [0.5:0.5:8.0] Height of lip bottom edge above floor

/* [Clip fit] */
module_length = 110.0;   // [15:5:150] Extrusion length along Z (one module)
jaw_interference = 0.40; // [0.0:0.1:1.0] Vertical snap preload (0 = pure slip fit)
jaw_depth = 7.0;         // [4.0:0.5:12.0] Jaw reach behind the lip front face
jaw_t = 2.0;             // [1.6:0.2:3.0] Top/bottom jaw thickness
front_wall_t = 2.0;      // [1.6:0.2:3.0] Front spine thickness
lead_chamfer = 1.2;      // [0.5:0.2:2.5] 45-deg entry chamfer on jaw mouths
clip_floor_clear = 0.50; // [0.2:0.1:1.5] Extra clearance above lip bottom edge

/* [Magnet tray] */
tray_depth = 11.0;   // [6.0:1.0:20.0] Forward projection of potting tray
tray_floor_t = 1.2;  // [0.8:0.2:2.4] Thin floor (3 layers at 0.2 mm) for magnetic reach
tray_wall_t = 1.6;   // [1.2:0.2:3.0] Front retaining wall thickness
tray_wall_h = 8.0;   // [4.0:0.5:14.0] Front retaining wall height above tray bottom

/* [Floor wiper] */
include_wiper = true; // Flexible-by-design 45-deg sweep lip ahead of magnet tray
wiper_tip_y = 0.5;    // [0.3:0.1:2.0] Wiper tip height above floor
wiper_t = 1.8;        // [1.4:0.2:3.0] Vertical thickness (~1.27 mm perpendicular)
wiper_tip_land = 1.2; // [1.2:0.2:2.0] Vertical height of blunt printable tip land (3+ perimeters)

// --- Derived geometry ---
// The jaw cavity must swallow the full lip thickness before the spine seats.
assert(jaw_depth > lip_t, "jaw_depth must exceed V10 lip thickness lip_t");
// The 45-deg mouth chamfers must leave a flat land on each jaw tip.
chamf = min(lead_chamfer, jaw_t - 0.5);
if (lead_chamfer > chamf)
    echo("WARNING: lead_chamfer clamped to", chamf, "mm to fit jaw_t");
clip_bottom_y = lip_floor_y + clip_floor_clear;
jaw_gap = lip_h - jaw_interference;
top_jaw_bottom_y = clip_bottom_y + jaw_t + jaw_gap;
top_y = top_jaw_bottom_y + jaw_t;
x_spine_front = -front_wall_t;
x_tray_front = x_spine_front - tray_depth;
tray_top_y = clip_bottom_y + tray_wall_h;
// Wiper top face is exactly 45 deg and ends at a finite vertical tip land
wiper_tip_top_y = wiper_tip_y + wiper_tip_land;
wiper_run = (clip_bottom_y + wiper_t) - wiper_tip_top_y;
assert(wiper_run > 0, "wiper tip land erases the 45-deg ramp");
x_wiper_tip = x_tray_front - wiper_run;

// Single closed 2D cross-section (no boolean seams): C-clip + front magnet tray + wiper
module profile_2d() {
    polygon(points = [
        // Wiper tip bottom -> tray floor underside -> bottom jaw underside
        [x_wiper_tip, wiper_tip_y],
        [x_tray_front, clip_bottom_y],
        [jaw_depth, clip_bottom_y],
        // Bottom jaw tip + lead-in chamfer into jaw cavity
        [jaw_depth, clip_bottom_y + jaw_t - chamf],
        [jaw_depth - chamf, clip_bottom_y + jaw_t],
        [0, clip_bottom_y + jaw_t],
        // Spine inner face (lip front plane X = 0) -> top jaw underside
        [0, top_jaw_bottom_y],
        [jaw_depth - chamf, top_jaw_bottom_y],
        // Top jaw lead-in chamfer + tip + top face back to spine front
        [jaw_depth, top_jaw_bottom_y + chamf],
        [jaw_depth, top_y],
        [x_spine_front, top_y],
        // Spine front face down to magnet tray floor top
        [x_spine_front, clip_bottom_y + tray_floor_t],
        // Tray floor top -> inner front wall -> tray wall top
        [x_tray_front + tray_wall_t, clip_bottom_y + tray_floor_t],
        [x_tray_front + tray_wall_t, tray_top_y],
        [x_tray_front, tray_top_y],
        // Tray outer front wall -> 45-deg wiper top -> tip upper (closes to tip lower)
        [x_tray_front, clip_bottom_y + wiper_t],
        [x_wiper_tip, wiper_tip_top_y]
    ]);
}

// Non-wiper profile built by truncating the wiper vertices at x_tray_front
module profile_no_wiper_2d() {
    polygon(points = [
        [x_tray_front, clip_bottom_y],
        [jaw_depth, clip_bottom_y],
        [jaw_depth, clip_bottom_y + jaw_t - chamf],
        [jaw_depth - chamf, clip_bottom_y + jaw_t],
        [0, clip_bottom_y + jaw_t],
        [0, top_jaw_bottom_y],
        [jaw_depth - chamf, top_jaw_bottom_y],
        [jaw_depth, top_jaw_bottom_y + chamf],
        [jaw_depth, top_y],
        [x_spine_front, top_y],
        [x_spine_front, clip_bottom_y + tray_floor_t],
        [x_tray_front + tray_wall_t, clip_bottom_y + tray_floor_t],
        [x_tray_front + tray_wall_t, tray_top_y],
        [x_tray_front, tray_top_y]
    ]);
}

// Top-level solid (single connected, watertight extrusion)
if (include_wiper) {
    linear_extrude(height = module_length, convexity = 10)
        profile_2d();
} else {
    linear_extrude(height = module_length, convexity = 10)
        profile_no_wiper_2d();
}

echo("V10 assumed lip:", lip_t, "x", lip_h, "mm above floor", lip_floor_y);
echo("C-clip jaw gap:", jaw_gap, "mm; jaw depth:", jaw_depth, "mm");
echo("Tray cavity (X x Y):", tray_depth - tray_wall_t, "x", tray_wall_h - tray_floor_t, "mm");
echo("Module length Z:", module_length, "mm (print 2x with ~36 mm center gate gap)");
