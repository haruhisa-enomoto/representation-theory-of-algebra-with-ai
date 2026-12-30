"""Violation-swap pairing with defect data on the chirality controls.

Permanent record of the swap-avoid discovery chain
(`2026-07-16-123107`, `2026-07-16-130731`, `2026-07-16-131021`): for each
control it computes, for every `E` in `Q - S` and `F` in `S - Q`:

  - the mutual-violation swap candidates (`F = (E - X) + V`, `V = cl_S(E)
    - E`, `X = cl_Q(F) - F`, reciprocal);
  - the defect supports and radical DEPTHS of the second-syzygy defect
    generators (`Omega^2` of the coordinate quotient, both variances);
  - the pairing outcomes under three selection rules: none (raw swap),
    strong avoidance (partner disjoint from the full defect support), and
    swapped-part avoidance (`V cap covdef(E) = X cap contradef(F) =
    empty`).

Headline results reproduced by this script: the raw mutual swap is
ambiguous; STRONG avoidance yields the complete canonical bijection on
inward A3 (11/11 unique, injective) but wrongly rejects lollipop's
level-forced partners at kept-defect vertices; swapped-part avoidance
fixes lollipop's forced cases but reopens A3's ambiguity blocks.  The
correct general selection therefore requires the transport's layer
structure ([I3] section 6), for which the recorded defect depths are the
first datum.

Run at repository root:

    uv run python experiments/op-invariance/violation_swap_pairing.py
"""
from __future__ import annotations

from datetime import datetime
from itertools import combinations
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle  # noqa: E402
from subcat.qpa_closure import closure_families  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402
from subcat.auslander_category import (  # noqa: E402
    AuslanderCategory,
    FunctorModule,
    factoring_ideal_components,
    kernel_basis,
    module_dim,
    projective_cover_lifts,
    rref,
    submodule_radical,
    vec_apply,
)

OUT_JSON = ROOT / "data/op-invariance/violation_swap_pairing.json"
OUT_MD = ROOT / "results/op-invariance/violation_swap_pairing.md"
COMMAND = (
    "uv run python experiments/op-invariance/violation_swap_pairing.py"
)
CONVENTIONS = (
    "GF(2); zero-based QPA indecomposable indices; closure families from "
    "the direct-sum-safe trace/joint-kernel oracles; covariant modules "
    "detect submodule closure, contravariant quotient closure (claim 76); "
    "defect = top of Omega^2 of the coordinate quotient with radical "
    "depth of each generator in its cover; swap candidates and selection "
    "rules as in the module docstring; scope is exactly the listed fixed "
    "algebras over GF(2)"
)

CASE_NAMES = ["A3_zigzag", "lollipop_r3", "string_cycle_beta_delta",
              "D4_hereditary"]


def defect_data(cat: AuslanderCategory, e_set, cov: bool):
    """Defect generators of Omega^2(B_E) in the given variance:
    list of (vertex, radical depth); [] when the defect vanishes."""
    n = cat.n
    rest = [x for x in range(n) if x not in e_set]
    if not rest or not e_set:
        return []
    proj = FunctorModule(cat, cov, rest)
    k1 = factoring_ideal_components(cat, proj, e_set)
    lifts = projective_cover_lifts(proj, k1)
    if not lifts:
        return []
    cover = FunctorModule(cat, cov, [z for z, _ in lifts])
    ker = {}
    for y in range(n):
        rows = [0] * cover.amb_dim[y]
        for ci, (z, v) in enumerate(lifts):
            off, d = cover.block[y][ci]
            basis = cat.hom_basis(z, y) if cov else cat.hom_basis(y, z)
            for bi in range(d):
                act = proj.action_matrix(z, y, basis[bi])
                rows[off + bi] = vec_apply(v, act)
        ker[y] = rref(kernel_basis(rows, 0))
    if module_dim(ker) == 0:
        return []
    radpows = [
        {y: [1 << i for i in range(cover.amb_dim[y])] for y in range(n)}
    ]
    while True:
        nxt = submodule_radical(cover, radpows[-1])
        if module_dim(nxt) == 0:
            break
        radpows.append(nxt)
    rad_k = submodule_radical(cover, ker)
    out = []
    for z in range(n):
        have = list(rad_k[z])
        for v in ker[z]:
            red = v
            for b in have:
                red = min(red, red ^ b)
            if red:
                have = rref(have + [red])
                depth = 0
                for dpt in range(len(radpows)):
                    vv = v
                    for b in radpows[dpt][z]:
                        vv = min(vv, vv ^ b)
                    if vv == 0:
                        depth = dpt
                    else:
                        break
                out.append((z, depth))
    return out


