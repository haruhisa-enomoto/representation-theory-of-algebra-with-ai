"""Finite automata and Laurent transport used by cyclic OP certificates.

The canonical automaton is pure Python.  The symmetric-form helpers accept a
Sage field and its distinguished Laurent parameter, so importing this module
does not itself require Sage.
"""

from __future__ import annotations

from collections import deque


def canonical_automaton(rank: int, edge_list):
    """Return the canonical small-root automaton of a simply-laced graph."""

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
    root_index = {root: index for index, root in enumerate(roots)}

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
    """Return the strongly connected components of a finite digraph."""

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


def transport_space(block_left, block_right, action, rank):
    """Solve signed Laurent two-cell transport equations combinatorially."""

    if len(block_left) != len(block_right):
        return None
    size = len(block_left)
    left_position = {state: index for index, state in enumerate(block_left)}
    right_position = {
        state: index for index, state in enumerate(block_right)
    }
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
    components = []
    for start in range(count):
        if component[start] >= 0:
            continue
        identifier = len(components)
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
        components.append((members, valid))
    good = [
        identifier
        for identifier, (_, valid) in enumerate(components)
        if valid
    ]
    return {
        "size": size,
        "component": component,
        "sign": signs,
        "exponent": exponents,
        "good": good,
        "component_count": len(components),
    }


def block_family(block, action, rank, field, q):
    """Build the Sage matrices of one diagonal exterior block."""

    from sage.all import matrix

    position = {state: index for index, state in enumerate(block)}
    family = []
    for letter in range(rank):
        entries = {}
        for state in block:
            source = position[state]
            readable, target, sign = action[letter][state]
            if readable:
                entries[(source, source)] = field.one()
            if target in position:
                row = position[target]
                entries[(row, source)] = (
                    entries.get((row, source), field.zero()) + sign * q
                )
        family.append(
            matrix(field, len(block), len(block), entries, sparse=True)
        )
    return family


def formal_symmetric_top(block, action, rank, field, q):
    """Return the canonical symmetrized Laurent transport and component count."""

    from sage.all import matrix

    space = transport_space(block, block, action, rank)
    coefficients = {
        component: field(index + 1)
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
                    * q ** space["exponent"][cell]
                )
    raw = matrix(field, size, size, entries, sparse=True)
    return raw + raw.transpose(), len(space["good"])
