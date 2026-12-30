#!/usr/bin/env python3
"""Enumerate and check every GF(2) coefficient cell on six dim-12 survivors."""

from __future__ import annotations

import argparse
import collections
import hashlib
import itertools
import json
import sys
from importlib.metadata import version
from pathlib import Path

import qpa
import sympy
from sympy.solvers.simplex import InfeasibleLPError, lpmin


Word = tuple[int, ...]
AnfMonomial = frozenset[int]
Anf = frozenset[AnfMonomial]
SURVIVOR_INDICES = (0, 5, 8, 9, 14, 17)


def determinant(matrix):
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def arrows_for(matrix):
    arrows = []
    for source in range(3):
        for target in range(3):
            for parallel_index in range(matrix[source][target]):
                arrows.append((source, target, parallel_index, f"a{len(arrows)}"))
    return tuple(arrows)


def composable_words(arrows, length):
    answer = [()]
    for _ in range(length):
        answer = [
            (*prefix, arrow)
            for prefix in answer
            for arrow in range(len(arrows))
            if not prefix or arrows[prefix[-1]][1] == arrows[arrow][0]
        ]
    return tuple(answer)


def endpoints(arrows, word):
    return arrows[word[0]][0], arrows[word[-1]][1]


def word_name(word, arrows):
    return "*".join(arrows[index][3] for index in word)


def radical_square_corners(cartan, arrow_matrix):
    return tuple(
        tuple(
            cartan[target][source]
            - int(target == source)
            - arrow_matrix[source][target]
            for source in range(3)
        )
        for target in range(3)
    )


def cartan_of_normal_words(arrows, normal):
    answer = [[int(i == j) for j in range(3)] for i in range(3)]
    for word in normal:
        source, target = endpoints(arrows, word)
        answer[target][source] += 1
    return answer


def enumerate_languages(cartan, arrow_matrix):
    arrows = arrows_for(arrow_matrix)
    higher = radical_square_corners(cartan, arrow_matrix)
    # The capacity vector is indexed by (source,target), while H has rows target.
    initial_remaining = tuple(
        higher[target][source] for source in range(3) for target in range(3)
    )
    higher_budget = sum(initial_remaining)
    # If a normal word has length L, factoriality supplies a distinct normal
    # subword at each length 2,...,L.  Thus L-1 <= higher_budget, proving the
    # universal cutoff L <= higher_budget+1.
    maximum_length = higher_budget + 1
    words_by_length = {
        length: composable_words(arrows, length)
        for length in range(2, maximum_length + 1)
    }
    languages = []

    def search(length, previous_layer, remaining, layers):
        if sum(remaining) == 0:
            normal_higher = tuple(word for layer in layers for word in layer)
            full_normal = tuple((i,) for i in range(len(arrows))) + normal_higher
            assert cartan_of_normal_words(arrows, full_normal) == cartan
            languages.append(tuple(layers))
            return
        if length > maximum_length:
            return
        if length == 2:
            allowed = words_by_length[length]
        else:
            allowed = tuple(
                word
                for word in words_by_length[length]
                if word[:-1] in previous_layer and word[1:] in previous_layer
            )
        allowed = tuple(
            word
            for word in allowed
            if remaining[3 * endpoints(arrows, word)[0] + endpoints(arrows, word)[1]]
        )
        for count in range(1, min(len(allowed), sum(remaining)) + 1):
            for chosen in itertools.combinations(allowed, count):
                new_remaining = list(remaining)
                valid = True
                for word in chosen:
                    source, target = endpoints(arrows, word)
                    index = 3 * source + target
                    new_remaining[index] -= 1
                    if new_remaining[index] < 0:
                        valid = False
                        break
                if valid:
                    search(
                        length + 1,
                        frozenset(chosen),
                        tuple(new_remaining),
                        (*layers, tuple(chosen)),
                    )

    search(2, frozenset(), initial_remaining, ())
    assert len(languages) == len(set(languages))
    return arrows, higher_budget, maximum_length, tuple(languages)


def minimal_tips(arrows, normal):
    maximum_normal_length = max(map(len, normal))
    tips = set()
    for length in range(2, maximum_normal_length + 2):
        for word in composable_words(arrows, length):
            if word in normal:
                continue
            if all(
                word[:cut] in normal and word[cut:] in normal
                for cut in range(1, length)
            ):
                tips.add(word)
    return tuple(sorted(tips, key=lambda word: (len(word), word)))


