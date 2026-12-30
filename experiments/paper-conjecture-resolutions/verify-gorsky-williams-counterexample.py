#!/usr/bin/env python3
"""Verify a counterexample to Gorsky--Williams Conjecture 4.11.

QPA reconstructs the radical-square-zero algebra and its complete finite
right-module category.  The surrounding exact combinatorics reconstructs the
support-tau-tilting Hasse diagram, all maximal green sequences, their square
equivalence classes, and every increasing polygonal deformation.
"""

from __future__ import annotations

import argparse
import itertools
import json
from collections import defaultdict
from pathlib import Path
from typing import Any

import qpa


DEFAULT_CERTIFICATE = Path(
    "data/paper-conjecture-resolutions/gorsky-williams-counterexample.json"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def field_from_record(record: dict[str, Any]):
    kind = record["kind"]
    if kind == "rational":
        return qpa.Field.rational()
    if kind == "prime":
        return qpa.Field.prime(int(record["characteristic"]))
    if kind == "extension":
        return qpa.Field.extension(int(record["characteristic"]), int(record["degree"]))
    raise AssertionError(f"unsupported coefficient-field kind: {kind}")


def build_algebra(field_or_characteristic: Any, presentation: dict[str, Any]):
    # Retain integer input for the separate prime-field Fac-membership audit.
    field = (
        qpa.Field.prime(field_or_characteristic)
        if isinstance(field_or_characteristic, int)
        else field_or_characteristic
    )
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
        for arrow_name in word[1:]:
            relation = relation * parent.generator(arrow_name)
        relations.append(relation)
    quotient = parent.quotient(relations)
    return quotient


def explicit_module_catalog(algebra: Any, records: list[dict[str, Any]]) -> list[Any]:
    """Construct the certified integral matrix representatives over a field."""
    return [
        algebra.module_from_integer_matrices(
            record["dimension"], list(record["maps"].items())
        )
        for record in records
    ]


def endomorphism_locality_certifies_indecomposable(module: Any) -> bool:
    """Use dim End(M)/rad End(M) = 1, valid over finite or infinite fields."""
    endomorphisms = module.endomorphism_algebra()
    return endomorphisms.dimension - len(endomorphisms.radical_basis_matrices) == 1


def direct_sum(modules: list[Any]):
    require(bool(modules), "empty direct sum requested")
    if len(modules) == 1:
        return modules[0]
    result = qpa.MatrixModule.direct_sum(modules)
    require(result is not None, "QPA returned an empty direct sum")
    return result


def hom_dimension(source: Any, target: Any) -> int:
    basis = source.hom_basis_to(target)
    require(basis is not None, "QPA Hom computation failed")
    return len(basis)


def module_signature(module: Any) -> dict[str, list[int]]:
    return {
        "dimension": [int(value) for value in module.dimension_vector],
        "top": [int(value) for value in module.top().dimension_vector],
        "socle": [int(value) for value in module.socle().dimension_vector],
    }


def module_class_index(modules: list[Any], candidate: Any) -> int | None:
    """Return the isomorphism-class index of ``candidate``, if already known."""
    for index, module in enumerate(modules):
        if (
            module.dimension_vector == candidate.dimension_vector
            and module.isomorphic_to(candidate)
        ):
            return index
    return None


def irreducible_neighbors(module: Any) -> list[Any]:
    """Return both AR-neighbor families, including defined translates."""

    def irreducibles(method: str) -> list[Any]:
        try:
            return getattr(module, method)()
        except qpa.InvalidInputError as error:
            # QPA reaches this edge case at a simple projective or injective:
            # the relevant radical map has zero source, hence no neighbors.
            if "decompose a zero map source" in str(error):
                return []
            raise

    neighbors = [
        morphism.source for morphism in irreducibles("irreducible_morphisms_ending_in")
    ]
    neighbors.extend(
        morphism.range for morphism in irreducibles("irreducible_morphisms_starting_in")
    )
    for method in ("d_tr", "tr_d"):
        translated = getattr(module, method)()
        if translated is not None and not translated.is_zero:
            neighbors.extend(translated.decompose())
    return neighbors


def knit_indecomposable_catalog(algebra: Any, expected_count: int) -> list[Any]:
    """Close projective, injective, and simple seeds under AR knitting."""
    modules = []
    for family in (
        algebra.indecomposable_projectives(),
        algebra.indecomposable_injectives(),
        algebra.simple_modules(),
    ):
        for module in family:
            if module_class_index(modules, module) is None:
                modules.append(module)

    cursor = 0
    while cursor < len(modules):
        for candidate in irreducible_neighbors(modules[cursor]):
            if module_class_index(modules, candidate) is not None:
                continue
            modules.append(candidate)
            require(
                len(modules) <= expected_count,
                "AR knitting exceeded the certified indecomposable count",
            )
        cursor += 1
    require(
        len(modules) == expected_count,
        "AR knitting did not recover the certified indecomposable count",
    )
    return modules


def order_modules_by_signatures(
    modules: list[Any], expected_signatures: list[dict[str, list[int]]]
) -> list[Any]:
    """Restore the certificate's stable module indices after AR knitting."""
    by_signature: dict[str, list[Any]] = defaultdict(list)
    for module in modules:
        by_signature[json.dumps(module_signature(module), sort_keys=True)].append(
            module
        )

    ordered = []
    for signature in expected_signatures:
        matches = by_signature[json.dumps(signature, sort_keys=True)]
        require(
            len(matches) == 1, f"module signature did not match uniquely: {signature}"
        )
        ordered.append(matches[0])
    require(len(ordered) == len(modules), "certificate omitted an AR-knitted module")
    return ordered


def enumerate_support_tau_tilting(algebra: Any, modules: list[Any]):
    projectives = algebra.indecomposable_projectives()
    rank = len(projectives)
    projective_indices = []
    for projective in projectives:
        matches = [
            index
            for index, candidate in enumerate(modules)
            if candidate.isomorphic_to(projective)
        ]
        require(len(matches) == 1, f"projective match failure: {matches}")
        projective_indices.append(matches[0])

    states = []
    for module_count in range(rank + 1):
        shifted_count = rank - module_count
        for module_indices in itertools.combinations(range(len(modules)), module_count):
            sum_module = (
                direct_sum([modules[index] for index in module_indices])
                if module_indices
                else None
            )
            if sum_module is not None and not sum_module.is_tau_rigid:
                continue
            for shifted_vertices in itertools.combinations(range(rank), shifted_count):
                if sum_module is not None and any(
                    hom_dimension(projectives[vertex], sum_module) != 0
                    for vertex in shifted_vertices
                ):
                    continue
                states.append(
                    {
                        "modules": frozenset(module_indices),
                        "shifted": frozenset(shifted_vertices),
                        "terms": frozenset(
                            [
                                *(f"m{index}" for index in module_indices),
                                *(f"p{vertex}" for vertex in shifted_vertices),
                            ]
                        ),
                    }
                )
    return projectives, projective_indices, states


def fac_memberships(
    projectives: list[Any], states: list[dict[str, Any]], modules: list[Any]
) -> list[frozenset[int]]:
    """List indecomposables in each Fac(M), using the AIR Hom criterion."""
    memberships = []
    for state in states:
        if not state["modules"]:
            memberships.append(frozenset())
            continue
        sum_module = direct_sum([modules[index] for index in state["modules"]])
        tau_module = sum_module.d_tr()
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
    require(
        len(set(memberships)) == len(states), "distinct states have the same Fac class"
    )
    return memberships


def hasse_edges(memberships: list[frozenset[int]]) -> set[tuple[int, int]]:
    edges = set()
    for top, top_members in enumerate(memberships):
        for bottom, bottom_members in enumerate(memberships):
            if top == bottom or not top_members > bottom_members:
                continue
            if any(
                top_members > middle_members > bottom_members
                for middle_members in memberships
            ):
                continue
            edges.add((top, bottom))
    return edges


def all_maximal_chains(
    top: int, bottom: int, edges: set[tuple[int, int]]
) -> list[tuple[int, ...]]:
    downward: dict[int, list[int]] = defaultdict(list)
    for source, target in sorted(edges):
        downward[source].append(target)
    chains = []

    def visit(vertex: int, path: tuple[int, ...]) -> None:
        if vertex == bottom:
            chains.append(path)
            return
        for target in downward[vertex]:
            visit(target, (*path, target))

    visit(top, (top,))
    return chains


def rank_two_faces(
    states: list[dict[str, Any]], edges: set[tuple[int, int]]
) -> list[tuple[frozenset[str], tuple[int, ...], tuple[int, ...]]]:
    rank = len(states[0]["terms"])
    undirected_edges = {frozenset(edge) for edge in edges}
    common_sets = sorted(
        {
            frozenset(common)
            for state in states
            for common in itertools.combinations(sorted(state["terms"]), rank - 2)
        },
        key=lambda common: sorted(common),
    )
    faces = []
    for common in common_sets:
        vertices = [
            index for index, state in enumerate(states) if common <= state["terms"]
        ]
        vertex_set = set(vertices)
        face_edges = [edge for edge in undirected_edges if edge <= vertex_set]
        degrees = {
            vertex: sum(vertex in edge for edge in face_edges) for vertex in vertices
        }
        require(
            len(vertices) >= 4 and all(degree == 2 for degree in degrees.values()),
            f"rank-two reduction {sorted(common)} is not a polygon",
        )
        oriented = [
            edge for edge in edges if edge[0] in vertex_set and edge[1] in vertex_set
        ]
        sources = [
            vertex
            for vertex in vertices
            if not any(target == vertex for _source, target in oriented)
        ]
        sinks = [
            vertex
            for vertex in vertices
            if not any(source == vertex for source, _target in oriented)
        ]
        require(
            len(sources) == len(sinks) == 1, "polygon orientation has no unique ends"
        )
        source, sink = sources[0], sinks[0]
        first_vertices = [target for start, target in oriented if start == source]
        require(len(first_vertices) == 2, "polygon does not have two directed sides")
        paths = []
        for first in sorted(first_vertices):
            path = [source, first]
            while path[-1] != sink:
                options = [target for start, target in oriented if start == path[-1]]
                require(len(options) == 1, "polygon side branches before its sink")
                path.append(options[0])
            paths.append(tuple(path))
        require(
            set(paths[0][1:-1]).isdisjoint(paths[1][1:-1]),
            "polygon sides meet before their sink",
        )
        faces.append((common, paths[0], paths[1]))
    return faces


def replacements(chain: tuple[int, ...], old: tuple[int, ...], new: tuple[int, ...]):
    for start in range(len(chain) - len(old) + 1):
        if chain[start : start + len(old)] == old:
            yield chain[:start] + new + chain[start + len(old) :]


class UnionFind:
    def __init__(self, size: int):
        self.parent = list(range(size))

    def find(self, item: int) -> int:
        while self.parent[item] != item:
            self.parent[item] = self.parent[self.parent[item]]
            item = self.parent[item]
        return item

    def union(self, left: int, right: int) -> None:
        left, right = self.find(left), self.find(right)
        if left != right:
            self.parent[right] = left


def quotient_maximal_green_sequences(
    states: list[dict[str, Any]],
    chains: list[tuple[int, ...]],
    faces: list[tuple[frozenset[str], tuple[int, ...], tuple[int, ...]]],
):
    chain_index = {chain: index for index, chain in enumerate(chains)}
    require(len(chain_index) == len(chains), "duplicate maximal chain")
    square_faces = []
    oriented_faces = []
    unoriented_faces = []
    for _common, left, right in faces:
        lengths = (len(left) - 1, len(right) - 1)
        if lengths == (2, 2):
            square_faces.append((left, right))
        elif 2 in lengths:
            short, long = (left, right) if lengths[0] == 2 else (right, left)
            require(len(long) > len(short), "oriented polygon has no long side")
            oriented_faces.append((long, short))
        else:
            require(min(lengths) > 2, f"invalid polygon-side lengths {lengths}")
            unoriented_faces.append((left, right))

    union_find = UnionFind(len(chains))
    for chain in chains:
        for left, right in square_faces:
            for replacement in itertools.chain(
                replacements(chain, left, right), replacements(chain, right, left)
            ):
                require(replacement in chain_index, "square replacement is not maximal")
                union_find.union(chain_index[chain], chain_index[replacement])

    roots = sorted({union_find.find(index) for index in range(len(chains))})
    class_number = {root: index for index, root in enumerate(roots)}
    classes = [class_number[union_find.find(index)] for index in range(len(chains))]
    summand_sets: list[frozenset[str] | None] = [None] * len(roots)
    for chain, class_id in zip(chains, classes, strict=True):
        summands = frozenset().union(*(states[vertex]["terms"] for vertex in chain))
        if summand_sets[class_id] is None:
            summand_sets[class_id] = summands
        else:
            require(
                summand_sets[class_id] == summands,
                "square equivalence changed the summand set",
            )

    deformation_edges = set()
    for chain, source_class in zip(chains, classes, strict=True):
        for long, short in oriented_faces:
            for replacement in replacements(chain, long, short):
                require(
                    replacement in chain_index, "polygon replacement is not maximal"
                )
                deformation_edges.add((source_class, classes[chain_index[replacement]]))
    return (
        classes,
        summand_sets,
        square_faces,
        oriented_faces,
        unoriented_faces,
        deformation_edges,
    )


def state_from_record(record: dict[str, Any], states: list[dict[str, Any]]) -> int:
    modules = frozenset(int(index) for index in record["modules"])
    shifted = frozenset(int(index) for index in record["shifted_projectives"])
    matches = [
        index
        for index, state in enumerate(states)
        if state["modules"] == modules and state["shifted"] == shifted
    ]
    require(len(matches) == 1, f"certificate state did not match uniquely: {record}")
    return matches[0]


def reachable_from(source: int, deformation_edges: set[tuple[int, int]]) -> set[int]:
    reached = {source}
    changed = True
    while changed:
        changed = False
        for left, right in deformation_edges:
            if left in reached and right not in reached:
                reached.add(right)
                changed = True
    return reached


def verify_field(
    certificate: dict[str, Any], field_record: dict[str, Any]
) -> dict[str, Any]:
    name = field_record["name"]
    expected = certificate["expected"]
    quotient = build_algebra(
        field_from_record(field_record), certificate["presentation"]
    )
    basis = quotient.canonical_basis()
    require(
        basis is not None and len(basis) == expected["algebra_dimension"],
        f"{name}: dimension",
    )
    decision = quotient.finite_type_decision()
    require(
        decision.value is True, f"{name}: representation-finiteness was not certified"
    )

    modules = explicit_module_catalog(quotient, certificate["module_catalog"])
    require(
        len(modules) == len(expected["module_signatures"]),
        f"{name}: explicit module-catalog size",
    )
    require(
        [module_signature(module) for module in modules]
        == expected["module_signatures"],
        f"{name}: module signatures",
    )
    require(
        len(
            {json.dumps(module_signature(module), sort_keys=True) for module in modules}
        )
        == len(modules),
        f"{name}: module signatures are not pairwise distinct",
    )
    require(
        all(
            endomorphism_locality_certifies_indecomposable(module) for module in modules
        ),
        f"{name}: decomposable module in census",
    )
    if field_record.get("ar_knitting", field_record["kind"] != "rational"):
        knitted = knit_indecomposable_catalog(quotient, len(modules))
        require(
            all(
                module_class_index(modules, candidate) is not None
                for candidate in knitted
            ),
            f"{name}: explicit catalog does not contain the AR-knitted census",
        )

    projectives, projective_indices, states = enumerate_support_tau_tilting(
        quotient, modules
    )
    require(
        projective_indices == expected["projective_module_indices"],
        f"{name}: projectives",
    )
    require(
        len(states) == expected["support_tau_tilting_states"], f"{name}: state count"
    )
    memberships = fac_memberships(projectives, states, modules)
    edges = hasse_edges(memberships)
    require(len(edges) == expected["hasse_edges"], f"{name}: Hasse-edge count")
    require(
        all(
            len(states[top]["terms"] & states[bottom]["terms"]) == 3
            for top, bottom in edges
        ),
        f"{name}: a Hasse edge is not a mutation",
    )

    top = next(
        index
        for index, members in enumerate(memberships)
        if len(members) == len(modules)
    )
    bottom = next(index for index, members in enumerate(memberships) if not members)
    chains = all_maximal_chains(top, bottom, edges)
    require(len(chains) == expected["maximal_green_sequences"], f"{name}: MGS count")
    faces = rank_two_faces(states, edges)
    require(len(faces) == expected["rank_two_polygons"], f"{name}: polygon count")
    classes, summand_sets, squares, oriented, unoriented, deformation_edges = (
        quotient_maximal_green_sequences(states, chains, faces)
    )
    require(len(squares) == expected["square_polygons"], f"{name}: square count")
    require(len(oriented) == expected["oriented_polygons"], f"{name}: oriented count")
    require(
        len(unoriented) == expected["unoriented_polygons"],
        f"{name}: unoriented count",
    )
    require(
        len(summand_sets) == expected["equivalence_classes"], f"{name}: class count"
    )
    require(
        len(deformation_edges) == expected["elementary_deformation_edges"],
        f"{name}: deformation-edge count",
    )

    representatives: dict[int, tuple[int, ...]] = {}
    for chain, class_id in zip(chains, classes, strict=True):
        representatives.setdefault(class_id, chain)
    length_four_classes = {
        class_id
        for chain, class_id in zip(chains, classes, strict=True)
        if len(chain) == 5
    }
    require(
        len(length_four_classes) == 1,
        f"{name}: the length-four maximum is not unique up to squares",
    )
    hn_maximum_class = next(iter(length_four_classes))
    classes_reaching_hn_maximum = {
        class_id
        for class_id in representatives
        if hn_maximum_class in reachable_from(class_id, deformation_edges)
    }
    require(
        len(classes_reaching_hn_maximum)
        == expected["classes_reaching_hn_maximum"],
        f"{name}: reachability count for the HN maximum",
    )
    require(
        len(representatives) - len(classes_reaching_hn_maximum)
        == expected["classes_missing_hn_maximum"],
        f"{name}: deformation/HN separation count",
    )

    source_chain = tuple(
        state_from_record(record, states) for record in certificate["source_chain"]
    )
    target_chain = tuple(
        state_from_record(record, states) for record in certificate["target_chain"]
    )
    require(source_chain in chains, f"{name}: source is not a maximal green sequence")
    require(target_chain in chains, f"{name}: target is not a maximal green sequence")
    source_class = classes[chains.index(source_chain)]
    target_class = classes[chains.index(target_chain)]
    source_summands = summand_sets[source_class]
    target_summands = summand_sets[target_class]
    require(
        source_summands is not None and target_summands is not None,
        "missing summand set",
    )
    require(
        sorted(source_summands) == expected["source_summands"],
        f"{name}: source summands",
    )
    require(
        sorted(target_summands) == expected["target_summands"],
        f"{name}: target summands",
    )
    require(source_summands >= target_summands, f"{name}: summand-order witness failed")

    reachable = reachable_from(source_class, deformation_edges)
    require(
        len(reachable) == expected["classes_reachable_from_source"],
        f"{name}: source reachability count",
    )
    require(
        target_class not in reachable,
        f"{name}: target unexpectedly reachable by increasing deformations",
    )
    return {
        "field": name,
        "algebra_dimension": len(basis),
        "indecomposable_modules": len(modules),
        "support_tau_tilting_states": len(states),
        "maximal_green_sequences": len(chains),
        "rank_two_polygons": len(faces),
        "equivalence_classes": len(summand_sets),
        "source_length": len(source_chain) - 1,
        "target_length": len(target_chain) - 1,
        "summand_inclusion": True,
        "target_reachable_by_increasing_deformations": False,
        "hn_maximum_length": len(representatives[hn_maximum_class]) - 1,
        "classes_reaching_hn_maximum": len(classes_reaching_hn_maximum),
        "classes_missing_hn_maximum": (
            len(representatives) - len(classes_reaching_hn_maximum)
        ),
    }


def field_aliases(record: dict[str, Any]) -> set[str]:
    name = str(record["name"])
    aliases = {name.casefold(), name.replace("(", "").replace(")", "").casefold()}
    if record["kind"] == "rational":
        aliases.update({"q", "rational", "rationals"})
    return aliases


def verify(certificate: dict[str, Any], selected_fields: set[str] | None = None):
    require(certificate.get("schema_version") == 2, "unsupported certificate schema")
    require(certificate.get("module_side") == "right", "module-side mismatch")
    require(
        certificate.get("path_multiplication") == "left-to-right",
        "path convention mismatch",
    )
    fields = list(certificate["fields"])
    if selected_fields is not None:
        selected = {value.casefold() for value in selected_fields}
        matched = [record for record in fields if selected & field_aliases(record)]
        recognized = set().union(*(field_aliases(record) for record in matched))
        require(selected <= recognized, "requested field not in certificate")
        fields = matched
    return {
        "status": "verified-computationally",
        "target": certificate["target"],
        "fields": [verify_field(certificate, record) for record in fields],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "certificate", nargs="?", type=Path, default=DEFAULT_CERTIFICATE
    )
    parser.add_argument(
        "--field",
        action="append",
        help="verify only this recorded field, e.g. Q, GF2, or GF(4) (repeatable)",
    )
    parser.add_argument(
        "--characteristic",
        action="append",
        type=int,
        help="compatibility selector for a recorded prime field (repeatable)",
    )
    args = parser.parse_args()
    certificate = json.loads(args.certificate.read_text(encoding="utf-8"))
    require(
        not (args.field and args.characteristic),
        "use either --field or --characteristic, not both",
    )
    selected = set(args.field) if args.field else None
    if args.characteristic:
        selected = {f"GF({value})" for value in args.characteristic}
    print(json.dumps(verify(certificate, selected), indent=2))


if __name__ == "__main__":
    main()
