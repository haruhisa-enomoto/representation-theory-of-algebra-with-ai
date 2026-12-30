"""Exact signed-exterior reversal certificates on four Coxeter graphs.

For the canonical reduced-word automaton and exterior degree k, put

    B_s^(k) = Lambda^k(E_s) + q Lambda^k(U_s).

This verifier proves trace reversal for every word, in every positive
exterior degree, on affine A2, paw, diamond, and K4.  It combines:

* exact enumeration of the transition semigroup, bounding recurrent degrees;
* SCC block triangularization of every exterior representation;
* Laurent-monomial pair-transport intertwiners between recurrent blocks;
* exact Q(q) kernel chains for the three singular degree-two blocks.

Degree one is independently certified by the earlier exact kernel-chain
package; this verifier rechecks degrees k >= 2.  A nonzero determinant after
specializing an explicitly reconstructed Laurent form modulo PRIME proves
that the formal determinant over Q(q) is nonzero.

Run from repository root:

    uv run python experiments/op-invariance/cyclic_signed_exterior_block_duality.py
"""

from __future__ import annotations

from collections import Counter, deque
from itertools import combinations
import json
import random
from pathlib import Path

import sympy
from sympy.polys.matrices import DomainMatrix


ROOT = Path(__file__).resolve().parents[2]
CERTIFICATE = ROOT / "data/op-invariance/cyclic_signed_exterior_block_duality.json"
PRIME = 2_147_483_647
Q0 = 987_654_321
Q = sympy.Symbol("q")

GRAPHS = {
    "affineA2": (3, ((0, 1), (0, 2), (1, 2))),
    "paw": (4, ((0, 1), (0, 2), (1, 2), (0, 3))),
    "diamond": (4, ((0, 1), (1, 2), (2, 3), (3, 0), (0, 2))),
    "K4": (
        4,
        ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)),
    ),
}


def canonical_automaton(rank: int, edge_list):
    edges = {frozenset(edge) for edge in edge_list}
    cartan = [
        [
            2 if i == j else (-1 if frozenset((i, j)) in edges else 0)
            for j in range(rank)
        ]
        for i in range(rank)
    ]
    simple = [
        tuple(1 if coordinate == i else 0 for coordinate in range(rank))
        for i in range(rank)
    ]
    roots = set(simple)
    queue = deque(simple)
    while queue:
        root = queue.popleft()
        for letter in range(rank):
            pairing = sum(
                cartan[letter][coordinate] * root[coordinate]
                for coordinate in range(rank)
            )
            if pairing == -1:
                target = tuple(
                    root[coordinate] + int(coordinate == letter)
                    for coordinate in range(rank)
                )
                if target not in roots:
                    roots.add(target)
                    queue.append(target)
    roots = sorted(roots)
    root_index = {root: i for i, root in enumerate(roots)}

    def transition(state, letter):
        alpha = simple[letter]
        if root_index[alpha] in state:
            return None
        image = {root_index[alpha]}
        for index in state:
            root = roots[index]
            pairing = sum(
                cartan[letter][coordinate] * root[coordinate]
                for coordinate in range(rank)
            )
            reflected = tuple(
                root[coordinate] - (pairing if coordinate == letter else 0)
                for coordinate in range(rank)
            )
            if reflected in root_index:
                image.add(root_index[reflected])
        return frozenset(image)

    states = [frozenset()]
    state_index = {states[0]: 0}
    queue = deque(states)
    while queue:
        state = queue.popleft()
        for letter in range(rank):
            target = transition(state, letter)
            if target is not None and target not in state_index:
                state_index[target] = len(states)
                states.append(target)
                queue.append(target)
    table = [
        [
            None
            if (target := transition(state, letter)) is None
            else state_index[target]
            for letter in range(rank)
        ]
        for state in states
    ]
    return states, table


