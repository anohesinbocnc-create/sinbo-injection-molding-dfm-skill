#!/usr/bin/env python3
"""
sinbo_injection_dfm.py — quick injection molding DFM calculators.

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

Usage examples:
    python sinbo_injection_dfm.py wall   --material abs --thickness 2.5
    python sinbo_injection_dfm.py draft  --depth 25 --texture medium
    python sinbo_injection_dfm.py rib    --wall 2.5 --rib-thickness 1.5 --height 8
    python sinbo_injection_dfm.py boss   --wall 2.5 --boss-wall 1.5
    python sinbo_injection_dfm.py hole   --dia 3 --depth 9
    python sinbo_injection_dfm.py flow   --material abs --thickness 2 --length 200
    python sinbo_injection_dfm.py shrink --material pOm --dim 100 --tol 0.1
    python sinbo_injection_dfm.py corner --wall 2.5 --radius 0.5
    python sinbo_injection_dfm.py checklist
    python sinbo_injection_dfm.py list
"""
from __future__ import annotations

import argparse
import json
import sys

# --------------------------------------------------------------------------
# Data
# --------------------------------------------------------------------------

# wall (min,max) mm · typ mm · shrink (min,max) % · flow L/T guide
MATERIALS = {
    "abs":   {"wall": (1.2, 3.5), "typ": 2.0, "shrink": (0.4, 0.7), "flow": 150},
    "pc":    {"wall": (1.2, 4.0), "typ": 2.5, "shrink": (0.5, 0.7), "flow": 100},
    "pc_abs": {"wall": (1.2, 3.5), "typ": 2.2, "shrink": (0.5, 0.7), "flow": 140},
    "pp":    {"wall": (0.8, 4.0), "typ": 1.5, "shrink": (1.0, 2.5), "flow": 250},
    "pe":    {"wall": (0.8, 4.0), "typ": 1.5, "shrink": (1.5, 3.0), "flow": 300},
    "pa":    {"wall": (0.5, 3.5), "typ": 1.5, "shrink": (0.6, 1.5), "flow": 150},
    "pom":   {"wall": (0.8, 3.5), "typ": 1.5, "shrink": (1.8, 2.5), "flow": 200},
    "peek":  {"wall": (1.0, 4.0), "typ": 2.5, "shrink": (1.0, 1.5), "flow": 120},
    "ps":    {"wall": (0.8, 3.5), "typ": 1.5, "shrink": (0.4, 0.7), "flow": 200},
    "pmma":  {"wall": (1.0, 4.0), "typ": 2.0, "shrink": (0.3, 0.8), "flow": 130},
    "tpu":   {"wall": (0.8, 4.0), "typ": 1.5, "shrink": (1.0, 2.0), "flow": 200},
}

ALIASES = {
    "abs": "abs", "pc": "pc", "pcabs": "pc_abs", "pc/abs": "pc_abs", "pc_abs": "pc_abs",
    "pp": "pp", "pe": "pe", "hdpe": "pe", "ldpe": "pe",
    "pa": "pa", "pa6": "pa", "pa66": "pa", "nylon": "pa",
    "pom": "pom", "delrin": "pom", "acetal": "pom",
    "peek": "peek", "ps": "ps", "pmma": "pmma", "acrylic": "pmma", "tpu": "tpu",
}

TEXTURE_ADD = {"none": 0.0, "light": 1.0, "medium": 2.0, "heavy": 3.0}

CHECKLIST = [
    ("IM-01", "Nominal wall", "in material range, uniform (variation ≤ 25 %)"),
    ("IM-02", "Wall transitions", "gradual ≤ 1:3; no sudden thick-thin"),
    ("IM-03", "Draft angle", "≥ 1° smooth; +1–3° for texture"),
    ("IM-04", "Ribs", "thickness 0.5–0.6× wall; height ≤ 3× wall"),
    ("IM-05", "Bosses", "boss wall 0.6× wall; base fillet"),
    ("IM-06", "Corner radii", "inside R ≥ 0.5× wall"),
    ("IM-07", "Molded holes", "depth ≤ 3× Ø; along mold direction"),
    ("IM-08", "Undercuts", "avoid — each adds slider / lifter"),
    ("IM-09", "Flow length", "length ÷ wall ≤ material guide"),
    ("IM-10", "Shrinkage & tolerance", "tolerance ≥ shrink spread"),
    ("IM-11", "Texture & draft", "coarse texture needs more draft"),
    ("IM-12", "Threads / inserts", "brass insert or thread-forming boss"),
]


