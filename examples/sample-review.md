# Example — Sinbo injection molding DFM review

**Input prompt:** "Review this injection molded cover for manufacturability: ABS, nominal
wall 2.5 mm, rib 2.5 mm thick × 8 mm tall, a 50 mm deep wall with no draft, a Ø3 × 12 mm
deep molded hole, inside corner R0.5, general tolerance ±0.1 mm over a 100 mm span."

**Calculator runs**

```text
$ python3 scripts/sinbo_injection_dfm.py wall --material abs --thickness 2.5
abs · wall 2.5 mm → OK (range 1.2–3.5, typical 2)

$ python3 scripts/sinbo_injection_dfm.py rib --wall 2.5 --rib-thickness 2.5 --height 8
rib 2.5 / wall 2.5 = 1 → aim 1.25–1.5 mm
WARNING: rib 2.5 mm = 1.00× wall — too thick, sink line risk (keep ≤ 0.6× = 1.5 mm)
WARNING: rib height 8 mm = 3.2× wall — above 3× wall, make it a boss/wall

$ python3 scripts/sinbo_injection_dfm.py draft --depth 50 --texture none
depth 50 mm · texture none → recommended draft 1.5° (base 1.5° + texture 0°)

$ python3 scripts/sinbo_injection_dfm.py hole --dia 3 --depth 12
Ø3 × 12 deep → ratio 4× → TOO DEEP
WARNING: hole depth/dia = 4.0 — > 3× breaks core pins; keep ≤ 2–3×D or drill after molding

$ python3 scripts/sinbo_injection_dfm.py corner --wall 2.5 --radius 0.5
inside R0.5 in wall 2.5 → TOO SHARP (recommended ≥ R1.25)

$ python3 scripts/sinbo_injection_dfm.py shrink --material abs --dim 100 --tol 0.1
abs · 100 mm → shrink allowance 0.4–0.7 mm (0.4–0.7%)
WARNING: tolerance ±0.1 mm is tighter than the shrinkage spread ±0.15 mm for abs —
plan post-machining / sorting
```

**Output**

## Sinbo injection molding DFM review — cover

Material: ABS | Surface: SPI B2 | Qty: 1,000 | Mold: 2-plate steel
Verdict: **FIX BEFORE TOOLING**

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | WARNING | IM-04 | Rib 2.5 mm thick on a 2.5 mm wall (1.0×) → sink line; height 3.2× wall | Reduce rib to 1.25–1.5 mm; height ≤ 7.5 mm or use a boss |
| 2 | WARNING | IM-03 | 50 mm deep wall has no draft (needs ≥ 1.5°) | Add ≥ 1.5° draft per side |
| 3 | WARNING | IM-07 | Ø3 × 12 mm hole (4×D) → core pin breaks | Keep ≤ 6–9 mm deep, or drill after molding |
| 4 | WARNING | IM-06 | Inside corner R0.5 < 0.5× wall (1.25 mm) | Change to R1.25–R1.5 |
| 5 | WARNING | IM-10 | ±0.1 mm over 100 mm is tighter than ABS shrink spread (0.4–0.7 mm) | Relax to ±0.3 mm, or post-machine / sort critical dims |
| 6 | NOTE | IM-11 | Surface grade not specified | State SPI grade (B2 assumed) |

**Cost hints:** fixing the rib and draft avoids a visible sink and a stuck part during
first samples. Confirm the tolerance intent before cutting steel.

> General shop defaults — confirm with the molder and resin data sheet before cutting steel.

> AI生成
