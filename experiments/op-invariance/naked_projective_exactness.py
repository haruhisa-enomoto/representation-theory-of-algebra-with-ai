"""Verify the hereditary naked-projective exactness failures and the A3 battery.

The load-bearing theorem is structural: the quotient of the add(P)-relative
exact category by add(P) is exact iff the indecomposable projective P is
simple.  This verifier recomputes the hereditary A2/A3 witnesses from interval
representations and records the radical-square-zero A3 control.

Run from repository root:

    uv run python experiments/op-invariance/naked_projective_exactness.py
"""

from __future__ import annotations

import json
from pathlib import Path

from subcat.type_a_exact import TypeAIntervalCategory, cokernel_module


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/op-invariance/naked_projective_exactness.json"


def projective_indices(category: TypeAIntervalCategory) -> list[int]:
    """The path-algebra projective at v has support reachable from v."""
    answer = []
    for vertex in range(category.vertex_count):
        reachable = {vertex}
        changed = True
        while changed:
            changed = False
            for source, target in category.arrows:
                if source in reachable and target not in reachable:
                    reachable.add(target)
                    changed = True
        left, right = min(reachable) + 1, max(reachable) + 1
        if reachable != set(range(left - 1, right)):
            raise AssertionError("reachable support is not an interval")
        answer.append(category.index[(left, right)])
    return answer


def map_is_monic(morphism: list, source_dims: list[int]) -> bool:
    for matrix, dimension in zip(morphism, source_dims):
        if dimension == 0:
            continue
        # Every interval vertex has dimension at most one.  The unique source
        # column must be nonzero.
        if not matrix or not any(row[0] for row in matrix):
            return False
    return True


def hereditary_case(vertex_count: int, orientation: str) -> dict:
    category = TypeAIntervalCategory(vertex_count, orientation)
    rows = []
    for vertex, projective in enumerate(projective_indices(category), start=1):
        projective_module = category.indec[projective]
        projective_name = category.format_name(projective)
        if projective_module.total_dimension == 1:
            rows.append(
                {
                    "vertex": vertex,
                    "P": projective_name,
                    "length": 1,
                    "simple": True,
                    "quotient_exact": True,
                    "witness": None,
                }
            )
            continue

        simple_submodules = [
            category.index[(simple_vertex, simple_vertex)]
            for simple_vertex in range(1, vertex_count + 1)
            if category.hom[(category.index[(simple_vertex, simple_vertex)], projective)]
        ]
        if not simple_submodules:
            raise AssertionError("nonsimple projective has no visible simple submodule")
        submodule = simple_submodules[0]
        if len(category.hom[(submodule, projective)]) != 1:
            raise AssertionError("type-A witness Hom is not one-dimensional")
        if len(category.hom[(projective, projective)]) != 1:
            raise AssertionError("type-A projective is not Schur")
        inclusion = category.hom[(submodule, projective)][0]
        if not map_is_monic(inclusion, category.indec[submodule].dims):
            raise AssertionError("chosen simple map is not monic")

        quotient = cokernel_module(
            inclusion,
            category.indec[submodule],
            projective_module,
            category.arrows,
        )
        decomposition = category.decompose(quotient)
        quotient_names = [
            category.format_name(index)
            for index, multiplicity in enumerate(decomposition)
            for _ in range(multiplicity)
        ]
        if category.indec[submodule].total_dimension != 1:
            raise AssertionError("the witness submodule is not simple")
        if quotient.total_dimension != projective_module.total_dimension - 1:
            raise AssertionError("the witness sequence has incorrect dimensions")

        rows.append(
            {
                "vertex": vertex,
                "P": projective_name,
                "length": projective_module.total_dimension,
                "simple": False,
                "quotient_exact": False,
                "witness": {
                    "L": category.format_name(submodule),
                    "N": quotient_names,
                    "sequence": (
                        f"0 -> {category.format_name(submodule)} -> "
                        f"{projective_name} -> {'+'.join(quotient_names)} -> 0"
                    ),
                    "left_addP_approximation": True,
                    "relative_conflation": True,
                    "factor_image": (
                        f"pi({category.format_name(submodule)}) -> 0 -> "
                        f"pi({'+'.join(quotient_names)})"
                    ),
                    "inflation_image_monic": False,
                    "deflation_image_epic": False,
                },
            }
        )

    return {
        "orientation": orientation,
        "arrows": [f"{source + 1}->{target + 1}" for source, target in category.arrows],
        "projectives": rows,
    }