def tail_coordinates(arrows, normal, tips):
    coordinates = []
    for tip in tips:
        tails = sorted(
            (
                word
                for word in normal
                if len(word) >= 2
                and endpoints(arrows, word) == endpoints(arrows, tip)
                and (len(word), word) < (len(tip), tip)
            ),
            key=lambda word: (len(word), word),
        )
        coordinates.extend((tip, tail) for tail in tails)
    return tuple(coordinates)


def anf_add(left: Anf, right: Anf) -> Anf:
    return left.symmetric_difference(right)


def anf_mul(left: Anf, right: Anf) -> Anf:
    answer: set[AnfMonomial] = set()
    for a in left:
        for b in right:
            product = a | b
            if product in answer:
                answer.remove(product)
            else:
                answer.add(product)
    return frozenset(answer)


def anf_variable(index: int) -> Anf:
    return frozenset({frozenset({index})})


def anf_evaluate(poly: Anf, values) -> int:
    return sum(all(values[index] for index in term) for term in poly) % 2


def anf_name(poly: Anf) -> str:
    if not poly:
        return "0"
    return "+".join(
        "1" if not term else "*".join(f"x{index}" for index in sorted(term))
        for term in sorted(poly, key=lambda term: (len(term), tuple(sorted(term))))
    )


def find_reduction(word, tips):
    candidates = []
    for tip in tips:
        for position in range(len(word) - len(tip) + 1):
            if word[position : position + len(tip)] == tip:
                candidates.append((position, tip))
    return min(candidates, default=None, key=lambda item: (item[0], len(item[1]), item[1]))


def reduce_symbolic(polynomial, tips, tails):
    polynomial = dict(polynomial)
    while True:
        reducible = [word for word in polynomial if find_reduction(word, tips)]
        if not reducible:
            return polynomial
        word = max(reducible, key=lambda value: (len(value), value))
        coefficient = polynomial.pop(word)
        position, tip = find_reduction(word, tips)
        prefix = word[:position]
        suffix = word[position + len(tip) :]
        for tail, variable in tails[tip]:
            replacement = prefix + tail + suffix
            value = anf_mul(coefficient, anf_variable(variable))
            value = anf_add(polynomial.get(replacement, frozenset()), value)
            if value:
                polynomial[replacement] = value
            else:
                polynomial.pop(replacement, None)


def proper_overlaps(left, right):
    for length in range(1, min(len(left), len(right))):
        if left[-length:] == right[:length]:
            yield length


def overlap_equations(tips, coordinates):
    tails = {tip: [] for tip in tips}
    for variable, (tip, tail) in enumerate(coordinates):
        tails[tip].append((tail, variable))
    equations = set()
    for left in tips:
        for right in tips:
            for overlap_length in proper_overlaps(left, right):
                prefix = left[:-overlap_length]
                suffix = right[overlap_length:]
                composition = {}
                for tail, variable in tails[left]:
                    word = tail + suffix
                    composition[word] = anf_add(
                        composition.get(word, frozenset()), anf_variable(variable)
                    )
                for tail, variable in tails[right]:
                    word = prefix + tail
                    composition[word] = anf_add(
                        composition.get(word, frozenset()), anf_variable(variable)
                    )
                remainder = reduce_symbolic(
                    {word: value for word, value in composition.items() if value},
                    tips,
                    tails,
                )
                equations.update(remainder.values())
    equations.discard(frozenset())
    return tuple(sorted(equations, key=anf_name))


def reduce_symbolic_integer(polynomial, tips, tails):
    polynomial = {
        word: sympy.expand(coefficient)
        for word, coefficient in polynomial.items()
        if coefficient != 0
    }
    while True:
        reducible = [word for word in polynomial if find_reduction(word, tips)]
        if not reducible:
            return polynomial
        word = max(reducible, key=lambda value: (len(value), value))
        coefficient = polynomial.pop(word)
        position, tip = find_reduction(word, tips)
        prefix = word[:position]
        suffix = word[position + len(tip) :]
        for tail, variable in tails[tip]:
            replacement = prefix + tail + suffix
            value = sympy.expand(polynomial.get(replacement, 0) + coefficient * variable)
            if value != 0:
                polynomial[replacement] = value
            else:
                polynomial.pop(replacement, None)