def tarjan_sccs(successors):
    count = len(successors)
    index = {}
    low = {}
    stack = []
    on_stack = set()
    result = []
    counter = [0]

    def visit(start):
        work = [(start, iter(successors[start]))]
        index[start] = low[start] = counter[0]
        counter[0] += 1
        stack.append(start)
        on_stack.add(start)
        while work:
            vertex, iterator = work[-1]
            for target in iterator:
                if target not in index:
                    index[target] = low[target] = counter[0]
                    counter[0] += 1
                    stack.append(target)
                    on_stack.add(target)
                    work.append((target, iter(successors[target])))
                    break
                if target in on_stack:
                    low[vertex] = min(low[vertex], index[target])
            else:
                work.pop()
                if work:
                    parent = work[-1][0]
                    low[parent] = min(low[parent], low[vertex])
                if low[vertex] == index[vertex]:
                    component = []
                    while True:
                        target = stack.pop()
                        on_stack.remove(target)
                        component.append(target)
                        if target == vertex:
                            break
                    result.append(sorted(component))

    for vertex in range(count):
        if vertex not in index:
            visit(vertex)
    return result


def transition_cycles(transformation):
    done = set()
    cycles = []
    for start in range(len(transformation)):
        if start in done:
            continue
        path = []
        position = {}
        vertex = start
        while vertex >= 0 and vertex not in done and vertex not in position:
            position[vertex] = len(path)
            path.append(vertex)
            vertex = transformation[vertex]
        if vertex >= 0 and vertex in position:
            cycles.append(path[position[vertex] :])
        done.update(path)
    return cycles


def transition_semigroup_summary(table, rank):
    identity = tuple(range(len(table)))
    seen = {identity}
    queue = deque([identity])
    maximum = 0
    while queue:
        transformation = queue.popleft()
        for letter in range(rank):
            target = tuple(
                -1
                if vertex < 0 or table[vertex][letter] is None
                else table[vertex][letter]
                for vertex in transformation
            )
            maximum = max(
                maximum, sum(len(cycle) for cycle in transition_cycles(target))
            )
            if target not in seen:
                seen.add(target)
                queue.append(target)
    return len(seen), maximum


def exterior_action(table, rank, degree):
    subsets = list(combinations(range(len(table)), degree))
    index = {subset: i for i, subset in enumerate(subsets)}
    action = []
    for letter in range(rank):
        entries = []
        for subset in subsets:
            images = [table[vertex][letter] for vertex in subset]
            if any(target is None for target in images):
                entries.append((0, None, 0))
            elif len(set(images)) < degree:
                entries.append((1, None, 0))
            else:
                inversions = sum(
                    images[i] > images[j]
                    for i in range(degree)
                    for j in range(i + 1, degree)
                )
                entries.append(
                    (
                        1,
                        index[tuple(sorted(images))],
                        -1 if inversions % 2 else 1,
                    )
                )
        action.append(entries)
    successors = [
        [
            target
            for letter in range(rank)
            for _, target, _ in [action[letter][state]]
            if target is not None
        ]
        for state in range(len(subsets))
    ]
    blocks = [
        component
        for component in tarjan_sccs(successors)
        if len(component) > 1
    ]
    blocks.sort(key=lambda component: (len(component), component))
    return subsets, action, blocks


def rref_mod_prime(matrix):
    matrix = [row[:] for row in matrix]
    pivots = []
    row = 0
    for column in range(len(matrix[0]) if matrix else 0):
        pivot = next(
            (
                candidate
                for candidate in range(row, len(matrix))
                if matrix[candidate][column] % PRIME
            ),
            None,
        )
        if pivot is None:
            continue
        matrix[row], matrix[pivot] = matrix[pivot], matrix[row]
        inverse = pow(matrix[row][column], PRIME - 2, PRIME)
        matrix[row] = [value * inverse % PRIME for value in matrix[row]]
        for other in range(len(matrix)):
            if other != row and matrix[other][column] % PRIME:
                factor = matrix[other][column]
                matrix[other] = [
                    (left - factor * right) % PRIME
                    for left, right in zip(matrix[other], matrix[row])
                ]
        pivots.append(column)
        row += 1
        if row == len(matrix):
            break
    return matrix[:row], pivots


