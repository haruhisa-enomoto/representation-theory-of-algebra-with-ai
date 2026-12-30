"""Exact radical certificates for ``K_n-{01,02}``.

This Sage verifier has three modes:

``profile``
    Compute the canonical top form over ``Q(q)`` and triangularize its
    radical for one of the stable ``A``, ``C``, or ``D`` blocks.

``lift``
    Reconstruct sparse rank-seven radical orbit seeds, lift every relabeling
    to a target rank, and verify that they are exactly the target radical.
    The optional commutator check proves that the commutator image is a sum
    of the character on which generator zero vanishes.

``three-blocks``
    Pair every three-state SCC in exterior degrees two and three by an exact
    invertible Laurent transport.
"""

from __future__ import annotations

import argparse
from collections import Counter
from itertools import combinations, permutations
import json
from pathlib import Path
import sys

from sage.all import (
    GF,
    PolynomialRing,
    QQ,
    identity_matrix,
    matrix,
)


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat import cyclic_exterior_transport as transport  # noqa: E402
from subcat import op_adjacent_defect as adjacent  # noqa: E402


PRIME = 1_000_003
FINITE_FIELD = GF(PRIME)


def restrict_family(family, kernel_rows):
    """Restrict column-acting generators to an invariant row space."""

    columns = kernel_rows.transpose()
    pivot_rows = list(columns.transpose().pivots())
    square = columns.matrix_from_rows(pivot_rows)
    inverse = square.inverse()
    restricted = []
    for generator in family:
        image = generator * columns
        target = inverse * image.matrix_from_rows(pivot_rows)
        if columns * target != image:
            raise AssertionError("invariant-space restriction failed")
        restricted.append(target)
    return restricted


def top_form(data, field, q):
    """Return the canonical top transport form and generator family."""

    local_block = list(range(len(data.objects)))
    form, components = transport.formal_symmetric_top(
        local_block,
        data.action,
        data.rank,
        field,
        q,
    )
    family = transport.block_family(
        local_block,
        data.action,
        data.rank,
        field,
        q,
    )
    if not all(
        form * generator == generator.transpose() * form
        for generator in family
    ):
        raise AssertionError("top form does not intertwine")
    return form, family, components


def exact_action_profile(rank, block_name, action, dimension):
    """Triangularize one exact ``Q(q)`` radical from localized action."""

    polynomial_ring = PolynomialRing(QQ, "q")
    field = polynomial_ring.fraction_field()
    q = field.gen()
    local_block = list(range(dimension))
    form, components = transport.formal_symmetric_top(
        local_block, action, rank, field, q
    )
    family = transport.block_family(
        local_block, action, rank, field, q
    )
    if not all(
        form * generator == generator.transpose() * form
        for generator in family
    ):
        raise AssertionError("top form does not intertwine")
    radical = form.right_kernel_matrix()
    restricted = restrict_family(family, radical)
    successors = [[] for _ in range(radical.nrows())]
    for generator in restricted:
        for (row, column), value in generator.dict().items():
            if value and row != column:
                successors[column].append(row)
    sccs = transport.tarjan_sccs(successors)
    if any(len(component) != 1 for component in sccs):
        raise AssertionError(
            ("nontrivial radical SCC", list(map(len, sccs)))
        )

    depth_cache = {}

    def depth(vertex):
        if vertex not in depth_cache:
            depth_cache[vertex] = max(
                (
                    1 + depth(target)
                    for target in successors[vertex]
                ),
                default=0,
            )
        return depth_cache[vertex]

    characters = Counter()
    for index in range(radical.nrows()):
        values = tuple(
            generator[index, index] for generator in restricted
        )
        if any(value not in (0, 1) for value in values):
            raise AssertionError(("non-character diagonal", index, values))
        characters[
            tuple(
                letter
                for letter, value in enumerate(values)
                if value == 0
            )
        ] += 1
    return {
        "rank": rank,
        "ordinary_labels": rank - 3,
        "block": block_name,
        "dimension": dimension,
        "top_components": components,
        "top_rank": form.rank(),
        "radical_dimension": radical.nrows(),
        "longest_offdiagonal_path": max(
            (depth(vertex) for vertex in range(radical.nrows())),
            default=0,
        ),
        "character_multiplicities": {
            str(zero_set): multiplicity
            for zero_set, multiplicity in sorted(characters.items())
        },
        "specialized_form_ranks": {
            str(value): form.apply_map(
                lambda entry, value=value: entry.subs({q: value})
            ).rank()
            for value in (-1, 1, 2)
        },
    }


