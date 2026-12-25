# fasttrack-tape-cradle — Engineering Specifications

## Reference Inputs
- **Target System**: Rubbermaid FastTrack Slatwall Panel (standard 3 in / 76.2 mm vertical groove pitch, ~17.5–19 mm panel thickness, ~8–9 mm slot opening, ~10–12 mm internal channel depth).
- **Use Case**: Grab-and-go open drop-in cradle for 1x standard 2-inch tape roll (duct, packing, or painter's tape up to ~115 mm OD) or 2x 1-inch rolls side by side.
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm; 200 mm usable max Z with 50 mm safety margin, 0.4 mm nozzle).
- **Material**: PETG recommended (handles garage/shop temperatures and provides slight flexural resilience for the slatwall hook; PLA acceptable for climate-controlled indoor use).

## Design Dimensions (mm)
| Feature | Dimension (mm) | Tolerance / Clearance (mm) | Notes |
| --- | --- | --- | --- |
| Overall X (depth from wall) | 122.99 | +/- 0.3 | Hook tip (`-10.5`) to cradle front lip (`+112.49`) |
| Overall Y (height on wall) | 109.5 | +/- 0.3 | Lower foot (`0.0`) to hook top (`109.5`) |
| Overall Z (width / capacity) | 60.0 | +/- 0.2 | Prints on its side; `57.6 mm` clear inner pocket |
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
| Top retention lip | 2.0 | +/- 0.2 | 45° chamfered inward rim at `Z = 60` (support-free) |

## Printability & Design Constraints
- **Print Orientation**: Lying flat on its side (`Z = 0` = base side cheek + hook/backplate side face). Continuous XY perimeter loops wrap from the hook tip down through the cradle so layer lines never shear under downward pull.
- **Minimum wall thickness**: >= 2.4 mm (well above 1.2 mm / 3-perimeter minimum at 0.4 mm nozzle).
- **Maximum unsupported overhang**: <= 45 deg (top inner retention lip uses a 45° chamfer; `Z = 0` cheek rests directly on build plate).
- **Bed contact**: Flat base resting on `Z = 0.0 mm`.

## Verification Checklist
- [ ] `stl_validate.py` passes (watertight, manifold, fits 220x220x200 mm usable Z, Z=0 grounded)
- [ ] Multi-angle render sheet inspected
- [ ] 12 mm hook test-fit slice printed first to verify FastTrack groove clearance before full 60 mm print
