"""S2(i') refutation sweep: fibers of direct-extension lines over far-source
overlaps (promoted from scratch 2026-07-13, claude independent OP campaign).

FINDINGS (note 2026-07-13-0310-claude-s2iprime-refuted-ll-model.md):
  - S2(i') (note 2026-07-11-1900, corollary) HOLDS for overlaps 'L', 'RL'
    but is FALSE for the 'LL' far-source overlap (e=3): the direct fiber is
    NOT constant on the three far-classes (forced values {4,5,6,7,9}).
  - The direct fiber IS independent of the extension's internal senses
    (only length matters) — 1815's finding 4, re-verified.
  - The one-step direct fiber on 'LL' obeys the exact generator-poset model
    d1(E) = 2 + #{nonempty forcing-closed subsets of A(E)},
    A(E) = {j : all proper tails [z_i,z_j] (i>=2) lie in E}, with forcing
    j' => j (j' < j) active when [z_1,z_j] in E.  Verified on all 24 states.
  - The q=1 bilinear identity itself (note 2026-07-11-1815) remains TRUE on
    'LL' for all tested (k,m) <= (2,2) pairings.

Also writes data/op-invariance/s2iprime_fiber_sweep.json (set S2_WRITE=1).

Line = type-A quiver on vertices y_k .. y_1, z_1 .. z_e (extension of length k,
overlap of length e).  Divergence edge y_1 -> z_1 (DIRECT).  Overlap senses:
a string of e-1 letters over {R, L}: letter i gives edge z_i -> z_{i+1} (R)
or z_i <- z_{i+1} (L).  FAR-SOURCE means the edge at z_e points z_e -> z_{e-1},
i.e. the last letter is L.  Extension senses: string of k-1 letters for the
y-side edges (y_{i+1} -> y_i is 'D' (toward overlap), y_{i+1} <- y_i is 'U').

For each configuration: enumerate L_Q of the whole line over GF(2) via QPA
hom images + trace closure; compute the overlap system L_Q(ell) the same way;
fiber f(E) = #{C in L_Q(W) : C cap Int(ell) = E}.  Far-classes of E:
  - forced: E contains an interval [z_i, z_e] with i < e (far-reaching)
  - present: far-free and S_e = [z_e,z_e] in E
  - absent:  far-free and S_e not in E
Report whether f is constant on each class and whether
f(present) + f(absent) = 2 f(forced).
"""
from __future__ import annotations

import itertools
import sys
from collections import deque
from pathlib import Path

REPO_ROOT = Path("<local-path>")
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from subcat.qpa_closure import gap_program, parse_gap, closure_families  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


def line_arrows(nv, senses, names):
    """senses: list over gaps i=0..nv-2; True = i+1 -> i+2, False = reverse."""
    arrows = []
    for i, s in enumerate(senses):
        if s:
            arrows.append((names[i], i + 1, i + 2))
        else:
            arrows.append((names[i], i + 2, i + 1))
    return arrows


def enumerate_line(nv, senses):
    names = [f"a{i}" for i in range(nv - 1)]
    arrows = line_arrows(nv, senses, names)
    st, out = run_gap_program(gap_program(nv, arrows, [], want_ar=False), 300)
    assert st == "ok", out[-300:]
    dvs, _, _, _, _, img = parse_gap(out)
    n = len(dvs)
    dims = [sum(dvs[m]) for m in range(n)]
    LQ, _LS = closure_families(n, dims, img)
    # interval support of each module
    supp = {}
    for m, dv in dvs.items():
        vs = [i for i, d in enumerate(dv) if d]
        supp[m] = (min(vs), max(vs))  # 0-indexed vertices
    return LQ, supp, n


def run_config(k, ext_senses, e, ov_senses):
    """Vertices 1..k are y_k..y_1 (positions), k+1..k+e are z_1..z_e.
    Edge y_1 -> z_1 is direct.  ov_senses[i] True = z_{i+1} -> z_{i+2}."""
    nv = k + e
    senses = []
    # extension edges between y_{i+1}, y_i: position j=1..k-1 joins vertex j,j+1
    # vertex order: y_k = 1, ..., y_1 = k, z_1 = k+1, ..., z_e = k+e
    senses.extend(ext_senses)  # length k-1: True = vertex j -> j+1 (toward overlap)
    senses.append(True)  # divergence edge y_1 -> z_1 (DIRECT)
    senses.extend(ov_senses)  # overlap edges
    LQ_W, supp_W, n_W = enumerate_line(nv, senses)

    # overlap-only system: line on z_1..z_e with senses ov_senses
    LQ_l, supp_l, n_l = enumerate_line(e, list(ov_senses))

    # identify overlap intervals inside W: supported in vertices k..k+e-1 (0-idx)
    ov_lo = k  # 0-indexed vertex of z_1
    W_ov_modules = {m: s for m, s in supp_W.items() if s[0] >= ov_lo}
    # map W-module (a,b) -> ell-module with support (a-ov_lo, b-ov_lo)
    l_by_supp = {s: m for m, s in supp_l.items()}

    def trace_state(C):
        return frozenset(
            l_by_supp[(supp_W[m][0] - ov_lo, supp_W[m][1] - ov_lo)]
            for m in C
            if m in W_ov_modules
        )

    # far data in the ell system (0-indexed): far vertex = e-1
    def far_class(E):
        far_reaching = any(
            supp_l[m][1] == e - 1 and supp_l[m][0] < e - 1 for m in E
        )
        if far_reaching:
            return "forced"
        has_far_simple = any(supp_l[m] == (e - 1, e - 1) for m in E)
        return "present" if has_far_simple else "absent"

    fibers = {}
    for C in LQ_W:
        E = trace_state(C)
        fibers[E] = fibers.get(E, 0) + 1

    # check every overlap state is hit and states = LQ_l
    states = set(LQ_l)
    by_class = {"forced": set(), "present": set(), "absent": set()}
    missing = []
    for E in states:
        if E not in fibers:
            missing.append(E)
            continue
        by_class[far_class(E)].add(fibers[E])
    return fibers, by_class, missing, len(states)