def exact_profile(rank, requested):
    """Triangularize one stable ``A``, ``C``, or ``D`` radical."""

    data = adjacent.block_data(rank, requested)
    return exact_action_profile(
        rank, requested, data.action, len(data.objects)
    )


def symmetry_mappings(data):
    """Return the ``S_(n-3) x S_2`` permutations of block objects."""

    object_position = {
        object_value: index
        for index, object_value in enumerate(data.objects)
    }
    ordinary = list(range(3, data.rank))
    result = []
    for ordinary_image in permutations(ordinary):
        for swap in (False, True):
            vertex_map = {
                0: 0,
                1: 2 if swap else 1,
                2: 1 if swap else 2,
                **dict(zip(ordinary, ordinary_image)),
            }
            result.append(
                [
                    object_position[
                        adjacent.transform_object(
                            data, object_value, vertex_map
                        )
                    ]
                    for object_value in data.objects
                ]
            )
    return result


def image_row(row, mapping):
    """Permute a row vector by an object mapping."""

    result = row * 0
    for source, target in enumerate(mapping):
        result[target] = row[source]
    return result


def orbit_seeds(data, radical):
    """Greedily choose sparse rows whose symmetry orbits span a radical."""

    mappings = symmetry_mappings(data)
    current = matrix(
        FINITE_FIELD, 0, len(data.objects), sparse=True
    )
    seeds = []
    candidates = sorted(
        radical.rows(),
        key=lambda row: sum(int(bool(value)) for value in row),
    )
    for row in candidates:
        if row in current.row_space():
            continue
        orbit = matrix(
            FINITE_FIELD,
            [image_row(row, mapping) for mapping in mappings],
            sparse=True,
        )
        old_rank = current.rank()
        current = current.stack(orbit).row_space().basis_matrix()
        used = set()
        for index, value in enumerate(row):
            if value:
                used |= adjacent.ordinary_support(
                    data, data.objects[index]
                )
        seeds.append(
            {
                "row": row,
                "terms": sum(int(bool(value)) for value in row),
                "ordinary_support": len(used),
                "orbit_rank_increment": current.rank() - old_rank,
                "cumulative_rank": current.rank(),
            }
        )
    if current.row_space() != radical.row_space():
        raise AssertionError("orbit seeds do not span the source radical")
    return seeds


def translate_seed(seed, source, target):
    """Lift one source seed through every target relabeling."""

    source_support = [
        index for index, value in enumerate(seed) if value
    ]
    used_labels = sorted(
        {
            coordinate
            for index in source_support
            for coordinate in adjacent.ordinary_support(
                source, source.objects[index]
            )
        }
    )
    target_position = {
        object_value: index
        for index, object_value in enumerate(target.objects)
    }
    target_ordinary = list(range(3, target.rank))
    result = []
    for ordinary_image in permutations(
        target_ordinary, len(used_labels)
    ):
        for swap in (False, True):
            vertex_map = {
                0: 0,
                1: 2 if swap else 1,
                2: 1 if swap else 2,
                **dict(zip(used_labels, ordinary_image)),
            }
            row = matrix(
                FINITE_FIELD,
                1,
                len(target.objects),
                sparse=True,
            ).row(0)
            for source_index in source_support:
                # The source root indices differ from the target root indices,
                # so rebuild the transformed vectors in the target root data.
                image_states = []
                for state in source.objects[source_index]:
                    image_roots = []
                    for root in source.states[state]:
                        vector = source.roots[root]
                        image = [0] * target.rank
                        for coordinate, value in enumerate(vector):
                            if value:
                                image[vertex_map[coordinate]] = value
                        image_roots.append(
                            target.root_index[tuple(image)]
                        )
                    image_states.append(
                        target.state_index[frozenset(image_roots)]
                    )
                target_object = tuple(sorted(image_states))
                row[target_position[target_object]] += seed[source_index]
            result.append(row)
    return result


def centered_exact(rows):
    """Lift finite-field rows to their centered integer representatives."""

    values = []
    for row in rows:
        values.append(
            [
                integer
                if (integer := int(value)) <= PRIME // 2
                else integer - PRIME
                for value in row
            ]
        )
    return matrix(QQ, values, sparse=True).row_space().basis_matrix()


