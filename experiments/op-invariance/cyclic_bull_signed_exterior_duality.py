"""Exact signed-exterior reversal certificate for the bull Coxeter graph.

This script must be run with Sage because the residual kernel chains are
solved exactly over Q(q):

    sage -python experiments/op-invariance/cyclic_bull_signed_exterior_duality.py

Use ``--degree K`` to replay selected recurrent degrees.  Candidate lookup for
direct block pairings uses finite-field character signatures, but every
accepted pairing is an exact Laurent transport certificate.  Every singular
self-block is then closed by an exact symmetric kernel chain over Q(q).
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import importlib.util
from itertools import product
import json
from pathlib import Path
import random

from sage.all import PolynomialRing, QQ, matrix


ROOT = Path(__file__).resolve().parents[2]
BASE_SOURCE = (
    ROOT / "experiments/op-invariance/cyclic_c4_signed_exterior_duality.py"
)
CERTIFICATE = (
    ROOT / "data/op-invariance/cyclic_bull_signed_exterior_duality.json"
)
SPEC = importlib.util.spec_from_file_location("recurrent_exterior_base", BASE_SOURCE)
RECURRENT = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(RECURRENT)

RANK = 5
EDGES = ((0, 1), (0, 2), (1, 2), (0, 3), (1, 4))
RECURRENT.RANK = RANK

POLYNOMIAL_RING = PolynomialRing(QQ, "q")
FIELD = POLYNOMIAL_RING.fraction_field()
Q = FIELD.gen()


def direct_block_analysis(degree, masks, table):
    action, blocks = RECURRENT.degree_action(table, masks)
    words = [
        word
        for length in range(1, 4)
        for word in product(range(RANK), repeat=length)
    ]
    word_index = {word: index for index, word in enumerate(words)}
    reverse_index = {
        word: word_index[tuple(reversed(word))] for word in words
    }
    signatures = {
        index: RECURRENT.character_signature(block, action, words)
        for index, block in enumerate(blocks)
    }
    groups = defaultdict(list)
    for index, block in enumerate(blocks):
        groups[(len(block), signatures[index])].append(index)

    remaining = set(range(len(blocks)))
    self_dual = 0
    paired = 0
    residual = []
    signature_length = len(words)
    while remaining:
        left = min(remaining)
        signature = signatures[left]
        reverse_signature = tuple(
            signature[offset + reverse_index[word]]
            for offset in (0, signature_length)
            for word in words
        )
        candidates = groups.get((len(blocks[left]), reverse_signature), [])
        found = None
        for right in candidates:
            if right == left or right not in remaining:
                continue
            certificate = RECURRENT.BASE.direct_certificate(
                blocks[left],
                blocks[right],
                action,
                RANK,
                20_000_033 * degree + 101 * left + right,
            )
            if certificate is not None:
                found = right
                break
        if found is None and left in candidates:
            certificate = RECURRENT.BASE.direct_certificate(
                blocks[left],
                blocks[left],
                action,
                RANK,
                10_000_019 * degree + left,
            )
            if certificate is not None:
                found = left
        remaining.remove(left)
        if found is None:
            residual.append(left)
        elif found == left:
            self_dual += 1
        else:
            remaining.remove(found)
            paired += 1

    summary = {
        "recurrent_subsets": len(masks),
        "nontrivial_scc_sizes": {
            str(size): count
            for size, count in sorted(Counter(map(len, blocks)).items())
        },
        "direct_self_dual_blocks": self_dual,
        "direct_block_pairs": paired,
    }
    return summary, action, blocks, residual


def block_family(block, action):
    position = {state: index for index, state in enumerate(block)}
    size = len(block)
    family = []
    for letter in range(RANK):
        entries = {}
        for state in block:
            source = position[state]
            readable, target, sign = action[letter][state]
            if readable:
                entries[(source, source)] = FIELD.one()
            if target in position:
                row = position[target]
                entries[(row, source)] = (
                    entries.get((row, source), FIELD.zero()) + sign * Q
                )
        family.append(matrix(FIELD, size, size, entries, sparse=True))
    return family


def formal_symmetric_top(block, action):
    space = RECURRENT.BASE.transport_space(
        block, block, action, RANK
    )
    coefficients = {
        component: FIELD(index + 1)
        for index, component in enumerate(space["good"])
    }
    size = len(block)
    entries = {}
    for row in range(size):
        for column in range(size):
            cell = row * size + column
            component = space["component"][cell]
            if component in coefficients:
                entries[(row, column)] = (
                    coefficients[component]
                    * space["sign"][cell]
                    * Q ** space["exponent"][cell]
                )
    raw = matrix(FIELD, size, size, entries, sparse=True)
    symmetric = raw + raw.transpose()
    return symmetric, len(space["good"])


def restrict_family(family, kernel_rows):
    columns = kernel_rows.transpose()
    pivot_rows = list(columns.transpose().pivots())
    square = columns.matrix_from_rows(pivot_rows)
    restricted = []
    for generator in family:
        image = generator * columns
        target = square.inverse() * image.matrix_from_rows(pivot_rows)
        if columns * target != image:
            raise AssertionError("kernel restriction failed")
        restricted.append(target)
    return restricted


def symmetric_system(family):
    size = family[0].nrows()
    cells = [
        (row, column)
        for row in range(size)
        for column in range(row, size)
    ]
    cell_index = {cell: index for index, cell in enumerate(cells)}

    def variable(row, column):
        if row > column:
            row, column = column, row
        return cell_index[(row, column)]

    entries = {}
    equation = 0
    for generator in family:
        for row in range(size):
            for column in range(row + 1, size):
                values = {}
                for middle in range(size):
                    left = generator[middle, column]
                    if left:
                        cell = variable(row, middle)
                        values[cell] = values.get(cell, FIELD.zero()) + left
                    right = generator[middle, row]
                    if right:
                        cell = variable(middle, column)
                        values[cell] = values.get(cell, FIELD.zero()) - right
                for cell, value in values.items():
                    if value:
                        entries[(equation, cell)] = value
                equation += 1
    return cells, matrix(
        FIELD, equation, len(cells), entries, sparse=True
    )


def choose_stage_form(family, seed):
    cells, system = symmetric_system(family)
    basis = system.right_kernel_matrix()
    if not basis.nrows():
        raise AssertionError("no symmetric stage intertwiner")
    size = family[0].nrows()
    rng = random.Random(seed)
    best = None
    best_rank = -1
    zero = basis.row(0) * 0
    for _ in range(8):
        vector = sum(
            (
                QQ(rng.randint(1, 1000)) * row
                for row in basis.rows()
            ),
            zero,
        )
        entries = {}
        for index, (row, column) in enumerate(cells):
            value = vector[index]
            if value:
                entries[(row, column)] = value
                entries[(column, row)] = value
        form = matrix(FIELD, size, size, entries, sparse=True)
        rank = form.rank()
        if rank > best_rank:
            best = form
            best_rank = rank
        if rank == size:
            break
    if best is None:
        raise AssertionError("failed to choose stage form")
    return best, basis.nrows()


def exact_kernel_chain(block, action, degree, block_index):
    family = block_family(block, action)
    form, components = formal_symmetric_top(block, action)
    for generator in family:
        if form * generator != generator.transpose() * form:
            raise AssertionError("formal top intertwining failed")
    rank = form.rank()
    kernel = form.right_kernel_matrix()
    if rank + kernel.nrows() != len(block):
        raise AssertionError("top rank/kernel sandwich failed")
    stages = []
    depth = 1
    while kernel.nrows():
        family = restrict_family(family, kernel)
        form, hom_dimension = choose_stage_form(
            family, 20260729 + 1009 * degree + block_index + depth
        )
        for generator in family:
            if form * generator != generator.transpose() * form:
                raise AssertionError("formal stage intertwining failed")
        stage_rank = form.rank()
        kernel = form.right_kernel_matrix()
        if stage_rank + kernel.nrows() != form.nrows():
            raise AssertionError("stage rank/kernel sandwich failed")
        stages.append(
            {
                "dimension": form.nrows(),
                "symmetric_hom_dimension": hom_dimension,
                "rank": stage_rank,
                "kernel": kernel.nrows(),
            }
        )
        depth += 1
        if depth > 8:
            raise AssertionError("kernel chain did not terminate")
    return {
        "block_index": block_index,
        "block_dimension": len(block),
        "top_transport_components": components,
        "top_rank": rank,
        "top_kernel": len(block) - rank,
        "stages": stages,
    }


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, action="append")
    return parser.parse_args()


def main():
    args = parse_args()
    states, table = RECURRENT.BASE.canonical_automaton(RANK, EDGES)
    semigroup, masks_by_degree = RECURRENT.recurrent_masks(table)
    expected = json.loads(CERTIFICATE.read_text())
    requested = (
        sorted(set(args.degree))
        if args.degree
        else sorted(masks_by_degree)
    )
    observed_degrees = {}
    for degree in requested:
        direct, action, blocks, residual = direct_block_analysis(
            degree, masks_by_degree[degree], table
        )
        chains = [
            exact_kernel_chain(blocks[index], action, degree, index)
            for index in residual
        ]
        observed = {**direct, "kernel_chains": chains}
        if observed != expected["degrees"][str(degree)]:
            raise AssertionError(
                (degree, observed, expected["degrees"][str(degree)])
            )
        observed_degrees[str(degree)] = observed
        print(json.dumps({"verified_degree": degree, **observed}), flush=True)

    summary = {
        "automaton_states": len(states),
        "transition_semigroup_size": len(semigroup),
        "maximum_recurrent_points": max(masks_by_degree),
    }
    for key, value in summary.items():
        if value != expected[key]:
            raise AssertionError((key, value, expected[key]))
    print(
        json.dumps(
            {
                "verified": True,
                **summary,
                "degrees": observed_degrees,
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
