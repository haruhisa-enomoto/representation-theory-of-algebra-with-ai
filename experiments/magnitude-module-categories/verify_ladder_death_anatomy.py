#!/usr/bin/env python3
"""Death-level anatomy of thin gamma-pairs.

For each both-thin pair: at the common death level m, report
whether the rung W_{m-1} is injective (case D1) or the level-m
rung mesh exists (case D2); in D2, the mesh type at W_m and the
kernels of the epic lowers from I, I' (dual-radeq test: simple?).
"""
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
    "exc2", "<local-path>")
exc = importlib.util.module_from_spec(spec)
sys.modules["exc2"] = exc
spec.loader.exec_module(exc)

fixtures = {}
fixtures["D4"] = hereditary(["0", "1", "2", "3"],
                            [("1", "0", "a1"), ("2", "0", "a2"), ("3", "0", "a3")])
fixtures["D5"] = hereditary(["0", "1", "2", "3", "4"],
                            [("1", "0", "a1"), ("2", "0", "a2"), ("3", "0", "a3"), ("4", "3", "a4")])
fixtures["D6"] = hereditary(list("123456"),
                            [("1", "3", "a1"), ("2", "3", "a2"), ("4", "3", "a3"), ("5", "4", "a4"), ("6", "5", "a5")])
p4 = list(exc.connected_posets(4))
fixtures["inc4_5"] = exc.incidence_algebra(4, p4[5])
p5 = [r for r in exc.connected_posets(5) if exc.positive_definite_tits(5, r)]
for n in (4, 17, 18, 19):
    fixtures[f"inc5_{n}"] = exc.incidence_algebra(5, p5[n])
p6 = [r for r in exc.connected_posets(6) if exc.positive_definite_tits(6, r)]
for n in (20, 21, 28, 31, 32, 40, 69, 72, 73, 74, 75, 77, 78, 80):
    fixtures[f"inc6_{n}"] = exc.incidence_algebra(6, p6[n])

for tag, algebra in fixtures.items():
    result = knit_indecomposables(algebra, cap=800)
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
    for i, mod in enumerate(mods):
        if i in proj:
            continue
        left, right = value(mod.almost_split_sequence)
        meshinfo[i] = (left, right)
        alpha[i] = len(value(right.source).decompose())
        tauinv[identify(value(left.source))] = i
    slots = set()
    for z in proj:
        radz = value(mods[z].radical)
        if not value(radz.is_zero):
            for su in radz.decompose():
                slots.add(identify(su))

    for i, (left, right) in meshinfo.items():
        if alpha[i] != 3:
            continue
        lowers, uppers = mesh_arms(left, right)
        p = sum(1 for a in uppers if value(a.is_injective))
        q = sum(1 for b in lowers if value(b.is_injective))
        if (p, q) != (3, 3):
            continue
        cols = []
        for b, a in zip(lowers, uppers):
            midid = identify(value(b.source))
            cok = value(a.cokernel_projection().range)
            cols.append((midid, midid in proj and int(value(cok.dimension)) == 1))
        radeqs = [m for m, r in cols if r]
        clean = [m for m in radeqs
                 if m not in inj and m not in slots
                 and tauinv.get(m) is not None and tauinv[m] not in inj]
        if len(clean) < 2:
            continue
        P1, P2 = clean[0], clean[1]

        def climbline(pid):
            seq = [pid]
            cur = pid
            for _ in range(40):
                if cur in inj:
                    return seq, True
                j = tauinv.get(cur)
                if j is None or alpha[j] != 1:
                    return seq, False
                cur = j
                seq.append(cur)
            return seq, False

        L1, ok1 = climbline(P1)
        L2, ok2 = climbline(P2)
        if not (ok1 and ok2):
            continue
        m = len(L1) - 1
        # rung line: X = mesh end i, climb tauinv
        rung = [i]
        cur = i
        for _ in range(m + 1):
            j = tauinv.get(cur)
            if j is None:
                break
            rung.append(j)
            cur = j
        # rung[k] = tau^-k X; W_{m-1} = rung[m-1]
        w_prev = rung[m - 1] if len(rung) > m - 1 else None
        w_m = rung[m] if len(rung) > m else None
        if w_prev is None:
            print(f"{tag} mesh {i}: rung ladder too short")
            continue
        d1 = w_prev in inj
        line = f"{tag} mesh {i}: m={m} W(m-1)_inj={d1}"
        if not d1 and w_m is not None:
            lw, rw = meshinfo[w_m]
            lo2, up2 = mesh_arms(lw, rw)
            pt = sum(1 for a in up2 if value(a.is_injective))
            qt = sum(1 for b in lo2 if value(b.is_injective))
            kers = []
            for b in lo2:
                src = identify(value(b.source))
                if src in (L1[m], L2[m]):
                    ker = value(b.kernel_inclusion().source)
                    kers.append((int(value(ker.dimension)),
                                 bool(value(ker.is_simple))))
            line += f" mesh(W_m) type=({pt},{qt}) alpha={alpha[w_m]} inj_lower_kernels={kers}"
        elif not d1:
            line += " W_m missing"
        print(line)