def lift_certificate(target_rank, requested, exact, commutator):
    """Lift rank-seven radical templates to one target rank."""

    source = adjacent.block_data(7, requested)
    target = adjacent.block_data(target_rank, requested)
    source_form, _, _ = top_form(
        source, FINITE_FIELD, FINITE_FIELD(17)
    )
    target_form, _, _ = top_form(
        target, FINITE_FIELD, FINITE_FIELD(17)
    )
    source_radical = source_form.right_kernel_matrix()
    target_radical = target_form.right_kernel_matrix()
    seeds = orbit_seeds(source, source_radical)
    lifted_rows = []
    for seed in seeds:
        lifted_rows.extend(
            translate_seed(seed["row"], source, target)
        )
    lifted = matrix(
        FINITE_FIELD, lifted_rows, sparse=True
    ).row_space().basis_matrix()
    if lifted * target_form:
        raise AssertionError("lifted rows do not annihilate the target form")
    if lifted.row_space() != target_radical.row_space():
        raise AssertionError("lifted rows are not the full target radical")

    result = {
        "source_rank": 7,
        "target_rank": target_rank,
        "block": requested,
        "seed_count": len(seeds),
        "maximum_seed_terms": max(seed["terms"] for seed in seeds),
        "maximum_seed_ordinary_support": max(
            seed["ordinary_support"] for seed in seeds
        ),
        "seed_profile": [
            {
                key: value
                for key, value in seed.items()
                if key != "row"
            }
            for seed in seeds
        ],
        "lifted_rows": len(lifted_rows),
        "lifted_rank": lifted.nrows(),
        "target_radical_dimension": target_radical.nrows(),
        "finite_field_prime": PRIME,
    }
    if not exact:
        return result

    exact_basis = centered_exact(lifted_rows)
    polynomial_ring = PolynomialRing(QQ, "q")
    field = polynomial_ring.fraction_field()
    q = field.gen()
    exact_form, exact_family, _ = top_form(target, field, q)
    exact_basis_over_field = matrix(field, exact_basis)
    if exact_basis_over_field * exact_form:
        raise AssertionError("exact lifted rows do not annihilate")
    if exact_basis.nrows() != target_radical.nrows():
        raise AssertionError("exact lifted rank is too small")
    result["exact_lifted_rank"] = exact_basis.nrows()
    result["exact_annihilates"] = True

    if commutator:
        commutator_rows = []
        for left, right in combinations(exact_family, 2):
            commutator = left * right - right * left
            commutator_rows.extend(
                (
                    exact_basis_over_field * commutator.transpose()
                ).rows()
            )
        commutator_space = matrix(
            field, commutator_rows, sparse=True
        ).row_space().basis_matrix()
        expected = (
            0
            if requested == "D"
            else (target_rank - 3) * (2 if requested == "C" else 1)
        )
        if commutator_space.nrows() != expected:
            raise AssertionError(
                ("commutator image dimension", commutator_space.nrows())
            )
        character = True
        if expected:
            restricted = restrict_family(
                exact_family, commutator_space
            )
            identity = identity_matrix(
                field, expected, sparse=True
            )
            character = (
                restricted[0].is_zero()
                and all(
                    generator == identity
                    for generator in restricted[1:]
                )
            )
        if not character:
            raise AssertionError("commutator image is not the zero-0 character")
        result.update(
            {
                "commutator_image_dimension": expected,
                "commutator_image_zero0_character": True,
                "commutator_square_zero": True,
            }
        )
    return result


def exact_transport(left, right, action, rank, field, q):
    """Construct the canonical exact transport between two three-blocks."""

    space = transport.transport_space(left, right, action, rank)
    coefficients = {
        component: field(index + 1)
        for index, component in enumerate(space["good"])
    }
    size = len(left)
    entries = {}
    for row in range(size):
        for column in range(size):
            cell = row * size + column
            component = space["component"][cell]
            if component in coefficients:
                entries[(row, column)] = (
                    coefficients[component]
                    * space["sign"][cell]
                    * q ** space["exponent"][cell]
                )
    result = matrix(field, size, size, entries, sparse=True)
    return space, result, result.det()


def pair_three_blocks(blocks, action, rank, field, q):
    """Greedily pair all three-blocks by exact Laurent transports."""

    remaining = set(range(len(blocks)))
    records = []
    while remaining:
        left_index = min(remaining)
        found = None
        for right_index in sorted(remaining - {left_index}):
            space, transport_matrix, determinant = exact_transport(
                blocks[left_index],
                blocks[right_index],
                action,
                rank,
                field,
                q,
            )
            if determinant:
                found = right_index
                records.append(
                    (
                        len(space["good"]),
                        space["component_count"],
                        str(transport_matrix),
                        str(determinant.factor()),
                    )
                )
                break
        if found is None:
            raise AssertionError(("unpaired three-block", left_index))
        remaining.remove(left_index)
        remaining.remove(found)
    return records


