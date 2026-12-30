#!/usr/bin/env python3
"""Profile the shared ladder of case-(gamma) radeq pairs.

At a (3,3) mesh with two slot-free radeq columns P, P' (Claim 100
case gamma: both tau^- translates noninjective), the co-corridors
of P and P' climb the SAME rung modules tau^-k X with identical
dimension sequences p_k = p'_k (recursion p_{k+1} = x_k - p_k).
Each line dies at its first injective translate (levels m, m').

Measured per pair, climbing while both lines are alive and their
meshes stay one-meshes:
  - the level sequence (p_k, line-P injective?, line-P' injective?,
    one-mesh? for both);
  - death levels m, m' (first injective translate);
  - whether the tops gamma, gamma' appear as a line module
    (the D4 anchor mechanism gamma = tau^-m P);
  - socle equality soc tau^-k P = soc tau^-k P' at each level.

Strata flags as in the audit script.  Informational; exits 0.
"""

from __future__ import annotations

import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import importlib.util


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


import qpa  # noqa: E402
from ar_knitting_qpa import knit_indecomposables  # noqa: E402
from verify_nonstandard_magnitude import build, value  # noqa: E402
from verify_twist3_crown import build_crown, mesh_arms  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
exceptional = load(
    "ladder_exceptional",
    ROOT
    / "experiments/magnitude-module-categories/verify_exceptional_support_hall_diagnostics.py",
)


def hereditary(vertices, arrows):
    return qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(vertices, arrows))


def socle_dimvec(mod):
    return tuple(value(mod.socle).dimension_vector)


def scan(tag, algebra, lines, cap=800):
    result = knit_indecomposables(algebra, cap=cap)
    if not result.exhausted:
        lines.append(f"{tag}: knitting not exhausted")
        return
    mods = list(result.modules)
    by_dimvec = defaultdict(list)
    for idx, mod in enumerate(mods):
        by_dimvec[tuple(mod.dimension_vector)].append(idx)

    def identify(module):
        for idx in by_dimvec[tuple(module.dimension_vector)]:
            if module.isomorphism_to(mods[idx]) is not None:
                return idx
        raise RuntimeError("unidentified module")

    proj = {i for i, m in enumerate(mods) if bool(value(m.is_projective))}
    inj = {i for i, m in enumerate(mods) if bool(value(m.is_injective))}
    dims = [int(value(m.dimension)) for m in mods]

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

    slots = Counter()
    for z in proj:
        radz = value(mods[z].radical)
        if not value(radz.is_zero):
            for s in radz.decompose():
                slots[identify(s)] += 1

    def climb(pid):
        """Follow the line pid -> tau^- pid ... while one-meshes."""
        seq = []
        cur = pid
        for _ in range(40):
            if cur in inj:
                seq.append((cur, "INJ-END"))
                return seq, True
            j = tauinv.get(cur)
            if j is None:
                seq.append((cur, "NO-TAUINV"))
                return seq, False
            if alpha[j] != 1:
                seq.append((cur, f"BRANCH(alpha={alpha[j]})"))
                return seq, False
            seq.append((cur, "thin"))
            cur = j
        return seq, False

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
            radeq = midid in proj and int(value(cok.dimension)) == 1
            cols.append((midid, radeq, identify(cok) if radeq else None))
        radeqs = [(m, t) for m, r, t in cols if r]
        clean = [(m, t) for m, t in radeqs
                 if m not in inj and slots.get(m, 0) == 0
                 and tauinv.get(m) is not None
                 and tauinv[m] not in inj]
        if len(clean) < 2:
            continue
        for x in range(len(clean)):
            for y in range(x + 1, len(clean)):
                (m1, top1), (m2, top2) = clean[x], clean[y]
                seq1, end1 = climb(m1)
                seq2, end2 = climb(m2)
                len1 = len(seq1) - 1 if end1 else None
                len2 = len(seq2) - 1 if end2 else None
                line1 = [s for s, _ in seq1]
                line2 = [s for s, _ in seq2]
                def locate(t):
                    a = line1.index(t) if t in line1 else None
                    b = line2.index(t) if t in line2 else None
                    return (a, b)
                top1_on = locate(top1)
                top2_on = locate(top2)
                socs = []
                for k in range(1, min(len(line1), len(line2))):
                    socs.append(
                        socle_dimvec(mods[line1[k]])
                        == socle_dimvec(mods[line2[k]]))
                dims1 = [dims[s] for s in line1]
                dims2 = [dims[s] for s in line2]
                lines.append(
                    f"{tag} mesh={i}: m={len1}({seq1[-1][1]}) "
                    f"m'={len2}({seq2[-1][1]}) dims1={dims1} "
                    f"dims2={dims2} top1@(own,other)={top1_on} "
                    f"top2@(other,own)={top2_on[::-1]} socle_eq={socs}"
                )


