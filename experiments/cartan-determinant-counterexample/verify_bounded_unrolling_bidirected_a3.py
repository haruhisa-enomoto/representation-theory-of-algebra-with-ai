#!/usr/bin/env python3
"""Close the smallest Chang--Tang bounded-unrolling orientation stratum.

The singular atom is the radical-square-zero bidirected A3 algebra.  Tensor it
with the one-arrow algebra, include the three disk projectives, and enumerate
the twelve indecomposable minimal two-term projective complexes.  Their
exhaustion follows because the separated differential quiver is the disjoint
union of two Dynkin A3 quivers.  QPA performs the algebra, module, Hom, Ext,
decomposition, and projective-dimension work.
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
import tomllib

import qpa


VERTICES = ("a", "b", "c")
ARROWS = (
    ("a", "b", "x"),
    ("b", "a", "y"),
    ("b", "c", "z"),
    ("c", "b", "w"),
)
DISK_INDICES = {"a": 0, "b": 2, "c": 4}
TERMINAL_INDICES = {"a": 1, "b": 3, "c": 5}
RANK_SIX_TARGET = [
    [1, 1, 1, 0, 1, 1],
    [1, 1, 1, 1, 0, 1],
    [1, 1, 1, 1, 1, 2],
    [0, 1, 1, 1, 1, 1],
    [1, 0, 1, 1, 1, 1],
    [1, 1, 2, 1, 1, 1],
]


def determinant(matrix: list[list[int]]) -> int:
    if not matrix:
        return 1
    return sum(
        (-1) ** column
        * matrix[0][column]
        * determinant([row[:column] + row[column + 1 :] for row in matrix[1:]])
        for column in range(len(matrix))
    )


def solve_unimodular(matrix: list[list[int]], vector: list[int]) -> list[int]:
    denominator = determinant(matrix)
    assert denominator in (-1, 1)
    answer = []
    for column in range(len(matrix)):
        replaced = [row[:] for row in matrix]
        for row in range(len(matrix)):
            replaced[row][column] = vector[row]
        answer.append(determinant(replaced) // denominator)
    return answer


def rank_six_target_gate():
    cases = []
    counts = {
        "singular_nonconstant_cross": 0,
        "negative_projective_multiplicity": 0,
        "contractible_or_decomposable_unit_terms": 0,
    }
    for disk_vertices in itertools.combinations(range(6), 3):
        complex_vertices = tuple(
            vertex for vertex in range(6) if vertex not in disk_vertices
        )
        disk = [[RANK_SIX_TARGET[i][j] for j in disk_vertices] for i in disk_vertices]
        cross = [
            [RANK_SIX_TARGET[i][j] for j in complex_vertices] for i in disk_vertices
        ]
        disk_determinant = determinant(disk)
        record = {
            "disk_vertices": list(disk_vertices),
            "complex_vertices": list(complex_vertices),
            "disk_block": disk,
            "disk_block_determinant": disk_determinant,
            "disk_to_complex_block": cross,
        }
        if disk_determinant == 0:
            assert all(entry == 1 for row in disk for entry in row)
            assert any(
                len({cross[row][column] for row in range(3)}) > 1 for column in range(3)
            )
            classification = "singular_nonconstant_cross"
        else:
            assert disk_determinant == -1
            multiplicity_columns = [
                solve_unimodular(disk, [cross[row][column] for row in range(3)])
                for column in range(3)
            ]
            record["degree_zero_projective_multiplicity_columns"] = multiplicity_columns
            if any(entry < 0 for column in multiplicity_columns for entry in column):
                classification = "negative_projective_multiplicity"
            else:
                unit_columns = [
                    column
                    for column in multiplicity_columns
                    if sum(column) == 1 and max(column) == 1
                ]
                assert len(unit_columns) >= 2
                record["forced_unit_columns"] = unit_columns
                classification = "contractible_or_decomposable_unit_terms"
        counts[classification] += 1
        record["classification"] = classification
        cases.append(record)

    assert counts == {
        "singular_nonconstant_cross": 8,
        "negative_projective_multiplicity": 8,
        "contractible_or_decomposable_unit_terms": 4,
    }
    return {"case_counts": counts, "cases": cases}


def sum_maps(maps):
    result = maps[0]
    for mapping in maps[1:]:
        result = result.add(mapping)
    return result


def direct_sum_sources(maps):
    source = qpa.MatrixModule.direct_sum([mapping.source for mapping in maps])
    if source is None:
        raise RuntimeError("failed to form a direct-sum source")
    return sum_maps(
        [
            projection.compose(mapping)
            for projection, mapping in zip(
                source.direct_sum_projections(), maps, strict=True
            )
        ]
    )


def fixed_point_free_involutions(size: int):
    def recurse(remaining, pairs):
        if not remaining:
            permutation = list(range(size))
            for left, right in pairs:
                permutation[left] = right
                permutation[right] = left
            yield tuple(permutation)
            return
        left = remaining[0]
        for position in range(1, len(remaining)):
            right = remaining[position]
            rest = remaining[1:position] + remaining[position + 1 :]
            yield from recurse(rest, pairs + [(left, right)])

    yield from recurse(tuple(range(size)), [])


def sector_determinants(cartan: list[list[int]], involution: tuple[int, ...]):
    representatives = []
    seen = set()
    for vertex in range(len(involution)):
        if vertex not in seen:
            representatives.append(vertex)
            seen.update((vertex, involution[vertex]))
    order = representatives + [involution[vertex] for vertex in representatives]
    reordered = [[cartan[i][j] for j in order] for i in order]
    rank = len(representatives)
    same = [row[:rank] for row in reordered[:rank]]
    cross = [row[rank:] for row in reordered[:rank]]
    plus = [[same[i][j] + cross[i][j] for j in range(rank)] for i in range(rank)]
    minus = [[same[i][j] - cross[i][j] for j in range(rank)] for i in range(rank)]
    return [determinant(plus), determinant(minus)]


def build_algebras():
    field = qpa.Field.prime(2)
    parent = qpa.PathAlgebra(field, qpa.Quiver(list(VERTICES), list(ARROWS)))
    arrows = [parent.generator(name) for _, _, name in ARROWS]
    relations = []
    for left in arrows:
        for right in arrows:
            product = left * right
            if not product.is_zero:
                relations.append(product)
    atom_quotient = parent.quotient(relations)
    assert atom_quotient.dimension() == "7"
    atom = qpa.QuiverAlgebra.from_quotient_algebra(atom_quotient)

    line_parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(["0", "1"], [("0", "1", "t")]),
    )
    line = qpa.QuiverAlgebra.from_path_algebra(line_parent)
    tensor = atom.tensor_product(line)
    assert tensor.quotient.dimension() == "21"
    return atom_quotient, tensor.quotient


def complex_module(projectives, sources, targets, edges):
    target_modules = [projectives[DISK_INDICES[source]] for source in sources]
    target_modules.extend(projectives[TERMINAL_INDICES[target]] for target in targets)
    target_sum = qpa.MatrixModule.direct_sum(target_modules)
    if target_sum is None:
        raise RuntimeError("failed to form the canonical projective target")
    inclusions = target_sum.direct_sum_inclusions()

    source_maps = []
    for source_number, source in enumerate(sources):
        terminal = projectives[TERMINAL_INDICES[source]]
        disk = projectives[DISK_INDICES[source]]
        terms = [terminal.hom_basis_to(disk)[0].compose(inclusions[source_number])]
        for edge_source, edge_target in edges:
            if edge_source != source:
                continue
            target_number = targets.index(edge_target)
            differential = terminal.hom_basis_to(
                projectives[TERMINAL_INDICES[edge_target]]
            )[0]
            terms.append(differential.compose(inclusions[len(sources) + target_number]))
        source_maps.append(sum_maps(terms))

    presentation = direct_sum_sources(source_maps)
    assert presentation.is_injective
    return presentation.cokernel()


def module_pool(projectives):
    pool = {}
    for vertex in VERTICES:
        pool[f"{vertex}[0]"] = complex_module(projectives, [vertex], [], [])
        pool[f"{vertex}[1]"] = projectives[TERMINAL_INDICES[vertex]]
    for source, target in (("a", "b"), ("b", "a"), ("b", "c"), ("c", "b")):
        pool[f"{source}->{target}"] = complex_module(
            projectives, [source], [target], [(source, target)]
        )
    pool["ac->b"] = complex_module(
        projectives,
        ["a", "c"],
        ["b"],
        [("a", "b"), ("c", "b")],
    )
    pool["b->ac"] = complex_module(
        projectives,
        ["b"],
        ["a", "c"],
        [("b", "a"), ("b", "c")],
    )
    assert len(pool) == 12
    return pool


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    atom, tensor = build_algebras()
    atom_projectives = atom.indecomposable_projectives()
    atom_cartan = [
        [len(source.hom_basis_to(target)) for target in atom_projectives]
        for source in atom_projectives
    ]
    assert atom_cartan == [[1, 1, 0], [1, 1, 1], [0, 1, 1]]
    assert determinant(atom_cartan) == -1

    projectives = tensor.indecomposable_projectives()
    disks = [projectives[index] for index in (0, 2, 4)]
    pool = module_pool(projectives)
    pool_labels = list(pool)

    pool_summary = {}
    for label, module in pool.items():
        decomposition = module.decompose()
        endomorphism_dimension = len(module.hom_basis_to(module))
        projective_dimension = module.projective_dimension(4)
        self_ext1 = module.ext1(module).dimension
        assert len(decomposition) == 1
        assert endomorphism_dimension == 1
        assert projective_dimension <= 1
        assert self_ext1 == 0
        pool_summary[label] = {
            "dimension_vector": module.dimension_vector,
            "projective_dimension": projective_dimension,
            "endomorphism_dimension": endomorphism_dimension,
            "self_ext1_dimension": self_ext1,
        }

    ext1 = {
        source_label: {
            target_label: pool[source_label].ext1(pool[target_label]).dimension
            for target_label in pool_labels
        }
        for source_label in pool_labels
    }

    triples_tested = 0
    rigid_triples = []
    for labels in itertools.combinations(pool_labels, 3):
        triples_tested += 1
        if any(ext1[source][target] for source in labels for target in labels):
            continue
        modules = disks + [pool[label] for label in labels]
        assert all(
            not (
                modules[left].dimension_vector == modules[right].dimension_vector
                and modules[left].isomorphic_to(modules[right])
            )
            for left in range(6)
            for right in range(left)
        )
        cartan = [
            [len(source.hom_basis_to(target)) for target in modules]
            for source in modules
        ]
        determinant_value = determinant(cartan)
        compatible_involutions = []
        for involution in fixed_point_free_involutions(6):
            if all(
                cartan[involution[i]][involution[j]] == cartan[i][j]
                for i in range(6)
                for j in range(6)
            ):
                compatible_involutions.append(
                    {
                        "permutation": list(involution),
                        "sector_determinants": sector_determinants(cartan, involution),
                    }
                )
        rigid_triples.append(
            {
                "labels": list(labels),
                "endomorphism_cartan": cartan,
                "endomorphism_cartan_determinant": determinant_value,
                "cartan_compatible_free_involutions": compatible_involutions,
            }
        )

    assert triples_tested == 220
    assert len(rigid_triples) == 20
    assert all(
        triple["endomorphism_cartan_determinant"] == 1 for triple in rigid_triples
    )
    assert all(
        not triple["cartan_compatible_free_involutions"] for triple in rigid_triples
    )

    qpa_root = Path(qpa.__file__).resolve().parents[2]
    with (qpa_root / "pyproject.toml").open("rb") as handle:
        qpa_version = tomllib.load(handle)["project"]["version"]
    result = {
        "backend": "qpa Python binding",
        "qpa_version": qpa_version,
        "field": "GF(2)",
        "module_side": "right",
        "path_product_convention": "left-to-right",
        "atom": {
            "description": "radical-square-zero bidirected A3",
            "dimension": 7,
            "cartan_matrix": atom_cartan,
            "cartan_determinant": -1,
            "global_dimension": "infinite (oriented two-cycles with radical square zero)",
        },
        "bounded_unrolling": {
            "description": "tensor with the one-arrow algebra",
            "dimension": 21,
            "disk_projective_indices": [0, 2, 4],
        },
        "two_term_pool_scope": (
            "all indecomposable minimal two-term projective complexes; the "
            "separated differential quiver is two disjoint Dynkin A3 quivers"
        ),
        "pool": pool_summary,
        "pool_ext1_dimensions": ext1,
        "triple_count": triples_tested,
        "rigid_triple_count": len(rigid_triples),
        "rigid_triples": rigid_triples,
        "determinant_distribution": {"1": len(rigid_triples)},
        "cartan_compatible_free_involution_count": 0,
        "negative_descent_sector_candidate_count": 0,
        "rank_six_green_target_standard_unrolling_gate": rank_six_target_gate(),
    }
    encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
    print(encoded, end="")
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded)


if __name__ == "__main__":
    main()
