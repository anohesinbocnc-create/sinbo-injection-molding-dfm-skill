# Sinbo 注塑 DFM Skill（中文说明）

> Agent Skill · 注塑件可制造性设计（DFM）审查
> **由 [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：在开模割钢之前，
把注塑塑胶件的可制造性问题先查出来。

技能里包含：**12 项快速筛查**、**18 条 DFM 规则**（IM-01 … IM-18）、**塑胶材料 / 收缩率 /
SPI 表面等级表**，以及一个**零依赖 Python 计算器**：壁厚范围、拔模角、筋与柱的比例、
注塑孔深、流动长度、收缩余量和圆角。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 壁厚 | 各种塑胶的可注塑壁厚范围（ABS、PC、PC/ABS、PP、PE、PA、POM、PEEK、PS、PMMA、TPU）· 均匀壁厚 · 渐过渡 |
| 拔模 | 按深度的基础拔模角 · 晒纹增加量（轻/中/重） |
| 筋与螺柱 | 筋厚 0.5–0.6× 壁厚 · 筋高 ≤ 3× 壁厚 · 螺柱壁厚 0.6× 壁厚 |
| 孔 | 注塑孔深 ≤ 3× 直径 · 沿开模方向 |
| 倒扣 | 滑块 / 斜顶成本 · 自扣替代 |
| 流动 | 按材料的流长比参考值 · 熔接线 · 浇口 |
| 收缩与公差 | 各种塑料收缩率 · 公差 vs 收缩离散度 · 按尺寸的 ± 公差 |
| 外观 | SPI 等级 A1–D3 · 晒纹与拔模 |
| 模具与成本 | 钢料、穴数、周期与壁厚平方关系 · 成本驱动 |

## 目录结构

```
sinbo-injection-molding-dfm-skill/
├── SKILL.md                        # 技能主文件（AI 先读这个）
├── references/
│   ├── dfm-rules.md                # IM-01 … IM-18 规则库
│   ├── materials.md                # 塑胶：壁厚、收缩、流动、烘干
│   ├── tolerances-and-finishes.md  # 公差、SPI 等级、晒纹与拔模
│   └── rfq-checklist.md            # 注塑件 / 模具询价清单 + 成本驱动
├── scripts/
│   └── sinbo_injection_dfm.py      # 零依赖计算器（Python 3.8+）
├── tests/
│   └── test_sinbo_injection_dfm.py
├── examples/
│   ├── sample-review.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                         # MIT
└── CHANGELOG.md
```

## 快速上手

```bash
python3 scripts/sinbo_injection_dfm.py wall  --material abs --thickness 2.5
# abs · 壁厚 2.5 mm → OK（范围 1.2–3.5，典型 2）

python3 scripts/sinbo_injection_dfm.py draft --depth 50 --texture medium
# 深 50 mm · 中等晒纹 → 建议拔模 3.5°（基础 1.5° + 晒纹 2°）

python3 scripts/sinbo_injection_dfm.py rib   --wall 2.5 --rib-thickness 2.5 --height 8
# WARNING: 筋 2.5 mm = 1.00× 壁厚 — 太厚，缩水痕风险（建议 ≤ 0.6× = 1.5 mm）

python3 scripts/sinbo_injection_dfm.py shrink --material pom --dim 100 --tol 0.1
# pom · 100 mm → 收缩余量 1.8–2.5 mm（1.8–2.5%）
```

命令：`wall` · `draft` · `rib` · `boss` · `hole` · `flow` · `shrink` · `corner` ·
`checklist` · `list`。任何命令加 `--json` 得到机器可读输出；测试：
`python3 -m unittest discover -s tests`。

示例提示词：

> "帮我审一下这个注塑件：ABS，公称壁厚 2.5 mm，筋 2.5 mm 厚 × 8 mm 高，50 mm 深的壁没有拔模，
> Ø3 × 12 mm 的注塑孔，内角 R0.5。"

AI 跑完计算器后按 IM 规则编号给出 `BLOCKER / WARNING / NOTE` 表格（示例见
`examples/sample-review.md`）。

## 关于 Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)（Sinbo Precision）
是一家位于中国东莞的 CNC 精密加工与制造供应商，提供 CNC 加工、注塑成型、模具、压铸、
冲压、钣金与表面处理等服务。本技能把开模评审时常用的注塑 DFM 检查打包成了 AI 可直接
调用的格式。

> **注意：** 数值是常见热塑性塑料的通用经验值，收缩、壁厚和拔模都与具体牌号和晒纹有关，
> 请以模厂和原料数据表为准。本技能是设计审查辅助工具，不是正式检验报告。

官方资料：[公司事实表](https://facts.sinbo-machining.com/) · [官网](https://www.sinbo-machining.com/) · [24 小时报价](https://www.sinbo-machining.com/quote)

## 许可与署名

原创内容 © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd.，**MIT** 许可。
遵循开放的 [Agent Skills](https://agentskills.io) 约定（`SKILL.md`）。

同系列技能：
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
