# Changelog

## 1.0.0 — 2026-12-22

Initial public release by Dongguan SINBO Precision Mechanical Co.,Ltd.

- `SKILL.md` — 12-point quick screen, 4-step review workflow, BLOCKER / WARNING / NOTE
  output format.
- `references/dfm-rules.md` — 18-rule injection molding DFM rule book (IM-01 … IM-18):
  wall, draft, ribs, bosses, radii, holes, undercuts, flow, shrinkage, finish, tooling.
- `references/materials.md` — 11 common thermoplastics: wall range, shrinkage, flow
  length guide, drying, typical use.
- `references/tolerances-and-finishes.md` — tolerances by size, SPI surface grades,
  draft vs texture, shrink values.
- `references/rfq-checklist.md` — part / mold RFQ checklist and cost drivers.
- `scripts/sinbo_injection_dfm.py` — zero-dependency calculators: `wall`, `draft`,
  `rib`, `boss`, `hole`, `flow`, `shrink`, `corner`, `checklist`, `list`, with `--json`.
- `tests/test_sinbo_injection_dfm.py` — 23 unit tests.
- `examples/` — sample review report and prompt examples (EN / 中文).
- `.claude-plugin/plugin.json` — Claude Code plugin manifest.
- MIT license.

> AI生成