def main():
    results = []
    # overlap senses: last letter must be L (far-source): edge z_{e-1}<-z_e
    # ov_senses[i]: True = z_{i+1} -> z_{i+2}; far-source: last = False
    import os
    e_range = tuple(int(x) for x in os.environ.get("S2_E", "2,3").split(","))
    for e in e_range:
        for ov in itertools.product([True, False], repeat=e - 1):
            if ov[-1]:  # far edge points z_{e-1} -> z_e : far-SINK, skip
                continue
            for k in (1, 2, 3):
                for ext in itertools.product([True, False], repeat=k - 1):
                    fib, bc, missing, nstates = run_config(k, list(ext), e, list(ov))
                    tag = (
                        f"e={e} ov={''.join('R' if s else 'L' for s in ov)} "
                        f"k={k} ext={''.join('D' if s else 'U' for s in ext)}"
                    )
                    const = all(len(v) <= 1 for v in bc.values())
                    vals = {c: sorted(v) for c, v in bc.items()}
                    mid = None
                    if const and all(len(v) == 1 for v in bc.values()):
                        a = vals["present"][0]
                        b = vals["absent"][0]
                        c = vals["forced"][0]
                        mid = (a + b == 2 * c)
                    results.append((tag, const, vals, mid, missing, nstates))
                    print(
                        f"{tag:34s} states={nstates:3d} const={const} "
                        f"vals={vals} midpoint={mid} missing={len(missing)}",
                        flush=True,
                    )
    bad = [r for r in results if not r[1] or r[3] is False]
    print("\nSUMMARY:", "all configs satisfy S2(i')" if not bad else f"{len(bad)} FAILURES")
    for r in bad:
        print("  FAIL:", r[0], r[2], r[3])

    # state-resolved 'LL' certificate table (e=3, k=1 direct) + model check
    table = ll_state_table()
    model_ok = all(v["f_dir_k1"] == v["model"] for v in table.values())
    print("LL generator-poset model check:", "PASS" if model_ok else "FAIL")

    if os.environ.get("S2_WRITE"):
        import json

        data = {
            "sweep": [
                {"config": t, "class_constant": c, "values": v,
                 "midpoint": m, "missing_states": len(mi), "states": ns}
                for (t, c, v, m, mi, ns) in results
            ],
            "ll_state_table": table,
            "ll_model_check": model_ok,
        }
        out = REPO_ROOT / "data" / "op-invariance" / "s2iprime_fiber_sweep.json"
        out.write_text(json.dumps(data, indent=2, default=str) + "\n")
        print("wrote", out)
    return 0 if model_ok else 1


def ll_state_table():
    """State-resolved 'LL' e=3, k=1 direct fibers with supports, plus the
    generator-poset model value for each state."""
    nv = 1 + 3
    senses = [True, False, False]  # y->z1, z2->z1, z3->z2
    LQ_W, supp_W, _ = enumerate_line(nv, senses)
    LQ_l, supp_l, _ = enumerate_line(3, [False, False])
    fibers = {}
    for C in LQ_W:
        E = frozenset(
            (supp_W[m][0] - 1, supp_W[m][1] - 1) for m in C if supp_W[m][0] >= 1
        )
        fibers[E] = fibers.get(E, 0) + 1

    def model_count(E):
        # available generators: j in {1,2,3}; j available iff all proper
        # tails [z_i,z_j], 2 <= i <= j, lie in E (0-indexed: (i-1, j-1))
        avail = set()
        for j in (1, 2, 3):
            if all((i - 1, j - 1) in E for i in range(2, j + 1)):
                avail.add(j)
        # forcing: if [z_1,z_j] in E then any chosen j' < j forces j
        forced_targets = {j for j in (2, 3) if (0, j - 1) in E}
        count = 0
        for size in range(1, 4):
            for S in itertools.combinations(sorted(avail), size):
                Sset = set(S)
                ok = True
                for j in forced_targets:
                    if j in avail and any(jp < j for jp in Sset) and j not in Sset:
                        ok = False
                        break
                if ok:
                    count += 1
        return 2 + count

    table = {}
    for E0 in LQ_l:
        E = frozenset(supp_l[m] for m in E0)
        far = (
            "forced"
            if any(hi == 2 and lo < 2 for (lo, hi) in E)
            else ("present" if (2, 2) in E else "absent")
        )
        key = "{" + ",".join(f"[{lo+1},{hi+1}]" for (lo, hi) in sorted(E)) + "}"
        table[key] = {
            "class": far,
            "f_dir_k1": fibers.get(E, 0),
            "model": model_count(E),
        }
    return table


if __name__ == "__main__":
    raise SystemExit(main())
