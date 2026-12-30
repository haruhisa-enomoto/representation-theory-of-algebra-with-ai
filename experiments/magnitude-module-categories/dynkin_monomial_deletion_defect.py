"""Exact deletion-defect census for monomial quotients of oriented Dynkin trees.

For every orientation and every admissible monomial ideal (encoded by its
antichain of minimal paths of length at least two), compute the full AR quiver
by uncapped QPA knitting.  Every quotient considered is representation-finite:
its module category embeds as a full subcategory of the module category of the
corresponding Dynkin path algebra.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.ar_knitting_qpa import (  # noqa: E402
    isomorphism_class_index,
    knit_indecomposables,
)


TREES = {
    "D5": (5, ((0, 2), (1, 2), (2, 3), (3, 4))),
    "D6": (6, ((0, 2), (1, 2), (2, 3), (3, 4), (4, 5))),
    "E6": (6, ((0, 1), (1, 2), (2, 3), (3, 4), (2, 5))),
}


def starting_maps(module):
    try:
        return module.irreducible_morphisms_starting_in()
    except qpa.InvalidInputError as error:
        if "decompose a zero map source" in str(error):
            return []
        raise


def engine_algebra(algebra):
    if isinstance(algebra, qpa.QuiverAlgebra):
        result = algebra.path_algebra or algebra.quotient_algebra
        if result is None:
            raise RuntimeError("empty QuiverAlgebra wrapper")
        return result
    return algebra


def dimension_vector(module):
    return tuple(int(value) for value in module.dimension_vector)


def ar_data(algebra):
    algebra = engine_algebra(algebra)
    result = knit_indecomposables(algebra)
    if not result.exhausted:
        raise RuntimeError("uncapped knitting did not exhaust")
    modules = list(result.modules)
    arrows = Counter()
    for source, module in enumerate(modules):
        for mapping in starting_maps(module):
            target = isomorphism_class_index(modules, mapping.range)
            if target is None:
                raise RuntimeError("irreducible target absent from knitted component")
            arrows[source, target] += 1
    tau = {}
    for target, module in enumerate(modules):
        if module.is_projective:
            continue
        sequence = module.almost_split_sequence()
        source = isomorphism_class_index(modules, sequence[0].source)
        if source is None:
            raise RuntimeError("AR translate absent from knitted component")
        tau[target] = source
    return algebra, modules, arrows, tau


def directed_paths(vertex_count, oriented_edges):
    outgoing = [[] for _ in range(vertex_count)]
    for source, target, label in oriented_edges:
        outgoing[source].append((target, label))
    paths = []

    def extend(vertex, labels):
        for target, label in outgoing[vertex]:
            extended = (*labels, label)
            if len(extended) >= 2:
                paths.append(extended)
            extend(target, extended)

    for vertex in range(vertex_count):
        extend(vertex, ())
    return tuple(paths)


def divides(shorter, longer):
    width = len(shorter)
    return any(
        longer[offset : offset + width] == shorter
        for offset in range(len(longer) - width + 1)
    )


def path_antichains(paths):
    for mask in range(1 << len(paths)):
        chosen = tuple(paths[index] for index in range(len(paths)) if mask >> index & 1)
        if all(
            not divides(left, right) and not divides(right, left)
            for left, right in combinations(chosen, 2)
        ):
            yield chosen


def path_element(parent, labels):
    result = parent.generator(labels[0])
    for label in labels[1:]:
        result = result * parent.generator(label)
    return result


def make_algebra(vertex_count, oriented_edges, relations):
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(
            [f"v{vertex}" for vertex in range(vertex_count)],
            [
                (f"v{source}", f"v{target}", label)
                for source, target, label in oriented_edges
            ],
        ),
    )
    ideal_generators = [path_element(parent, relation) for relation in relations]
    return parent.quotient(ideal_generators) if ideal_generators else parent


def deletion_defect(algebra, modules, arrows, tau, deleted):
    vectors = [dimension_vector(module) for module in modules]
    support = {index for index, vector in enumerate(vectors) if vector[deleted]}
    base = sorted(set(range(len(modules))) - support)
    base_set = set(base)
    tau_inverse = {source: target for target, source in tau.items()}

    crossing = sum(
        multiplicity
        for (source, target), multiplicity in arrows.items()
        if (source in support) != (target in support)
    )
    hammock_projectives = sum(
        tau_inverse.get(vertex) not in support for vertex in support
    )
    internal_arrows = Counter(
        {
            pair: multiplicity
            for pair, multiplicity in arrows.items()
            if pair[0] in base_set and pair[1] in base_set
        }
    )

    wrapper = (
        qpa.QuiverAlgebra.from_path_algebra(algebra)
        if isinstance(algebra, qpa.PathAlgebra)
        else qpa.QuiverAlgebra.from_quotient_algebra(algebra)
    )
    quotient, quotient_modules, quotient_arrows, _ = ar_data(
        wrapper.quiver_algebra_of_a_mod_aea([deleted + 1])
    )
    lift = {}
    for quotient_index, module in enumerate(quotient_modules):
        short = dimension_vector(module)
        long = (*short[:deleted], 0, *short[deleted:])
        choices = [index for index in base if vectors[index] == long]
        if len(choices) != 1:
            raise RuntimeError(
                f"quotient module has {len(choices)} dimension-vector lifts: {long}"
            )
        lift[quotient_index] = choices[0]
    lifted_quotient_arrows = Counter(
        {
            (lift[source], lift[target]): multiplicity
            for (source, target), multiplicity in quotient_arrows.items()
        }
    )
    lost = internal_arrows - lifted_quotient_arrows
    if lost:
        raise RuntimeError(f"internal AR arrows lost on rejection: {lost}")
    new_arrows = lifted_quotient_arrows - internal_arrows
    c_value = sum(new_arrows.values())
    r_value = crossing - (hammock_projectives - 1)
    delta = c_value - r_value

    rank = len(algebra.simple_modules())
    quotient_rank = len(quotient.simple_modules())
    surplus = 2 * (len(modules) - rank) - sum(arrows.values())
    quotient_surplus = (
        2 * (len(quotient_modules) - quotient_rank)
        - sum(quotient_arrows.values())
    )
    internal_hammock_arrows = sum(
        multiplicity
        for (source, target), multiplicity in arrows.items()
        if source in support and target in support
    )
    hammock_euler_excess = (
        2 * len(support)
        - internal_hammock_arrows
        - hammock_projectives
        - 1
    )
    if surplus - quotient_surplus != hammock_euler_excess + delta:
        raise RuntimeError(
            "deletion identity mismatch: "
            f"{surplus}-{quotient_surplus} != "
            f"{hammock_euler_excess}+{delta}"
        )
    return {
        "N": len(modules),
        "S": surplus,
        "Squot": quotient_surplus,
        "hammock_e": hammock_euler_excess,
        "c": c_value,
        "r": r_value,
        "delta": delta,
    }


def orientations(edges):
    for mask in range(1 << len(edges)):
        yield tuple(
            (left, right, f"a{index}")
            if not (mask >> index & 1)
            else (right, left, f"a{index}")
            for index, (left, right) in enumerate(edges)
        )


def dynkin_form_is_positive(vertex_count, edges):
    """Check positive definiteness of 2I-adjacency by rational LDL^T."""

    matrix = [
        [Fraction(2 if row == column else 0) for column in range(vertex_count)]
        for row in range(vertex_count)
    ]
    for left, right in edges:
        matrix[left][right] = matrix[right][left] = Fraction(-1)
    lower = [[Fraction(0) for _ in range(vertex_count)] for _ in range(vertex_count)]
    diagonal = [Fraction(0) for _ in range(vertex_count)]
    for row in range(vertex_count):
        diagonal[row] = matrix[row][row] - sum(
            lower[row][column] ** 2 * diagonal[column]
            for column in range(row)
        )
        if diagonal[row] <= 0:
            return False
        lower[row][row] = Fraction(1)
        for next_row in range(row + 1, vertex_count):
            lower[next_row][row] = (
                matrix[next_row][row]
                - sum(
                    lower[next_row][column]
                    * lower[row][column]
                    * diagonal[column]
                    for column in range(row)
                )
            ) / diagonal[row]
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("tree", choices=sorted(TREES))
    parser.add_argument("--progress-every", type=int, default=25)
    args = parser.parse_args()
    vertex_count, edges = TREES[args.tree]
    if not dynkin_form_is_positive(vertex_count, edges):
        raise RuntimeError(f"{args.tree} encoding is not a finite Dynkin tree")
    totals = Counter()
    delta_distribution = Counter()
    examples = []
    algebra_number = 0
    for orientation_number, oriented_edges in enumerate(orientations(edges)):
        paths = directed_paths(vertex_count, oriented_edges)
        for relations in path_antichains(paths):
            algebra_number += 1
            algebra = make_algebra(vertex_count, oriented_edges, relations)
            algebra, modules, arrows, tau = ar_data(algebra)
            totals["algebras"] += 1
            totals["modules"] += len(modules)
            for deleted in range(vertex_count):
                row = deletion_defect(algebra, modules, arrows, tau, deleted)
                totals["deletions"] += 1
                delta_distribution[row["delta"]] += 1
                if row["delta"] < 0:
                    totals["negative_delta"] += 1
                    examples.append(
                        {
                            "orientation": orientation_number,
                            "arrows": oriented_edges,
                            "relations": relations,
                            "deleted": deleted + 1,
                            **row,
                        }
                    )
                if row["S"] < row["Squot"]:
                    totals["surplus_increase"] += 1
            if algebra_number % args.progress_every == 0:
                print(
                    "progress",
                    algebra_number,
                    "totals",
                    dict(totals),
                    "delta",
                    sorted(delta_distribution.items()),
                    flush=True,
                )
    print("tree", args.tree)
    print("totals", dict(totals))
    print("delta_distribution", sorted(delta_distribution.items()))
    print("negative_examples", examples[:20])


if __name__ == "__main__":
    main()
