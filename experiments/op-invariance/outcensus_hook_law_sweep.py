"""Campaign: OUT-OF-CENSUS falsification test of the unconditional hook law
(checklist item 5): cyclic/self-injective algebras absent from the battery.

Algebras: preprojective A2, A3; Brauer star 3 edges (rad^L cyclic Nakayama
variants); k[x]/x^5, k[x]/x^6; commutative square with loop-ish; the
2-loop rad-square-zero local (rep-finite? k<x,y>/(x2,y2,xy,yx): special
biserial rep-finite, self-injective-ish).

For each: extract mesh, then test (a) hook law over all rooted 4-sets,
(b) tau-fixed vertices with non-tau-fixed 2-cycle partners,
(c) K4 = W4tot - D4tot and the reversal balances.
"""
from __future__ import annotations

import sys
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREV = HERE.parent / "fable-20260712-opweak"
sys.path[:0] = [str(HERE), str(PREV)]

from ar_mesh_extract import extract_mesh  # noqa: E402

CAP = 500

ALGS = {
    "preproj_A2": {
        "vertices": ["1", "2"],
        "arrows": [("a", "1", "2"), ("b", "2", "1")],
        "mono": [["a", "b"], ["b", "a"]],
        "bi": [],
    },
    "preproj_A3": {
        "vertices": ["1", "2", "3"],
        "arrows": [("a", "1", "2"), ("astar", "2", "1"),
                   ("b", "2", "3"), ("bstar", "3", "2")],
        # preprojective relations: a astar = 0 (at 1), bstar b = 0 (at 3),
        # astar a = b bstar?? QPA relation format in nonsb_op_test: mono =
        # zero monomial relations, bi = binomial relations [p, q] p = q.
        "mono": [["a", "astar"], ["bstar", "b"]],
        "bi": [[["astar", "a"], ["b", "bstar"]]],
    },
    "kx5": {
        "vertices": ["1"],
        "arrows": [("x", "1", "1")],
        "mono": [["x", "x", "x", "x", "x"]],
        "bi": [],
    },
    "kx6": {
        "vertices": ["1"],
        "arrows": [("x", "1", "1")],
        "mono": [["x", "x", "x", "x", "x", "x"]],
        "bi": [],
    },
    "nak3c4": {  # cyclic Nakayama 3 vertices rad^4
        "vertices": ["1", "2", "3"],
        "arrows": [("a", "1", "2"), ("b", "2", "3"), ("c", "3", "1")],
        "mono": [["a", "b", "c", "a"], ["b", "c", "a", "b"],
                 ["c", "a", "b", "c"]],
        "bi": [],
    },
    "nak4c3": {  # cyclic Nakayama 4 vertices rad^3
        "vertices": ["1", "2", "3", "4"],
        "arrows": [("a", "1", "2"), ("b", "2", "3"), ("c", "3", "4"),
                   ("d", "4", "1")],
        "mono": [["a", "b", "c"], ["b", "c", "d"], ["c", "d", "a"],
                 ["d", "a", "b"]],
        "bi": [],
    },
}


def sides(mesh):
    n = mesh["n"]
    # extract_mesh returns int-keyed dicts
    tau = dict(mesh["tau"])
    proj = dict(mesh["proj"])
    inj = dict(mesh["inj"])
    in_nb = {v: set(mesh["radp"].get(v, [])) if proj[v]
             else set(mesh["mid"].get(v, [])) for v in range(n)}
    out_nb = {v: set() for v in range(n)}
    for v, us in in_nb.items():
        for u in us:
            out_nb[u].add(v)
    tinv = {v: w for w, v in tau.items()}
    return n, proj, inj, tau, tinv, in_nb, out_nb


def killed(D, in_nb, marker, tau):
    Dset = set(D)
    lnb = {v: [u for u in in_nb[v] if u in Dset] for v in D}
    for w in D:
        y2, y1 = None, {i: (1 if i == w else 0) for i in D}
        cov, it = marker[w], 0
        while any(y1.values()) and not cov:
            if it >= CAP:
                return True
            nxt = {i: 0 for i in D}
            for v, cc in y1.items():
                for u in lnb[v]:
                    nxt[u] += cc
            if y2 is not None:
                for v, cc in y2.items():
                    tv = tau.get(v)
                    if tv is not None and tv in Dset and lnb[v]:
                        nxt[tv] -= cc
                nxt = {i: max(cc, 0) for i, cc in nxt.items()}
            y2, y1 = y1, nxt
            it += 1
            cov = any(marker[i] and cc > 0 for i, cc in y1.items())
        if not cov:
            return True
    return False


def rooted(D, in_nb, marker):
    Dset = set(D)
    reach = {w for w in D if marker[w]}
    grew = True
    while grew:
        grew = False
        for w in D:
            if w not in reach and any(x in reach for x in in_nb[w] if x in Dset):
                reach.add(w)
                grew = True
    return len(reach) == len(D)


def hooks(D, in_nb, marker, tau):
    Dset = set(D)
    m = 0
    for w in D:
        x = tau.get(w)
        if x is None or x not in Dset:
            continue
        inw = set(in_nb[w]) & Dset
        if len(inw) != 1:
            continue
        u = next(iter(inw))
        if u == x or marker[u]:
            continue
        if set(in_nb[u]) & Dset == {x}:
            m += 1
    return m


def main():
    for tag, cfg in ALGS.items():
        try:
            mesh = extract_mesh(cfg)
        except Exception as ex:
            print(f"{tag}: EXTRACT FAIL {ex}")
            continue
        n, proj, inj, tau, tinv, in_nb, out_nb = sides(mesh)
        # tau-fixed with non-fixed 2-cycle partner?
        weird = []
        for u, t in tau.items():
            if t != u:
                continue
            for v in in_nb[u]:
                if u in in_nb[v] and tau.get(v) != v:
                    weird.append((u, v))
        # hook law both sides
        viol = 0
        K4 = W = D2 = 0
        for D in combinations(range(n), 4):
            if not rooted(D, in_nb, proj):
                continue
            k = killed(D, in_nb, proj, tau)
            m = hooks(D, in_nb, proj, tau)
            if k != (m >= 1):
                viol += 1
                if viol <= 3:
                    print(f"  HOOK-LAW VIOLATION {tag} D={D} killed={k} m={m}")
            if k:
                K4 += 1
            W += m
            D2 += max(m - 1, 0)
        K4s = sum(1 for D in combinations(range(n), 4)
                  if rooted(D, out_nb, inj) and killed(D, out_nb, inj, tinv))
        print(f"{tag}: n={n} tau-fixed-weird={weird} hookviol={viol} "
              f"K4={K4} K4*={K4s} {'BAL' if K4 == K4s else 'UNBAL!!'} "
              f"W-D={W - D2}")


if __name__ == "__main__":
    main()