def three_block_certificate(rank):
    """Pair all degree-two and degree-three three-state SCCs."""

    states, table = transport.canonical_automaton(
        rank, adjacent.edges(rank)
    )
    recurrent = adjacent.recurrent_state_block(table)
    pairs, pair_action, pair_blocks = adjacent.subset_action_blocks(
        table, recurrent, 2
    )
    degree_two = [block for block in pair_blocks if len(block) == 3]
    adjacency = {
        index: set() for index in range(len(recurrent))
    }
    local_position = {
        state: index for index, state in enumerate(recurrent)
    }
    for block in pair_blocks:
        for index in block:
            left, right = pairs[index]
            left = local_position[left]
            right = local_position[right]
            adjacency[left].add(right)
            adjacency[right].add(left)
    cliques = adjacent.cliques_from_adjacency(adjacency)
    _, degree_three_action, degree_three_blocks = adjacent.clique_action(
        cliques[3], table, recurrent
    )
    degree_three = [
        block for block in degree_three_blocks if len(block) == 3
    ]

    polynomial_ring = PolynomialRing(QQ, "q")
    field = polynomial_ring.fraction_field()
    q = field.gen()
    result = {}
    for degree, blocks, action in (
        (2, degree_two, pair_action),
        (3, degree_three, degree_three_action),
    ):
        profile = Counter(
            pair_three_blocks(blocks, action, rank, field, q)
        )
        result[str(degree)] = {
            "blocks": len(blocks),
            "pairs": len(blocks) // 2,
            "transport_types": [
                {
                    "multiplicity": multiplicity,
                    "good_components": record[0],
                    "component_count": record[1],
                    "matrix": record[2],
                    "determinant": record[3],
                }
                for record, multiplicity in sorted(profile.items())
            ],
        }
    return {
        "rank": rank,
        "ordinary_labels": rank - 3,
        "degrees": result,
    }


def higher_block_certificate(rank):
    """Profile every non-three-state SCC in degrees three and four."""

    states, table = transport.canonical_automaton(
        rank, adjacent.edges(rank)
    )
    recurrent = adjacent.recurrent_state_block(table)
    pairs, _, pair_blocks = adjacent.subset_action_blocks(
        table, recurrent, 2
    )
    adjacency = {
        index: set() for index in range(len(recurrent))
    }
    local_position = {
        state: index for index, state in enumerate(recurrent)
    }
    for block in pair_blocks:
        for index in block:
            left, right = pairs[index]
            left = local_position[left]
            right = local_position[right]
            adjacency[left].add(right)
            adjacency[right].add(left)
    cliques = adjacent.cliques_from_adjacency(adjacency)
    records = {}
    for degree in (3, 4):
        _, action, blocks = adjacent.clique_action(
            cliques[degree], table, recurrent
        )
        profiles = []
        for index, block in enumerate(blocks):
            if len(block) == 3:
                continue
            profiles.append(
                exact_action_profile(
                    rank,
                    f"degree_{degree}_block_{index}",
                    adjacent.localize_action(action, block),
                    len(block),
                )
            )
        records[str(degree)] = profiles
    return {
        "rank": rank,
        "ordinary_labels": rank - 3,
        "degrees": records,
    }


def parse_args():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="mode", required=True)

    profile = subparsers.add_parser("profile")
    profile.add_argument("rank", type=int)
    profile.add_argument("block", choices=("A", "C", "D"))

    lift = subparsers.add_parser("lift")
    lift.add_argument("target_rank", type=int)
    lift.add_argument("block", choices=("A", "C", "D"))
    lift.add_argument("--exact", action="store_true")
    lift.add_argument("--commutator", action="store_true")

    three = subparsers.add_parser("three-blocks")
    three.add_argument("rank", type=int, nargs="?", default=7)

    higher = subparsers.add_parser("higher-blocks")
    higher.add_argument("rank", type=int, nargs="?", default=7)
    return parser.parse_args()


def main():
    args = parse_args()
    if args.mode == "profile":
        result = exact_profile(args.rank, args.block)
    elif args.mode == "lift":
        if args.target_rank < 7:
            raise ValueError("target rank must be at least seven")
        if args.commutator and not args.exact:
            raise ValueError("--commutator requires --exact")
        result = lift_certificate(
            args.target_rank,
            args.block,
            args.exact,
            args.commutator,
        )
    elif args.mode == "three-blocks":
        result = three_block_certificate(args.rank)
    else:
        result = higher_block_certificate(args.rank)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
