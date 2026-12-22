# Sinbo Precision — Injection Molding DFM Rule Book

Rule IDs `IM-01` … `IM-18`. Values are general shop defaults for common thermoplastic
injection molding. Confirm grade-specific data (shrink, wall, drying) with the resin
data sheet and the molder.

**Severity scale:** `BLOCKER` = cannot fill / release / mold as drawn ·
`WARNING` = moldable but sink / warp / weld line / slider cost ·
`NOTE` = suggestion.

---

## Wall and shape

### IM-01 — Nominal wall thickness

Keep the nominal wall within the material's moldable range and **as uniform as possible**.

| Material | Typical wall (mm) | Range (mm) |
|---|---|---|
| ABS | 2.0 | 1.2–3.5 |
| PC | 2.5 | 1.2–4.0 |
| PC/ABS | 2.2 | 1.2–3.5 |
| PP | 1.5 | 0.8–4.0 |
| PE | 1.5 | 0.8–4.0 |
| PA (nylon) | 1.5 | 0.5–3.5 |
| POM | 1.5 | 0.8–3.5 |
| PEEK | 2.5 | 1.0–4.0 |
| PS | 1.5 | 0.8–3.5 |
| PMMA | 2.0 | 1.0–4.0 |

- Thick walls cool slowly → sink marks, warpage, longer cycle.
- Thin walls resist filling → short shots, high injection pressure.
- Keep wall variation **≤ 25 %** across the part.

### IM-02 — Wall transitions

- Avoid sudden thick-to-thin steps: use a gradual taper ≤ **1 : 3** (thickness vs.
  length), or add a smooth transition / radius.
- A thick rib next to a thin wall is the classic sink / void cause.
- **Fix:** core out thick sections (add pockets from the back side) or taper.

### IM-03 — Draft angles

| Surface | Minimum draft |
|---|---|
| Smooth, shallow (≤ 25 mm) | 1.0° per side |
| Smooth, deeper | 1.0° + 0.5° per extra 25 mm |
| Fine texture (light) | +1.0° |
| Medium texture | +2.0° |
| Heavy / deep texture | +3.0° |

- Inside walls (cores) need draft too — often slightly more (1.5°).
- 0° draft on a vertical wall frees the part only with a slider (cost) or scratches.
- **Fix:** add draft ≥ 1° (and respect texture additions).

### IM-04 — Ribs

- Rib thickness **0.5–0.6 × wall** (max 0.6×) — thicker causes sink on the visible face.
- Rib height **≤ 3× wall** (above that the rib wants to be a boss or a wall).
- Rib spacing ≥ 2× rib thickness; add a base radius; 1–2° draft per side.
- Ribs are the cheap way to stiffen a part — prefer them to thickening the wall.

### IM-05 — Bosses

- Boss wall thickness **0.6 × main wall**.
- Base fillet radius ≈ 0.25–0.5× boss diameter.
- Deep bosses may need a core pin; draft ~1–2°.
- Sink mark on the far side is likely if boss wall > 0.7× wall.
- **Fix:** hollow boss/core, or use a smaller boss with an insert.

### IM-06 — Corners and radii

- Inside corner radius **≥ 0.5 × wall** (stress concentration + fill).
- Outside corner radius = inside radius + wall.
- Sharp corners = stress risers, notch-sensitive, hard to fill.
- **Fix:** add radii all around; for a sharp edge, add C/R 0.5× wall.

### IM-07 — Molded holes

- Holes are formed by core pins — must **open along the mold direction** (no side hole
  without a slider).
- Depth **≤ 3 × Ø** (2×Ø comfortable). Deeper → pin breaks.
- Hole edge distance ≥ 1×Ø from wall.
- Holes in the bottom of a deep boss need a supported pin.
- **Fix:** keep depth ≤ 2×Ø, or drill after molding.

### IM-08 — Undercuts

- Every undercut needs a **slider / lifter** → tooling cost + cycle time + flash risk.
- External undercut → slider; internal undercut → lifter or collapsing core.
- Check whether a **snap fit** or a **post-machining** alternative is cheaper.
- **Fix:** redesign to avoid; or accept the slider cost and tell the user explicitly.

---

## Flow, gates and tooling

### IM-09 — Flow length

