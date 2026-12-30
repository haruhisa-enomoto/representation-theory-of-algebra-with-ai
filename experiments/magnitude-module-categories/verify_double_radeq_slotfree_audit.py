#!/usr/bin/env python3
"""Audit the slot-free double-radeq exclusion (Claim 100 candidate).

At a (3,3) mesh 0 -> R -> P + P' + B -> X -> 0 with radeq columns
(projective middle, simple upper cokernel), define slots(P) =
number of projectives Z with P a radical summand of Z.  Proved
chain under slots(P) = 0:

  alpha(tau^- P) = out(P) = 1 + slots(P) = 1,
  so 0 -> P -> X -> tau^- P -> 0 is almost split (exact), and
  B embeds in tau^- P ~ X/P with codimension 1.

Cases (alpha)/(beta) then show: TWO radeq columns, both slot-free,
with tau^- P or tau^- P' injective, force P ~ P' — impossible
(arrow multiplicity R -> P is 1).  This script audits:

  A. identity alpha(tau^- P) = 1 + slots(P) at every radeq column;
  B. exactness middle(mesh(tau^- P)) = X when slots(P) = 0;
  C. FORBIDDEN: a mesh with two slot-free radeq columns where at
     least one tau^- translate is injective (must have count 0,
     else the proof of cases (alpha)/(beta) is wrong);
  D. gamma-pair profile: for surviving pairs (both slot-free, both
     tau^- noninjective), record (B injective?, X injective?,
     slots(X), slots(tau^- P)) — the level-1 pincer predicts
     never (B inj & X noninj & slots(X)=0 & slots(tau^- P)=0).

Strata: --hered (D4..E8, crowns 1-2, nonstd 3-4), --inc4,
--inc5 A B, --inc6 A B.  Exit 0 iff no violation.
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
    "audit_exceptional",
    ROOT
    / "experiments/magnitude-module-categories/verify_exceptional_support_hall_diagnostics.py",
)


def hereditary(vertices, arrows):
    return qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(vertices, arrows))


def scan(tag, algebra, counts, violations, gamma_rows, cap=800):
    result = knit_indecomposables(algebra, cap=cap)
    if not result.exhausted:
        violations.append((tag, "knitting not exhausted"))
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

    for i, (left, right) in meshinfo.items():
        if alpha[i] != 3:
            continue
        lowers, uppers = mesh_arms(left, right)
        p = sum(1 for a in uppers if value(a.is_injective))
        q = sum(1 for b in lowers if value(b.is_injective))
        if (p, q) != (3, 3):
            continue
        counts["meshes33"] += 1
        cols = []
        for b, a in zip(lowers, uppers):
            midid = identify(value(b.source))
            cok = value(a.cokernel_projection().range)
            radeq = midid in proj and int(value(cok.dimension)) == 1
            cols.append((midid, radeq))
        radeq_ids = [m for m, r in cols if r]
        counts[("n_radeq", len(radeq_ids))] += 1
        if not radeq_ids:
            continue
        clean = []
        for midid in radeq_ids:
            counts["radeq_columns"] += 1
            if midid in inj:
                counts["radeq_projinj"] += 1
                continue
            j = tauinv.get(midid)
            sl = slots.get(midid, 0)
            aj = alpha.get(j)
            if aj != 1 + sl:
                violations.append((tag, i, midid, "identity", aj, sl))
                counts["identity_BAD"] += 1
            else:
                counts["identity_ok"] += 1
            if sl == 0:
                lj, rj = meshinfo[j]
                mid_ok = value(rj.source).isomorphism_to(mods[i]) is not None
                dim_ok = dims[j] == dims[i] - dims[midid]
                if not (mid_ok and dim_ok):
                    violations.append((tag, i, midid, "exactness",
                                       mid_ok, dim_ok))
                    counts["exactness_BAD"] += 1
                else:
                    counts["exactness_ok"] += 1
            clean.append((midid, sl, j in inj))
        for x in range(len(clean)):
            for y in range(x + 1, len(clean)):
                m1, s1, i1 = clean[x]
                m2, s2, i2 = clean[y]
                if s1 == 0 and s2 == 0 and (i1 or i2):
                    violations.append(
                        (tag, i, "FORBIDDEN", m1, m2, i1, i2))
                    counts["forbidden_pairs"] += 1
                elif s1 == 0 and s2 == 0:
                    counts["gamma_pairs"] += 1
                    b_ids = [m for m, r in cols if m not in (m1, m2)]
                    bid = b_ids[0] if len(b_ids) == 1 else None
                    gamma_rows.append(
                        (tag, i,
                         bid in inj if bid is not None else "AMBIG",
                         i in inj,
                         slots.get(i, 0),
                         slots.get(m1, 0) if False else slots.get(
                             tauinv.get(m1), 0),
                         slots.get(tauinv.get(m2), 0))
                    )
                else:
                    counts["slotted_pairs"] += 1


def main() -> int:
    counts: Counter = Counter()
    violations: list = []
    gamma_rows: list = []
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
            scan(tag, algebra, counts, violations, gamma_rows)
            algebras += 1
    if "--inc4" in sys.argv:
        for number, relation in enumerate(exceptional.connected_posets(4)):
            if not exceptional.positive_definite_tits(4, relation):
                continue
            scan(f"inc4_{number}", exceptional.incidence_algebra(4, relation),
                 counts, violations, gamma_rows)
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
            scan(
                f"inc{size}_{number}",
                exceptional.incidence_algebra(size, posets[number]),
                counts, violations, gamma_rows,
            )
            algebras += 1
    print(f"algebras={algebras}")
    for key, cnt in sorted(counts.items(), key=str):
        print(f"  {key}: {cnt}")
    if gamma_rows:
        print("gamma pairs (tag, mesh, B_inj, X_inj, slots_X, "
              "slots_tauinvP, slots_tauinvP2):")
        for row in gamma_rows:
            print(f"  {row}")
    for v in violations:
        print(f"VIOLATION: {v}")
    print("ALL OK" if not violations else "VIOLATIONS PRESENT")
    return 0 if not violations else 1


if __name__ == "__main__":
    raise SystemExit(main())
