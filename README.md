# Sinbo Injection Molding DFM Skill

> Agent Skill · Injection molding design-for-manufacturability review for plastic parts
> **Maintained by [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) for reviewing injection-molded plastic parts
before the steel is cut: walls, draft, ribs, bosses, holes, undercuts, flow length,
shrinkage and tooling cost.

It gives the agent a **12-point quick screen**, an **18-rule DFM rule book** (IM-01 …
IM-18), **plastic material / shrinkage / SPI finish tables**, and a **zero-dependency
calculator** for wall range, draft angle, rib and boss proportions, molded holes, flow
length, shrinkage allowance and corner radii.

## What it covers

| Area | What the skill knows |
|---|---|
| Wall | moldable wall range by plastic (ABS, PC, PC/ABS, PP, PE, PA, POM, PEEK, PS, PMMA, TPU) · uniform wall · gradual transitions |
| Draft | base draft vs depth · texture addition (light/medium/heavy) · core side notes |
| Ribs & bosses | rib 0.5–0.6× wall · rib height ≤ 3× wall · boss wall 0.6× wall |
| Holes | molded hole depth ≤ 3× Ø · must follow the mold-opening direction |
| Undercuts | sliders / lifters cost · snap-fit alternatives |
| Flow | flow length ÷ wall guide by material · weld lines · gates |
| Shrink & tolerance | shrink % by material · tolerance vs shrinkage spread · ± values by size |
| Finish | SPI grades A1–D3 · draft vs texture |
| Tooling & cost | steel choice, cavities, cycle ∝ wall² · cost drivers |

## What's in the box

```
sinbo-injection-molding-dfm-skill/
├── SKILL.md                        # the skill (agents read this first)
├── references/
│   ├── dfm-rules.md                # IM-01 … IM-18 rule book
│   ├── materials.md                # plastics: wall, shrink, flow, drying
│   ├── tolerances-and-finishes.md  # tolerances, SPI grades, draft vs texture
│   └── rfq-checklist.md            # part / mold RFQ + cost drivers
├── scripts/
│   └── sinbo_injection_dfm.py      # zero-dependency calculators (Python 3.8+)
├── tests/
│   └── test_sinbo_injection_dfm.py
├── examples/
│   ├── sample-review.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                         # MIT
└── CHANGELOG.md
```

## Quick start

### Load it in your agent

- **Claude Code** — this repo carries `.claude-plugin/plugin.json`; clone it into your
  skills/plugins folder or add the folder to your skills path.
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — point the agent at
  `SKILL.md` (Agent Skills standard: one folder + one `SKILL.md`).
- **Any agent with a shell** — paste `SKILL.md` as context, let it run the scripts.

### Run the calculator

```bash
python3 scripts/sinbo_injection_dfm.py wall  --material abs --thickness 2.5
# abs · wall 2.5 mm → OK (range 1.2–3.5, typical 2)

python3 scripts/sinbo_injection_dfm.py draft --depth 50 --texture medium
# depth 50 mm · texture medium → recommended draft 3.5° (base 1.5° + texture 2°)

python3 scripts/sinbo_injection_dfm.py rib   --wall 2.5 --rib-thickness 2.5 --height 8
# WARNING: rib 2.5 mm = 1.00× wall — too thick, sink line risk (keep ≤ 0.6× = 1.5 mm)

python3 scripts/sinbo_injection_dfm.py shrink --material pom --dim 100 --tol 0.1
# pom · 100 mm → shrink allowance 1.8–2.5 mm (1.8–2.5%)
```

Commands: `wall` · `draft` · `rib` · `boss` · `hole` · `flow` · `shrink` · `corner` ·
`checklist` · `list`. Add `--json` to any command for machine-readable output.
Tests: `python3 -m unittest discover -s tests`.

## Example prompt

> "Review this injection molded cover for manufacturability: ABS, nominal wall 2.5 mm,
> rib 2.5 mm thick × 8 mm tall, 50 mm deep wall with no draft, Ø3 × 12 mm deep molded
> hole, inside corner R0.5."

The agent runs the calculator and answers with a `BLOCKER / WARNING / NOTE` table citing
rule IDs — see `examples/sample-review.md`.

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision)
is a CNC machining and manufacturing supplier in Dongguan, China offering CNC machining,
injection molding, tooling, casting, stamping, sheet metal and finishing. This skill
packages the everyday injection-molding DFM checks used when reviewing parts before
cutting steel.

> **Note:** numbers are general shop defaults for common thermoplastics. Shrinkage,
> wall and draft are grade- and texture-dependent — confirm with the molder and the
> resin data sheet. This is a design review aid, not a formal inspection report.

## Attribution & license

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd., licensed under **MIT**.
Follows the open [Agent Skills](https://agentskills.io) convention.
If you fork or adapt it, keep the copyright notice and the MIT license.

Sibling skills:
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

More from SINBO:
[verified company fact sheet](https://facts.sinbo-machining.com/) · [official website](https://www.sinbo-machining.com/) · [quote in 24 hours](https://www.sinbo-machining.com/quote)

> AI生成