def _r(x, nd=2):
    return round(float(x), nd)


def _material(m):
    key = (m or "abs").strip().lower().replace("-", "")
    if key not in ALIASES:
        raise SystemExit(f"unknown material '{m}' (e.g. abs, pc, pc_abs, pp, pe, pa, pom, peek, ps, pmma, tpu)")
    return ALIASES[key]


# --------------------------------------------------------------------------
# Calculations
# --------------------------------------------------------------------------

def wall_check(material="abs", thickness=2.0, variation=None):
    mat = _material(material)
    d = MATERIALS[mat]
    lo, hi = d["wall"]
    warnings = []
    if thickness < lo:
        verdict = "thin"
        warnings.append(f"wall {thickness:g} mm is below the {mat} range {lo:g}–{hi:g} mm — short shot / fill risk")
    elif thickness > hi:
        verdict = "thick"
        warnings.append(f"wall {thickness:g} mm is above the {mat} range {lo:g}–{hi:g} mm — sink / warp / long cycle")
    else:
        verdict = "ok"
    if variation is not None and variation > 0.25:
        warnings.append(f"wall variation {variation*100:.0f}% > 25% — make the wall more uniform")
    return {
        "material": mat,
        "thickness_mm": _r(thickness),
        "recommended_range_mm": [lo, hi],
        "typical_wall_mm": d["typ"],
        "verdict": verdict,
        "warnings": warnings,
    }


def draft_check(depth, texture="none"):
    key = (texture or "none").strip().lower()
    if key not in TEXTURE_ADD:
        raise SystemExit("texture must be none / light / medium / heavy")
    base = 1.0 + 0.5 * max(0.0, (depth - 25.0) / 25.0)
    add = TEXTURE_ADD[key]
    rec = round(base + add, 1)
    return {
        "depth_mm": _r(depth, 1),
        "texture": key,
        "base_draft_deg": _r(base, 1),
        "texture_addition_deg": add,
        "recommended_draft_deg": rec,
        "warnings": ["0° draft on a deep wall — add draft or plan a slider"] if rec > 0 and depth >= 25 else [],
    }


def rib_check(wall, rib_t, height=None):
    if wall <= 0 or rib_t <= 0:
        raise SystemExit("wall and rib-thickness must be > 0")
    ratio = rib_t / wall
    warnings = []
    if ratio > 0.6:
        warnings.append(f"rib {rib_t:g} mm = {ratio:.2f}× wall — too thick, sink line risk (keep ≤ 0.6× = {0.6*wall:g} mm)")
    elif ratio < 0.4:
        warnings.append(f"rib {rib_t:g} mm = {ratio:.2f}× wall — thin rib may not fill / short shot")
    out = {
        "wall_mm": _r(wall),
        "rib_thickness_mm": _r(rib_t),
        "rib_to_wall_ratio": _r(ratio, 2),
        "recommended_rib_range_mm": [_r(0.5 * wall), _r(0.6 * wall)],
        "warnings": warnings,
    }
    if height is not None:
        h_ratio = height / wall
        out["height_mm"] = _r(height)
        out["height_to_wall_ratio"] = _r(h_ratio, 1)
        if h_ratio > 3.0:
            warnings.append(f"rib height {height:g} mm = {h_ratio:.1f}× wall — above 3× wall, make it a boss/wall")
    return out


