"""Search normalized local dimension-six algebras with layers (1,2,2,1)."""

from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import mutually_orthogonal, self_orthogonal_closure  # noqa: E402


ARROWS = (("v", "v", "x"), ("v", "v", "y"))
QUADRATICS = ("xx", "xy", "yx", "yy")
CUBICS = ("xxx", "xxy", "xyx", "xyy", "yxx", "yxy", "yyx", "yyy")


def parity(value: int) -> int:
    return value.bit_count() & 1


def span(vectors: tuple[int, ...] | list[int]) -> frozenset[int]:
    result = {0}
    for vector in vectors:
        result |= {value ^ vector for value in tuple(result)}
    return frozenset(result)


def basis(vectors) -> tuple[int, ...]:
    pivots: dict[int, int] = {}
    for vector in vectors:
        value = vector
        while value:
            pivot = value.bit_length() - 1
            if pivot in pivots:
                value ^= pivots[pivot]
            else:
                pivots[pivot] = value
                for other_pivot, other in tuple(pivots.items()):
                    if other_pivot != pivot and (other >> pivot) & 1:
                        pivots[other_pivot] = other ^ value
                break
    return tuple(pivots[pivot] for pivot in sorted(pivots, reverse=True))


def quadratic_planes():
    spaces = {
        span((left, right))
        for left, right in itertools.combinations(range(1, 16), 2)
        if left != right
    }
    return sorted(spaces, key=lambda space: tuple(sorted(space)))


def cubic_consequences(plane: frozenset[int]) -> frozenset[int]:
    generators = []
    plane_basis = basis(plane)
    for relation in plane_basis:
        for operation in range(4):
            result = 0
            for bit in range(4):
                if not (relation >> bit) & 1:
                    continue
                left, right = divmod(bit, 2)
                if operation == 0:
                    cubic = 2 * left + right
                elif operation == 1:
                    cubic = 4 + 2 * left + right
                elif operation == 2:
                    cubic = 4 * left + 2 * right
                else:
                    cubic = 4 * left + 2 * right + 1
                result ^= 1 << cubic
            generators.append(result)
    return span(generators)


def presentations():
    for plane in quadratic_planes():
        consequences = cubic_consequences(plane)
        for functional in range(1, 256):
            if all(parity(functional & value) == 0 for value in consequences):
                hyperplane = basis(
                    value
                    for value in range(1, 256)
                    if parity(functional & value) == 0
                )
                if len(hyperplane) != 7:
                    raise RuntimeError((plane, functional, hyperplane))
                yield plane, functional, hyperplane


def paths(parent: qpa.PathAlgebra, length: int):
    current = [(label, parent.generator(label)) for _, _, label in ARROWS]
    for _ in range(1, length):
        current = [
            (word + label, element * parent.generator(label))
            for word, element in current
            for _, _, label in ARROWS
        ]
    return current


def linear_combination(vector: int, elements):
    terms = [element for index, element in enumerate(elements) if vector >> index & 1]
    if not terms:
        raise ValueError("zero relation")
    return sum(terms[1:], terms[0])


def expression(vector: int, words: tuple[str, ...]) -> str:
    return "+".join(word for index, word in enumerate(words) if vector >> index & 1)


def cubic_representative(functional: int) -> int:
    return functional & -functional


def build(
    plane: frozenset[int],
    functional: int,
    cubic_hyperplane: tuple[int, ...],
    tail_mask: int,
):
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2), qpa.Quiver(["v"], list(ARROWS))
    )
    quadratic_elements = [element for _, element in paths(parent, 2)]
    cubic_elements = [element for _, element in paths(parent, 3)]
    cubic_tail = linear_combination(
        cubic_representative(functional), cubic_elements
    )
    relations = []
    for index, vector in enumerate(basis(plane)):
        relation = linear_combination(vector, quadratic_elements)
        if tail_mask & (1 << index):
            relation = relation + cubic_tail
        relations.append(relation)
    relations.extend(
        linear_combination(vector, cubic_elements) for vector in cubic_hyperplane
    )
    relations.extend(element for _, element in paths(parent, 4))
    quotient = parent.quotient(relations)
    if quotient.dimension() != "6":
        raise RuntimeError((plane, cubic_hyperplane, quotient.dimension()))
    return qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def residue_degree(module: qpa.MatrixModule) -> int:
    endomorphisms = module.endomorphism_algebra()
    return endomorphisms.dimension - len(endomorphisms.radical_basis_matrices)


def run(plane, functional, cubic_hyperplane, tail_mask: int, bound: int):
    modules = build(
        plane, functional, cubic_hyperplane, tail_mask
    ).all_indec_modules_of_length_at_most(bound)
    closures = {}
    unresolved = 0
    for index, module in enumerate(modules):
        closure = self_orthogonal_closure(module, 256, 1024)
        if closure.status == "certified":
            closures[index] = closure
        elif closure.status == "unresolved":
            unresolved += 1
    pairs = []
    for left, right in itertools.combinations(closures, 2):
        if mutually_orthogonal(
            modules[left], closures[left], modules[right], closures[right]
        ):
            pairs.append((left, right))
    return {
        "quadratic_relation_space": [
            expression(vector, QUADRATICS) for vector in basis(plane)
        ],
        "cubic_quotient_functional": f"{functional:02x}",
        "cubic_quotient_functional_support": expression(functional, CUBICS),
        "quadratic_socle_tail_mask": tail_mask,
        "module_bound": bound,
        "indecomposables": len(modules),
        "self_orthogonal": [
            {
                "index": index,
                "dimension": modules[index].dimension,
                "residue_degree": residue_degree(modules[index]),
            }
            for index in closures
        ],
        "compatible_pairs": [
            {
                "indices": pair,
                "dimensions": [modules[index].dimension for index in pair],
            }
            for pair in pairs
        ],
        "unresolved": unresolved,
        "witness": bool(pairs),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument(
        "--nontrivial-deformations",
        action="store_true",
        help="search the three nonzero quadratic socle-tail maps per graded case",
    )
    args = parser.parse_args()
    cases = list(presentations())
    if len(quadratic_planes()) != 35 or len(cases) != 63:
        raise RuntimeError((len(quadratic_planes()), len(cases)))
    search_cases = [
        (*case, tail_mask)
        for case in cases
        for tail_mask in (range(1, 4) if args.nontrivial_deformations else (0,))
    ]
    rows = []
    for index, case in enumerate(search_cases):
        row = run(*case, args.bound)
        rows.append(row)
        print(
            f"case={index + 1}/{len(search_cases)} indec={row['indecomposables']}"
            f" so={len(row['self_orthogonal'])}"
            f" pairs={len(row['compatible_pairs'])}"
            f" unresolved={row['unresolved']}",
            flush=True,
        )
        if row["witness"]:
            print("WITNESS", json.dumps(row, sort_keys=True), flush=True)
            break
    totals = {
        "graded_presentations": len(cases),
        "presentation_scope": len(search_cases),
        "searched": len(rows),
        "indecomposables": sum(int(row["indecomposables"]) for row in rows),
        "self_orthogonal": sum(len(row["self_orthogonal"]) for row in rows),
        "compatible_pairs": sum(len(row["compatible_pairs"]) for row in rows),
        "unresolved": sum(int(row["unresolved"]) for row in rows),
        "witnesses": sum(bool(row["witness"]) for row in rows),
    }
    print(json.dumps(totals, sort_keys=True))
    if args.output:
        args.output.write_text(
            json.dumps(
                {"field": "GF(2)", "module_side": "right", "rows": rows, "totals": totals},
                indent=2,
                sort_keys=True,
            )
            + "\n"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
