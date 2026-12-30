# fasttrack-tape-cradle — Engineering Specifications

## Reference Inputs
- **Target System**: Rubbermaid FastTrack Slatwall Panel (standard 3 in / 76.2 mm vertical groove pitch, ~17.5–19 mm panel thickness, ~8–9 mm slot opening, ~10–12 mm internal channel depth).
- **Use Case**: Grab-and-go open drop-in cradle for 2x standard 2-inch tape rolls (duct, packing, or painter's tape up to ~115 mm OD) or 4x 1-inch rolls side by side per half. A mirrored second half (`mirror_half = true`) pushes open-face to open-face against the standard half for a 240 mm wide two-part cradle with both outer ends enclosed.
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm; 200 mm usable max Z with 50 mm safety margin, 0.4 mm nozzle).
- **Material**: PETG recommended (handles garage/shop temperatures and provides slight flexural resilience for the slatwall hook; PLA acceptable for climate-controlled indoor use).

## Design Dimensions (mm)
| Feature | Dimension (mm) | Tolerance / Clearance (mm) | Notes |
| --- | --- | --- | --- |
| Overall X (depth from wall) | 122.99 | +/- 0.3 | Hook tip (`-10.5`) to cradle front lip (`+112.49`) |
| Overall Y (height on wall) | 109.5 | +/- 0.3 | Lower foot (`0.0`) to hook top (`109.5`) |
| Overall Z (width / capacity) | 120.0 | +/- 0.2 | Prints on its side; `117.6 mm` clear inner pocket |
| Hook tongue height | 9.0 | +/- 0.2 | Engagement lip behind upper slat, 1.5 mm 45° entry chamfer |
| Hook tongue thickness | 4.0 | +/- 0.2 | Fits inside ~10–12 mm FastTrack channel |
| Slot neck gap | 6.5 | +/- 0.2 | Clears plastic slat face lip without binding |
| Backplate thickness | 5.0 | +/- 0.2 | Rigid spine from hook neck down to lower foot |
| Lower stabilizer foot drop | 95.0 | +/- 0.3 | Distance below hook neck; bridges 76.2 mm pitch onto lower slat |
| Lower second-notch tab | 8.0 deep x 6.5 tall | +/- 0.2 | Non-latching square tab centered 76.2 mm below top hook neck |
| Cradle inner radius | 58.0 | +/- 0.3 | 116 mm inner diameter, accommodates up to ~115 mm OD rolls |
| Cradle wall thickness | 4.5 | +/- 0.2 | Continuous perimeter loop with backplate |
| Front retaining lip height | 22.0 | +/- 0.2 | Above inner trough floor; rounded top edge for one-handed grab |
| Base side cheek thickness | 2.4 | +/- 0.2 | At `Z = 0` bed plane; prevents roll from sliding out bottom end |
| Top retention lip | 2.0 | +/- 0.2 | 45° chamfered inward rim at `Z = 120` (support-free) |
| FastTrack hook segments | 2x 25.4 | +/- 0.5 | Upper hook (neck + tongue) + lower stabilizer tab at both Z ends (`hook_seg_len`; 60+ = continuous full-width hook) |
| Hook support wedges | 45° x2 | +/- 2° | Under the upper hook segment (5.3 mm neck span + stabilizer tab), backed into the backplate; tongue/fillet caps cantilever unsupported above (small, hidden in slot) |
| Mirrored half (`design_mirrored.stl`) | 122.99 x 109.5 x 120.0 | same as standard | X-mirrored (`-D mirror_half=true`); prints cheek-down, hook faces `+X` in file |
| Pair assembly (both halves) | 122.99 x 109.5 x 240.0 | +/- 0.3 | Open faces flush at `Z = 120`; continuous 235.2 mm bore; 4 mm rib ring at joint retains full-size seated rolls |

## Printability & Design Constraints
- **Print Orientation**: Lying flat on its side (`Z = 0` = base side cheek + hook/backplate side face). Continuous XY perimeter loops wrap from the hook tip down through the cradle so layer lines never shear under downward pull.
- **Minimum wall thickness**: >= 2.4 mm (well above 1.2 mm / 3-perimeter minimum at 0.4 mm nozzle).
- **Maximum unsupported overhang**: ≤45° everywhere except 0.07% of total area (46.9 mm² tongue/fillet caps at `Z = 94.6`, hidden inside the wall slot, plus 1.9 mm² of 45°-boundary lip facets; validator prints 0.08% on its non-bed basis; zero supports needed).
- **Bed contact**: Flat base resting on `Z = 0.0 mm`.
- **Mirrored half orientation**: The mirrored half is X-mirrored so it prints cheek-down exactly like the standard half. Flip it end-over-end (180° about the file's Y axis) so its open face points down and both hooks point the same way, then stack it open-face to open-face onto the standard half; outer left/right ends are enclosed by the 2.4 mm cheeks.
- **Hook micro-overhangs**: the 4x9 mm tongue caps (plus ~2.5 mm fillet caps) at the upper segment are one-sided cantilevers with nothing below (hidden inside the wall slot, print fine); everything else is ≤45°.

## Verification Checklist
- [ ] `stl_validate.py` passes (watertight, manifold, fits 220x220x200 mm usable Z, Z=0 grounded)
- [ ] Multi-angle render sheet inspected
- [ ] 12 mm hook test-fit slice printed first to verify FastTrack groove clearance before full 120 mm print