def main() -> int:
    lines: list = []
    algebras = 0
    if "--hered" in sys.argv:
        fixtures = {
            "D4": hereditary(["0", "1", "2", "3"],
                             [("1", "0", "a1"), ("2", "0", "a2"), ("3", "0", "a3")]),
            "D4src": hereditary(["0", "1", "2", "3"],
                                [("0", "1", "a1"), ("0", "2", "a2"), ("0", "3", "a3")]),
            "D5": hereditary(["0", "1", "2", "3", "4"],
                             [("1", "0", "a1"), ("2", "0", "a2"), ("3", "0", "a3"), ("4", "3", "a4")]),
            "D6": hereditary(list("123456"),
                             [("1", "3", "a1"), ("2", "3", "a2"), ("4", "3", "a3"), ("5", "4", "a4"), ("6", "5", "a5")]),
            "E6": hereditary(list("123456"),
                             [("1", "2", "a1"), ("2", "3", "a2"), ("4", "3", "a3"), ("5", "4", "a4"), ("6", "3", "a5")]),
            "E7": hereditary(list("1234567"),
                             [("1", "2", "a1"), ("2", "3", "a2"), ("4", "3", "a3"), ("5", "4", "a4"), ("6", "5", "a5"), ("7", "3", "a6")]),
            "E8": hereditary(list("12345678"),
                             [("1", "2", "a1"), ("2", "3", "a2"), ("4", "3", "a3"), ("5", "4", "a4"), ("6", "5", "a5"), ("7", "6", "a6"), ("8", "3", "a7")]),
            "D7": hereditary(list("1234567"),
                             [("1", "3", "a1"), ("2", "3", "a2"), ("4", "3", "a3"), ("5", "4", "a4"), ("6", "5", "a5"), ("7", "6", "a6")]),
            "D8": hereditary(list("12345678"),
                             [("1", "3", "a1"), ("2", "3", "a2"), ("4", "3", "a3"), ("5", "4", "a4"), ("6", "5", "a5"), ("7", "6", "a6"), ("8", "7", "a7")]),
            "crown1": build_crown(1),
            "crown2": build_crown(2),
            "nonstd3": build(3, True),
            "nonstd4": build(4, True),
        }
        for tag, algebra in fixtures.items():
            scan(tag, algebra, lines)
            algebras += 1
    if "--inc4" in sys.argv:
        for number, relation in enumerate(exceptional.connected_posets(4)):
            if not exceptional.positive_definite_tits(4, relation):
                continue
            scan(f"inc4_{number}", exceptional.incidence_algebra(4, relation),
                 lines)
            algebras += 1
    for size in (5, 6):
        flag = f"--inc{size}"
        if flag not in sys.argv:
            continue
        pos = sys.argv.index(flag)
        lo, hi = int(sys.argv[pos + 1]), int(sys.argv[pos + 2])
        posets = [
            relation
            for relation in exceptional.connected_posets(size)
            if exceptional.positive_definite_tits(size, relation)
        ]
        for number in range(lo, min(hi, len(posets))):
            scan(f"inc{size}_{number}",
                 exceptional.incidence_algebra(size, posets[number]), lines)
            algebras += 1
    print(f"algebras={algebras}, gamma pairs profiled={len(lines)}")
    for ln in lines:
        print(" ", ln)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
