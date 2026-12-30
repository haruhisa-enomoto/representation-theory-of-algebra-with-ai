#!/usr/bin/env python3
"""Verify the omitted (2,3) and target (3,3) two-point monomial strata."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import string
from collections import Counter, deque
from importlib.metadata import version
from pathlib import Path

import qpa


DIMENSION_BOUND = 16
STRATA = ((2, 3), (3, 3))


def subsets(values, maximum_size, *, nonempty=False):
    values = tuple(sorted(values))
    first_size = 1 if nonempty else 0
    for size in range(first_size, min(len(values), maximum_size) + 1):
        yield from map(frozenset, itertools.combinations(values, size))


def endpoints(word, forward_arrow_count):
    source = 0 if word[0] < forward_arrow_count else 1
    target = 1 - source if len(word) % 2 else source
    return source, target


def extensions(previous):
    return {
        left + (right[-1],)
        for left in previous
        for right in previous
        if left[1:] == right[:-1]
    }


def terminal_languages(forward_count, backward_count):
    """All non-radical-square-zero factorial languages through dimension 16."""

    forward = tuple(range(forward_count))
    backward = tuple(range(forward_count, forward_count + backward_count))
    quadratics = {(left, right) for left in forward for right in backward}
    quadratics |= {(left, right) for left in backward for right in forward}
    budget = DIMENSION_BOUND - (2 + forward_count + backward_count)

    def descend(layers, tips, remaining):
        candidates = extensions(layers[-1])
        for normal in subsets(candidates, remaining):
            next_tips = tips | (candidates - normal)
            if not normal:
                yield tuple(layers), frozenset(next_tips)
                continue
            yield from descend(layers + [normal], next_tips, remaining - len(normal))

    for normal_quadratics in subsets(quadratics, budget, nonempty=True):
        yield from descend(
            [normal_quadratics],
            quadratics - normal_quadratics,
            budget - len(normal_quadratics),
        )


def endpoint_bounded_subsets(candidates, remaining, forward_count):
    groups = [[] for _ in range(4)]
    for word in sorted(candidates):
        source, target = endpoints(word, forward_count)
        groups[2 * source + target].append(word)
    choices = []
    for group, bound in zip(groups, remaining, strict=True):
        choices.append(
            tuple(
                frozenset(combination)
                for size in range(min(len(group), bound) + 1)
                for combination in itertools.combinations(group, size)
            )
        )
    for pieces in itertools.product(*choices):
        yield frozenset().union(*pieces)


def target_terminal_languages_3x3(target_cartan):
    """Generate only languages with one requested dimension-16 Cartan matrix."""

    forward_count = 3
    base = ((1, 3), (3, 1))
    remaining = tuple(
        target_cartan[source][target] - base[source][target]
        for source in range(2)
        for target in range(2)
    )
    assert sum(remaining) == 8 and min(remaining) >= 0
    forward = tuple(range(3))
    backward = tuple(range(3, 6))
    quadratics = {(left, right) for left in forward for right in backward}
    quadratics |= {(left, right) for left in backward for right in forward}

    def used_endpoint_counts(words):
        answer = [0, 0, 0, 0]
        for word in words:
            source, target = endpoints(word, forward_count)
            answer[2 * source + target] += 1
        return answer

    def descend(layers, tips, still_needed):
        candidates = extensions(layers[-1])
        for normal in endpoint_bounded_subsets(candidates, still_needed, forward_count):
            if not normal:
                continue
            next_needed = tuple(
                value - consumed
                for value, consumed in zip(
                    still_needed, used_endpoint_counts(normal), strict=True
                )
            )
            next_tips = tips | (candidates - normal)
            if not any(next_needed):
                yield (
                    tuple(layers + [normal]),
                    frozenset(next_tips | extensions(normal)),
                )
                continue
            yield from descend(layers + [normal], next_tips, next_needed)

    for normal_quadratics in endpoint_bounded_subsets(
        quadratics, remaining, forward_count
    ):
        if not normal_quadratics:
            continue
        next_needed = tuple(
            value - consumed
            for value, consumed in zip(
                remaining, used_endpoint_counts(normal_quadratics), strict=True
            )
        )
        tips = quadratics - normal_quadratics
        if not any(next_needed):
            yield (normal_quadratics,), frozenset(tips | extensions(normal_quadratics))
            continue
        yield from descend([normal_quadratics], tips, next_needed)


def cartan_matrix(forward_count, backward_count, layers):
    matrix = [[1, forward_count], [backward_count, 1]]
    for layer in layers:
        for word in layer:
            source, target = endpoints(word, forward_count)
            matrix[source][target] += 1
    return matrix


def determinant(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def tail_table(forward_count, layers, tips):
    normal = set().union(*layers)
    table = {}
    for tip in tips:
        options = {
            word
            for word in normal
            if len(word) >= 2
            and endpoints(word, forward_count) == endpoints(tip, forward_count)
            and (len(word), word) < (len(tip), tip)
        }
        if options:
            table[tip] = frozenset(options)
    return table


def arrow_maps(forward_count, backward_count):
    for forward_values in itertools.permutations(range(forward_count)):
        for backward_values in itertools.permutations(range(backward_count)):
            yield {
                **{index: forward_values[index] for index in range(forward_count)},
                **{
                    forward_count + index: forward_count + backward_values[index]
                    for index in range(backward_count)
                },
            }
    if forward_count != backward_count:
        return
    for forward_values in itertools.permutations(range(forward_count)):
        for backward_values in itertools.permutations(range(backward_count)):
            yield {
                **{
                    index: forward_count + forward_values[index]
                    for index in range(forward_count)
                },
                **{
                    forward_count + index: backward_values[index]
                    for index in range(backward_count)
                },
            }


def transformed_signature(layers, arrow_map, *, opposite=False):
    words = set().union(*layers)
    return tuple(
        sorted(
            tuple(arrow_map[index] for index in (reversed(word) if opposite else word))
            for word in words
        )
    )


def canonical_signature(forward_count, backward_count, layers, *, include_opposite):
    return min(
        transformed_signature(layers, arrow_map, opposite=opposite)
        for arrow_map in arrow_maps(forward_count, backward_count)
        for opposite in ((False, True) if include_opposite else (False,))
    )


def layers_and_tips_from_signature(forward_count, backward_count, signature):
    maximum_length = max(map(len, signature))
    layers = tuple(
        frozenset(word for word in signature if len(word) == length)
        for length in range(2, maximum_length + 1)
    )
    forward = tuple(range(forward_count))
    backward = tuple(range(forward_count, forward_count + backward_count))
    candidates = {(left, right) for left in forward for right in backward}
    candidates |= {(left, right) for left in backward for right in forward}
    tips = set()
    for layer in layers:
        tips |= candidates - layer
        candidates = extensions(layer)
    tips |= candidates
    return layers, frozenset(tips)


def minimum_coordinate_representatives(forward_count, backward_count, signature):
    layers, _ = layers_and_tips_from_signature(forward_count, backward_count, signature)
    all_candidates = []
    long_tip_candidates = []
    for arrow_map in arrow_maps(forward_count, backward_count):
        for opposite in (False, True):
            transformed = transformed_signature(layers, arrow_map, opposite=opposite)
            transformed_layers, transformed_tips = layers_and_tips_from_signature(
                forward_count, backward_count, transformed
            )
            tails = tail_table(forward_count, transformed_layers, transformed_tips)
            coordinate_count = sum(map(len, tails.values()))
            all_candidates.append((coordinate_count, transformed))
            if any(len(tip) >= 3 and tails[tip] for tip in tails):
                long_tip_candidates.append((coordinate_count, transformed))
    minimum_all, representative_all = min(all_candidates)
    if not long_tip_candidates:
        return minimum_all, representative_all, None, None
    minimum_long, representative_long = min(long_tip_candidates)
    return minimum_all, representative_all, minimum_long, representative_long


def normalized_cartan_key(cartan, *, equal_arrow_counts):
    a, b = cartan[0]
    c, d = cartan[1]
    values = [((a, b), (c, d)), ((d, b), (c, a))]
    if equal_arrow_counts:
        values.extend([((d, c), (b, a)), ((a, c), (b, d))])
    return min(values)


def matrix_key(matrix):
    return json.dumps(matrix, separators=(",", ":"))


def counter_json(counter):
    return {str(key): value for key, value in sorted(counter.items())}


def matrix_counter_json(counter):
    return {
        matrix_key([list(row) for row in key]): value
        for key, value in sorted(counter.items())
    }


def signature_digest(signature):
    encoded = json.dumps(signature, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


def enumerate_stratum(forward_count, backward_count):
    target_restricted = (forward_count, backward_count) == (3, 3)
    target_cartans = (((3, 4), (4, 5)), ((5, 4), (4, 3)))
    if target_restricted:
        source = itertools.chain.from_iterable(
            target_terminal_languages_3x3(target) for target in target_cartans
        )
        ambient_total = 0
    else:
        source = terminal_languages(forward_count, backward_count)
        ambient_total = 1  # The omitted radical-square-zero language.

    negative = 0
    long_deformable = 0
    isomorphism_signatures = set()
    opposite_signatures = set()
    long_isomorphism_signatures = set()
    long_opposite_signatures = set()
    labeled_matrices = Counter()
    labeled_dimensions = Counter()
    for layers, tips in source:
        ambient_total += 1
        cartan = cartan_matrix(forward_count, backward_count, layers)
        if target_restricted:
            assert tuple(map(tuple, cartan)) in target_cartans
        if determinant(cartan) != -1:
            continue
        negative += 1
        labeled_matrices[tuple(map(tuple, cartan))] += 1
        labeled_dimensions[sum(map(sum, cartan))] += 1
        iso = canonical_signature(
            forward_count,
            backward_count,
            layers,
            include_opposite=False,
        )
        opposite = canonical_signature(
            forward_count,
            backward_count,
            layers,
            include_opposite=True,
        )
        isomorphism_signatures.add(iso)
        opposite_signatures.add(opposite)
        tails = tail_table(forward_count, layers, tips)
        if any(len(tip) >= 3 and tails[tip] for tip in tails):
            long_deformable += 1
            long_isomorphism_signatures.add(iso)
            long_opposite_signatures.add(opposite)

    representatives = []
    all_coordinates = Counter()
    long_coordinates = Counter()
    normalized_matrices = Counter()
    orbit_dimensions = Counter()
    for canonical in opposite_signatures:
        minimum_all, representative_all, minimum_long, representative_long = (
            minimum_coordinate_representatives(forward_count, backward_count, canonical)
        )
        representative = (
            representative_long
            if representative_long is not None
            else representative_all
        )
        layers, _ = layers_and_tips_from_signature(
            forward_count, backward_count, representative
        )
        cartan = cartan_matrix(forward_count, backward_count, layers)
        all_coordinates[minimum_all] += 1
        if minimum_long is not None:
            long_coordinates[minimum_long] += 1
        normalized_matrices[
            normalized_cartan_key(
                cartan, equal_arrow_counts=forward_count == backward_count
            )
        ] += 1
        orbit_dimensions[sum(map(sum, cartan))] += 1
        representatives.append(
            {
                "canonical": canonical,
                "representative": representative,
                "minimum_all_coordinates": minimum_all,
                "minimum_long_coordinates": minimum_long,
            }
        )

    summary = {
        "scope": (
            "dimension-16 Cartan targets [[3,4],[4,5]] and vertex swap"
            if target_restricted
            else "all finite factorial languages of dimension at most 16"
        ),
        "ambient_labeled_languages": ambient_total,
        "determinant_minus_one_labeled_languages": negative,
        "isomorphism_orbits": len(isomorphism_signatures),
        "isomorphism_and_opposite_orbits": len(opposite_signatures),
        "long_tip_deformable_labeled_languages": long_deformable,
        "long_tip_deformable_isomorphism_orbits": len(long_isomorphism_signatures),
        "long_tip_deformable_isomorphism_and_opposite_orbits": len(
            long_opposite_signatures
        ),
        "labeled_cartan_distribution": matrix_counter_json(labeled_matrices),
        "labeled_dimension_distribution": counter_json(labeled_dimensions),
        "normalized_orbit_cartan_distribution": matrix_counter_json(
            normalized_matrices
        ),
        "orbit_dimension_distribution": counter_json(orbit_dimensions),
        "minimum_all_tail_coordinate_distribution": counter_json(all_coordinates),
        "minimum_nonzero_tail_coordinate_distribution": counter_json(
            Counter({key: value for key, value in all_coordinates.items() if key > 0})
        ),
        "nontrivial_fixed_tip_deformation_orbits": sum(
            value for key, value in all_coordinates.items() if key > 0
        ),
        "minimum_long_tip_coordinate_distribution": counter_json(long_coordinates),
    }
    return summary, sorted(representatives, key=lambda row: row["canonical"])


def arrow_data(forward_count, backward_count):
    count = forward_count + backward_count
    names = tuple(string.ascii_lowercase[:count])
    arrows = tuple(
        ("v0", "v1", names[index]) for index in range(forward_count)
    ) + tuple(
        ("v1", "v0", names[forward_count + index]) for index in range(backward_count)
    )
    return names, arrows


def path_element(generators, word):
    answer = generators[word[0]]
    for arrow in word[1:]:
        answer = answer * generators[arrow]
    return answer


def path_string(names, word):
    return "*".join(names[index] for index in word)


def build_monomial_quotient(forward_count, backward_count, tips):
    names, arrows = arrow_data(forward_count, backward_count)
    parent = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(["v0", "v1"], list(arrows)))
    generators = tuple(parent.generator(name) for name in names)
    relations = [path_element(generators, tip) for tip in sorted(tips)]
    return names, parent, parent.quotient(relations)


def reduced_signature(parent, quotient):
    reduced = quotient.groebner_basis.completely_reduced_basis()
    relations = reduced.as_list
    tips = {
        str(parent.tip_monomial_and_coefficient_of_vector([relation])[1])
        for relation in relations
    }
    nontips = {str(value) for value in reduced.nontips()}
    return tips, nontips


def existing_class(classes, candidate):
    for index, representative in enumerate(classes):
        if (
            representative.dimension_vector == candidate.dimension_vector
            and representative.isomorphic_to(candidate)
        ):
            return index
    return None


def directed_cycle(edges):
    state = [0] * len(edges)
    stack = []
    position = {}

    def visit(source):
        state[source] = 1
        position[source] = len(stack)
        stack.append(source)
        for target in edges[source]:
            if state[target] == 0:
                answer = visit(target)
                if answer is not None:
                    return answer
            elif state[target] == 1:
                return stack[position[target] :] + [target]
        stack.pop()
        position.pop(source)
        state[source] = 2
        return None

    for source in range(len(edges)):
        if state[source] == 0:
            answer = visit(source)
            if answer is not None:
                return answer
    return None


def path_to_vertex(edges, target):
    predecessor = {0: None}
    queue = deque([0])
    while queue:
        source = queue.popleft()
        if source == target:
            break
        for child in edges[source]:
            if child not in predecessor:
                predecessor[child] = source
                queue.append(child)
    assert target in predecessor
    answer = []
    cursor = target
    while cursor is not None:
        answer.append(cursor)
        cursor = predecessor[cursor]
    return list(reversed(answer))


def simple_resolution_outcome(simple, *, class_bound):
    if simple.is_projective:
        return {"status": "finite", "projective_dimension": 0}
    classes = [simple]
    edges = [[]]
    syzygy_dimensions = []
    cursor = 0
    while cursor < len(classes):
        syzygy = classes[cursor].first_syzygy()
        syzygy_dimensions.append(list(syzygy.dimension_vector))
        if not syzygy.is_zero:
            for summand in syzygy.decompose():
                if summand.is_projective:
                    continue
                target = existing_class(classes, summand)
                if target is None:
                    assert len(classes) < class_bound
                    target = len(classes)
                    classes.append(summand)
                    edges.append([])
                edges[cursor].append(target)
        cursor += 1

    cycle = directed_cycle(edges)
    if cycle is not None:
        prefix = path_to_vertex(edges, cycle[0])
        witness_pairs = list(zip(prefix, prefix[1:], strict=False))
        witness_pairs += list(zip(cycle, cycle[1:], strict=False))
        witness_nodes = sorted({index for pair in witness_pairs for index in pair})
        witness_classes = [
            {
                "class": index,
                "dimension_vector": list(classes[index].dimension_vector),
                "syzygy_dimension_vector": syzygy_dimensions[index],
            }
            for index in witness_nodes
        ]
        witness_edges = []
        for source, target in witness_pairs:
            assert target in edges[source]
            witness_edges.append([source, target, edges[source].count(target)])
        return {
            "status": "infinite_summand_cycle",
            "classes_explored": len(classes),
            "path_to_cycle": prefix,
            "cycle": cycle,
            "witness_classes": witness_classes,
            "witness_edges": witness_edges,
        }

    indegrees = [0] * len(classes)
    for targets in edges:
        for target in set(targets):
            indegrees[target] += 1
    queue = deque(index for index, value in enumerate(indegrees) if value == 0)
    order = []
    while queue:
        source = queue.popleft()
        order.append(source)
        for target in set(edges[source]):
            indegrees[target] -= 1
            if indegrees[target] == 0:
                queue.append(target)
    assert len(order) == len(classes)
    projective_dimensions = [0] * len(classes)
    for source in reversed(order):
        projective_dimensions[source] = 1 + max(
            (projective_dimensions[target] for target in edges[source]),
            default=0,
        )
    exact = projective_dimensions[0]
    assert simple.projective_dimension(exact) == exact
    return {
        "status": "finite",
        "projective_dimension": exact,
        "classes_explored": len(classes),
    }


def orientation_certificate(quotient, *, class_bound):
    finite_dimensions = []
    for simple_index, simple in enumerate(quotient.simple_modules()):
        outcome = simple_resolution_outcome(simple, class_bound=class_bound)
        if outcome["status"] == "infinite_summand_cycle":
            return {"simple_index": simple_index, **outcome}
        finite_dimensions.append(outcome["projective_dimension"])
    return {
        "status": "finite_global_dimension",
        "global_dimension": max(finite_dimensions),
    }


def verify_orbit(
    forward_count,
    backward_count,
    orbit_index,
    representative_row,
    *,
    class_bound,
):
    signature = representative_row["representative"]
    layers, tips = layers_and_tips_from_signature(
        forward_count, backward_count, signature
    )
    tails = tail_table(forward_count, layers, tips)
    coordinates = tuple(
        (tip, tail) for tip in sorted(tails) for tail in sorted(tails[tip])
    )
    expected_coordinate_count = (
        representative_row["minimum_long_coordinates"]
        if representative_row["minimum_long_coordinates"] is not None
        else representative_row["minimum_all_coordinates"]
    )
    assert len(coordinates) == expected_coordinate_count
    names, parent, quotient = build_monomial_quotient(
        forward_count, backward_count, tips
    )
    actual_tips, actual_nontips = reduced_signature(parent, quotient)
    expected_tips = {path_string(names, tip) for tip in tips}
    expected_nontips = {
        "v0",
        "v1",
        *names,
        *(path_string(names, word) for word in signature),
    }
    assert actual_tips == expected_tips
    assert actual_nontips == expected_nontips
    assert quotient.is_admissible
    dimension = int(quotient.dimension())
    assert dimension == len(expected_nontips)
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    cartan = algebra.cartan_matrix()
    assert cartan == cartan_matrix(forward_count, backward_count, layers)
    assert determinant(cartan) == -1
    direct = orientation_certificate(quotient, class_bound=class_bound)
    opposite = orientation_certificate(quotient.opposite(), class_bound=class_bound)
    assert direct["status"] == "infinite_summand_cycle"
    assert opposite["status"] == "infinite_summand_cycle"
    return {
        "orbit_index": orbit_index,
        "canonical_signature": [list(word) for word in representative_row["canonical"]],
        "canonical_signature_sha256": signature_digest(representative_row["canonical"]),
        "normal_signature": [path_string(names, word) for word in signature],
        "minimal_tips": sorted(expected_tips),
        "nontips": sorted(expected_nontips),
        "tail_coordinates": [
            {
                "tip": path_string(names, tip),
                "tail": path_string(names, tail),
            }
            for tip, tail in coordinates
        ],
        "coordinate_count": len(coordinates),
        "minimum_all_tail_coordinate_count": representative_row[
            "minimum_all_coordinates"
        ],
        "minimum_long_tip_coordinate_count": representative_row[
            "minimum_long_coordinates"
        ],
        "dimension": dimension,
        "loewy_length": quotient.loewy_length,
        "cartan_matrix": cartan,
        "direct_cycle_certificate": direct,
        "opposite_cycle_certificate": opposite,
    }


EXPECTED_ENUMERATION = {
    "2x3": {
        "ambient_labeled_languages": 171529,
        "determinant_minus_one_labeled_languages": 7815,
        "isomorphism_orbits": 684,
        "isomorphism_and_opposite_orbits": 347,
        "long_tip_deformable_labeled_languages": 7234,
        "long_tip_deformable_isomorphism_orbits": 642,
        "long_tip_deformable_isomorphism_and_opposite_orbits": 323,
        "nontrivial_fixed_tip_deformation_orbits": 342,
        "normalized_orbit_cartan_distribution": {
            "[[1,2],[3,5]]": 3,
            "[[2,3],[3,4]]": 12,
            "[[3,2],[5,3]]": 20,
            "[[3,4],[4,5]]": 312,
        },
        "minimum_all_tail_coordinate_distribution": {
            "0": 5,
            "1": 8,
            "2": 11,
            "3": 21,
            "4": 27,
            "5": 34,
            "6": 31,
            "7": 38,
            "8": 39,
            "9": 39,
            "10": 34,
            "11": 27,
            "12": 15,
            "13": 10,
            "14": 5,
            "15": 3,
        },
    },
    "3x3": {
        "ambient_labeled_languages": 78120,
        "determinant_minus_one_labeled_languages": 78120,
        "isomorphism_orbits": 1121,
        "isomorphism_and_opposite_orbits": 584,
        "long_tip_deformable_labeled_languages": 74132,
        "long_tip_deformable_isomorphism_orbits": 1120,
        "long_tip_deformable_isomorphism_and_opposite_orbits": 583,
        "nontrivial_fixed_tip_deformation_orbits": 584,
        "normalized_orbit_cartan_distribution": {"[[3,4],[4,5]]": 584},
        "minimum_all_tail_coordinate_distribution": {
            "1": 1,
            "2": 4,
            "3": 15,
            "4": 28,
            "5": 34,
            "6": 46,
            "7": 56,
            "8": 66,
            "9": 67,
            "10": 56,
            "11": 51,
            "12": 54,
            "13": 35,
            "14": 28,
            "15": 21,
            "16": 13,
            "17": 7,
            "18": 1,
            "20": 1,
        },
    },
}


def verify_expected_enumeration(name, summary):
    for key, expected in EXPECTED_ENUMERATION[name].items():
        assert summary[key] == expected, (name, key, summary[key], expected)


def run_stratum(forward_count, backward_count, *, class_bound):
    name = f"{forward_count}x{backward_count}"
    enumeration, representatives = enumerate_stratum(forward_count, backward_count)
    verify_expected_enumeration(name, enumeration)
    assert len(representatives) == enumeration["isomorphism_and_opposite_orbits"]
    assert len({row["canonical"] for row in representatives}) == len(representatives)
    orbits = []
    for orbit_index, representative in enumerate(representatives):
        orbits.append(
            verify_orbit(
                forward_count,
                backward_count,
                orbit_index,
                representative,
                class_bound=class_bound,
            )
        )
        if len(orbits) % 50 == 0:
            print(
                json.dumps(
                    {
                        "stratum": name,
                        "qpa_orbits_complete": len(orbits),
                        "qpa_orbits_total": len(representatives),
                    },
                    sort_keys=True,
                ),
                flush=True,
            )
    assert len(orbits) == EXPECTED_ENUMERATION[name]["isomorphism_and_opposite_orbits"]
    direct_lengths = Counter(
        len(row["direct_cycle_certificate"]["cycle"]) - 1 for row in orbits
    )
    opposite_lengths = Counter(
        len(row["opposite_cycle_certificate"]["cycle"]) - 1 for row in orbits
    )
    qpa_summary = {
        "orbits_checked": len(orbits),
        "exact_reduced_tip_and_nontip_checks": len(orbits),
        "admissible_determinant_minus_one_checks": len(orbits),
        "direct_summand_cycle_certificates": len(orbits),
        "opposite_summand_cycle_certificates": len(orbits),
        "finite_global_dimension_candidates": [],
        "unresolved_orbits": [],
        "maximum_direct_classes_explored": max(
            row["direct_cycle_certificate"]["classes_explored"] for row in orbits
        ),
        "maximum_opposite_classes_explored": max(
            row["opposite_cycle_certificate"]["classes_explored"] for row in orbits
        ),
        "direct_cycle_length_distribution": counter_json(direct_lengths),
        "opposite_cycle_length_distribution": counter_json(opposite_lengths),
    }
    return {
        "forward_arrow_count": forward_count,
        "backward_arrow_count": backward_count,
        "enumeration": enumeration,
        "qpa_summary": qpa_summary,
        "orbits": orbits,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--class-bound", default=64, type=int)
    args = parser.parse_args()
    assert args.class_bound >= 9
    strata = [run_stratum(p, q, class_bound=args.class_bound) for p, q in STRATA]
    result = {
        "schema": "cartan-omitted-two-point-monomial-gf2-v1",
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "module_side": "right; quotient.opposite() checks the other orientation",
        "quiver_convention": (
            "vertices v0,v1; p arrows v0->v1 followed by q arrows v1->v0"
        ),
        "path_product_convention": "left to right",
        "path_order": "length, then left lexicographic",
        "symmetry": (
            "parallel-arrow permutations; vertex interchange when p=q; "
            "opposite combined with the induced two-vertex identification"
        ),
        "dimension_bound": DIMENSION_BOUND,
        "class_bound": args.class_bound,
        "certificate_meaning": (
            "witness_edges are [source_class,target_class,multiplicity]; "
            "each edge Y->Z asserts that Z is a nonprojective "
            "indecomposable direct summand of Omega(Y); a directed cycle "
            "reachable from a simple certifies infinite projective dimension"
        ),
        "strata": strata,
        "totals": {
            "orbits_checked": sum(
                row["qpa_summary"]["orbits_checked"] for row in strata
            ),
            "direct_cycle_certificates": sum(
                row["qpa_summary"]["direct_summand_cycle_certificates"]
                for row in strata
            ),
            "opposite_cycle_certificates": sum(
                row["qpa_summary"]["opposite_summand_cycle_certificates"]
                for row in strata
            ),
            "finite_global_dimension_candidates": [],
            "unresolved_orbits": [],
        },
        "reproduction_command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "omitted-two-point-monomial-gf2-python-qpa.py "
            f"--class-bound {args.class_bound} --output {args.output}"
        ),
    }
    assert result["totals"] == {
        "orbits_checked": 931,
        "direct_cycle_certificates": 931,
        "opposite_cycle_certificates": 931,
        "finite_global_dimension_candidates": [],
        "unresolved_orbits": [],
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result["totals"], sort_keys=True))


if __name__ == "__main__":
    main()
