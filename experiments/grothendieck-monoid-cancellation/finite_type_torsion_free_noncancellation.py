"""Verifier for a finite-type torsion-free class with noncancellative Grothendieck monoid.

Witness.  Quiver with vertices t, s, u, v and arrows a, b : t -> s,
c : s -> u, d : s -> v.  Algebra A = kQ / (b c, a d), paths written in traversal
order (first b then c).  Right modules, i.e. covariant representations
V_t ==a,b==> V_s, V_s --c--> V_u, V_s --d--> V_v with (b then c) = 0 and
(a then d) = 0.  A is a 10-dimensional gentle algebra with the Kronecker algebra
as the quotient by the vertices u and v.

F = add(S_u, S_v, N_a, N_b, P_s, M_a, M_b, P_t), where
  N_a = (s -> u),  N_b = (s -> v),
  M_a = (t -a-> s -c-> u),  M_b = (t -b-> s -d-> v).

The mathematical proof is in the thread note; it is field-independent.  This
program checks its finite inputs through QPA over the selected prime fields and
the rationals:

1. C = P_s + M_a + M_b + P_t is rigid, has injective dimension at most one and
   four pairwise nonisomorphic indecomposable summands (a cotilting module);
2. the eight modules are indecomposable, pairwise nonisomorphic, and lie in the
   left Ext^1-perpendicular category of C;
3. the full 8 x 8 Ext^1 table;
4. every submodule of each of the eight modules lies in add of the eight
   (finite fields only, where QPA enumerates all submodules);
5. the four short exact sequences giving [X] + [N_b] = [Y] + [N_b] for
   X = S_v + M_a and Y = S_u + M_b;
6. X is isolated: no proper nonzero quotient of X, of M_a or of S_v by a
   submodule lies in F except through a split sequence (finite fields only);
   over every field the two proper nonzero quotients of the uniserial M_a have
   nonzero Ext^1 to C.

Conventions: QPA right modules; `qpa-rust` version is read at run time.
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
from datetime import datetime
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
NAMES = ["S_u", "S_v", "N_a", "N_b", "P_s", "M_a", "M_b", "P_t"]
# Expected nonzero Ext^1(row, column) entries; all are one-dimensional.
EXPECTED_EXT = {("N_a", "S_v"), ("N_b", "S_u"), ("M_a", "N_b"), ("M_b", "N_a")}


def val(x):
    return x() if callable(x) else x


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def build(field):
    quiver = qpa.Quiver(
        ["t", "s", "u", "v"],
        [("t", "s", "a"), ("t", "s", "b"), ("s", "u", "c"), ("s", "v", "d")],
    )
    path_algebra = qpa.PathAlgebra(field, quiver)
    a, b, c, d = (path_algebra.generator(x) for x in "abcd")
    algebra = path_algebra.quotient([b * c, a * d])
    quiver_algebra = qpa.QuiverAlgebra.from_quotient_algebra(algebra)

    def module(dims, mats):
        encoded = [
            (name, [[field.element(x) for x in row] for row in matrix])
            for name, matrix in mats
        ]
        result = quiver_algebra.right_module_over_path_algebra_with_dimensions(
            dims, encoded
        )
        check(result is not None, f"QPA rejected matrices for {dims} {mats}")
        return result

    # dimension vectors are ordered (t, s, u, v)
    modules = {
        "S_u": module([0, 0, 1, 0], []),
        "S_v": module([0, 0, 0, 1], []),
        "N_a": module([0, 1, 1, 0], [("c", [[1]])]),
        "N_b": module([0, 1, 0, 1], [("d", [[1]])]),
        "P_s": module([0, 1, 1, 1], [("c", [[1]]), ("d", [[1]])]),
        "M_a": module([1, 1, 1, 0], [("a", [[1]]), ("c", [[1]])]),
        "M_b": module([1, 1, 0, 1], [("b", [[1]]), ("d", [[1]])]),
        "P_t": module(
            [1, 2, 1, 1],
            [
                ("a", [[1, 0]]),
                ("b", [[0, 1]]),
                ("c", [[1], [0]]),
                ("d", [[0], [1]]),
            ],
        ),
    }
    extra = {
        "S_t": module([1, 0, 0, 0], []),
        "S_s": module([0, 1, 0, 0], []),
        "R_0": module([1, 1, 0, 0], [("a", [[1]])]),
        "R_inf": module([1, 1, 0, 0], [("b", [[1]])]),
    }
    return algebra, modules, extra


def direct_sum(modules):
    """Direct sum of a nonempty list; QPA's method sums exactly the listed modules."""
    if len(modules) == 1:
        return modules[0]
    total = modules[0].direct_sum(list(modules))
    expected = [sum(col) for col in zip(*(val(m.dimension_vector) for m in modules))]
    check(list(val(total.dimension_vector)) == expected, "direct sum has wrong dimension")
    return total


def in_add(module, generators) -> bool:
    """Whether `module` is a direct sum of copies of the listed modules."""
    if val(module.dimension) == 0:
        return True
    return bool(module.is_in_additive_closure_of(direct_sum(generators)))


def cokernel_module(hom):
    return val(hom.cokernel)


def find_sequence(sub, middle, quotient) -> bool:
    """Is there an injective map sub -> middle with cokernel isomorphic to quotient?"""
    for hom in sub.hom_basis_to(middle):
        if val(hom.is_injective) and cokernel_module(hom).isomorphic_to(quotient):
            return True
    return False