def determinant_mod_prime(matrix):
    matrix = [row[:] for row in matrix]
    determinant = 1
    for column in range(len(matrix)):
        pivot = next(
            (
                row
                for row in range(column, len(matrix))
                if matrix[row][column] % PRIME
            ),
            None,
        )
        if pivot is None:
            return 0
        if pivot != column:
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            determinant = -determinant
        value = matrix[column][column] % PRIME
        determinant = determinant * value % PRIME
        inverse = pow(value, PRIME - 2, PRIME)
        for row in range(column + 1, len(matrix)):
            factor = matrix[row][column] * inverse % PRIME
            if factor:
                matrix[row] = [
                    (left - factor * right) % PRIME
                    for left, right in zip(matrix[row], matrix[column])
                ]
    return determinant % PRIME


def transport_space(block_left, block_right, action, rank):
    if len(block_left) != len(block_right):
        return None
    size = len(block_left)
    left_position = {state: i for i, state in enumerate(block_left)}
    right_position = {state: i for i, state in enumerate(block_right)}
    count = size * size
    adjacency = [[] for _ in range(count)]
    forced_zero = [False] * count

    def cell(row, column):
        return row * size + column

    def relate(source, target, sign, exponent):
        adjacency[source].append((target, sign, exponent))
        adjacency[target].append((source, sign, -exponent))

    for letter in range(rank):
        for right_state in block_right:
            row = right_position[right_state]
            dr, ur_global, sr = action[letter][right_state]
            ur = right_position.get(ur_global)
            for left_state in block_left:
                column = left_position[left_state]
                dl, ul_global, sl = action[letter][left_state]
                ul = left_position.get(ul_global)
                base = cell(row, column)
                if dl == dr:
                    if dl == 0:
                        continue
                    if ul is not None and ur is not None:
                        relate(cell(row, ul), cell(ur, column), sl * sr, 0)
                    elif ul is not None:
                        forced_zero[cell(row, ul)] = True
                    elif ur is not None:
                        forced_zero[cell(ur, column)] = True
                elif dl == 1:
                    if ul is None:
                        forced_zero[base] = True
                    else:
                        relate(cell(row, ul), base, -sl, 1)
                else:
                    if ur is None:
                        forced_zero[base] = True
                    else:
                        relate(cell(ur, column), base, -sr, 1)

    component = [-1] * count
    signs = [0] * count
    exponents = [0] * count
    valid_components = []
    for start in range(count):
        if component[start] >= 0:
            continue
        identifier = len(valid_components)
        component[start] = identifier
        signs[start] = 1
        members = [start]
        valid = not forced_zero[start]
        queue = deque([start])
        while queue:
            source = queue.popleft()
            for target, sign, exponent in adjacency[source]:
                expected_sign = sign * signs[source]
                expected_exponent = exponent + exponents[source]
                if component[target] < 0:
                    component[target] = identifier
                    signs[target] = expected_sign
                    exponents[target] = expected_exponent
                    members.append(target)
                    valid = valid and not forced_zero[target]
                    queue.append(target)
                elif (
                    signs[target] != expected_sign
                    or exponents[target] != expected_exponent
                ):
                    valid = False
        valid_components.append((members, valid))
    good = [
        identifier
        for identifier, (_, valid) in enumerate(valid_components)
        if valid
    ]
    return {
        "size": size,
        "component": component,
        "sign": signs,
        "exponent": exponents,
        "good": good,
        "component_count": len(valid_components),
    }