def overlap_equations_integer(tips, coordinates):
    variables = sympy.symbols(f"x0:{len(coordinates)}")
    tails = {tip: [] for tip in tips}
    for variable, (tip, tail) in zip(variables, coordinates, strict=True):
        tails[tip].append((tail, variable))
    equations = set()
    for left in tips:
        for right in tips:
            for overlap_length in proper_overlaps(left, right):
                prefix = left[:-overlap_length]
                suffix = right[overlap_length:]
                composition = {}
                # Relations are tip - sum(x_i tail_i).  The overlap
                # composition is -(left tail)*suffix + prefix*(right tail).
                for tail, variable in tails[left]:
                    word = tail + suffix
                    composition[word] = sympy.expand(
                        composition.get(word, 0) - variable
                    )
                for tail, variable in tails[right]:
                    word = prefix + tail
                    composition[word] = sympy.expand(
                        composition.get(word, 0) + variable
                    )
                remainder = reduce_symbolic_integer(composition, tips, tails)
                equations.update(
                    sympy.expand(value) for value in remainder.values() if value != 0
                )
    # Equation signs are immaterial; normalize each primitive integer
    # polynomial to a positive leading coefficient.
    normalized = set()
    for equation in equations:
        polynomial = sympy.Poly(equation, *variables, domain=sympy.ZZ)
        content, primitive = polynomial.primitive()
        # In this frontier every nonzero overlap is already a signed monomial
        # with unit coefficient.  Assert this before any primitive/Groebner
        # normalization so no characteristic-dependent integer content is lost.
        assert abs(int(content)) == 1
        assert len(primitive.terms()) == 1
        if primitive.LC() < 0:
            primitive = -primitive
        normalized.add(sympy.expand(primitive.as_expr()))
    if not normalized:
        return ()
    basis = sympy.groebner(
        list(normalized), *variables, order="grevlex", domain=sympy.QQ
    )
    reduced = set()
    for basis_polynomial in basis.polys:
        polynomial = sympy.Poly(basis_polynomial.as_expr(), *variables, domain=sympy.QQ)
        denominator = 1
        for coefficient in polynomial.coeffs():
            denominator = sympy.ilcm(denominator, coefficient.q)
        integral = sympy.Poly(
            sympy.expand(polynomial.as_expr() * denominator),
            *variables,
            domain=sympy.ZZ,
        )
        _content, primitive = integral.primitive()
        if primitive.LC() < 0:
            primitive = -primitive
        reduced.add(sympy.expand(primitive.as_expr()))
    return tuple(sorted(reduced, key=str))


def path_element(generators, word):
    answer = generators[word[0]]
    for arrow in word[1:]:
        answer = answer * generators[arrow]
    return answer


def build_quotient(arrows, tips, coordinates, values):
    vertices = ["v0", "v1", "v2"]
    specifications = [
        (f"v{source}", f"v{target}", name)
        for source, target, _parallel, name in arrows
    ]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2), qpa.Quiver(vertices, specifications)
    )
    generators = tuple(parent.generator(name) for *_rest, name in arrows)
    tails = {tip: [] for tip in tips}
    for coefficient, (tip, tail) in zip(values, coordinates, strict=True):
        if coefficient:
            tails[tip].append(tail)
    relations = []
    for tip in tips:
        relation = path_element(generators, tip)
        for tail in tails[tip]:
            relation = relation + path_element(generators, tail)
        relations.append(relation)
    return parent, parent.quotient(relations)


def reduced_data(parent, quotient):
    reduced = quotient.groebner_basis.completely_reduced_basis()
    relations = reduced.as_list
    return {
        "tips": {
            str(parent.tip_monomial_and_coefficient_of_vector([relation])[1])
            for relation in relations
        },
        "nontips": {str(path) for path in reduced.nontips()},
        "path_length_homogeneous": all(
            len({int(path.length) for path, _coefficient in relation.terms}) <= 1
            for relation in relations
        ),
        "relation_supports": [
            [str(path) for path, _coefficient in relation.terms]
            for relation in relations
        ],
    }


