#!/usr/bin/env python3
"""Test the cover-descent law at every radeq column.

Derived: for a radeq column (P, top gamma) at a (3,3) mesh X, the
cover q_P factors through the sibling translates, so either
(a) gamma's mesh has X as a middle (arrow X -> gamma), or
(b) Hom(tau^- S, gamma) != 0 for some other middle S of mesh(X)
    (noninjective), i.e. gamma in top tau^- S.
Scan all radeq columns over hered+inc4+inc5+inc6."""
import sys
from collections import defaultdict

sys.path.insert(0, "<local-path>")
sys.path.insert(0, "<local-path>")

import qpa
import importlib.util
from ar_knitting_qpa import knit_indecomposables
from verify_nonstandard_magnitude import build, value
from verify_twist3_crown import build_crown, mesh_arms


def hereditary(vertices, arrows):
    return qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(vertices, arrows))


spec = importlib.util.spec_from_file_location(
    "exc3", "<local-path>")
exc = importlib.util.module_from_spec(spec)
sys.modules["exc3"] = exc
spec.loader.exec_module(exc)

fixtures = {}
fixtures["D4"] = hereditary(["0", "1", "2", "3"],
                            [("1", "0", "a1"), ("2", "0", "a2"), ("3", "0", "a3")])
fixtures["D4src"] = hereditary(["0", "1", "2", "3"],
                               [("0", "1", "a1"), ("0", "2", "a2"), ("0", "3", "a3")])
fixtures["D5"] = hereditary(["0", "1", "2", "3", "4"],
                            [("1", "0", "a1"), ("2", "0", "a2"), ("3", "0", "a3"), ("4", "3", "a4")])
fixtures["D6"] = hereditary(list("123456"),
                            [("1", "3", "a1"), ("2", "3", "a2"), ("4", "3", "a3"), ("5", "4", "a4"), ("6", "5", "a5")])
fixtures["E6"] = hereditary(list("123456"),
                            [("1", "2", "a1"), ("2", "3", "a2"), ("4", "3", "a3"), ("5", "4", "a4"), ("6", "3", "a5")])
fixtures["E7"] = hereditary(list("1234567"),
                            [("1", "2", "a1"), ("2", "3", "a2"), ("4", "3", "a3"), ("5", "4", "a4"), ("6", "5", "a5"), ("7", "3", "a6")])
fixtures["E8"] = hereditary(list("12345678"),
                            [("1", "2", "a1"), ("2", "3", "a2"), ("4", "3", "a3"), ("5", "4", "a4"), ("6", "5", "a5"), ("7", "6", "a6"), ("8", "3", "a7")])
fixtures["crown1"] = build_crown(1)
fixtures["crown2"] = build_crown(2)
fixtures["nonstd3"] = build(3, True)
fixtures["nonstd4"] = build(4, True)
for number, relation in enumerate(exc.connected_posets(4)):
    if exc.positive_definite_tits(4, relation):
        fixtures[f"inc4_{number}"] = exc.incidence_algebra(4, relation)
p5 = [r for r in exc.connected_posets(5) if exc.positive_definite_tits(5, r)]
for n, r in enumerate(p5):
    fixtures[f"inc5_{n}"] = exc.incidence_algebra(5, r)
p6 = [r for r in exc.connected_posets(6) if exc.positive_definite_tits(6, r)]
for n, r in enumerate(p6):
    fixtures[f"inc6_{n}"] = exc.incidence_algebra(6, r)

total = 0
ok_a = ok_b = ok_both = bad = 0
bad_rows = []
for tag, algebra in fixtures.items():
    result = knit_indecomposables(algebra, cap=800)
    if not result.exhausted:
        continue
    mods = list(result.modules)
    by_dimvec = defaultdict(list)
    for idx, mod in enumerate(mods):
        by_dimvec[tuple(mod.dimension_vector)].append(idx)

    def identify(module):
        for idx in by_dimvec[tuple(module.dimension_vector)]:
            if module.isomorphism_to(mods[idx]) is not None:
                return idx
        raise RuntimeError

    proj = {i for i, m in enumerate(mods) if bool(value(m.is_projective))}
    inj = {i for i, m in enumerate(mods) if bool(value(m.is_injective))}
    meshinfo = {}
    alpha = {}
    tauinv = {}
    middles_of = {}
    for i, mod in enumerate(mods):
        if i in proj:
            continue
        left, right = value(mod.almost_split_sequence)
        meshinfo[i] = (left, right)
        mids = [identify(s) for s in value(right.source).decompose()]
        middles_of[i] = mids
        alpha[i] = len(mids)
        tauinv[identify(value(left.source))] = i

    for i in meshinfo:
        if alpha[i] != 3:
            continue
        left, right = meshinfo[i]
        lowers, uppers = mesh_arms(left, right)
        p = sum(1 for a in uppers if value(a.is_injective))
        q = sum(1 for b in lowers if value(b.is_injective))
        if (p, q) != (3, 3):
            continue
        cols = []
        for b, a in zip(lowers, uppers):
            midid = identify(value(b.source))
            cok = value(a.cokernel_projection().range)
            cols.append((midid, midid in proj and int(value(cok.dimension)) == 1,
                         identify(cok)))
        for midid, radeq, gid in cols:
            if not radeq:
                continue
            total += 1
            gmod = mods[gid]
            # (a) X a middle of gamma's mesh?
            a_holds = (gid in meshinfo) and (i in middles_of[gid])
            # (b) gamma in top tau^- S for some other middle S
            b_holds = False
            for sid, _r, _g in cols:
                if sid == midid or sid in inj:
                    continue
                ts = tauinv.get(sid)
                if ts is None:
                    continue
                if (mods[ts].hom_basis_to(gmod) or []):
                    b_holds = True
                    break
            if a_holds and b_holds:
                ok_both += 1
            elif a_holds:
                ok_a += 1
            elif b_holds:
                ok_b += 1
            else:
                bad += 1
                bad_rows.append((tag, i, midid, gid))
print(f"radeq columns: {total}; only-(a) {ok_a}; only-(b) {ok_b}; "
      f"both {ok_both}; NEITHER {bad}")
for r in bad_rows:
    print("VIOLATION:", r)
print("ALL OK" if not bad else "LAW FAILS")
