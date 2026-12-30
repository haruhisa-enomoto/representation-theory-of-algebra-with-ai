#!/usr/bin/env python3
"""Verify the GF(4) diamond split and its expanded tensor-word pool."""

from __future__ import annotations

import argparse
import itertools
import json
import subprocess
import tempfile
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SOURCE = (
    ROOT / "data/boundedness-counterexample/diamond-closed-point-mutations-gf2.json"
)
DEFAULT_SOLVER = (
    ROOT / ".research-scratch/boundedness-counterexample/tensor-word-capacity/MoMC"
)


def build():
    field = qpa.Field.extension(2, 2)
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["v0", "v1", "v2"],
            [
                ("v0", "v1", "a"),
                ("v0", "v1", "b"),
                ("v1", "v2", "c"),
                ("v1", "v2", "d"),
            ],
        ),
    )
    a, b, c, d = (parent.generator(name) for name in "abcd")
    first_relation = a * d - b * c
    second_relation = b * d + b * c + a * c
    root = field.primitive_element()
    conjugate = field.frobenius(root, 1)
    alpha = a + b.scale_left(conjugate)
    beta = a + b.scale_left(root)
    gamma = c + d.scale_left(root)
    delta = c + d.scale_left(conjugate)
    first_factor = alpha * gamma
    second_factor = beta * delta
    if first_factor != second_relation + first_relation.scale_left(root):
        raise RuntimeError("first rank-one factorization failed")
    if second_factor != second_relation + first_relation.scale_left(conjugate):
        raise RuntimeError("second rank-one factorization failed")
    algebra = parent.quotient([first_relation, second_relation])
    return field, algebra, root, conjugate


def scalar_module(algebra, dimension_vector, actions):
    quiver_algebra = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
    module = quiver_algebra.right_module_over_path_algebra_with_dimensions(
        dimension_vector, actions
    )
    if module is None:
        raise RuntimeError("scalar-matrix module construction failed")
    return module


def closed_point(algebra, field, root):
    one = field.element(1)
    return scalar_module(
        algebra,
        [1, 1, 1],
        [
            ("a", [[one]]),
            ("b", [[root]]),
            ("c", [[one]]),
            ("d", [[root]]),
        ],
    )


def base_change(module_row, arrow_order, algebra):
    dimensions = module_row["dimension_vector"]
    endpoints = [(0, 1), (0, 1), (1, 2), (1, 2)]
    actions = [
        (arrow, matrix)
        for arrow, matrix, (source, target) in zip(
            arrow_order, module_row["arrow_matrices"], endpoints
        )
        if dimensions[source] and dimensions[target]
    ]
    return algebra.module_from_integer_matrices(dimensions, actions)


def ext_profile(source, target, depth=3):
    values = []
    current = source
    for _ in range(depth):
        values.append(current.ext1(target).dimension)
        current = current.first_syzygy()
        if current.is_zero:
            values.extend([0] * (depth - len(values)))
            break
    return values


def end_data(module):
    end = module.endomorphism_algebra()
    radical = len(end.radical_basis_matrices)
    return [end.dimension, radical, end.dimension - radical]


def maximum_clique(adjacency):
    best = []

    def expand(clique, candidates):
        nonlocal best
        if len(clique) + len(candidates) <= len(best):
            return
        while candidates:
            vertex = candidates.pop()
            next_clique = clique + [vertex]
            if len(next_clique) > len(best):
                best = next_clique
            expand(
                next_clique,
                [other for other in candidates if other in adjacency[vertex]],
            )

    expand([], list(range(len(adjacency))))
    return best


def direction_vanishes(left, right, positive, strong):
    return any(pair in strong for pair in zip(left, right)) or all(
        pair in positive for pair in zip(left, right)
    )


def word_graph(modules, positive, strong, length, separated):
    words = list(itertools.product(range(len(modules)), repeat=length))

    def tensor_dimension(word):
        result = (1,)
        for letter in word:
            result = tuple(
                old * new
                for old in result
                for new in modules[letter].dimension_vector
            )
        return result

    dimensions = [tensor_dimension(word) for word in words]
    edges = []
    for left_index, left in enumerate(words):
        for right_index in range(left_index + 1, len(words)):
            right = words[right_index]
            if not (
                direction_vanishes(left, right, positive, strong)
                and direction_vanishes(right, left, positive, strong)
            ):
                continue
            if separated and not (
                dimensions[left_index] != dimensions[right_index]
                or any(pair in strong for pair in zip(left, right))
                or any(pair in strong for pair in zip(right, left))
            ):
                continue
            edges.append((left_index + 1, right_index + 1))
    return words, edges


