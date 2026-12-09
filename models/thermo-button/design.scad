// thermo-button — parametric rebuild of thermo-button.stl (thermostat button).
// Units: millimeters. Original mesh is broken (3 components, open edges); this rebuilds
// the stepped L-profile clean: base block + paddle arm + raised pad. Centered in X,
// front (paddle) at -Y. Prints as modeled, no supports. TEST-FIT against the thermostat.

$fn = 32;
eps = 0.05;

// --- Measured envelope 7.5 x 12.5 x 8 (vertex-band analysis) ---
base_w = 7.5;
base_d = 7.5;
base_h = 5.0;
paddle_w = 5.0;
paddle_reach = 6.5;    // forward from base front face region
paddle_h = 2.0;
pad_h = 1.0;

module thermo_button() {
    // Base block (back).
    translate([-base_w / 2, 12.5 - base_d, 0])
        cube([base_w, base_d, base_h]);
    // Paddle arm (z 5..7).
    translate([-paddle_w / 2, 0, base_h - eps])
        cube([paddle_w, paddle_reach, paddle_h + eps]);
    // Raised pad (z 7..8, back of paddle).
    translate([-paddle_w / 2, paddle_reach - 1.5, base_h + paddle_h - eps])
        cube([paddle_w, 1.5, pad_h + eps]);
}

thermo_button();
