"""Verifier: a cotilting perpendicular category over a representation-finite
algebra with noncancellative Grothendieck monoid.

Witness.  Lambda is the Auslander algebra of k[x]/(x^3): quiver
1 <-> 2 <-> 3 with arrows a1: 1->2, b1: 2->1, a2: 2->3, b2: 3->2 and relations
a1*b1 = 0, b1*a1 = a2*b2 (paths in traversal order; QPA right modules).
E is the left perpendicular category of the simple module S_2,

    E = { Y : Ext^1(Y, S_2) = 0 = Ext^2(Y, S_2) }.

With N = P_3 / P_1 there are exact sequences 0 -> P_1 -> P_3 -> N -> 0 and
0 -> N -> P_3 -> I_1 -> 0 in E, and P_1, I_1 are nonisomorphic simple objects
of E with the same dimension vector.  The proof is in the thread note and is
field-independent; this program checks its finite inputs through QPA.

Checks, for each field:
 1. dim Lambda = 14, global dimension 2, P_3 is injective;
 2. AR knitting exhausts with 21 indecomposables (finite fields only);
 3. P_1 and I_1 are uniserial of length three, nonisomorphic, with equal
    dimension vectors;
 4. the two exact sequences, with N = P_3/P_1 isomorphic to the syzygy of I_1
    and the syzygy of N isomorphic to P_1;
 5. P_1, N, P_3, I_1 lie in E; the proper nonzero quotients of P_1 and of I_1
    do not;
 6. the indecomposables of E, its Ext-injective indecomposables U, and that
    U is a cotilting module of injective dimension two with perp U = E
    (finite fields only).
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
import sys
from datetime import datetime
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib" / "python"))

from subcat.qpa_lattice import enumerate_ind_by_knitting  # noqa: E402


def val(x):
    return x() if callable(x) else x


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def build(field):
    quiver = qpa.Quiver(
        ["1", "2", "3"],
        [("1", "2", "a1"), ("2", "1", "b1"), ("2", "3", "a2"), ("3", "2", "b2")],
    )
    path = qpa.PathAlgebra(field, quiver)
    a1, b1, a2, b2 = (path.generator(x) for x in ("a1", "b1", "a2", "b2"))
    return path.quotient_high_level([a1 * b1, b1 * a1 - a2 * b2])


def dimension_vector(module) -> list[int]:
    return [int(x) for x in val(module.dimension_vector)]


def direct_sum(modules):
    if len(modules) == 1:
        return modules[0]
    total = modules[0].direct_sum(list(modules))
    expected = [sum(col) for col in zip(*(dimension_vector(m) for m in modules))]
    check(dimension_vector(total) == expected, "direct sum has wrong dimension")
    return total


def ext_to(module, target) -> tuple[int, int]:
    """(dim Ext^1, dim Ext^2) into `target`; Ext^2(Y,-) = Ext^1(syzygy Y,-)."""
    first = module.ext1_dimension(target)
    if val(module.is_projective):
        return first, 0
    syzygy = val(module.first_syzygy)
    second = 0 if val(syzygy.is_zero) else syzygy.ext1_dimension(target)
    return first, second


def is_uniserial(module) -> bool:
    layers = val(module.radical_series)
    return all(sum(int(x) for x in layer) == 1 for layer in layers)


def exact_pair(sub, middle, quotient) -> bool:
    for hom in sub.hom_basis_to(middle):
        if val(hom.is_injective) and val(hom.cokernel).isomorphic_to(quotient):
            return True
    return False


def by_dimension(modules, vector):
    found = [m for m in modules if dimension_vector(m) == vector]
    check(len(found) == 1, f"expected one module of dimension {vector}")
    return found[0]


def verify(field, label: str, knit: bool) -> dict:
    algebra = build(field)
    record: dict = {"field": label}
    check(int(val(algebra.dimension)) == 14, "dim Lambda != 14")

    projectives = val(algebra.indecomposable_projectives)
    injectives = val(algebra.indecomposable_injectives)
    simples = val(algebra.simple_modules)
    p1 = by_dimension(projectives, [1, 1, 1])
    p2 = by_dimension(projectives, [1, 2, 2])
    p3 = by_dimension(projectives, [1, 2, 3])
    i1 = by_dimension(injectives, [1, 1, 1])
    s1 = by_dimension(simples, [1, 0, 0])
    s2 = by_dimension(simples, [0, 1, 0])
    s3 = by_dimension(simples, [0, 0, 1])
    check(bool(val(p3.is_injective)), "P_3 is not injective")
    for simple in simples:
        check(simple.projective_dimension(5) <= 2, "a simple has pd > 2")
    check(s1.projective_dimension(5) == 2, "pd S_1 != 2")
    record["global_dimension"] = 2

    if knit:
        indecomposables, complete = enumerate_ind_by_knitting(algebra, cap=60)
        check(complete and len(indecomposables) == 21, "knitting did not give 21")
        record["indecomposables"] = 21

    # 3
    check(is_uniserial(p1) and is_uniserial(i1), "P_1 or I_1 is not uniserial")
    check(dimension_vector(val(p1.top)) == [1, 0, 0], "top P_1")
    check(dimension_vector(val(i1.top)) == [0, 0, 1], "top I_1")
    check(not p1.isomorphic_to(i1), "P_1 = I_1")

    # 4
    inclusions = [h for h in p1.hom_basis_to(p3) if val(h.is_injective)]
    check(bool(inclusions), "P_1 does not embed in P_3")
    n_module = val(inclusions[0].cokernel)
    check(dimension_vector(n_module) == [0, 1, 2], "dim N")
    check(val(i1.first_syzygy).isomorphic_to(n_module), "syzygy I_1 != N")
    check(val(n_module.first_syzygy).isomorphic_to(p1), "syzygy N != P_1")
    check(exact_pair(p1, p3, n_module), "no 0 -> P_1 -> P_3 -> N -> 0")
    check(exact_pair(n_module, p3, i1), "no 0 -> N -> P_3 -> I_1 -> 0")
    record["conflations"] = [["P_1", "P_3", "N"], ["N", "P_3", "I_1"]]

    # 5
    def uniserial_quotients(module):
        socle_inclusion = val(module.socle_inclusion)
        first = val(socle_inclusion.cokernel)  # length two
        second = val(val(first.socle_inclusion).cokernel)  # length one
        return [first, second]

    inside = {"P_1": p1, "N": n_module, "P_3": p3, "I_1": i1}
    for name, module in inside.items():
        check(ext_to(module, s2) == (0, 0), f"{name} is not in E")
    outside = {}
    for name, module in (("P_1", p1), ("I_1", i1)):
        for quotient in uniserial_quotients(module):
            ext = ext_to(quotient, s2)
            check(ext != (0, 0), f"a proper quotient of {name} lies in E")
            outside[f"{name} quotient {dimension_vector(quotient)}"] = list(ext)
    record["quotients_outside_E"] = outside
    check(s3.ext1_dimension(s2) > 0, "Ext^1(S_3, S_2) = 0")

    record["common_dimension_vector"] = [1, 1, 1]
    if not knit:
        return record

    # 6 (needs the list of indecomposables; finite fields only)
    members = [m for m in indecomposables if ext_to(m, s2) == (0, 0)]
    record["E_dimension_vectors"] = sorted(dimension_vector(m) for m in members)
    check(len(members) == 9, f"E has {len(members)} indecomposables")
    ext_injective = [
        w for w in members if all(y.ext1_dimension(w) == 0 for y in members)
    ]
    record["U_dimension_vectors"] = sorted(dimension_vector(m) for m in ext_injective)
    check(len(ext_injective) == 3, "E does not have three Ext-injectives")
    cotilting = direct_sum(ext_injective)
    result = cotilting.cotilting(4)
    check(result is not None, "QPA does not accept U as cotilting")
    check(int(val(result.injective_dimension)) == 2, "id U != 2")
    perp_u = [m for m in indecomposables if ext_to(m, cotilting) == (0, 0)]
    check(len(perp_u) == 9, "perp U has a different size")
    for module in perp_u:
        check(any(module.isomorphic_to(m) for m in members), "perp U != E")
    record["cotilting_injective_dimension"] = 2
    return record


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--primes", type=int, nargs="*", default=[2, 3, 5])
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT
        / "data"
        / "grothendieck-monoid-cancellation"
        / "cotilting-perp-noncancellation.json",
    )
    args = parser.parse_args()
    records = [verify(qpa.Field.prime(p), f"GF({p})", knit=True) for p in args.primes]
    # QPA decomposes modules only over finite fields, so checks 2 and 6 are
    # skipped over the rationals.
    records.append(verify(qpa.Field.rational(), "Q", knit=False))
    payload = {
        "generated": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "qpa-rust " + importlib.metadata.version("qpa-rust"),
        "conventions": "right modules; paths in traversal order; vertices (1,2,3)",
        "algebra": "Auslander algebra of k[x]/(x^3): a1*b1 = 0, b1*a1 = a2*b2",
        "records": records,
        "status": "all checks passed",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
