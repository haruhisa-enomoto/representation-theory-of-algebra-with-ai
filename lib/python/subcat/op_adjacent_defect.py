"""Uniform helpers for ``K_n-{01,02}`` signed-exterior certificates."""

from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations, permutations

from subcat import cyclic_exterior_transport as transport


@dataclass(frozen=True)
class BlockData:
    """A canonical adjacent-defect block and its ambient root data."""

    rank: int
    states: list
    table: list
    recurrent: list
    objects: list
    action: list
    block: list
    roots: list
    root_index: dict
    state_index: dict


def edges(rank):
    """Return the Coxeter edges of ``K_rank-{01,02}``."""

    missing = {(0, 1), (0, 2)}
    return tuple(
        edge for edge in combinations(range(rank), 2) if edge not in missing
    )


def recurrent_state_block(table):
    """Return the unique nontrivial recurrent state component."""

    successors = [
        [target for target in row if target is not None] for row in table
    ]
    components = [
        component
        for component in transport.tarjan_sccs(successors)
        if len(component) > 1
    ]
    if len(components) != 1:
        raise AssertionError(
            ("expected one recurrent state component", list(map(len, components)))
        )
    return components[0]


def subset_action_blocks(table, recurrent, degree):
    """Build the exterior action and recurrent SCCs on all subsets."""

    subsets = list(combinations(recurrent, degree))
    subset_index = {subset: index for index, subset in enumerate(subsets)}
    action = []
    for letter in range(len(table[0])):
        entries = []
        for subset in subsets:
            images = [table[state][letter] for state in subset]
            if any(target is None for target in images):
                entries.append((0, None, 0))
            elif len(set(images)) < degree:
                entries.append((1, None, 0))
            else:
                inversions = sum(
                    images[left] > images[right]
                    for left in range(degree)
                    for right in range(left + 1, degree)
                )
                target = tuple(sorted(images))
                entries.append(
                    (
                        1,
                        subset_index.get(target),
                        -1 if inversions % 2 else 1,
                    )
                )
        action.append(entries)
    successors = [
        [
            target
            for letter in range(len(table[0]))
            for _, target, _ in [action[letter][state]]
            if target is not None
        ]
        for state in range(len(subsets))
    ]
    blocks = [
        component
        for component in transport.tarjan_sccs(successors)
        if len(component) > 1
    ]
    blocks.sort(key=lambda block: (len(block), block))
    return subsets, action, blocks


def localize_action(action, block):
    """Restrict an exterior action to one diagonal SCC block."""

    position = {state: index for index, state in enumerate(block)}
    return [
        [
            (readable, position.get(target), sign)
            for state in block
            for readable, target, sign in [letter_action[state]]
        ]
        for letter_action in action
    ]


def roots_and_indices(rank, graph_edges, states):
    """Reconstruct small-root coordinates and canonical lookup maps."""

    cartan = [
        [
            2
            if left == right
            else (
                -1
                if tuple(sorted((left, right))) in graph_edges
                else 0
            )
            for right in range(rank)
        ]
        for left in range(rank)
    ]
    simple = [
        tuple(int(coordinate == vertex) for coordinate in range(rank))
        for vertex in range(rank)
    ]
    root_set = set(simple)
    queue = list(simple)
    while queue:
        root = queue.pop()
        for letter in range(rank):
            pairing = sum(
                cartan[letter][coordinate] * root[coordinate]
                for coordinate in range(rank)
            )
            if pairing == -1:
                target = tuple(
                    value + int(coordinate == letter)
                    for coordinate, value in enumerate(root)
                )
                if target not in root_set:
                    root_set.add(target)
                    queue.append(target)
    roots = sorted(root_set)
    root_index = {root: index for index, root in enumerate(roots)}
    state_index = {state: index for index, state in enumerate(states)}
    return roots, root_index, state_index


def block_data(rank, requested):
    """Build the stable ``A``, ``C``, or ``D`` block at a given rank."""

    graph_edges = edges(rank)
    states, table = transport.canonical_automaton(rank, graph_edges)
    recurrent = recurrent_state_block(table)
    recurrent_position = {
        state: index for index, state in enumerate(recurrent)
    }
    if requested == "A":
        action = [
            [
                (
                    int(table[state][letter] is not None),
                    recurrent_position.get(table[state][letter]),
                    1,
                )
                for state in recurrent
            ]
            for letter in range(rank)
        ]
        block = list(range(len(recurrent)))
        objects = [(state,) for state in recurrent]
    elif requested in {"C", "D"}:
        all_pairs, action, blocks = subset_action_blocks(
            table, recurrent, 2
        )
        candidates = sorted(
            (candidate for candidate in blocks if len(candidate) > 3),
            key=lambda candidate: (len(candidate), candidate),
        )
        block = candidates[-1] if requested == "C" else candidates[0]
        objects = [all_pairs[index] for index in block]
    else:
        raise ValueError(f"unknown adjacent-defect block: {requested}")
    roots, root_index, state_index = roots_and_indices(
        rank, graph_edges, states
    )
    return BlockData(
        rank=rank,
        states=states,
        table=table,
        recurrent=recurrent,
        objects=objects,
        action=localize_action(action, block),
        block=block,
        roots=roots,
        root_index=root_index,
        state_index=state_index,
    )


