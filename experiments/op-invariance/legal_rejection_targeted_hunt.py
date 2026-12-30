"""Targeted exact hunt for a weak-OP defect at legal singleton rejections.

This is not a generic bound-quiver census.  It compares the two rooted filters

    {T in L_Q(B) : P in T},    {F in L_S(B) : I in F}

whenever ``rad P ~= I/soc I``.  A defect would propagate through the inverse
singleton insertion and give a weak-OP counterexample.  The selected scopes
are structurally different:

* every exposed-path rejection in canonical monomial quotients of the
  hereditary Dynkin trees D5, D6, E6, and E7;
* four chiral/binomial mesh presentations, where direct-sum generation is
  genuinely present;
* the four socle rejections in Aus(kA4), including rooted filters with millions
  of members; and
* all six edge rejections of a chiral Brauer spider, computed in the validated
  string-and-hook model and compared with the reflected cyclic ordering.

QPA computations use right modules over GF(2), paths written left-to-right,
Fac closure by spans of all Hom images, and Sub closure by joint kernels.  The
Brauer calculation is field-independent at multiplicity one.

Run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/legal_rejection_targeted_hunt.py
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import os
import subprocess
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))
sys.path.insert(0, str(REPO_ROOT / "experiments" / "faithful-coefficient"))
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from faithful_orbit_graded_qpa import StratumMachine
from rejection_amplifier_probe import PAIR_EXTRA, pair_lines
from subcat.faithful_oracle import oracle_program, parse_oracle
from subcat.nonsb_op_test import (
    RUST_PROFILE_BIN,
    minimal_fac_source_masks,
    minimal_sub_source_masks,
    pack_row,
    packed_basis,
    vector_space_full_mask,
)
from subcat.qpa_pipeline_lib import run_gap_program


OUT_JSON = REPO_ROOT / "data" / "op-invariance" / "legal_rejection_targeted_hunt.json"
OUT_MD = REPO_ROOT / "results" / "op-invariance" / "legal_rejection_targeted_hunt.md"

CONVENTIONS = {
    "qpa_field": "GF(2)",
    "modules": "right modules",
    "path_order": "left-to-right",
    "quotient_closure": "spans of all Hom-image subspaces",
    "submodule_closure": "joint kernels of all maps to selected sources",
    "brauer_scope": "multiplicity-one Brauer tree string-and-hook model",
}


def rooted_profiles_rust(parsed: dict, projective: int, injective: int, timeout: int) -> tuple[list[int], list[int]]:
    """Build exact Fac/Sub Horn rules, force the two roots, and enumerate."""
    n = len(parsed["dimensions"])
    if n > 64 or not RUST_PROFILE_BIN.exists():
        raise RuntimeError(f"Rust profiler unavailable for {n} indecomposables")
    dims = parsed["dimensions"]
    packed = {key: [pack_row(row) for row in rows] for key, rows in parsed["images"].items()}

    def space_mask(rows: list[int]) -> int:
        vectors = [0]
        for row in packed_basis(rows):
            vectors += [value ^ row for value in vectors]
        mask = 0
        for value in vectors:
            mask |= 1 << value
        return mask

    fac_states: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for (source, target), rows in packed.items():
        space = space_mask(rows)
        if space != 1:
            fac_states[target].append((source, space))
    fac_generators = [
        minimal_fac_source_masks(fac_states[target], dims[target])
        for target in range(n)
    ]

    sub_states: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for (target, source), data in packed.items():
        dim = dims[target]
        rows = [0] * dim
        offset = 0
        hom_count = len(data) // dim if dim else 0
        for hom_index in range(hom_count):
            block = data[hom_index * dim : (hom_index + 1) * dim]
            for row in range(dim):
                rows[row] |= block[row] << offset
            offset += dims[source]
        kernel = 0
        for vector in range(1 << dim):
            image = 0
            for row in range(dim):
                if vector & (1 << row):
                    image ^= rows[row]
            if image == 0:
                kernel |= 1 << vector
        if kernel != vector_space_full_mask(dim):
            sub_states[target].append((source, kernel))
    sub_generators = [
        minimal_sub_source_masks(sub_states[target], dims[target])
        for target in range(n)
    ]

    def profile(generators: list[list[int]], root: int) -> list[int]:
        rooted = [list(items) for items in generators]
        rooted[root].append(0)
        lines = [f"OP_PROFILE_V1 {n} {sum(map(len, rooted))}"]
        for target, items in enumerate(rooted):
            lines.extend(f"{target} {premise}" for premise in items)
        environment = os.environ.copy()
        environment["OP_PROFILE_ALGO"] = environment.get("OP_PROFILE_ALGO", "delete-level")
        completed = subprocess.run(
            [str(RUST_PROFILE_BIN)],
            input="\n".join(lines) + "\n",
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout,
            check=True,
            env=environment,
        )
        for line in completed.stdout.splitlines():
            parts = line.split()
            if parts and parts[0] == "PROFILE":
                return [int(value) for value in parts[1:]]
        raise RuntimeError(f"Rust profiler emitted no profile: {completed.stderr[-1000:]}")

    return profile(fac_generators, projective), profile(sub_generators, injective)


def direct_rooted_profiles(parsed: dict, projective: int, injective: int) -> tuple[list[int], list[int], int, int]:
    machine = StratumMachine(parsed)
    q_core = machine.q_close(1 << projective)
    s_core = machine.s_close(1 << injective)
    q_states = machine.stratum(machine.q_close, q_core)
    s_states = machine.stratum(machine.s_close, s_core)
    q_profile = [sum(state.bit_count() == rank for state in q_states) for rank in range(machine.n + 1)]
    s_profile = [sum(state.bit_count() == rank for state in s_states) for rank in range(machine.n + 1)]
    return q_profile, s_profile, q_core.bit_count(), s_core.bit_count()


def run_qpa(config: dict, timeout: int = 900) -> tuple[dict, str]:
    program = oracle_program(config).replace("\nQUIT;", "\n" + PAIR_EXTRA + "\nQUIT;")
    status, output = run_gap_program(program, timeout)
    if status != "ok" or "CAPPED" in output:
        raise RuntimeError(f"QPA run failed ({status}): {output[-2000:]}")
    return parse_oracle(output), output


def rooted_row(parsed: dict, projective: int, injective: int, timeout: int = 1800) -> dict:
    machine = StratumMachine(parsed)
    q_core = machine.q_close(1 << projective)
    s_core = machine.s_close(1 << injective)
    if machine.n >= 30:
        q_profile, s_profile = rooted_profiles_rust(parsed, projective, injective, timeout)
    else:
        q_profile, s_profile, _, _ = direct_rooted_profiles(parsed, projective, injective)
    return {
        "projective_index": projective + 1,
        "injective_index": injective + 1,
        "module_count": machine.n,
        "q_core_size": q_core.bit_count(),
        "s_core_size": s_core.bit_count(),
        "q_total": sum(q_profile),
        "s_total": sum(s_profile),
        "total_match": sum(q_profile) == sum(s_profile),
        "profile_match": q_profile == s_profile,
        "q_profile": q_profile,
        "s_profile": s_profile,
    }


def anchored_indices(parsed: dict, config: dict) -> tuple[int, int]:
    source_position = config["vertices"].index(config["source"])
    sink_position = config["vertices"].index(config["sink"])
    projective = next(
        index for index in parsed["projectives"]
        if parsed["metadata"][index]["top_vector"][source_position] == 1
    )
    injective = next(
        index for index in parsed["injectives"]
        if parsed["metadata"][index]["socle_vector"][sink_position] == 1
    )
    return projective, injective


def run_anchored_config(config: dict) -> dict:
    algebra = {key: config[key] for key in ("vertices", "arrows", "mono", "bi")}
    parsed, output = run_qpa(algebra, int(config.get("timeout", 900)))
    projective, injective = anchored_indices(parsed, config)
    legal_pairs = pair_lines(output, "ADMISS")
    if (projective, injective) not in legal_pairs:
        raise AssertionError(f"{config['name']}: marked pair is not legal")
    row = rooted_row(parsed, projective, injective, int(config.get("profile_timeout", 1800)))
    row.update({
        "name": config["name"],
        "source": config["source"],
        "sink": config["sink"],
        "legal_pair_verified": True,
        "config": algebra,
    })
    return row


def run_all_legal(name: str, config: dict, description: str) -> dict:
    parsed, output = run_qpa(config, 1800)
    rows = []
    for projective, injective in sorted(pair_lines(output, "ADMISS")):
        rows.append(rooted_row(parsed, projective, injective, 2400))
    return {
        "name": name,
        "description": description,
        "module_count": len(parsed["dimensions"]),
        "legal_pair_count": len(rows),
        "legal_pairs": rows,
        "config": config,
    }


# ---------------------------------------------------------------------------
# Exposed-path monomial quotients of hereditary Dynkin trees.

ARM_TYPES = {
    "D5": (2, 1, 1),
    "D6": (3, 1, 1),
    "E6": (2, 2, 1),
    "E7": (3, 2, 1),
}


def is_subpath(small: tuple[str, ...], large: tuple[str, ...]) -> bool:
    length = len(small)
    return any(large[start : start + length] == small for start in range(len(large) - length + 1))


def minimize_relations(relations: set[tuple[str, ...]]) -> tuple[tuple[str, ...], ...]:
    return tuple(sorted(
        (relation for relation in relations if not any(
            other != relation and is_subpath(other, relation) for other in relations
        )),
        key=lambda relation: (len(relation), relation),
    ))


def directed_paths(vertices: list[str], arrows: list[tuple[str, str, str]]) -> list[tuple[str, ...]]:
    outgoing = {vertex: [] for vertex in vertices}
    for label, source, target in arrows:
        outgoing[source].append((label, target))
    paths = []
    for start in vertices:
        stack = [(start, ())]
        while stack:
            vertex, word = stack.pop()
            for label, target in outgoing[vertex]:
                extended = word + (label,)
                if len(extended) >= 2:
                    paths.append(extended)
                stack.append((target, extended))
    return sorted(set(paths), key=lambda path: (len(path), path))


def arm_tree(arm_lengths: tuple[int, int, int], start_arm: int, end_arm: int, third_bits: tuple[int, ...]):
    vertices = ["c"]
    arms = []
    for arm, length in enumerate(arm_lengths):
        nodes = [f"a{arm}_{radius}" for radius in range(1, length + 1)]
        vertices.extend(nodes)
        arms.append(nodes)
    arrows: list[tuple[str, str, str]] = []
    labels: dict[tuple[str, str], str] = {}

    def add_edge(source: str, target: str) -> None:
        label = f"x{len(arrows)}"
        arrows.append((label, source, target))
        labels[(source, target)] = label

    start_nodes = arms[start_arm]
    for radius in range(len(start_nodes) - 1, 0, -1):
        add_edge(start_nodes[radius], start_nodes[radius - 1])
    add_edge(start_nodes[0], "c")
    end_nodes = arms[end_arm]
    add_edge("c", end_nodes[0])
    for radius in range(len(end_nodes) - 1):
        add_edge(end_nodes[radius], end_nodes[radius + 1])
    third_arm = ({0, 1, 2} - {start_arm, end_arm}).pop()
    third_nodes = arms[third_arm]
    chain = ["c", *third_nodes]
    for radius, bit in enumerate(third_bits):
        add_edge(chain[radius], chain[radius + 1]) if bit else add_edge(chain[radius + 1], chain[radius])

    source = start_nodes[-1]
    sink = end_nodes[-1]

    def unique_path(start: str, finish: str) -> tuple[str, ...] | None:
        outgoing = {vertex: [] for vertex in vertices}
        for label, tail, head in arrows:
            outgoing[tail].append((label, head))
        stack = [(start, ())]
        while stack:
            vertex, word = stack.pop()
            if vertex == finish:
                return word
            stack.extend((target, word + (label,)) for label, target in outgoing[vertex])
        return None

    distinguished = unique_path(source, sink)
    adjacent = third_nodes[0]
    mandatory = unique_path(source, adjacent) if ("c", adjacent) in labels else unique_path(adjacent, sink)
    assert distinguished is not None and mandatory is not None
    return vertices, arrows, source, sink, distinguished, mandatory


def dynkin_configs(type_name: str):
    lengths = ARM_TYPES[type_name]
    seen = set()
    for start_arm, end_arm in itertools.combinations(range(3), 2):
        third_arm = ({0, 1, 2} - {start_arm, end_arm}).pop()
        for third_bits in itertools.product((0, 1), repeat=lengths[third_arm]):
            vertices, arrows, source, sink, path, mandatory = arm_tree(
                lengths, start_arm, end_arm, third_bits
            )
            optional = [
                candidate for candidate in directed_paths(vertices, arrows)
                if not is_subpath(candidate, path) and candidate != mandatory
            ]
            for mask in range(1 << len(optional)):
                pre_relations = {mandatory}
                pre_relations.update(
                    optional[index] for index in range(len(optional)) if mask & (1 << index)
                )
                pre_relations = minimize_relations(pre_relations)
                if any(is_subpath(relation, path) for relation in pre_relations):
                    continue
                quotient_relations = minimize_relations(set(pre_relations) | {path})
                key = (tuple(arrows), quotient_relations, source, sink)
                if key in seen:
                    continue
                seen.add(key)
                yield {
                    "name": f"{type_name}_p{start_arm}{end_arm}_o{''.join(map(str, third_bits))}_r{len(seen)}",
                    "vertices": vertices,
                    "arrows": arrows,
                    "mono": [list(relation) for relation in quotient_relations],
                    "bi": [],
                    "source": source,
                    "sink": sink,
                }


# ---------------------------------------------------------------------------
# Chiral mesh cases and the four Aus(kA4) socle rejections.

FORK_AUSLANDER = {
    "vertices": ["1", "2", "3", "4", "5", "6"],
    "arrows": [
        ("a1", "1", "5"), ("a2", "2", "1"), ("a3", "2", "3"),
        ("a4", "3", "5"), ("a5", "5", "4"), ("a6", "5", "6"),
    ],
    "mono": [["a1", "a6"], ["a4", "a5"], ["a2", "a1", "a5"]],
    "bi": [(["a2", "a1"], ["a3", "a4"])],
}

FORK_AUSLANDER_EXTRA_CUT = {
    **FORK_AUSLANDER,
    "mono": FORK_AUSLANDER["mono"] + [["a1", "a5"]],
}

UNEQUAL_FLAGGED_DIAMOND = {
    "vertices": ["0", "1", "2", "3", "4", "5", "6"],
    "arrows": [
        ("z", "0", "1"), ("a", "1", "2"), ("b", "1", "3"),
        ("c", "2", "4"), ("d", "3", "4"), ("e", "4", "5"),
        ("f", "5", "6"),
    ],
    "mono": [],
    "bi": [(["a", "c"], ["b", "d"])],
}

A4_LEFT_CUT_AUSLANDER = {
    "vertices": [f"v{index}" for index in range(1, 9)],
    "arrows": [
        ("a1", "v1", "v5"), ("a2", "v2", "v6"), ("a3", "v3", "v2"),
        ("a4", "v3", "v8"), ("a5", "v4", "v3"), ("a6", "v6", "v7"),
        ("a7", "v7", "v1"), ("a8", "v8", "v6"),
    ],
    "mono": [
        ["a5", "a4"], ["a7", "a1"], ["a8", "a6"],
        ["a3", "a2", "a6"], ["a5", "a3", "a2"],
    ],
    "bi": [(["a3", "a2"], ["a4", "a8"])],
}

MESH_CASES = [
    ("auslander_A3_fork", FORK_AUSLANDER, "binomial Auslander mesh of k(1->2<-3)"),
    ("fork_mesh_one_extra_cut", FORK_AUSLANDER_EXTRA_CUT, "one-sided monomial cut of that mesh"),
    ("unequal_flagged_diamond", UNEQUAL_FLAGGED_DIAMOND, "chiral commutative diamond with unequal flags"),
    ("auslander_A4_left_cut", A4_LEFT_CUT_AUSLANDER, "Auslander algebra of k(A4)/(first length-two path)"),
]

AUSLANDER_A4 = {
    "vertices": [f"v{index}" for index in range(1, 11)],
    "arrows": [
        ("a1", "v1", "v5"), ("a2", "v2", "v1"), ("a3", "v2", "v6"),
        ("a4", "v3", "v2"), ("a5", "v3", "v8"), ("a6", "v4", "v3"),
        ("a7", "v5", "v7"), ("a8", "v6", "v5"), ("a9", "v6", "v9"),
        ("a10", "v7", "v10"), ("a11", "v8", "v6"), ("a12", "v9", "v7"),
    ],
    "mono": [
        ["a6", "a5"], ["a11", "a9"], ["a12", "a10"],
        ["a4", "a3", "a9"], ["a6", "a4", "a3"],
        ["a8", "a7", "a10"], ["a11", "a8", "a7"],
        ["a2", "a1", "a7", "a10"], ["a4", "a2", "a1", "a7"],
        ["a6", "a4", "a2", "a1"],
    ],
    "bi": [
        (["a2", "a1"], ["a3", "a8"]),
        (["a4", "a3"], ["a5", "a11"]),
        (["a8", "a7"], ["a9", "a12"]),
    ],
}

AUSLANDER_A4_REJECTIONS = [
    ("P1", ["a1", "a7", "a10"], "v1", "v10"),
    ("P2", ["a2", "a1", "a7"], "v2", "v7"),
    ("P3", ["a4", "a2", "a1"], "v3", "v5"),
    ("P4", ["a6", "a4", "a2"], "v4", "v1"),
]


def auslander_rejection_configs():
    for label, killed_path, source, sink in AUSLANDER_A4_REJECTIONS:
        yield {
            **AUSLANDER_A4,
            "name": f"Aus(kA4)_socle_rejection_{label}",
            "mono": AUSLANDER_A4["mono"] + [killed_path],
            "source": source,
            "sink": sink,
            "timeout": 2400,
            "profile_timeout": 3600,
        }


# ---------------------------------------------------------------------------
# Multiplicity-one Brauer spider string-and-hook calculation.

class Brauer:
    def __init__(self, tree: dict[str, list[str]]):
        self.tree = {vertex: list(edges) for vertex, edges in tree.items() if len(edges) >= 2}
        self.edges = sorted({edge for edges in tree.values() for edge in edges})
        self.out = {edge: [] for edge in self.edges}
        self.inn = {edge: [] for edge in self.edges}
        for vertex, edges in self.tree.items():
            for index in range(len(edges)):
                arrow = (vertex, index)
                self.out[edges[index]].append(arrow)
                self.inn[edges[(index + 1) % len(edges)]].append(arrow)
        self.cycle_length = {vertex: len(edges) for vertex, edges in self.tree.items()}

    def head(self, arrow):
        vertex, index = arrow
        edges = self.tree[vertex]
        return edges[(index + 1) % len(edges)]

    def tail(self, arrow):
        vertex, index = arrow
        return self.tree[vertex][index]

    def extensions(self, positions, letters):
        edge = positions[-1]

        def run_length(vertex, direction):
            length = 0
            for arrow, current_direction in reversed(letters):
                if arrow[0] == vertex and current_direction == direction:
                    length += 1
                else:
                    break
            return length

        last = letters[-1] if letters else None
        for arrow in self.out[edge]:
            vertex = arrow[0]
            if last:
                previous, direction = last
                if direction == 1 and previous[0] != vertex:
                    continue
                if direction == -1 and arrow == previous:
                    continue
                if direction == 1 and run_length(vertex, 1) + 1 > self.cycle_length[vertex] - 1:
                    continue
            yield self.head(arrow), (arrow, 1)
        for arrow in self.inn[edge]:
            vertex = arrow[0]
            if last:
                previous, direction = last
                if direction == -1 and previous[0] != vertex:
                    continue
                if direction == 1 and arrow == previous:
                    continue
                if direction == -1 and run_length(vertex, -1) + 1 > self.cycle_length[vertex] - 1:
                    continue
            yield self.tail(arrow), (arrow, -1)

    def strings(self):
        seen = set()
        strings = []
        stack = [((edge,), ()) for edge in self.edges]
        while stack:
            positions, letters = stack.pop()
            word = canonical((positions, letters))
            if word not in seen:
                seen.add(word)
                strings.append(word)
            for next_edge, letter in self.extensions(positions, letters):
                stack.append((positions + (next_edge,), letters + (letter,)))
        return strings


def canonical(word):
    positions, letters = word
    reverse_positions = tuple(reversed(positions))
    reverse_letters = tuple((arrow, -direction) for arrow, direction in reversed(letters))
    return min((tuple(positions), tuple(letters)), (reverse_positions, reverse_letters))


def peaks(word):
    positions, letters = word
    last = len(positions) - 1
    return [
        index for index in range(last + 1)
        if (index == 0 or letters[index - 1][1] == -1)
        and (index == last or letters[index][1] == 1)
    ]


def pieces(word, kind: str):
    positions, letters = word
    last = len(positions) - 1
    output = []
    for left in range(last + 1):
        for right in range(left, last + 1):
            if kind == "F":
                valid_left = left == 0 or letters[left - 1][1] == -1
                valid_right = right == last or letters[right][1] == 1
            else:
                valid_left = left == 0 or letters[left - 1][1] == 1
                valid_right = right == last or letters[right][1] == -1
            if valid_left and valid_right:
                output.append((left, right))
    return output


def subwalk(word, left: int, right: int):
    positions, letters = word
    return tuple(positions[left : right + 1]), tuple(letters[left:right])


def minimal_union_source_masks(source_states: list[tuple[int, int]], full: int) -> list[int]:
    """Minimal source sets whose image pieces cover every peak."""
    states: dict[int, list[int]] = {0: [0]}

    def add_antichain(items: list[int], candidate: int) -> list[int]:
        if any(old & ~candidate == 0 for old in items):
            return items
        return [old for old in items if candidate & ~old != 0] + [candidate]

    for source, contribution in source_states:
        updates: dict[int, list[int]] = {}
        for covered, masks in list(states.items()):
            enlarged = covered | contribution
            if enlarged == covered:
                continue
            for mask in masks:
                target = updates.setdefault(enlarged, list(states.get(enlarged, [])))
                updates[enlarged] = add_antichain(target, mask | (1 << source))
        states.update(updates)
    return sorted(states.get(full, []), key=lambda mask: (mask.bit_count(), mask))


def horn_profile(generators: list[list[int]], forced: list[int], timeout: int = 900) -> list[int]:
    """Enumerate one exact closure profile using the shared Rust engine."""
    rooted = [list(items) for items in generators]
    for root in forced:
        rooted[root].append(0)
    lines = [f"OP_PROFILE_V1 {len(rooted)} {sum(map(len, rooted))}"]
    for target, items in enumerate(rooted):
        lines.extend(f"{target} {premise}" for premise in items)
    environment = os.environ.copy()
    environment["OP_PROFILE_ALGO"] = environment.get("OP_PROFILE_ALGO", "delete-level")
    completed = subprocess.run(
        [str(RUST_PROFILE_BIN)],
        input="\n".join(lines) + "\n",
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
        check=True,
        env=environment,
    )
    for line in completed.stdout.splitlines():
        parts = line.split()
        if parts and parts[0] == "PROFILE":
            return [int(value) for value in parts[1:]]
    raise RuntimeError(f"Rust profiler emitted no profile: {completed.stderr[-1000:]}")


def brauer_rooted_profiles(tree: dict[str, list[str]]) -> dict:
    algebra = Brauer(tree)
    strings = algebra.strings()
    peak_positions = [peaks(word) for word in strings]
    factors = [
        {canonical(subwalk(word, left, right)) for left, right in pieces(word, "F")}
        for word in strings
    ]
    generators: list[list[tuple[int, int]]] = [[] for _ in strings]
    for target_index, target in enumerate(strings):
        peak_bits = {peak: 1 << position for position, peak in enumerate(peak_positions[target_index])}
        for source_index, source_factors in enumerate(factors):
            covered = 0
            for left, right in pieces(target, "I"):
                if canonical(subwalk(target, left, right)) in source_factors:
                    for peak in peak_positions[target_index]:
                        if left <= peak <= right:
                            covered |= peak_bits[peak]
            if covered:
                generators[target_index].append((source_index, covered))
    full = [(1 << len(positions)) - 1 for positions in peak_positions]

    hooks = {}
    for edge in algebra.edges:
        best = None
        best_length = -1
        for index, word in enumerate(strings):
            word_peaks = peaks(word)
            if len(word_peaks) == 1 and word[0][word_peaks[0]] == edge and len(word[0]) > best_length:
                best = index
                best_length = len(word[0])
        assert best is not None
        hooks[edge] = best

    string_generators = [
        minimal_union_source_masks(generators[target], full[target])
        for target in range(len(strings))
    ]
    closed_string_profile = horn_profile(string_generators, [])

    # Add one free projective variable for every nondeleted edge.  The rule
    # P_f -> H_f makes that variable selectable exactly when its hook string
    # is present.  Thus one augmented Horn profile computes
    # sum_C q^|C| (1+q)^{# available hooks in C} without traversing the
    # 378,000 closed string states in Python.
    profiles = {}
    for deleted_edge, root in hooks.items():
        augmented = [list(items) for items in string_generators]
        for edge, hook in hooks.items():
            if edge == deleted_edge:
                continue
            projective = len(augmented)
            augmented.append([])
            augmented[hook].append(1 << projective)
        profiles[deleted_edge] = horn_profile(augmented, [root])
    return {
        "string_count": len(strings),
        "closed_string_state_count": sum(closed_string_profile),
        "module_count_after_rejection": len(strings) + len(hooks) - 1,
        "profiles": profiles,
    }


def run_brauer_spider() -> dict:
    plus = {
        "c": ["a", "b1", "d1"],
        "vb": ["b1", "b2"],
        "vd1": ["d1", "d2"],
        "vd2": ["d2", "d3"],
    }
    minus = {
        "c": ["a", "d1", "b1"],
        "vb": ["b1", "b2"],
        "vd1": ["d1", "d2"],
        "vd2": ["d2", "d3"],
    }
    q_side = brauer_rooted_profiles(plus)
    s_side = brauer_rooted_profiles(minus)
    rows = []
    for edge in sorted(q_side["profiles"]):
        q_profile = q_side["profiles"][edge]
        s_profile = s_side["profiles"][edge]
        rows.append({
            "edge": edge,
            "q_total": sum(q_profile),
            "s_total": sum(s_profile),
            "total_match": sum(q_profile) == sum(s_profile),
            "profile_match": q_profile == s_profile,
            "q_profile": q_profile,
            "s_profile": s_profile,
        })
    return {
        "description": "all edge-socle rejections of the chiral arms-(1,2,3) Brauer spider",
        "plus_tree": plus,
        "opposite_tree": minus,
        "plus_string_count": q_side["string_count"],
        "opposite_string_count": s_side["string_count"],
        "plus_closed_string_state_count": q_side["closed_string_state_count"],
        "opposite_closed_string_state_count": s_side["closed_string_state_count"],
        "module_count_after_rejection": q_side["module_count_after_rejection"],
        "legal_pair_count": len(rows),
        "legal_pairs": rows,
    }


def all_pair_rows(payload: dict):
    yield from payload["dynkin_exposed_path"]["cases"]
    for case in payload["chiral_mesh"]["cases"]:
        yield from case["legal_pairs"]
    yield from payload["auslander_A4_socle_rejections"]["cases"]
    yield from payload["chiral_brauer_spider"]["legal_pairs"]


def markdown(payload: dict) -> str:
    dynkin = payload["dynkin_exposed_path"]
    mesh = payload["chiral_mesh"]
    auslander = payload["auslander_A4_socle_rejections"]
    brauer = payload["chiral_brauer_spider"]
    lines = [
        "# Targeted legal-rejection hunt",
        "",
        f"Date: {payload['date']}",
        "",
        "## Outcome",
        "",
        f"No rooted total or coefficient-profile mismatch occurred in {payload['summary']['legal_pair_count']} exact legal pairs.",
        "A mismatch would have supplied a weak-OP counterexample through inverse singleton insertion; this finite negative result does not prove OP or weak OP for the full representation-finite class.",
        "",
        "## Exact scopes",
        "",
        f"- Exposed-path Dynkin quotients: {dynkin['case_count']} canonical legal bases ({', '.join(f'{key}: {value}' for key, value in dynkin['counts_by_type'].items())}); indecomposable counts {dynkin['min_module_count']}--{dynkin['max_module_count']}, rooted totals {dynkin['min_rooted_total']:,}--{dynkin['max_rooted_total']:,}.",
        f"- Chiral/binomial mesh presentations: {mesh['case_count']} algebras, {mesh['legal_pair_count']} legal pairs, indecomposable counts {mesh['min_module_count']}--{mesh['max_module_count']}, rooted totals {mesh['min_rooted_total']:,}--{mesh['max_rooted_total']:,}.",
        f"- Four socle rejections in Aus(kA4): {auslander['case_count']} bases, each with {auslander['module_count']} indecomposables; rooted totals {auslander['min_rooted_total']:,}--{auslander['max_rooted_total']:,}.",
        f"- Chiral Brauer spider: {brauer['legal_pair_count']} edge rejections, {brauer['module_count_after_rejection']} indecomposables after each rejection, rooted totals {min(row['q_total'] for row in brauer['legal_pairs']):,}--{max(row['q_total'] for row in brauer['legal_pairs']):,}; both cyclic orders have {brauer['plus_string_count']} strings and {brauer['plus_closed_string_state_count']:,} closed string states.",
        "",
        "These scopes were chosen for different mechanisms: guaranteed-representation-finite monomial Dynkin quotients, asymmetric binomial/direct-sum mesh closure, large non-string Auslander filters, and a selfinjective-origin chiral string family. They are not a random presentation census.",
        "",
        "## Conventions and reproducibility",
        "",
        "- QPA: right modules over GF(2), paths left-to-right.",
        "- Fac closure: spans of all Hom images; Sub closure: joint kernels.",
        "- Every marked QPA pair was checked by `rad P ~= I/soc I` in QPA.",
        "- Full coefficient arrays and every bound-quiver presentation are in the paired JSON certificate.",
        "- Command: `bash tools/uv-run python experiments/op-invariance/legal_rejection_targeted_hunt.py`.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--out-json", type=Path, default=OUT_JSON)
    parser.add_argument("--out-md", type=Path, default=OUT_MD)
    args = parser.parse_args()

    print(json.dumps(CONVENTIONS, sort_keys=True), flush=True)
    dynkin_work = [config for type_name in ARM_TYPES for config in dynkin_configs(type_name)]
    dynkin_rows = []
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(run_anchored_config, config): config["name"] for config in dynkin_work}
        for completed, future in enumerate(as_completed(futures), 1):
            row = future.result()
            dynkin_rows.append(row)
            print(f"dynkin {completed}/{len(futures)} {row['name']} n={row['module_count']} total={row['q_total']} match={row['profile_match']}", flush=True)
    dynkin_rows.sort(key=lambda row: row["name"])

    mesh_cases = []
    for name, config, description in MESH_CASES:
        case = run_all_legal(name, config, description)
        mesh_cases.append(case)
        print(f"mesh {name} n={case['module_count']} pairs={case['legal_pair_count']}", flush=True)

    auslander_rows = []
    for config in auslander_rejection_configs():
        row = run_anchored_config(config)
        auslander_rows.append(row)
        print(f"auslander {row['name']} n={row['module_count']} total={row['q_total']} match={row['profile_match']}", flush=True)

    print("brauer plus/minus string closures", flush=True)
    brauer = run_brauer_spider()
    for row in brauer["legal_pairs"]:
        print(f"brauer edge={row['edge']} total={row['q_total']} match={row['profile_match']}", flush=True)

    counts_by_type = {
        type_name: sum(row["name"].startswith(type_name + "_") for row in dynkin_rows)
        for type_name in ARM_TYPES
    }
    mesh_pair_rows = [row for case in mesh_cases for row in case["legal_pairs"]]
    payload = {
        "date": datetime.now().astimezone().isoformat(),
        "experiment": "experiments/op-invariance/legal_rejection_targeted_hunt.py",
        "command": "bash tools/uv-run python experiments/op-invariance/legal_rejection_targeted_hunt.py",
        "conventions": CONVENTIONS,
        "dynkin_exposed_path": {
            "description": "all canonical optional monomial ideals for every oriented exposed path in D5, D6, E6, E7",
            "case_count": len(dynkin_rows),
            "counts_by_type": counts_by_type,
            "min_module_count": min(row["module_count"] for row in dynkin_rows),
            "max_module_count": max(row["module_count"] for row in dynkin_rows),
            "min_rooted_total": min(row["q_total"] for row in dynkin_rows),
            "max_rooted_total": max(row["q_total"] for row in dynkin_rows),
            "cases": dynkin_rows,
        },
        "chiral_mesh": {
            "description": "four selected chiral mesh mechanisms; not a census",
            "case_count": len(mesh_cases),
            "legal_pair_count": len(mesh_pair_rows),
            "min_module_count": min(case["module_count"] for case in mesh_cases),
            "max_module_count": max(case["module_count"] for case in mesh_cases),
            "min_rooted_total": min(row["q_total"] for row in mesh_pair_rows),
            "max_rooted_total": max(row["q_total"] for row in mesh_pair_rows),
            "cases": mesh_cases,
        },
        "auslander_A4_socle_rejections": {
            "description": "all four projective-injective socle rejections in Aus(kA4)",
            "case_count": len(auslander_rows),
            "module_count": auslander_rows[0]["module_count"],
            "min_rooted_total": min(row["q_total"] for row in auslander_rows),
            "max_rooted_total": max(row["q_total"] for row in auslander_rows),
            "cases": auslander_rows,
        },
        "chiral_brauer_spider": brauer,
    }
    rows = list(all_pair_rows(payload))
    payload["summary"] = {
        "legal_pair_count": len(rows),
        "total_mismatch_count": sum(not row["total_match"] for row in rows),
        "profile_mismatch_count": sum(not row["profile_match"] for row in rows),
        "all_total_match": all(row["total_match"] for row in rows),
        "all_profile_match": all(row["profile_match"] for row in rows),
    }
    if not payload["summary"]["all_profile_match"]:
        raise AssertionError("rooted profile mismatch found; inspect before overwriting summary")

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    args.out_md.write_text(markdown(payload), encoding="utf-8")
    print(json.dumps(payload["summary"], sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