def boss_check(wall, boss_wall):
    if wall <= 0 or boss_wall <= 0:
        raise SystemExit("inputs must be > 0")
    ratio = boss_wall / wall
    warnings = []
    if ratio > 0.7:
        warnings.append(f"boss wall {boss_wall:g} mm = {ratio:.2f}× wall — sink mark risk (keep 0.6× = {0.6*wall:g} mm)")
    return {
        "wall_mm": _r(wall),
        "boss_wall_mm": _r(boss_wall),
        "boss_to_wall_ratio": _r(ratio, 2),
        "recommended_boss_wall_mm": _r(0.6 * wall, 2),
        "warnings": warnings,
    }


def hole_check(dia, depth):
    if dia <= 0 or depth <= 0:
        raise SystemExit("dia and depth must be > 0")
    ratio = depth / dia
    if ratio > 3.0:
        verdict = "too deep"
        warnings = [f"hole depth/dia = {ratio:.1f} — > 3× breaks core pins; keep ≤ 2–3×D or drill after molding"]
    elif ratio > 2.0:
        verdict = "caution"
        warnings = [f"hole depth/dia = {ratio:.1f} — above 2×D, watch core-pin support"]
    else:
        verdict = "ok"
        warnings = []
    return {"dia_mm": _r(dia), "depth_mm": _r(depth), "ratio": _r(ratio, 1),
            "verdict": verdict, "warnings": warnings}


def flow_check(material, thickness, length):
    mat = _material(material)
    if thickness <= 0 or length <= 0:
        raise SystemExit("thickness and length must be > 0")
    limit = MATERIALS[mat]["flow"]
    ratio = length / thickness
    ok = ratio <= limit
    warnings = [] if ok else [
        f"flow length ÷ wall = {ratio:.0f} > {limit} guide for {mat} — "
        f"add a gate, thicken the wall, or use a higher-flow grade"]
    return {"material": mat, "thickness_mm": _r(thickness), "length_mm": _r(length),
            "ratio": _r(ratio, 0), "guide_max": limit, "verdict": "ok" if ok else "long flow",
            "warnings": warnings}


def shrink_check(material, dim, tol=None):
    mat = _material(material)
    if dim <= 0:
        raise SystemExit("dim must be > 0")
    lo, hi = MATERIALS[mat]["shrink"]
    low = dim * lo / 100.0
    high = dim * hi / 100.0
    spread = high - low
    warnings = []
    if tol is not None and tol < spread / 2.0:
        warnings.append(
            f"tolerance ±{tol:g} mm is tighter than the shrinkage spread ±{spread/2:.2f} mm "
            f"for {mat} — plan post-machining / sorting")
    return {
        "material": mat, "dimension_mm": _r(dim),
        "shrink_range_pct": [lo, hi],
        "shrink_allowance_mm": [_r(low, 2), _r(high, 2)],
        "spread_mm": _r(spread, 2),
        "warnings": warnings,
    }


def corner_check(wall, radius):
    if wall <= 0 or radius < 0:
        raise SystemExit("invalid input")
    rec = 0.5 * wall
    ok = radius >= rec
    return {
        "wall_mm": _r(wall), "inside_radius_mm": _r(radius, 2),
        "recommended_min_radius_mm": _r(rec, 2),
        "verdict": "ok" if ok else "too sharp",
        "warnings": [] if ok else [f"inside R{radius:g} < 0.5× wall ({rec:g} mm) — stress / fill risk"],
    }


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def _emit(args, payload, text):
    if getattr(args, "json", False):
        print(json.dumps(payload, indent=2))
    else:
        print(text)


