# Sinbo Precision — Injection Molding Tolerances & Surface Finish

## Typical dimensional tolerances

| Dimension | Normal tolerance | Comment |
|---|---|---|
| ≤ 30 mm | ±0.1 mm | achievable |
| 30–100 mm | ±0.2 mm | |
| 100–300 mm | ±0.3 mm | |
| > 300 mm | ±0.5 mm or ±0.1 % | |
| Angle / draft | ±0.5° | |
| Flatness (100 mm) | 0.2 mm | |

- Tighter tolerances make sense only on critical dimensions (sealing faces, mating
  holes). Demand **±0.05 mm on a 100 mm molded part** = post-machining / gauge / scrap.
- Always quote the **tolerance per dimension** — don't assume "the whole drawing is ±0.1".
- Shrinkage tolerance is material-dependent and dominated by wall thickness and gate
  location.
- For fit-critical holes: mold undersize, then ream to H7 as a secondary operation.

## SPI surface finish (mold texture grades)

| SPI | Appearance | Roughness (approx.) | Typical use |
|---|---|---|---|
| A1 | high gloss, mirror | Ra ~0.05 µm | optical / clear |
| A2 | gloss | Ra ~0.1 µm | cosmetic |
| A3 | fine gloss | Ra ~0.2 µm | cosmetic |
| B1 | semi-gloss | Ra ~0.3 µm | general cosmetic |
| B2 | semi-matte | Ra ~0.5 µm | most housings |
| B3 | matte | Ra ~0.8 µm | hides tool marks |
| C1 | satin | Ra ~1.0 µm | non-cosmetic |
| C2 | dull | Ra ~1.5 µm | non-cosmetic |
| C3 | rough | Ra ~2.0 µm | utility |
| D1 | fine texture | — | grip / hiding |
| D2 | medium texture | — | grip / hiding |
| D3 | coarse texture | — | grip |

**Rule:** each grade up adds cost (mirror polishing is done by hand) and needs more
draft. Gloss walls must be thick enough to look good.

## Draft vs texture

| Surface | Draft added by texture |
|---|---|
| A / B (smooth) | none — base 1° minimum |
| C/D light texture | +1° |
| D2 medium | +2° |
| D3 heavy | +3° |

## Shrinkage values (unfilled, typical)

| Material | Shrink % |
|---|---|
| ABS | 0.4–0.7 |
| PC | 0.5–0.7 |
| PC/ABS | 0.5–0.7 |
| PP | 1.0–2.5 |
| PE | 1.5–3.0 |
| PA | 0.6–1.5 |
| POM | 1.8–2.5 |
| PEEK | 1.0–1.5 |
| PS | 0.4–0.7 |
| PMMA | 0.3–0.8 |
| TPU | 1.0–2.0 |

The mold is scaled up by the shrink rate; the **spread** (max−min) is the tolerance
floor that molding alone cannot beat. Tighter → post-machining or 100 % inspection.

## Wall vs cooling time

Cooling time grows roughly with the square of wall thickness:

$$t_{cool} \propto h^2$$

A 3 mm wall needs ≈ 2.25× the cooling time of a 2 mm wall → longer cycle, higher cost.
Design the thinnest uniform wall that fills and is strong enough.

> AI生成