def transform_state(data, state, vertex_map):
    """Apply a graph-label permutation to an automaton state."""

    transformed = []
    for root in data.states[state]:
        vector = data.roots[root]
        image = [0] * data.rank
        for coordinate, value in enumerate(vector):
            image[vertex_map.get(coordinate, coordinate)] = value
        transformed.append(data.root_index[tuple(image)])
    return data.state_index[frozenset(transformed)]


def transform_object(data, object_value, vertex_map):
    """Apply a graph-label permutation to a block basis object."""

    return tuple(
        sorted(
            transform_state(data, state, vertex_map)
            for state in object_value
        )
    )


def ordinary_support(data, object_value):
    """Return the ordinary labels used by a block basis object."""

    return {
        coordinate
        for state in object_value
        for root in data.states[state]
        for coordinate, value in enumerate(data.roots[root])
        if coordinate >= 3 and value
    }


def canonical_object(objects, states, roots):
    """Canonicalize a tuple of states under ``S_(n-3) x S_2``."""

    used = sorted(
        {
            coordinate
            for state in objects
            for root in states[state]
            for coordinate, value in enumerate(roots[root])
            if coordinate >= 3 and value
        }
    )
    canonical = None
    for ordinary_image in permutations(range(len(used))):
        relabel = dict(zip(used, ordinary_image))
        for swap in (False, True):
            encoded_states = []
            for state in objects:
                encoded_roots = []
                for root in states[state]:
                    vector = roots[root]
                    special = (
                        vector[0],
                        vector[2] if swap else vector[1],
                        vector[1] if swap else vector[2],
                    )
                    ordinary = [0] * len(used)
                    for coordinate in used:
                        ordinary[relabel[coordinate]] = vector[coordinate]
                    encoded_roots.append((*special, *ordinary))
                encoded_states.append(tuple(sorted(encoded_roots)))
            encoded = tuple(sorted(encoded_states))
            if canonical is None or encoded < canonical:
                canonical = encoded
    return canonical


def cliques_from_adjacency(adjacency):
    """Enumerate cliques of sizes three through five."""

    triangles = set()
    for left in adjacency:
        for middle in adjacency[left]:
            if middle <= left:
                continue
            for right in adjacency[left] & adjacency[middle]:
                if right > middle:
                    triangles.add((left, middle, right))
    fours = set()
    for triangle in triangles:
        common = set.intersection(
            *(adjacency[vertex] for vertex in triangle)
        )
        for fourth in common:
            if fourth > triangle[-1]:
                fours.add((*triangle, fourth))
    fives = set()
    for four in fours:
        common = set.intersection(*(adjacency[vertex] for vertex in four))
        for fifth in common:
            if fifth > four[-1]:
                fives.add((*four, fifth))
    return {3: triangles, 4: fours, 5: fives}


def clique_action(cliques, table, recurrent):
    """Build the signed exterior action on an explicit clique list."""

    clique_list = sorted(cliques)
    clique_index = {clique: index for index, clique in enumerate(clique_list)}
    local_position = {
        state: index for index, state in enumerate(recurrent)
    }
    degree = len(clique_list[0])
    action = []
    for letter in range(len(table[0])):
        entries = []
        for clique in clique_list:
            global_states = [recurrent[index] for index in clique]
            images = [table[state][letter] for state in global_states]
            if any(target is None for target in images):
                entries.append((0, None, 0))
            elif len(set(images)) < degree:
                entries.append((1, None, 0))
            else:
                inversions = sum(
                    images[left] > images[right]
                    for left in range(degree)
                    for right in range(left + 1, degree)
                )
                local_target = tuple(
                    sorted(local_position[target] for target in images)
                )
                entries.append(
                    (
                        1,
                        clique_index.get(local_target),
                        -1 if inversions % 2 else 1,
                    )
                )
        action.append(entries)
    successors = [
        [
            target
            for letter in range(len(table[0]))
            for _, target, _ in [action[letter][state]]
            if target is not None
        ]
        for state in range(len(clique_list))
    ]
    blocks = [
        component
        for component in transport.tarjan_sccs(successors)
        if len(component) > 1
    ]
    blocks.sort(key=lambda block: (len(block), block))
    return clique_list, action, blocks