def main(argv=None):
    p = argparse.ArgumentParser(prog="sinbo_injection_dfm.py",
                                description="Sinbo Precision — injection molding DFM calculators.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("wall", "nominal wall vs material range")
    s.add_argument("--material", default="abs")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--variation", type=float, default=None, help="wall variation fraction, e.g. 0.25")

    s = add("draft", "recommended draft angle by depth and texture")
    s.add_argument("--depth", type=float, required=True)
    s.add_argument("--texture", default="none")

    s = add("rib", "rib thickness and height checks")
    s.add_argument("--wall", type=float, required=True)
    s.add_argument("--rib-thickness", type=float, required=True)
    s.add_argument("--height", type=float, default=None)

    s = add("boss", "boss wall thickness check")
    s.add_argument("--wall", type=float, required=True)
    s.add_argument("--boss-wall", type=float, required=True)

    s = add("hole", "molded hole depth/dia")
    s.add_argument("--dia", type=float, required=True)
    s.add_argument("--depth", type=float, required=True)

    s = add("flow", "flow length ÷ wall vs material guide")
    s.add_argument("--material", default="abs")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--length", type=float, required=True)

    s = add("shrink", "shrinkage allowance and tolerance check")
    s.add_argument("--material", default="abs")
    s.add_argument("--dim", type=float, required=True)
    s.add_argument("--tol", type=float, default=None)

    s = add("corner", "inside corner radius vs wall")
    s.add_argument("--wall", type=float, required=True)
    s.add_argument("--radius", type=float, required=True)

    add("checklist", "print the 12-point quick screen")
    add("list", "dump all tables as JSON")

    args = p.parse_args(argv)

    if args.cmd == "wall":
        r = wall_check(args.material, args.thickness, args.variation)
        lines = [f"{r['material']} · wall {r['thickness_mm']:g} mm → {r['verdict'].upper()} "
                 f"(range {r['recommended_range_mm'][0]:g}–{r['recommended_range_mm'][1]:g}, "
                 f"typical {r['typical_wall_mm']:g})"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "draft":
        r = draft_check(args.depth, args.texture)
        lines = [f"depth {r['depth_mm']:g} mm · texture {r['texture']} → recommended draft "
                 f"{r['recommended_draft_deg']:g}° (base {r['base_draft_deg']:g}° + texture "
                 f"{r['texture_addition_deg']:g}°)"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "rib":
        r = rib_check(args.wall, args.rib_thickness, args.height)
        lines = [f"rib {r['rib_thickness_mm']:g} / wall {r['wall_mm']:g} = "
                 f"{r['rib_to_wall_ratio']:g} → aim {r['recommended_rib_range_mm'][0]:g}–"
                 f"{r['recommended_rib_range_mm'][1]:g} mm"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "boss":
        r = boss_check(args.wall, args.boss_wall)
        lines = [f"boss wall {r['boss_wall_mm']:g} / wall {r['wall_mm']:g} = "
                 f"{r['boss_to_wall_ratio']:g} → target {r['recommended_boss_wall_mm']:g} mm"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "hole":
        r = hole_check(args.dia, args.depth)
        lines = [f"Ø{r['dia_mm']:g} × {r['depth_mm']:g} deep → ratio {r['ratio']:g}× → {r['verdict'].upper()}"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "flow":
        r = flow_check(args.material, args.thickness, args.length)
        lines = [f"{r['material']} · {r['length_mm']:g} mm ÷ {r['thickness_mm']:g} mm = "
                 f"{r['ratio']:g} → {r['verdict'].upper()} (guide ≤ {r['guide_max']})"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "shrink":
        r = shrink_check(args.material, args.dim, args.tol)
        lines = [f"{r['material']} · {r['dimension_mm']:g} mm → shrink allowance "
                 f"{r['shrink_allowance_mm'][0]:g}–{r['shrink_allowance_mm'][1]:g} mm "
                 f"({r['shrink_range_pct'][0]:g}–{r['shrink_range_pct'][1]:g}%)"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "corner":
        r = corner_check(args.wall, args.radius)
        lines = [f"inside R{r['inside_radius_mm']:g} in wall {r['wall_mm']:g} → {r['verdict'].upper()} "
                 f"(recommended ≥ R{r['recommended_min_radius_mm']:g})"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "checklist":
        rows = [f"{i + 1:>2}. {rid:<7} {name:<24} {rule}"
                for i, (rid, name, rule) in enumerate(CHECKLIST)]
        _emit(args, [{"id": a, "check": b, "guideline": c} for a, b, c in CHECKLIST],
              "Sinbo injection molding quick screen\n" + "\n".join(rows))
        return 0

    if args.cmd == "list":
        print(json.dumps({"materials": MATERIALS, "texture_add_deg": TEXTURE_ADD}, indent=2))
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())