def solve(words, edges, solver, timeout):
    with tempfile.NamedTemporaryFile(mode="w", suffix=".clq", delete=False) as stream:
        graph_path = Path(stream.name)
        stream.write(f"p edge {len(words)} {len(edges)}\n")
        for left, right in edges:
            stream.write(f"e {left} {right}\n")
    try:
        completed = subprocess.run(
            ["nice", "-n", "15", str(solver), str(graph_path)],
            text=True,
            capture_output=True,
            timeout=timeout,
            check=True,
        )
    finally:
        graph_path.unlink(missing_ok=True)
    maximum = None
    clique = None
    branching = None
    for line in completed.stdout.splitlines():
        if line.startswith("M "):
            clique = [int(entry) - 1 for entry in line.split()[1:]]
        if line.startswith("s Instance"):
            fields = line.split()
            maximum = int(fields[fields.index("Max_CLQ") + 1])
            branching = int(fields[fields.index("Branching") + 1])
    if maximum is None or clique is None or len(clique) != maximum:
        raise RuntimeError("could not parse exact maximum-clique result")
    return maximum, clique, branching


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--solver", type=Path, default=DEFAULT_SOLVER)
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not args.solver.is_file():
        raise FileNotFoundError(args.solver)
    source = json.loads(args.source.read_text())
    if source.get("field") != "GF(2)" or source.get("rank") != 3:
        raise ValueError("source pool is not the claim-29 GF(2) rank-three pool")
    arrow_order = source.get("arrow_order")
    if arrow_order != ["a", "b", "c", "d"]:
        raise ValueError("source pool lacks the expected arrow-matrix certificate")

    field, algebra, root, conjugate = build()
    modules = [base_change(row, arrow_order, algebra) for row in source["modules"]]
    labels = [row["label"] for row in source["modules"]]
    for index, scalar in enumerate((root, conjugate)):
        modules.append(closed_point(algebra, field, scalar))
        labels.append(f"X{index}")
    if len(modules) != 12 or any(not module.is_indecomposable for module in modules):
        raise RuntimeError("expanded elementary pool is not twelve indecomposables")
    self_profiles = [ext_profile(module, module) for module in modules]
    if any(any(profile) for profile in self_profiles):
        raise RuntimeError("an elementary module is not self-orthogonal")
    projective_dimensions = [module.projective_dimension(4) for module in modules]
    if any(value is None or value > 2 for value in projective_dimensions):
        raise RuntimeError("an elementary projective dimension exceeds two")
    endomorphisms = [end_data(module) for module in modules]
    if any(row[2] != 1 for row in endomorphisms):
        raise RuntimeError("an elementary End residue is not split")

    positive = set()
    strong = set()
    hom_dimensions = []
    for left, right in itertools.product(range(len(modules)), repeat=2):
        profile = ext_profile(modules[left], modules[right])
        hom = len(modules[left].hom_basis_to(modules[right]))
        hom_dimensions.append([left, right, hom])
        if not any(profile):
            positive.add((left, right))
            if hom == 0:
                strong.add((left, right))

    direct_adjacency = [set() for _ in modules]
    for left, right in itertools.combinations(range(len(modules)), 2):
        if (left, right) in positive and (right, left) in positive:
            direct_adjacency[left].add(right)
            direct_adjacency[right].add(left)
    direct = maximum_clique(direct_adjacency)

    tensor = []
    for length in (2, 3):
        words, unrestricted_edges = word_graph(
            modules, positive, strong, length, separated=False
        )
        separated_words, separated_edges = word_graph(
            modules, positive, strong, length, separated=True
        )
        if words != separated_words:
            raise RuntimeError("word enumerations disagree")
        unrestricted_maximum, unrestricted_clique, branching = solve(
            words, unrestricted_edges, args.solver, args.timeout
        )
        if separated_edges == unrestricted_edges:
            separated_maximum = unrestricted_maximum
            separated_clique = unrestricted_clique
        else:
            separated_maximum, separated_clique, _ = solve(
                words, separated_edges, args.solver, args.timeout
            )
        tensor.append(
            {
                "length": length,
                "vertices": len(words),
                "unrestricted_edges": len(unrestricted_edges),
                "separated_edges": len(separated_edges),
                "all_compatible_pairs_separated": separated_edges
                == unrestricted_edges,
                "unrestricted_maximum": unrestricted_maximum,
                "separated_maximum": separated_maximum,
                "rank_power": 3**length,
                "branching": branching,
                "separated_clique_words": [words[index] for index in separated_clique],
            }
        )

    result = {
        "field": "GF(4)",
        "module_side": "right",
        "rank": 3,
        "algebra_dimension": int(algebra.dimension()),
        "simple_projective_dimensions": [
            module.projective_dimension(4) for module in algebra.simple_modules()
        ],
        "presentation": {
            "arrows": ["a,b:v0->v1", "c,d:v1->v2"],
            "relations": ["ad-bc", "bd+bc+ac"],
        },
        "gentle_change_of_basis": {
            "root_polynomial": "z^2+z+1",
            "new_first_arrows": ["alpha=a+z^2*b", "beta=a+z*b"],
            "new_second_arrows": ["gamma=c+z*d", "delta=c+z^2*d"],
            "new_relations": ["alpha*gamma", "beta*delta"],
        },
        "source_pool": str(args.source.relative_to(ROOT)),
        "certified_elementary_types": len(modules),
        "modules": [
            {
                "position": index,
                "label": labels[index],
                "dimension_vector": module.dimension_vector,
                "projective_dimension": projective_dimensions[index],
                "endomorphism": endomorphisms[index],
                "self_ext_degrees_1_to_3": self_profiles[index],
            }
            for index, module in enumerate(modules)
        ],
        "closed_point_cross_ext_degrees_1_to_3": {
            "X0_to_X1": ext_profile(modules[10], modules[11]),
            "X1_to_X0": ext_profile(modules[11], modules[10]),
        },
        "positive_edges": [list(edge) for edge in sorted(positive)],
        "strong_edges_list": [list(edge) for edge in sorted(strong)],
        "hom_dimensions": hom_dimensions,
        "direct": {
            "maximum_clique": len(direct),
            "clique": [labels[index] for index in direct],
        },
        "tensor_word_decisions": tensor,
        "solver": "MoMC2016 revised 2019 source",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
