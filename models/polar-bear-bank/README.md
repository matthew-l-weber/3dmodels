# polar-bear-bank

> **Status: research — not a printable model.** Idea placeholder only: turn the [polar-bear](../polar-bear/README.md) figurine into a hollow coin bank. Nothing here is modeled, validated, or printable yet.

## Idea
Reuse the polar bear's SDF geometry as the outer shell, hollow it out, and add a coin slot plus a removable plug so it works as a piggy bank. The [polar-bear](../polar-bear/README.md) figurine stays untouched; this becomes a separate model.

## Planned approach
- **Shell:** subtract an inward-offset copy of the bear field for ~2.5–3 mm walls (one step in the SDF pipeline).
- **Interior:** shape the cavity as a tapered/teardrop void with ≤45° slopes so the inner ceiling prints support-free (supports inside a closed body can't be removed).
- **Coin slot:** thin box subtracted along the back (~30 × 4 mm for euro coins), with a small flattened landing or embossed rim since the back is curved. 4 mm bridges fine without supports.
- **Retrieval hole + plug:** cylinder subtracted under the belly (hidden, faces the bed) plus a second small STL for the plug with a knob. Start with friction fit at +0.30 mm clearance.

## Open questions (the actual research)
- Interior ceiling geometry: confirm the tapered void really prints clean — needs a test print.
- Plug retention: friction vs bayonet twist-lock vs printed threads; expect 1–2 fit iterations.
- Coin path: coins must drop from slot to belly without wedging between inner wall and shell — rattle test.
- Slot placement: exact spot/angle on the curved back for clean bridging and a natural look.

## Effort estimate
One focused modeling session reusing `polar-bear/design.py`'s SDF stages, plus one or two test-print rounds for plug fit and interior.

## Files
- [specs.md](./specs.md) — target dimensions and constraints (draft, unverified)
- Base geometry: [models/polar-bear/design.py](../polar-bear/design.py)

## References
- Parent model: [polar-bear](../polar-bear/README.md) (155.87 x 77.16 x 100.00 mm, ready)
- Euro coin max: €2 at 25.75 mm dia x 2.2 mm thick → slot ~30 x 4 mm
- Printer profile: `.devcontainer/config/printer-ender3v2.env` (Creality Ender 3 v2)