def positive_weight_grading(arrows, relation_supports):
    variables = sympy.symbols(f"w0:{len(arrows)}")

    def path_weight(path_name):
        if path_name.startswith("v"):
            return sympy.Integer(0)
        return sum(variables[int(name[1:])] for name in path_name.split("*"))

    constraints = [variable >= 1 for variable in variables]
    for support in relation_supports:
        if len(support) > 1:
            base = path_weight(support[0])
            for path_name in support[1:]:
                difference = path_weight(path_name) - base
                # Encode equality as two inequalities.  This also avoids an
                # orientation bug in SymPy 1.14's simplex handling of Eq.
                constraints.extend((difference >= 0, -difference >= 0))
    try:
        _minimum, solution = lpmin(0, constraints)
    except InfeasibleLPError:
        return None
    rational_weights = [sympy.Rational(solution[variable]) for variable in variables]
    denominator = sympy.ilcm(*(weight.q for weight in rational_weights))
    integer_weights = [int(weight * denominator) for weight in rational_weights]
    divisor = abs(sympy.igcd(*integer_weights))
    integer_weights = [weight // divisor for weight in integer_weights]
    assert min(integer_weights) > 0
    for support in relation_supports:
        degrees = {
            sum(integer_weights[int(name[1:])] for name in path_name.split("*"))
            if not path_name.startswith("v")
            else 0
            for path_name in support
        }
        assert len(degrees) == 1
    return integer_weights


def directed_cycle(adjacency):
    state = [0] * len(adjacency)
    stack = []
    positions = {}

    def visit(vertex):
        state[vertex] = 1
        positions[vertex] = len(stack)
        stack.append(vertex)
        for target in sorted(adjacency[vertex]):
            if state[target] == 0:
                answer = visit(target)
                if answer is not None:
                    return answer
            elif state[target] == 1:
                return stack[positions[target] :] + [target]
        stack.pop()
        positions.pop(vertex)
        state[vertex] = 2
        return None

    for vertex in range(len(adjacency)):
        if state[vertex] == 0:
            answer = visit(vertex)
            if answer is not None:
                return answer
    return None


def access_path(parents, vertex):
    answer = []
    while True:
        answer.append(vertex)
        if parents[vertex] is None:
            return list(reversed(answer))
        vertex = parents[vertex]


def cycle_certificate(algebra, max_nodes, max_expansions):
    modules = []
    buckets = {}
    adjacency = []
    multiplicities = collections.Counter()
    parents = []
    depths = []
    roots = []
    queue = collections.deque()
    bound_reason = None

    def intern(module, parent, depth, root):
        nonlocal bound_reason
        dimension = tuple(module.dimension_vector)
        for index in buckets.get(dimension, []):
            if module.isomorphic_to(modules[index]):
                return index
        if len(modules) >= max_nodes:
            bound_reason = "max_nodes"
            return -1
        index = len(modules)
        modules.append(module)
        buckets.setdefault(dimension, []).append(index)
        adjacency.append(set())
        parents.append(parent)
        depths.append(depth)
        roots.append(root)
        queue.append(index)
        return index

    for simple_index, simple in enumerate(algebra.simple_modules()):
        if not simple.is_projective:
            assert intern(simple, None, 0, simple_index) >= 0

    cycle = None
    expansions = 0
    while queue and cycle is None and bound_reason is None:
        if expansions >= max_expansions:
            bound_reason = "max_expansions"
            break
        source = queue.popleft()
        expansions += 1
        syzygy = modules[source].first_syzygy()
        if syzygy.is_zero or syzygy.is_projective:
            continue
        parts = syzygy.decompose()
        assert all(part.is_indecomposable is True for part in parts)
        assert [
            sum(part.dimension_vector[index] for part in parts)
            for index in range(len(syzygy.dimension_vector))
        ] == list(syzygy.dimension_vector)
        for part in parts:
            if part.is_projective:
                continue
            target = intern(part, source, depths[source] + 1, roots[source])
            if target < 0:
                break
            adjacency[source].add(target)
            multiplicities[(source, target)] += 1
        if bound_reason is None:
            cycle = directed_cycle(adjacency)

    access = access_path(parents, cycle[0]) if cycle else None
    witness_pairs = []
    if cycle:
        for pair in [*zip(access, access[1:]), *zip(cycle, cycle[1:])]:
            if pair not in witness_pairs:
                witness_pairs.append(pair)
        rechecks = {}
        for source, target in witness_pairs:
            rechecks.setdefault(source, modules[source].first_syzygy())
            assert modules[target].is_direct_summand_of(rechecks[source])
    return {
        "status": "cycle_certified"
        if cycle
        else ("bound" if bound_reason else "exhausted_acyclic"),
        "bound_reason": bound_reason,
        "root_simple_index": roots[cycle[0]] if cycle else None,
        "access_path": access,
        "cycle": cycle,
        "cycle_length": len(cycle) - 1 if cycle else None,
        "witness_edges": [[s, t, multiplicities[(s, t)]] for s, t in witness_pairs],
        "witness_edges_reverified_as_direct_summands": cycle is not None,
        "node_dimensions": [
            [index, list(modules[index].dimension_vector)]
            for index in sorted({vertex for pair in witness_pairs for vertex in pair})
        ],
        "node_count": len(modules),
        "expansions": expansions,
        "maximum_depth": max(depths, default=0),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frontier", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--max-nodes", type=int, default=256)
    parser.add_argument("--max-expansions", type=int, default=256)
    args = parser.parse_args()

    frontier = json.loads(args.frontier.read_text())
    totals = collections.Counter(pair_patterns=len(SURVIVOR_INDICES))
    coordinate_distribution = collections.Counter()
    maximum_length_distribution = collections.Counter()
    pair_summaries = []
    cells = []

    for pair_index in SURVIVOR_INDICES:
        pair = frontier["rows"][pair_index]
        cartan = pair["cartan"]
        arrow_matrix = pair["arrow_multiplicities_rows_are_sources"]
        arrows, higher_budget, cutoff, languages = enumerate_languages(
            cartan, arrow_matrix
        )
        pair_counter = collections.Counter(cells=len(languages))
        totals["fixed_label_cells"] += len(languages)
        for realization_index, layers in enumerate(languages):
            normal = frozenset((index,) for index in range(len(arrows))) | frozenset(
                word for layer in layers for word in layer
            )
            maximum_normal_length = max(map(len, normal))
            maximum_length_distribution[maximum_normal_length] += 1
            tips = minimal_tips(arrows, normal)
            coordinates = tail_coordinates(arrows, normal, tips)
            equations = overlap_equations(tips, coordinates)
            integer_equations = overlap_equations_integer(tips, coordinates)
            coordinate_distribution[len(coordinates)] += 1
            pair_counter["ambient_gf2_points"] += 2 ** len(coordinates)
            totals["ambient_gf2_points"] += 2 ** len(coordinates)
            cell_counter = collections.Counter()
            points = []
            for values in itertools.product((0, 1), repeat=len(coordinates)):
                intended_supports = {tip: [tip] for tip in tips}
                for coefficient, (tip, tail) in zip(
                    values, coordinates, strict=True
                ):
                    if coefficient:
                        intended_supports[tip].append(tail)
                intended_support_names = [
                    [word_name(word, arrows) for word in intended_supports[tip]]
                    for tip in tips
                ]
                intended_weights = positive_weight_grading(
                    arrows, intended_support_names
                )
                if intended_weights is None:
                    cell_counter["ambient_not_positive_weight_graded"] += 1
                    totals["ambient_not_positive_weight_graded"] += 1
                    pair_counter["ambient_not_positive_weight_graded"] += 1
                else:
                    cell_counter["ambient_positive_weight_graded"] += 1
                    totals["ambient_positive_weight_graded"] += 1
                    pair_counter["ambient_positive_weight_graded"] += 1
                parent, quotient = build_quotient(
                    arrows, tips, coordinates, values
                )
                reduced = reduced_data(parent, quotient)
                expected_tips = {word_name(tip, arrows) for tip in tips}
                expected_nontips = {
                    "v0",
                    "v1",
                    "v2",
                    *(arrow[3] for arrow in arrows),
                    *(word_name(word, arrows) for layer in layers for word in layer),
                }
                fixed_tip = (
                    reduced["tips"] == expected_tips
                    and reduced["nontips"] == expected_nontips
                )
                equations_zero = all(
                    anf_evaluate(equation, values) == 0 for equation in equations
                )
                assert fixed_tip == equations_zero
                dimension = int(quotient.dimension())
                admissible = bool(quotient.is_admissible)
                actual_cartan = (
                    qpa.QuiverAlgebra.from_quotient_algebra(quotient).cartan_matrix()
                    if admissible
                    else None
                )
                point = {
                    "values": list(values),
                    "fixed_tip": fixed_tip,
                    "admissible": admissible,
                    "dimension": dimension,
                    "cartan_qpa_right_module_convention": actual_cartan,
                    "determinant": determinant(actual_cartan)
                    if actual_cartan is not None
                    else None,
                    "path_length_homogeneous": reduced["path_length_homogeneous"],
                    "completely_reduced_relation_supports": reduced[
                        "relation_supports"
                    ],
                    "intended_relation_supports": intended_support_names,
                    "intended_positive_arrow_weights": intended_weights,
                }
                cell_counter["ambient_gf2_points"] += 1
                if fixed_tip:
                    assert dimension == 12
                    cell_counter["fixed_tip_points"] += 1
                    totals["fixed_tip_points"] += 1
                    pair_counter["fixed_tip_points"] += 1
                    if not admissible:
                        cell_counter["nonadmissible_fixed_tip_points"] += 1
                        totals["nonadmissible_fixed_tip_points"] += 1
                        pair_counter["nonadmissible_fixed_tip_points"] += 1
                    else:
                        assert actual_cartan == transpose(cartan)
                        assert determinant(actual_cartan) == -1
                        cell_counter["admissible_fixed_tip_points"] += 1
                        totals["admissible_fixed_tip_points"] += 1
                        pair_counter["admissible_fixed_tip_points"] += 1
                        if reduced["path_length_homogeneous"]:
                            cell_counter["path_length_homogeneous_points"] += 1
                            totals["path_length_homogeneous_points"] += 1
                            pair_counter["path_length_homogeneous_points"] += 1
                        else:
                            cell_counter["path_length_inhomogeneous_points"] += 1
                            totals["path_length_inhomogeneous_points"] += 1
                            pair_counter["path_length_inhomogeneous_points"] += 1
                        weights = positive_weight_grading(
                            arrows, reduced["relation_supports"]
                        )
                        point["positive_arrow_weights"] = weights
                        if weights is not None:
                            cell_counter["positive_weight_graded_points"] += 1
                            totals["positive_weight_graded_points"] += 1
                            pair_counter["positive_weight_graded_points"] += 1
                        else:
                            cell_counter["not_positive_weight_graded_points"] += 1
                            totals["not_positive_weight_graded_points"] += 1
                            pair_counter["not_positive_weight_graded_points"] += 1
                            direct = cycle_certificate(
                                quotient, args.max_nodes, args.max_expansions
                            )
                            opposite = cycle_certificate(
                                quotient.opposite(),
                                args.max_nodes,
                                args.max_expansions,
                            )
                            point["direct_cycle"] = direct
                            point["opposite_cycle"] = opposite
                            cell_counter[f"direct_{direct['status']}"] += 1
                            cell_counter[f"opposite_{opposite['status']}"] += 1
                            totals[f"direct_{direct['status']}"] += 1
                            totals[f"opposite_{opposite['status']}"] += 1
                            pair_counter[f"direct_{direct['status']}"] += 1
                            pair_counter[f"opposite_{opposite['status']}"] += 1
                else:
                    cell_counter["changed_tip_points"] += 1
                    totals["changed_tip_points"] += 1
                    pair_counter["changed_tip_points"] += 1
                points.append(point)
            cells.append(
                {
                    "pair_index": pair_index,
                    "realization_index": realization_index,
                    "normal_paths_by_length": {
                        str(length): [word_name(word, arrows) for word in layer]
                        for length, layer in enumerate(layers, start=2)
                    },
                    "maximum_normal_path_length": maximum_normal_length,
                    "tips": [word_name(word, arrows) for word in tips],
                    "coordinates": [
                        {
                            "tip": word_name(tip, arrows),
                            "tail": word_name(tail, arrows),
                        }
                        for tip, tail in coordinates
                    ],
                    "overlap_equations_over_gf2": [
                        anf_name(equation) for equation in equations
                    ],
                    "overlap_equations_over_Z": [
                        str(equation) for equation in integer_equations
                    ],
                    "counts": dict(cell_counter),
                    "points": points,
                }
            )
        pair_summaries.append(
            {
                "pair_index": pair_index,
                "cartan": cartan,
                "arrow_multiplicities_rows_are_sources": arrow_matrix,
                "arrows": [
                    {"name": name, "source": source, "target": target}
                    for source, target, _parallel, name in arrows
                ],
                "higher_path_budget": higher_budget,
                "proved_maximum_normal_path_length": cutoff,
                "counts": dict(pair_counter),
            }
        )

    assert totals["fixed_label_cells"] == 28
    assert totals["ambient_gf2_points"] == 107
    assert totals["ambient_positive_weight_graded"] == 104
    assert totals["ambient_not_positive_weight_graded"] == 3
    assert totals["admissible_fixed_tip_points"] == 104
    assert totals["positive_weight_graded_points"] == 104
    integer_equation_cells = {
        (cell["pair_index"], cell["realization_index"]): cell[
            "overlap_equations_over_Z"
        ]
        for cell in cells
        if cell["overlap_equations_over_Z"]
    }
    assert integer_equation_cells == {(5, 0): ["x0"], (8, 3): ["x0*x1"]}
    nongraded_ambient_supports = [
        (cell["pair_index"], cell["realization_index"], point["values"])
        for cell in cells
        for point in cell["points"]
        if point["intended_positive_arrow_weights"] is None
    ]
    assert nongraded_ambient_supports == [
        (0, 0, [1]),
        (5, 0, [1]),
        (8, 3, [1, 1]),
    ]
    result = {
        "schema": "cartan-three-simple-dimension12-survivor-gf2-v1",
        "status": "exact language/cell enumeration and QPA audit",
        "scope": {
            "field": "GF(2)",
            "dimension": 12,
            "split_basic_simples": 3,
            "pair_indices": list(SURVIVOR_INDICES),
            "path_order": "length-left-lexicographic with arrows a0<a1<...",
            "path_products": "left-to-right",
            "qpa_convention": "QPA quotient algebras and Cartan matrices",
            "language_cutoff_proof": (
                "A normal word of length L has a distinct normal contiguous "
                "subword at each length 2 through L, so L-1 is at most the "
                "number of higher normal paths."
            ),
        },
        "totals": dict(totals),
        "coordinate_distribution": dict(sorted(coordinate_distribution.items())),
        "maximum_normal_length_distribution": dict(
            sorted(maximum_length_distribution.items())
        ),
        "field_independent_support_conclusion": {
            "integer_overlap_equation_cells": {
                f"{pair_index}:{realization_index}": equations
                for (pair_index, realization_index), equations in sorted(
                    integer_equation_cells.items()
                )
            },
            "nongraded_ambient_supports": [
                {
                    "pair_index": pair_index,
                    "realization_index": realization_index,
                    "support_bits": values,
                }
                for pair_index, realization_index, values in nongraded_ambient_supports
            ],
            "reason": (
                "All other coordinate support subsets admit displayed positive "
                "integral arrow weights.  The row-5 and row-8 nongraded subsets "
                "violate the characteristic-independent monomial overlap "
                "equations x0=0 and x0*x1=0.  In row 0, x0!=0 gives "
                "u^2=x0*u for the nonzero normal path u=a3*a1, so the arrow "
                "ideal is not nilpotent and the presentation is not admissible."
            ),
        },
        "pair_summaries": pair_summaries,
        "cells": cells,
        "reproduction": {
            "command": (
                "uv run python "
                f"{Path(__file__).resolve().relative_to(Path.cwd().resolve())} "
                "--frontier "
                f"{args.frontier} --output {args.output} --max-nodes "
                f"{args.max_nodes} --max-expansions {args.max_expansions}"
            ),
            "python": sys.version,
            "qpa_package": version("qpa-rust"),
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "frontier_sha256": hashlib.sha256(args.frontier.read_bytes()).hexdigest(),
        },
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "totals": result["totals"],
                "coordinate_distribution": result["coordinate_distribution"],
                "maximum_normal_length_distribution": result[
                    "maximum_normal_length_distribution"
                ],
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