def analyze(name: str) -> dict:
    cfg = FL1_CASES[name]
    st, out = run_gap_program(oracle_program(cfg), 580)
    if st != "ok":
        raise RuntimeError((name, out[-2000:]))
    p = parse_oracle(out)
    n = len(p["dimensions"])
    cat = AuslanderCategory(p)
    lq, ls = closure_families(n, p["dimensions"], p["images"])
    Qs = {frozenset(c) for c in lq}
    Ss = {frozenset(c) for c in ls}
    only_q = Qs - Ss
    only_s = Ss - Qs
    qm = sorted(sum(1 << i for i in c) for c in Qs)
    sm = sorted(sum(1 << i for i in c) for c in Ss)

    def clo(masks, e):
        seed = sum(1 << i for i in e)
        r = None
        for m in masks:
            if m & seed == seed:
                r = m if r is None else r & m
        return frozenset(i for i in range(n) if (r >> i) & 1)

    covdef = {e: defect_data(cat, e, True) for e in only_q}
    contradef = {f: defect_data(cat, f, False) for f in only_s}

    def swap_candidates(e):
        v = clo(sm, e) - e
        cands = []
        for x_tuple in combinations(sorted(e), len(v)):
            f = frozenset(set(e) - set(x_tuple)) | v
            if f not in only_s:
                continue
            if clo(qm, f) - f != frozenset(x_tuple):
                continue
            cands.append((frozenset(x_tuple), f))
        return v, cands

    def run_rule(rule):
        stats = {"unique": 0, "ambiguous": 0, "none": 0}
        images = {}
        for e in only_q:
            v, cands = swap_candidates(e)
            kept = []
            for x, f in cands:
                cd = frozenset(z for z, _ in covdef[e])
                fd = frozenset(z for z, _ in contradef[f])
                if rule == "strong" and ((f & cd) or (e & fd)):
                    continue
                if rule == "swapped" and ((v & cd) or (x & fd)):
                    continue
                kept.append(f)
            if len(kept) == 1:
                stats["unique"] += 1
                images[kept[0]] = images.get(kept[0], 0) + 1
            elif len(kept) > 1:
                stats["ambiguous"] += 1
            else:
                stats["none"] += 1
        injective = all(c == 1 for c in images.values())
        bijection = (
            stats["unique"] == len(only_q)
            and injective
            and len(images) == len(only_s)
        )
        return {
            "stats": stats,
            "injective": injective,
            "full_bijection": bijection,
        }

    record = {
        "n": n,
        "only_q": len(only_q),
        "only_s": len(only_s),
        "rules": {
            rule: run_rule(rule) for rule in ("raw", "strong", "swapped")
        },
        "defect_depths_q": {
            str(sorted(e)): covdef[e] for e in sorted(only_q, key=sorted)
        },
        "defect_depths_s": {
            str(sorted(f)): contradef[f]
            for f in sorted(only_s, key=sorted)
        },
    }
    return record


def main() -> None:
    results = {}
    for name in CASE_NAMES:
        results[name] = analyze(name)
        r = results[name]
        print(
            f"{name}: |Q-S|={r['only_q']} "
            + " ".join(
                f"{rule}:{r['rules'][rule]['stats']}"
                f"/bij={r['rules'][rule]['full_bijection']}"
                for rule in ("raw", "strong", "swapped")
            )
        )
    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "script": "experiments/op-invariance/violation_swap_pairing.py",
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "date": stamp,
        "results": results,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=1, sort_keys=True))
    lines = [
        "# Violation-swap pairing with defect data",
        "",
        f"Script: `{payload['script']}`",
        f"Command: `{COMMAND}`",
        f"Date: {stamp}",
        f"Conventions: {CONVENTIONS}",
        "",
        "| control | `|Q-S|` | rule | unique | ambiguous | none | "
        "injective | full bijection |",
        "|---|---:|---|---:|---:|---:|---|---|",
    ]
    for name in CASE_NAMES:
        r = results[name]
        for rule in ("raw", "strong", "swapped"):
            s = r["rules"][rule]
            lines.append(
                f"| {name} | {r['only_q']} | {rule} | "
                f"{s['stats']['unique']} | {s['stats']['ambiguous']} | "
                f"{s['stats']['none']} | {s['injective']} | "
                f"{s['full_bijection']} |"
            )
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
