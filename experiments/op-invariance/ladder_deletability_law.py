"""Verify the LADDER DELETABILITY LAW against ground-truth closure families.

Law (Iyama tau-categories, assembled in
threads/op-invariance/notes/2026-07-12-1725-claude-ladder-reading-answers.md):
a deleted set D of ind A has quotient-closed complement iff for every w in D
some deleted indecomposable projective P appears in some ladder item
theta_bar_n(w) of the factor tau-category (mod A)/[add(ind A \ D)]:

    theta_bar_0(w) = w,   theta_bar_1 = theta_bar,
    theta_bar_n = (theta_bar . theta_bar_{n-1} - tau_bar . theta_bar_{n-2})_+

with theta_bar(w) = internal AR in-neighbours of w (multiplicity as listed) and
tau_bar(w) = tau(w) if tau(w) is internal and theta_bar(w) != 0, else 0
([I4;1.4(2)] + [I3;7.2(2)]).  S-side dual: injective markers, out-neighbours,
tau^{-1}.

Scope: ALL 2^n deleted subsets, both sides, 16 battery algebras of
data/op-invariance/ladder_law_full_verification_v1.json (mesh data embedded
there; ground truth recomputed here from the Rust op_profile Horn dumps).

Run from repo root (about 10 minutes, dominated by the two n=18/19 posets):

    uv run python experiments/op-invariance/ladder_deletability_law.py

Optional: pass algebra tags to restrict, e.g. `... crossing A5_zigzag`.
"""
from __future__ import annotations

import glob
import json
import os
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "lib" / "python"))

from subcat.nonsb_op_test import profiles  # noqa: E402

DATA = REPO / "data/op-invariance/ladder_law_full_verification_v1.json"
CAP = 5000


def horn_rules(cfg, tag, workdir):
    """Run the profile engine with Horn dumps; return (n, fac_rules, sub_rules)."""
    prefix = Path(workdir) / f"horn_{tag}"
    for old in glob.glob(str(prefix) + "_*.horn"):
        os.remove(old)
    os.environ["OP_PROFILE_DUMP_PREFIX"] = str(prefix)
    try:
        pq, ps, err = profiles(cfg, want_sub=True, timeout=580)
    finally:
        del os.environ["OP_PROFILE_DUMP_PREFIX"]
    if pq is None:
        raise RuntimeError(f"{tag}: {err}")
    n = len(pq) - 1

    def parse(label):
        lines = Path(f"{prefix}_{label}_n{n}.horn").read_text().splitlines()
        assert lines[0].split()[0] == "OP_PROFILE_V1", lines[0]
        return [(int(m), int(t)) for t, m in
                (ln.split() for ln in lines[1:] if ln.strip())]

    return n, parse("FAC"), parse("SUB")


def closed_family(n, rules):
    """All closed masks of the Horn system via lattice BFS."""
    def close(X):
        C, changed = X, True
        while changed:
            changed = False
            for pm, t in rules:
                if not C & (1 << t) and pm & ~C == 0:
                    C |= 1 << t
                    changed = True
        return C

    bot = close(0)
    fam, stack = {bot}, [bot]
    while stack:
        C = stack.pop()
        for z in range(n):
            if not C & (1 << z):
                D = close(C | (1 << z))
                if D not in fam:
                    fam.add(D)
                    stack.append(D)
    return fam


def build_side(mesh, side):
    """(marker, neighbour-map, tau-link) for the Q-side or the dual S-side."""
    n = mesh["n"]
    tau = {int(k): v for k, v in mesh["tau"].items()}
    in_nb = {v: list(mesh["radp"][str(v)]) if mesh["proj"][str(v)]
             else list(mesh["mid"][str(v)]) for v in range(n)}
    if side == "Q":
        return {v: mesh["proj"][str(v)] for v in range(n)}, in_nb, tau
    out_nb = {v: [] for v in range(n)}
    for v, us in in_nb.items():
        for u in us:
            out_nb[u].append(v)
    return ({v: mesh["inj"][str(v)] for v in range(n)}, out_nb,
            {w: v for v, w in tau.items()})


def law(marker, nb, tlink, D):
    """Ladder deletability verdict for the deleted set D."""
    Dset = set(D)
    lnb = {v: [u for u in nb[v] if u in Dset] for v in D}
    for w in D:
        y2, y1 = None, {i: (1 if i == w else 0) for i in D}
        covered, n = marker[w], 0
        while any(y1.values()) and not covered:
            if n >= CAP:
                raise RuntimeError(f"ladder cap: D={D} w={w}")
            nxt = {i: 0 for i in D}
            for v, c in y1.items():
                for u in lnb[v]:
                    nxt[u] += c
            if y2 is not None:
                for v, c in y2.items():
                    t = tlink.get(v)
                    if t is not None and t in Dset and lnb[v]:
                        nxt[t] -= c
                nxt = {i: max(c, 0) for i, c in nxt.items()}
            y2, y1 = y1, nxt
            n += 1
            covered = any(marker[i] and c > 0 for i, c in y1.items())
        if not covered:
            return False
    return True


def main():
    data = json.loads(DATA.read_text())
    tags = sys.argv[1:] or list(data["mesh_data"].keys())
    print("Conventions:", data["conventions"])
    grand_ok = grand_bad = 0
    with tempfile.TemporaryDirectory() as workdir:
        for tag in tags:
            mesh = data["mesh_data"][tag]
            cfg = {k: [tuple(x) if isinstance(x, list) else x for x in v]
                   for k, v in data["algebra_configs"][tag].items()}
            n, rq, rs = horn_rules(cfg, tag, workdir)
            assert n == mesh["n"], (tag, n, mesh["n"])
            full = (1 << n) - 1
            for side, rules in (("Q", rq), ("S", rs)):
                fam = closed_family(n, rules)
                marker, nb, tlink = build_side(mesh, side)
                ok = bad = 0
                for mask in range(1 << n):
                    D = [v for v in range(n) if mask & (1 << v)]
                    truth = (full & ~mask) in fam
                    if law(marker, nb, tlink, D) == truth:
                        ok += 1
                    else:
                        bad += 1
                        if bad <= 3:
                            print(f"  MISS {tag} {side} D={tuple(D)} truth={truth}")
                grand_ok += ok
                grand_bad += bad
                print(f"{tag} n={n} side={side}: {ok}/{ok + bad} ok, {bad} miss")
    print(f"GRAND TOTAL: {grand_ok}/{grand_ok + grand_bad} correct, "
          f"{grand_bad} mismatches")


if __name__ == "__main__":
    main()
