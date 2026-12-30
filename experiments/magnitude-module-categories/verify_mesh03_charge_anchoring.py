#!/usr/bin/env python3
"""Census: every lower charge of a (0,3) mesh is anchored (alpha = 1).

Claim 31 anchors NONSIMPLE mono charges (their mesh is a one-mesh).
The discriminator work of 2026-09-01 observed that at (0,3) meshes
even the SIMPLE lower charges are anchored — unlike at the
monochromatic (3,3)/(0,0) meshes, where the unanchored simple
charges are exactly the boundary leaks.  This script censuses the
law over closed strata: for every type-(0,3) mesh, every lower
cokernel has a one-middle mesh (alpha = 1) and is non-projective.

Consequence if the law holds: at any (0,3) mesh all three quotient
maps factor through the single arm W ->> C of the charge's
one-mesh, with kernel tau C — the common-W platform for Lemma B'.

Strata flags: --hered (hereditary D4-E8 + crowns s=1,2 + nonstd
m=3,4), --inc4 (all Tits-positive connected posets on 4 points),
--inc5 A B / --inc6 A B (poset index ranges [A,B) of the
Tits-positive connected 5-/6-posets, for time-capped splitting).

Exit 0 iff no violation was found in the strata scanned; prints
exact counts.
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
    "mesh03_exceptional",
    ROOT
    / "experiments/magnitude-module-categories/verify_exceptional_support_hall_diagnostics.py",
)


def hereditary(vertices, arrows):
    return qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(vertices, arrows))


def scan(tag, algebra, counts, violations, cap=800):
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

    mods_of = mods
    alpha = {}
    meshinfo = {}
    for i, mod in enumerate(mods):
        if mod.is_projective:
            continue
        left, right = value(mod.almost_split_sequence)
        alpha[i] = len(value(left.range).decompose())
        meshinfo[i] = (left, right)
    full_ns = "--full-ns" in sys.argv
    tauinv_alpha = {}
    if full_ns:
        for i in meshinfo:
            left, _r = meshinfo[i]
            tauinv_alpha[identify(value(left.source))] = alpha[i]
    for i, (left, right) in meshinfo.items():
        if alpha[i] != 3:
            continue
        lowers, uppers = mesh_arms(left, right)
        p = sum(1 for a in uppers if value(a.is_injective))
        q = sum(1 for b in lowers if value(b.is_injective))
        if full_ns:
            # (NS) in full: every monic lower cokernel anchored
            # (alpha = 1), every epic upper kernel co-anchored (the
            # mesh starting at it is a one-mesh), at EVERY
            # three-middle mesh type.
            for b in lowers:
                if not value(b.is_injective):
                    continue
                cid = identify(value(b.cokernel_projection().range))
                simple = bool(value(mods_of[cid].is_simple))
                counts[("lower", (p, q),
                        "simple" if simple else "nonsimple")] += 1
                if alpha.get(cid) != 1:
                    violations.append(
                        (tag, i, (p, q), "lower", cid, alpha.get(cid))
                    )
            for a in uppers:
                if not value(a.is_surjective):
                    continue
                kid = identify(value(a.kernel_inclusion().source))
                simple = bool(value(mods_of[kid].is_simple))
                counts[("upper", (p, q),
                        "simple" if simple else "nonsimple")] += 1
                if tauinv_alpha.get(kid) != 1:
                    violations.append(
                        (tag, i, (p, q), "upper", kid, tauinv_alpha.get(kid))
                    )
            continue
        if (p, q) != (0, 3):
            continue
        counts["meshes"] += 1
        for b in lowers:
            cok = value(b.cokernel_projection().range)
            cid = identify(cok)
            counts["charges"] += 1
            simple = bool(value(cok.is_simple))
            counts["simple" if simple else "nonsimple"] += 1
            if cid not in alpha:
                violations.append((tag, i, cid, "charge projective"))
            elif alpha[cid] != 1:
                violations.append((tag, i, cid, f"alpha={alpha[cid]}"))


def main() -> int:
    counts: Counter = Counter()
    violations: list = []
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
            "crown1": build_crown(1),
            "crown2": build_crown(2),
            "nonstd3": build(3, True),
            "nonstd4": build(4, True),
        }
        for tag, algebra in fixtures.items():
            scan(tag, algebra, counts, violations)
            algebras += 1
    if "--inc4" in sys.argv:
        for number, relation in enumerate(exceptional.connected_posets(4)):
            if not exceptional.positive_definite_tits(4, relation):
                continue
            scan(f"inc4_{number}", exceptional.incidence_algebra(4, relation),
                 counts, violations)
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
        print(f"tits-positive connected {size}-posets: {len(posets)}")
        for number in range(lo, min(hi, len(posets))):
            scan(
                f"inc{size}_{number}",
                exceptional.incidence_algebra(size, posets[number]),
                counts,
                violations,
            )
            algebras += 1
    if "--full-ns" in sys.argv:
        print(f"algebras={algebras}")
        for key, cnt in sorted(
            (k, c) for k, c in counts.items() if isinstance(k, tuple)
        ):
            print(f"  {key}: {cnt}")
        print("total arms:",
              sum(c for k, c in counts.items() if isinstance(k, tuple)))
    else:
        print(f"algebras={algebras} (0,3) meshes={counts['meshes']} "
              f"charges={counts['charges']} simple={counts['simple']} "
              f"nonsimple={counts['nonsimple']}")
    if violations:
        for row in violations:
            print("VIOLATION", row)
        return 1
    print("ALL ANCHORED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
