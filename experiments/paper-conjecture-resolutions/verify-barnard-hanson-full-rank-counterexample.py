#!/usr/bin/env python3
"""Verify the Barnard--Hanson full-rank semibrick-pair counterexample.

The verifier reconstructs the radical-square-zero diamond algebra and its
complete finite right-module category, enumerates all support-tau-tilting
states and their two-term simple-minded collections, and checks that the
certified full-rank semibrick pair is the unique full-rank pair not among
those collections.
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
from typing import Any

import qpa


DEFAULT_CERTIFICATE = Path(
    "data/paper-conjecture-resolutions/barnard-hanson-full-rank-counterexample.json"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def field_from_record(record: dict[str, Any]):
    if record["kind"] == "rational":
        return qpa.Field.rational()
    if record["kind"] == "prime":
        return qpa.Field.prime(int(record["characteristic"]))
    raise AssertionError(f"unsupported field: {record}")


def build_algebra(field: Any, presentation: dict[str, Any]):
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            presentation["vertices"],
            [tuple(arrow) for arrow in presentation["arrows"]],
        ),
    )
    relations = []
    for word in presentation["monomial_relations"]:
        relation = parent.generator(word[0])
        for arrow in word[1:]:
            relation = relation * parent.generator(arrow)
        relations.append(relation)
    return parent.quotient(relations)


def module_signature(module: Any) -> tuple[tuple[int, ...], ...]:
    return (
        tuple(int(value) for value in module.dimension_vector),
        tuple(int(value) for value in module.top().dimension_vector),
        tuple(int(value) for value in module.socle().dimension_vector),
    )


def hom_dimension(source: Any, target: Any) -> int:
    basis = source.hom_basis_to(target)
    require(basis is not None, "QPA Hom computation failed")
    return len(basis)


def direct_sum(modules: list[Any]):
    require(bool(modules), "empty direct sum")
    if len(modules) == 1:
        return modules[0]
    result = qpa.MatrixModule.direct_sum(modules)
    require(result is not None, "QPA returned an empty direct sum")
    return result


def class_index(modules: list[Any], candidate: Any) -> int | None:
    for index, module in enumerate(modules):
        if module.dimension_vector == candidate.dimension_vector and module.isomorphic_to(candidate):
            return index
    return None


def irreducible_neighbors(module: Any) -> list[Any]:
    def arrows(method: str) -> list[Any]:
        try:
            return getattr(module, method)()
        except qpa.InvalidInputError as error:
            if "decompose a zero map source" in str(error):
                return []
            raise

    neighbors = [
        morphism.source for morphism in arrows("irreducible_morphisms_ending_in")
    ]
    neighbors.extend(
        morphism.range for morphism in arrows("irreducible_morphisms_starting_in")
    )
    for method in ("d_tr", "tr_d"):
        translated = getattr(module, method)()
        if translated is not None and not translated.is_zero:
            neighbors.extend(translated.decompose())
    return neighbors


def knit_catalog(algebra: Any) -> list[Any]:
    modules = []
    for family in (
        algebra.indecomposable_projectives(),
        algebra.indecomposable_injectives(),
        algebra.simple_modules(),
    ):
        for module in family:
            if class_index(modules, module) is None:
                modules.append(module)
    cursor = 0
    while cursor < len(modules):
        for candidate in irreducible_neighbors(modules[cursor]):
            if class_index(modules, candidate) is None:
                modules.append(candidate)
                require(len(modules) <= 10, "AR knitting exceeded the certificate")
        cursor += 1
    return modules


def support_tau_tilting_states(algebra: Any, modules: list[Any]):
    projectives = algebra.indecomposable_projectives()
    rank = len(projectives)
    states = []
    for module_count in range(rank + 1):
        for indices in itertools.combinations(range(len(modules)), module_count):
            module_sum = direct_sum([modules[index] for index in indices]) if indices else None
            if module_sum is not None and not module_sum.is_tau_rigid:
                continue
            for shifted in itertools.combinations(range(rank), rank - module_count):
                if module_sum is not None and any(
                    hom_dimension(projectives[vertex], module_sum) != 0
                    for vertex in shifted
                ):
                    continue
                states.append({"modules": frozenset(indices), "shifted": frozenset(shifted)})
    return projectives, states


def fac_memberships(projectives: list[Any], states: list[dict[str, Any]], modules: list[Any]):
    memberships = []
    for state in states:
        if not state["modules"]:
            memberships.append(frozenset())
            continue
        module_sum = direct_sum([modules[index] for index in state["modules"]])
        tau_module = module_sum.d_tr()
        memberships.append(
            frozenset(
                index
                for index, module in enumerate(modules)
                if not any(
                    hom_dimension(projectives[vertex], module) != 0
                    for vertex in state["shifted"]
                )
                and hom_dimension(module, tau_module) == 0
            )
        )
    require(len(set(memberships)) == len(states), "duplicate Fac classes")
    return memberships


def hasse_edges(memberships: list[frozenset[int]]) -> set[tuple[int, int]]:
    return {
        (top, bottom)
        for top, top_members in enumerate(memberships)
        for bottom, bottom_members in enumerate(memberships)
        if top_members > bottom_members
        and not any(
            top_members > middle_members > bottom_members
            for middle_members in memberships
        )
    }


def verify_field(certificate: dict[str, Any], field_record: dict[str, Any]) -> dict[str, Any]:
    field_name = field_record["name"]
    expected = certificate["expected"]
    algebra = build_algebra(field_from_record(field_record), certificate["presentation"])
    basis = algebra.canonical_basis()
    require(basis is not None and len(basis) == expected["algebra_dimension"], f"{field_name}: algebra dimension")
    require(algebra.finite_type_decision().value is True, f"{field_name}: finite type")

    modules = [
        algebra.module_from_integer_matrices(record["dimension"], list(record["maps"].items()))
        for record in certificate["module_catalog"]
    ]
    require(len(modules) == expected["indecomposable_modules"], f"{field_name}: catalog size")
    require(len({module_signature(module) for module in modules}) == len(modules), f"{field_name}: signatures")
    require(
        all(module.endomorphism_algebra().dimension - len(module.endomorphism_algebra().radical_basis_matrices) == 1 for module in modules),
        f"{field_name}: indecomposability",
    )
    if field_record["ar_knitting"]:
        knitted = knit_catalog(algebra)
        require(len(knitted) == len(modules), f"{field_name}: AR catalog size")
        require(all(class_index(modules, item) is not None for item in knitted), f"{field_name}: AR completeness")

    hom = [[hom_dimension(left, right) for right in modules] for left in modules]
    ext1 = [[left.ext1(right).dimension for right in modules] for left in modules]
    bricks = [index for index in range(len(modules)) if hom[index][index] == 1]
    require(len(bricks) == len(modules), f"{field_name}: every indecomposable should be a brick")
    projectives, states = support_tau_tilting_states(algebra, modules)
    require(len(states) == expected["support_tau_tilting_states"], f"{field_name}: state count")
    memberships = fac_memberships(projectives, states, modules)
    edges = hasse_edges(memberships)

    labels = {}
    for top, bottom in edges:
        candidates = [
            brick
            for brick in bricks
            if brick in memberships[top]
            and all(hom[member][brick] == 0 for member in memberships[bottom])
        ]
        require(len(candidates) == 1, f"{field_name}: cover label")
        labels[(top, bottom)] = candidates[0]
    smcs = set()
    for state in range(len(states)):
        down = frozenset(labels[edge] for edge in edges if edge[0] == state)
        up = frozenset(labels[edge] for edge in edges if edge[1] == state)
        require(len(down) + len(up) == 4, f"{field_name}: SMC rank")
        smcs.add((down, up))
    require(len(smcs) == len(states), f"{field_name}: SMC count")

    semibricks = {}
    for size in range(5):
        semibricks[size] = [
            frozenset(subset)
            for subset in itertools.combinations(bricks, size)
            if all(
                hom[left][right] == hom[right][left] == 0
                for left, right in itertools.combinations(subset, 2)
            )
        ]
    pairs = []
    non_smc = []
    for d_size in range(5):
        for down in semibricks[d_size]:
            for up in semibricks[4 - d_size]:
                if down & up:
                    continue
                if not all(hom[d][u] == 0 and ext1[d][u] == 0 for d in down for u in up):
                    continue
                pairs.append((down, up))
                if (down, up) not in smcs:
                    non_smc.append((down, up))
    require(len(pairs) == expected["full_rank_semibrick_pairs"], f"{field_name}: full-rank pairs")
    require(len(non_smc) == expected["non_smc_full_rank_pairs"], f"{field_name}: non-SMC pairs")

    down = frozenset(certificate["witness"]["D"])
    up = frozenset(certificate["witness"]["U"])
    require(non_smc == [(down, up)], f"{field_name}: witness identity")
    require([[hom[i][j] for j in sorted(down)] for i in sorted(down)] == expected["hom_DD"], f"{field_name}: Hom(D,D)")
    require([[hom[i][j] for j in sorted(up)] for i in sorted(up)] == expected["hom_UU"], f"{field_name}: Hom(U,U)")
    require([[hom[i][j] for j in sorted(up)] for i in sorted(down)] == expected["hom_DU"], f"{field_name}: Hom(D,U)")
    require([[ext1[i][j] for j in sorted(up)] for i in sorted(down)] == expected["ext1_DU"], f"{field_name}: Ext1(D,U)")
    p0 = certificate["witness"]["P0"]
    require([hom[p0][u] for u in sorted(up)] == expected["hom_P0_U"], f"{field_name}: P0 in left perpendicular")
    return {
        "field": field_name,
        "algebra_dimension": len(basis),
        "indecomposable_modules": len(modules),
        "support_tau_tilting_states": len(states),
        "full_rank_semibrick_pairs": len(pairs),
        "non_smc_full_rank_pairs": len(non_smc),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate", nargs="?", type=Path, default=DEFAULT_CERTIFICATE)
    args = parser.parse_args()
    certificate = json.loads(args.certificate.read_text(encoding="utf-8"))
    require(certificate["schema_version"] == 1, "certificate schema")
    require(certificate["module_side"] == "right", "module side")
    require(certificate["path_multiplication"] == "left-to-right", "path convention")
    result = {
        "status": "verified-computationally",
        "target": certificate["target"],
        "fields": [verify_field(certificate, field) for field in certificate["fields"]],
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