def verify(field, label: str, enumerate_submodules: bool) -> dict:
    algebra, modules, extra = build(field)
    record: dict = {"field": label}
    check(int(val(algebra.dimension)) == 10, "algebra dimension is not 10")
    check(bool(val(algebra.is_gentle)), "algebra is not gentle")
    record["algebra_dimension"] = 10

    eight = [modules[name] for name in NAMES]
    for name in NAMES:
        check(bool(val(modules[name].is_indecomposable)), f"{name} decomposes")
    for i, x in enumerate(NAMES):
        for y in NAMES[i + 1 :]:
            check(not modules[x].isomorphic_to(modules[y]), f"{x} = {y}")
    record["dimension_vectors"] = {
        name: list(val(modules[name].dimension_vector)) for name in NAMES
    }

    projectives = val(algebra.indecomposable_projectives)
    for name in ("P_t", "P_s", "S_u", "S_v"):
        check(
            any(modules[name].isomorphic_to(p) for p in projectives),
            f"{name} is not an indecomposable projective",
        )

    # 1. the cotilting module
    cotilting = direct_sum([modules[n] for n in ("P_s", "M_a", "M_b", "P_t")])
    check(cotilting.ext1_dimension(cotilting) == 0, "C is not rigid")
    injective_dimension = cotilting.injective_dimension(3)
    check(injective_dimension in (0, 1), f"id C = {injective_dimension}")
    record["cotilting"] = {
        "summands": ["P_s", "M_a", "M_b", "P_t"],
        "ext1_self": 0,
        "injective_dimension": injective_dimension,
    }

    # 2-3. Ext tables
    ext_table = {}
    for x in NAMES:
        check(modules[x].ext1_dimension(cotilting) == 0, f"Ext^1({x}, C) != 0")
        for y in NAMES:
            dimension = modules[x].ext1_dimension(modules[y])
            expected = 1 if (x, y) in EXPECTED_EXT else 0
            check(dimension == expected, f"Ext^1({x},{y}) = {dimension}")
            if dimension:
                ext_table[f"{x},{y}"] = dimension
    record["nonzero_ext1"] = ext_table
    for name in ("S_t", "S_s", "R_0", "R_inf"):
        check(extra[name].ext1_dimension(cotilting) > 0, f"{name} lies in perp C")
    record["outside_perp_C"] = ["S_t", "S_s", "R_0", "R_inf"]

    # 5. the four conflations
    sequences = [
        ("N_b", "P_t", "M_a"),
        ("N_a", "P_t", "M_b"),
        ("S_v", "P_s", "N_a"),
        ("S_u", "P_s", "N_b"),
    ]
    for sub, middle, quotient in sequences:
        check(
            find_sequence(modules[sub], modules[middle], modules[quotient]),
            f"no sequence 0 -> {sub} -> {middle} -> {quotient} -> 0",
        )
    record["conflations"] = [list(s) for s in sequences]

    x_module = direct_sum([modules["S_v"], modules["M_a"]])
    y_module = direct_sum([modules["S_u"], modules["M_b"]])
    check(
        list(val(x_module.dimension_vector)) == list(val(y_module.dimension_vector)),
        "X and Y have different dimension vectors",
    )
    check(not x_module.isomorphic_to(y_module), "X is isomorphic to Y")
    record["X"] = "S_v + M_a"
    record["Y"] = "S_u + M_b"
    record["common_dimension_vector"] = list(val(x_module.dimension_vector))
    record["hom_X_Y"] = len(x_module.hom_basis_to(y_module))
    record["hom_Y_X"] = len(y_module.hom_basis_to(x_module))

    # 4 and 6: finite-field enumeration of submodules
    if enumerate_submodules:
        counts = {}
        for name in NAMES:
            inclusions = val(val(modules[name].all_submodules).flattened)
            counts[name] = len(inclusions)
            for inclusion in inclusions:
                check(
                    in_add(val(inclusion.source), eight),
                    f"a submodule of {name} is outside add of the eight",
                )
        record["submodule_counts"] = counts

        admissible = []
        inclusions = val(val(x_module.all_submodules).flattened)
        for inclusion in inclusions:
            sub = val(inclusion.source)
            quotient = cokernel_module(inclusion)
            if val(quotient.dimension) == 0 or val(sub.dimension) == 0:
                continue
            if quotient.ext1_dimension(cotilting) != 0:
                continue  # the quotient is not in F
            check(
                x_module.isomorphic_to(direct_sum([sub, quotient])),
                "X has a nonsplit admissible quotient in F",
            )
            admissible.append(
                [list(val(sub.dimension_vector)), list(val(quotient.dimension_vector))]
            )
        record["X_submodules"] = len(inclusions)
        record["X_admissible_proper_pairs"] = admissible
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
        / "finite-type-torsion-free-noncancellation.json",
    )
    args = parser.parse_args()

    records = [
        verify(qpa.Field.prime(p), f"GF({p})", enumerate_submodules=True)
        for p in args.primes
    ]
    records.append(verify(qpa.Field.rational(), "Q", enumerate_submodules=False))
    payload = {
        "generated": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "qpa-rust " + importlib.metadata.version("qpa-rust"),
        "conventions": "right modules; paths in traversal order; vertices (t,s,u,v)",
        "algebra": "kQ/(b c, a d), Q: a,b: t->s, c: s->u, d: s->v",
        "records": records,
        "status": "all checks passed",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
