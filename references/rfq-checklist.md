# Sinbo Precision — Injection Molding RFQ Checklist

## What to send for a part / mold quote

| # | Item | Why it matters |
|---|---|---|
| 1 | **3D STEP** (the exact geometry to mold) | Tool design is CAM from the STEP |
| 2 | **2D drawing** — critical dims, tolerances, surface grade, parting-line hints | Defines acceptance |
| 3 | **Material + grade + colour** (e.g. ABS, PC/ABS, PP, PA66+GF30) | Shrink, wall, drying |
| 4 | **Quantity + annual volume** | Cavity count, tool steel, soft vs production tool |
| 5 | **Surface finish** (SPI grade / texture) | Polish / texture work + draft |
| 6 | **Inserts / threads** (brass insert, self-tapping screw, thread size) | Boss design + placement |
| 7 | **Special requirements** — food contact, UL flame class, noise/vibration, colour match | Grade + compliance |
| 8 | **Secondary ops** — painting, laser marking, assembly | Adds a step and lead time |
| 9 | **Parting-line preference** and visible-face calls | Where flash is acceptable |
| 10 | **Target price, lead time, shipping terms** | Shop optimises process |

## Tooling cost drivers

1. **Number of cavities** — 1, 2, 4, 8 … more cavities = more machined steel, but spreads
   per-part time.
2. **Tool steel** — P20/718H common; 420/H13 for high volume or abrasive resin.
3. **Sliders and lifters** — each undercut = extra mechanism, add cost & cycle.
4. **Texture / polish** — SPI grade + mold texture etching.
5. **Gate and runner complexity** — hot runner vs cold runner.
6. **Tolerance** — tight tolerances add EDM / polishing / trial runs.

## Part price drivers

1. **Part weight × resin price** — biggest lever.
2. **Cycle time** — wall thickness, cooling, ejector.
3. **Cavity count** — parts per shot.
4. **Scrap rate** — sink, warp, short shot.
5. **Secondary ops** — inserts, painting, machining.

## Quick ways to reduce cost

- Uniform wall everywhere; thicken only where strength needs it.
- Thin wall = much faster cooling (cooling time ∝ h²).
- Add drafting so no slider is needed.
- Same mouldability with a cheaper grade (ABS instead of PC/ABS where possible).
- Standard SPI B2 finish instead of gloss A2.
- Avoid approval-critical ±0.05 mm tolerances — post-machine only where needed.
- Check whether CNC machining / 3D printing is cheaper below ~500 pcs.

## Questions the molder will ask back

- Is the STEP the same revision as the drawing?
- Which faces are cosmetic, and what SPI grade?
- Which dimensions are truly critical (sealing, mating, bearing)?
- Food / medical / UL compliance or colour requirements?
- Where is the gate allowed (vestige on a visible face)?
- Are inserts / threads purchased by you or supplied by the molder?
- What is the annual volume and expected price break?

> AI生成