- Flow length ÷ wall thickness should stay below the material guide
  (ABS ≈ 150, PC ≈ 100, PP ≈ 250, PA ≈ 150, POM ≈ 200, PEEK ≈ 120).
- Longer flow → higher pressure, trapped air, hesitation marks; add gates.
- Multiple gates create **weld lines** — avoid placing them on cosmetic / strength areas.
- **Fix:** move gate, add gates, thicken wall, or switch to a higher-flow grade.

### IM-10 — Shrinkage and tolerance

- Plastics shrink when cooling: ABS 0.4–0.7 %, PC 0.5–0.7 %, PP 1.0–2.5 %,
  POM 1.8–2.5 %, PA 0.6–1.5 %, PEEK 1.0–1.5 %.
- Mold dimensions are scaled up by the shrink rate → shrinkage tolerance is wider than
  machining tolerance.
- General tolerances: **±0.1 mm** up to ~30 mm, ±0.2 mm to 100 mm, ±0.3–0.5 mm beyond.
- Don't ask for ±0.05 mm on a 100 mm molded dimension.
- **Fix:** state only critical dims tight; use post-machining for the rest.

### IM-11 — Texture and surface finish

- SPI surface grades: A1–A3 gloss, B1–B3 semi-gloss, C1–C3 matte, D1–D3 textured.
- Light texture +1° draft per side, medium +2°, heavy +3°.
- Texture hides flow lines / sink marks; glossy surfaces show everything.
- **Fix:** pick the coarsest grade the product allows; add draft.

### IM-12 — Threads and inserts

- Never tap directly into thin plastic. Use **brass / stainless threaded inserts**
  (heat-set or ultrasonic) or a **thread-forming screw** in a boss sized for it.
- Insert bosses: wall ≥ 0.6× wall; depth ≥ insert length; flat seat.
- Thread-forming screws need a properly sized pilot and boss OD — follow the screw maker.

### IM-13 — Gates, runners and parting line

- Gate location decides weld-line location, flow balance and gate vestige.
- Parting line should sit where flash is hidden (edge) — keep it flat.
- Gate vestige on a cosmetic face needs a plan (dimple / masked area).

### IM-14 — Ejection and cooling

- Ejector pin marks on the back face — plan them where not visible.
- Cooling channels follow the shape: deep thin features (thick sections) cool slowly and
  pull the part.
- Glass-fibre reinforced grades warp more (fiber orientation); design ribs balanced.

### IM-15 — Mold and tooling basics

| Item | Typical |
|---|---|
| Steel | P20 / 718H for common parts; 420 / H13 for high volume or abrasive resin |
| Cavities | 1, 2, 4, 8, … — more cavities = spread the tooling cost |
| Soft tooling | aluminium / prototype mold for low volume (< ~500) |
| Cycle time | dominated by wall thickness (cooling time ∝ wall²) |

### IM-16 — Assembly features

- Snap fits: keep cantilever strain under the material's allowed strain.
- Living hinge only on PP / PE-type materials, thin (0.3–0.5 mm).
- Orientation marks, ribs for alignment: molded-in, cheap.

### IM-17 — Secondary operations

- Machining after molding (for threads, reamed holes, tight tolerances) — say so up front.
- Painting / laser marking / ultrasonic welding need flat surfaces and access.

### IM-18 — Part-level sanity

- Does the part need to fill from one gate with balanced flow?
- Is the wall thick-to-thin transition gradual in both directions?
- Is every vertical wall drafted to release?
- Does the design force sliders? Count them and quote them.
- Is the tolerance realistic for a molded part?

---

## Cost notes

Injection molding cost = **tooling (NRE)** + **part price**:

1. **Tool** — cavities, steel grade, sliders, texture, gating. One-off, big.
2. **Cycle time** — wall thickness, cooling, ejector.
3. **Part weight × material price** — resin choice, fillers, regrind.
4. **Scrap rate** — sink, short shot, warpage.
5. **Quantity** — tooling amortised; low volume → soft tooling or CNC alternative.
6. **Secondary ops** — inserts, painting, machining, assembly.

Cheapest wins: uniform wall, adequate draft, no sliders, simple two-plate mold,
standard SPI finish, realistic tolerances.

> AI生成