def evaluated_transport(space, seed):
    size = space["size"]
    rng = random.Random(seed)
    coefficients = {
        identifier: rng.randrange(1, PRIME) for identifier in space["good"]
    }
    q_inverse = pow(Q0, PRIME - 2, PRIME)
    matrix = [[0] * size for _ in range(size)]
    for row in range(size):
        for column in range(size):
            index = row * size + column
            identifier = space["component"][index]
            if identifier not in coefficients:
                continue
            exponent = space["exponent"][index]
            q_power = pow(
                Q0 if exponent >= 0 else q_inverse, abs(exponent), PRIME
            )
            matrix[row][column] = (
                coefficients[identifier]
                * space["sign"][index]
                * q_power
            ) % PRIME
    return matrix


def direct_certificate(block_left, block_right, action, rank, seed):
    space = transport_space(block_left, block_right, action, rank)
    if space is None:
        return None
    left_position = {state: i for i, state in enumerate(block_left)}
    right_position = {state: i for i, state in enumerate(block_right)}
    for trial in range(4):
        matrix = evaluated_transport(space, seed + trial)
        for letter in range(rank):
            for right_state in block_right:
                row = right_position[right_state]
                dr, ur_global, sr = action[letter][right_state]
                ur = right_position.get(ur_global)
                for left_state in block_left:
                    column = left_position[left_state]
                    dl, ul_global, sl = action[letter][left_state]
                    ul = left_position.get(ul_global)
                    lhs = dl * matrix[row][column]
                    if ul is not None:
                        lhs += Q0 * sl * matrix[row][ul]
                    rhs = dr * matrix[row][column]
                    if ur is not None:
                        rhs += Q0 * sr * matrix[ur][column]
                    if (lhs - rhs) % PRIME:
                        raise AssertionError("specialized transport failure")
        determinant = determinant_mod_prime(matrix)
        if determinant:
            return {
                "determinant_mod_prime": determinant,
                "transport_components": space["component_count"],
                "nonzero_components": len(space["good"]),
                "trial": trial,
            }
    return None


def block_family(block, action, rank):
    position = {state: i for i, state in enumerate(block)}
    family = []
    for letter in range(rank):
        matrix = sympy.zeros(len(block), len(block))
        for state in block:
            source = position[state]
            readable, target, sign = action[letter][state]
            if readable:
                matrix[source, source] = 1
            if target in position:
                matrix[position[target], source] = sign * Q
        family.append(matrix)
    return family


def exact_canonical_form(block, action, rank):
    space = transport_space(block, block, action, rank)
    if len(space["good"]) != 1:
        raise AssertionError(("expected canonical component", len(space["good"])))
    size = len(block)
    minimum = min(
        space["exponent"][index]
        for index in range(size * size)
        if space["component"][index] in space["good"]
    )
    matrix = sympy.zeros(size, size)
    for row in range(size):
        for column in range(size):
            index = row * size + column
            if space["component"][index] in space["good"]:
                matrix[row, column] = (
                    space["sign"][index]
                    * Q ** (space["exponent"][index] - minimum)
                )
    if matrix != matrix.T:
        raise AssertionError("canonical form is not symmetric")
    for letter_matrix in block_family(block, action, rank):
        if matrix * letter_matrix != letter_matrix.T * matrix:
            raise AssertionError("formal transport identity failed")
    return matrix


def nullspace_columns(matrix):
    rows = (
        DomainMatrix.from_Matrix(matrix)
        .to_field()
        .nullspace(divide_last=True)
        .to_Matrix()
    )
    return rows.T


def restrict_family(family, kernel):
    _, pivot_rows = kernel.T.rref()
    pivot_rows = list(pivot_rows)
    square = kernel[pivot_rows, :]
    inverse = square.inv()
    restricted = []
    for matrix in family:
        target = sympy.cancel(inverse * (matrix * kernel)[pivot_rows, :])
        if kernel * target != matrix * kernel:
            raise AssertionError("kernel restriction failed")
        restricted.append(target)
    return restricted