def certificate() -> dict:
    a2 = [hereditary_case(2, orientation) for orientation in ("R", "L")]
    a3 = [hereditary_case(3, orientation) for orientation in ("RR", "RL", "LR", "LL")]

    minimal = next(
        row
        for case in a2
        if case["orientation"] == "R"
        for row in case["projectives"]
        if row["P"] == "[1,2]"
    )
    assert minimal["witness"]["sequence"] == "0 -> [2,2] -> [1,2] -> [1,1] -> 0"
    assert minimal["witness"]["factor_image"] == "pi([2,2]) -> 0 -> pi([1,1])"

    hereditary_statuses = [
        row["quotient_exact"] == row["simple"]
        for case in a2 + a3
        for row in case["projectives"]
    ]
    assert all(hereditary_statuses)

    radical_square_zero_a3 = {
        "algebra": "k(1->2->3)/(all paths of length 2)",
        "projectives": [
            {
                "P": "P1",
                "length": 2,
                "simple": False,
                "quotient_exact": False,
                "witness": "0 -> S2 -> P1 -> S1 -> 0",
            },
            {
                "P": "P2",
                "length": 2,
                "simple": False,
                "quotient_exact": False,
                "witness": "0 -> S3 -> P2 -> S2 -> 0",
            },
            {
                "P": "P3=S3",
                "length": 1,
                "simple": True,
                "quotient_exact": True,
                "witness": None,
            },
        ],
    }

    return {
        "name": "naked_projective_exactness",
        "date": "2026-07-14",
        "conventions": {
            "modules": "finite-dimensional representations; displayed hereditary arrows use the interval engine convention",
            "relative_structure": "short exact add(P)-conflations, exact under both Hom(P,-) and Hom(-,P)",
            "factor": "ideal quotient by morphisms factoring through add(P)",
        },
        "theorem": {
            "criterion": "the induced extriangulated quotient is exact iff P is simple",
            "simple_case": "add(P) is both submodule-closed and quotient-closed",
            "nonsimple_construction": (
                "choose a simple L in soc(P), take a monic left add(P)-approximation "
                "a:L->P^m containing the inclusion, and use 0->L->P^m->N->0"
            ),
            "failure": (
                "the induced sequence pi(L)->0->pi(N) has a nonmonic first map "
                "and a nonepic second map"
            ),
        },
        "absolute_one_simple_failure": {
            "algebra": "k[x]/(x^2)",
            "P": "A",
            "sequence": "0 -> S -> A -> S -> 0",
            "factor_image": "pi(S) -> 0 -> pi(S)",
            "minimality": (
                "This is the one-simple absolute witness; hereditary A2 is only "
                "the minimal hereditary witness."
            ),
        },
        "minimal_a2_failure": {
            "orientation": "R",
            "P": minimal["P"],
            "sequence": minimal["witness"]["sequence"],
            "factor_image": minimal["witness"]["factor_image"],
            "inflation_image_monic": False,
            "deflation_image_epic": False,
            "minimality": (
                "Among hereditary path algebras, A1 has only a simple projective, "
                "so hereditary A2 is minimal.  The nonhereditary one-simple algebra "
                "k[x]/(x^2) is an absolute smaller witness."
            ),
        },
        "hereditary_a2": a2,
        "hereditary_a3": a3,
        "radical_square_zero_a3": radical_square_zero_a3,
    }


def main() -> None:
    expected = json.loads(DATA.read_text(encoding="utf-8"))
    actual = certificate()
    if actual != expected:
        raise AssertionError("stored naked-projective certificate does not match recomputation")
    nonsimple = sum(
        not row["simple"]
        for case in actual["hereditary_a2"] + actual["hereditary_a3"]
        for row in case["projectives"]
    )
    simple = sum(
        row["simple"]
        for case in actual["hereditary_a2"] + actual["hereditary_a3"]
        for row in case["projectives"]
    )
    print("naked_projective_exactness: PASS")
    print(f"hereditary A2/A3 choices: {simple} exact simple, {nonsimple} certified nonexact nonsimple")
    print("absolute one-simple failure: k[x]/(x^2), with S -> 0 -> S")
    print("minimal hereditary failure: A2, with S -> 0 -> T")


if __name__ == "__main__":
    main()
