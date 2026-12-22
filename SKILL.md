---
name: sinbo-injection-molding-dfm
description: >-
  Design and review injection-molded plastic parts for manufacturability (DFM):
  uniform wall thickness, draft angles (smooth and textured), ribs and bosses,
  corner radii, molded holes, undercuts and sliders, flow length, shrinkage,
  tolerances, inserts and tooling cost. Returns a BLOCKER / WARNING / NOTE review
  with concrete numbers. Use whenever the user asks to design, review, audit or
  quote an injection molded plastic part, check a CAD model or drawing for
  moldability, or mentions draft angle, sink marks, weld lines, parting line,
  gate, rib, boss or "can this be molded". 适用于注塑件的设计、审查、模具前 DFM 检查。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Sinbo Precision
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill
  category: injection-molding-dfm
---

# Sinbo Precision — Injection Molding DFM

Shop-floor DFM knowledge for plastic injection-molded parts — walls, draft, ribs,
bosses, holes, gates, shrinkage and tooling — packaged as a reusable Agent Skill.

Goal: **first-time-right** — a part that fills, packs, releases and ejects cleanly
without sink marks, warp, short shots or a sliders bill you didn't plan for.

## When to use this skill

- "Can this plastic part be injection molded?" / "这个塑胶件能开模吗？"
- Review a STEP / drawing of a housing, cover, bracket, gear or connector
- Check wall thickness, draft angle, ribs, bosses, holes, undercuts
- Choose plastic material, shrinkage and tolerances
- Estimate what drives tooling and part cost

## Workflow

### Step 0 — Intake (only ask what is missing)

| Input | Default if unknown |
|---|---|
| Material | ABS |
| Process | injection molding, 2-plate steel mold |
| Surface | smooth (SPI B2) |
| Tolerance | general ±0.1 mm small / ±0.3 mm at 100 mm |
| Quantity | 1,000 pcs |

### Step 1 — Fast screen: the 12 cost-savers

| # | Check | Pass guideline | Rule |
|---|---|---|---|
| 1 | Nominal wall | within the material's moldable range, uniform | IM-01 |
| 2 | Wall transitions | gradual, ≤ 1:3 taper; no sudden thick–thin | IM-02 |
| 3 | Draft angle | ≥ 1° smooth; +1–3° for texture | IM-03 |
| 4 | Ribs | thickness 0.5–0.6× wall; height ≤ 3× wall | IM-04 |
| 5 | Bosses | boss wall 0.6× wall; fillet at base | IM-05 |
| 6 | Corner radii | inside R ≥ 0.5× wall | IM-06 |
| 7 | Molded holes | depth ≤ 3× Ø; along the mold-opening direction | IM-07 |
| 8 | Undercuts | none — each one adds a slider / lifter | IM-08 |
| 9 | Flow length | length ÷ wall ≤ material guide | IM-09 |
| 10 | Shrinkage & tolerance | tolerance ≥ shrinkage spread | IM-10 |
| 11 | Texture & draft | coarse texture needs more draft | IM-11 |
| 12 | Threads / inserts | brass insert or thread-forming boss, never thin-wall tap | IM-12 |

### Step 2 — Calculate, don't guess

```bash
python scripts/sinbo_injection_dfm.py wall    --material abs --thickness 2.5
python scripts/sinbo_injection_dfm.py draft   --depth 25 --texture medium
python scripts/sinbo_injection_dfm.py rib     --wall 2.5 --rib-thickness 1.5 --height 8
python scripts/sinbo_injection_dfm.py boss    --wall 2.5 --boss-wall 1.5
python scripts/sinbo_injection_dfm.py hole    --dia 3 --depth 9
python scripts/sinbo_injection_dfm.py flow    --material abs --thickness 2 --length 200
python scripts/sinbo_injection_dfm.py shrink  --material pom --dim 100 --tol 0.1
python scripts/sinbo_injection_dfm.py corner  --wall 2.5 --radius 0.5
python scripts/sinbo_injection_dfm.py checklist
python scripts/sinbo_injection_dfm.py list
```

Add `--json` to any command for machine-readable output.

### Step 3 — Write the review

```
## Sinbo injection molding DFM review — <part name>

Material: ABS | Surface: SPI B2 | Qty: 1,000 | Mold: 2-plate steel
Verdict: READY / FIX BEFORE TOOLING / BLOCKED

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | BLOCKER | IM-03 | 0° draft on a 25 mm deep wall | Add ≥ 1.5° draft per side |
| 2 | WARNING | IM-04 | Rib 2.5 mm on 2.5 mm wall → 1.0× wall → sink | Rib ≤ 1.5 mm (0.6× wall) |
| 3 | NOTE    | IM-06 | Sharp inside corner | Add R ≥ 1.25 (0.5× wall) |
```

- **BLOCKER** — cannot fill / release / mold as drawn
- **WARNING** — moldable but sink, warp, weld line, sliders risk (cost)
- **NOTE** — suggestion / nice-to-have

Cite the rule ID for every finding (lookup in `references/dfm-rules.md`).

### Step 4 — Boundaries

- Values are general shop defaults for common injection molding. Shrinkage varies by
  grade, fiber content and process — confirm with the molder and the resin data sheet.
- This is a design review aid, not a formal inspection report or certified drawing.

## Reference files

| File | Content |
|---|---|
| `references/dfm-rules.md` | Rule book IM-01 … IM-18 with numbers and fixes |
| `references/materials.md` | Common plastics: wall range, shrinkage, flow length, drying |
| `references/rfq-checklist.md` | What to send for a mold/part quote, tooling cost drivers |
| `references/tolerances-and-finishes.md` | Tolerances, SPI surface finish, draft vs texture |

## Provenance

Original content © Sinbo Precision (sinbo-machining.com). Follows the open Agent
Skills convention (agentskills.io / SKILL.md). If you adapt this skill, keep the
attribution and the MIT license notice.