def intertwiner_basis(family):
    size = family[0].rows
    unknowns = sympy.symbols(f"x0:{size * size}")
    matrix = sympy.Matrix(size, size, unknowns)
    equations = []
    for letter_matrix in family:
        equations.extend(matrix * letter_matrix - letter_matrix.T * matrix)
    coefficient_matrix, _ = sympy.linear_eq_to_matrix(equations, unknowns)
    rows = (
        DomainMatrix.from_Matrix(coefficient_matrix)
        .to_field()
        .nullspace(divide_last=True)
        .to_Matrix()
    )
    return [
        sympy.Matrix(size, size, list(rows.row(index)))
        for index in range(rows.rows)
    ]


def choose_symmetric_form(basis, seed):
    rng = random.Random(seed)
    size = basis[0].rows
    best = None
    best_rank = -1
    for _ in range(20):
        candidate = sympy.zeros(size, size)
        for matrix in basis:
            candidate += rng.randint(-10, 10) * matrix
        candidate += candidate.T
        rank = candidate.rank()
        if rank > best_rank:
            best = candidate
            best_rank = rank
        if rank == size:
            break
    if best_rank <= 0:
        raise AssertionError("no nonzero symmetric stage form")
    return best, best_rank


def exact_kernel_chain(block, action, rank, seed):
    form = exact_canonical_form(block, action, rank)
    family = block_family(block, action, rank)
    dimensions = [len(block)]
    hom_dimensions = []
    final_determinant = None
    for depth in range(8):
        kernel = nullspace_columns(form)
        dimensions.append(kernel.cols)
        if kernel.cols == 0:
            final_determinant = sympy.factor(form.det())
            break
        family = restrict_family(family, kernel)
        basis = intertwiner_basis(family)
        hom_dimensions.append(len(basis))
        form, _ = choose_symmetric_form(basis, seed + depth)
    else:
        raise AssertionError("kernel chain did not terminate")
    return {
        "dimensions": dimensions,
        "stage_hom_dimensions": hom_dimensions,
        "final_determinant": str(final_determinant),
    }


def count_sizes(blocks):
    counts = Counter(map(len, blocks))
    return {str(size): count for size, count in sorted(counts.items())}


def analyze_graph(name, rank, edge_list):
    states, table = canonical_automaton(rank, edge_list)
    semigroup_size, recurrent_bound = transition_semigroup_summary(table, rank)
    degree_data = {}
    for degree in range(2, recurrent_bound + 1):
        subsets, action, blocks = exterior_action(table, rank, degree)
        unmatched = set(range(len(blocks)))
        direct_pairs = 0
        chains = []
        while unmatched:
            left = min(unmatched)
            found = None
            for right in sorted(unmatched):
                if len(blocks[left]) != len(blocks[right]):
                    continue
                seed = 1_000_003 * degree + 101 * left + 17 * right
                certificate = direct_certificate(
                    blocks[left], blocks[right], action, rank, seed
                )
                if certificate is not None:
                    found = right
                    break
            if found is not None:
                unmatched.remove(left)
                unmatched.discard(found)
                direct_pairs += 1
                continue
            chain = exact_kernel_chain(
                blocks[left], action, rank, 10_000 + degree * 100 + left
            )
            unmatched.remove(left)
            chains.append({"block_size": len(blocks[left]), **chain})
        degree_data[str(degree)] = {
            "exterior_dimension": len(subsets),
            "nontrivial_scc_sizes": count_sizes(blocks),
            "direct_block_pairs": direct_pairs,
            "kernel_chains": chains,
        }
    return {
        "automaton_states": len(states),
        "transition_semigroup_size": semigroup_size,
        "maximum_recurrent_points": recurrent_bound,
        "degrees": degree_data,
    }


def main():
    observed = {
        name: analyze_graph(name, rank, edges)
        for name, (rank, edges) in GRAPHS.items()
    }
    expected = json.loads(CERTIFICATE.read_text())
    if observed != expected:
        raise AssertionError((observed, expected))
    print(json.dumps({"verified": True, "graphs": observed}, sort_keys=True))


if __name__ == "__main__":
    main()
