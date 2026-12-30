"""Stable recurrence certificate for ``K_n-{01,02}``.

Rank seven contains every equality-pattern orbit of recurrent pairs and
cliques, together with a fresh ordinary generator.  The script also checks
the exact finite formulas at any requested rank at least four.
"""

from __future__ import annotations

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat import cyclic_exterior_transport as transport  # noqa: E402
from subcat import op_adjacent_defect as adjacent  # noqa: E402


def formulas(ordinary):
    """Return the stable block dimensions and multiplicities."""

    if ordinary == 1:
        a = 50
    else:
        a = (
            ordinary**3
            + 15 * ordinary**2
            + 78 * ordinary
            + 12
        ) // 2
    return {
        "A": a,
        "C": (
            ordinary**3
            + 15 * ordinary**2
            + 62 * ordinary
            + 7
        ),
        "D": 2 * (ordinary**2 + 6 * ordinary + 1),
        "three_block_count": (
            ordinary * (ordinary**2 + 6 * ordinary - 1) // 3
        ),
    }


def pair_adjacency(recurrent, pairs, blocks):
    """Project recurrent pair blocks to a graph on recurrent states."""

    local_position = {
        state: index for index, state in enumerate(recurrent)
    }
    adjacency = {index: set() for index in range(len(recurrent))}
    for block in blocks:
        for index in block:
            left, right = pairs[index]
            left = local_position[left]
            right = local_position[right]
            adjacency[left].add(right)
            adjacency[right].add(left)
    return adjacency, local_position


def template_profile(objects, states, roots):
    """Count symmetry templates and their maximum ordinary support."""

    templates = {
        adjacent.canonical_object(value, states, roots)
        for value in objects
    }
    maximum_support = max(
        (len(template[0][0]) - 3 for template in templates),
        default=0,
    )
    return len(templates), maximum_support


def nonreturn_profile(
    extras,
    degree,
    rank,
    states,
    roots,
    table,
    recurrent,
    adjacency,
    local_position,
):
    """Verify that every compatible nonrecurrent clique immediately exits."""

    status_counts = Counter()
    extra_templates = set()
    for clique in extras:
        global_states = tuple(recurrent[index] for index in clique)
        extra_templates.add(
            adjacent.canonical_object(global_states, states, roots)
        )
        used = {
            coordinate
            for state in global_states
            for root in states[state]
            for coordinate, value in enumerate(roots[root])
            if coordinate >= 3 and value
        }
        for letter in range(rank):
            images = [table[state][letter] for state in global_states]
            category = (
                "special"
                if letter < 3
                else "used_ordinary"
                if letter in used
                else "fresh_ordinary"
            )
            if any(target is None for target in images):
                status = "unreadable"
            elif len(set(images)) < degree:
                status = "collision"
            else:
                target = tuple(
                    sorted(local_position[image] for image in images)
                )
                if all(
                    right in adjacency[left]
                    for left, right in combinations(target, 2)
                ):
                    raise AssertionError(
                        ("extra clique has a compatible advance", clique)
                    )
                status = "forbidden_pair"
            status_counts[(category, status)] += 1
    return {
        "template_count": len(extra_templates),
        "transition_status_counts": {
            f"{category}:{status}": count
            for (category, status), count in sorted(status_counts.items())
        },
    }


def analyze(rank):
    """Compute and verify the recurrent exterior classification."""

    ordinary = rank - 3
    expected = formulas(ordinary)
    states, table = transport.canonical_automaton(
        rank, adjacent.edges(rank)
    )
    recurrent = adjacent.recurrent_state_block(table)
    if len(recurrent) != expected["A"]:
        raise AssertionError(
            ("degree-one dimension", len(recurrent), expected["A"])
        )

    pairs, _, pair_blocks = adjacent.subset_action_blocks(
        table, recurrent, 2
    )
    expected_pair_sizes = Counter(
        {
            3: expected["three_block_count"],
            expected["D"]: 2,
            expected["C"]: 1,
        }
    )
    observed_pair_sizes = Counter(map(len, pair_blocks))
    if observed_pair_sizes != expected_pair_sizes:
        raise AssertionError(
            ("degree-two blocks", observed_pair_sizes, expected_pair_sizes)
        )

    result = {
        "rank": rank,
        "ordinary_labels": ordinary,
        "automaton_states": len(states),
        "degree_one": {
            "dimension": len(recurrent),
            "block_sizes": {str(len(recurrent)): 1},
        },
        "degree_two": {
            "recurrent_subsets": sum(map(len, pair_blocks)),
            "block_sizes": {
                str(size): count
                for size, count in sorted(observed_pair_sizes.items())
            },
        },
    }
    adjacency, local_position = pair_adjacency(
        recurrent, pairs, pair_blocks
    )
    roots, _, _ = adjacent.roots_and_indices(
        rank, adjacent.edges(rank), states
    )
    state_templates, state_support = template_profile(
        ((state,) for state in recurrent), states, roots
    )
    result["degree_one"].update(
        {
            "template_count": state_templates,
            "maximum_ordinary_support": state_support,
        }
    )
    recurrent_pairs = [
        pairs[index] for block in pair_blocks for index in block
    ]
    pair_templates, pair_support = template_profile(
        recurrent_pairs, states, roots
    )
    result["degree_two"].update(
        {
            "template_count": pair_templates,
            "maximum_ordinary_support": pair_support,
        }
    )

    cliques = adjacent.cliques_from_adjacency(adjacency)
    for degree in (3, 4, 5):
        if not cliques[degree]:
            result[f"degree_{degree}"] = {
                "compatible_subsets": 0,
                "recurrent_subsets": 0,
                "block_sizes": {},
                "template_count": 0,
                "recurrent_template_count": 0,
            }
            continue
        clique_list, _, blocks = adjacent.clique_action(
            cliques[degree], table, recurrent
        )
        recurrent_indices = {
            index for block in blocks for index in block
        }
        recurrent_cliques = [
            tuple(recurrent[index] for index in clique_list[position])
            for position in recurrent_indices
        ]
        extras = [
            clique
            for position, clique in enumerate(clique_list)
            if position not in recurrent_indices
        ]
        all_templates, maximum_support = template_profile(
            (
                tuple(recurrent[index] for index in clique)
                for clique in clique_list
            ),
            states,
            roots,
        )
        recurrent_templates, _ = template_profile(
            recurrent_cliques, states, roots
        )
        result[f"degree_{degree}"] = {
            "compatible_subsets": len(clique_list),
            "recurrent_subsets": len(recurrent_indices),
            "extra_subsets": len(extras),
            "block_sizes": {
                str(size): count
                for size, count in sorted(
                    Counter(map(len, blocks)).items()
                )
            },
            "template_count": all_templates,
            "recurrent_template_count": recurrent_templates,
            "maximum_ordinary_support": maximum_support,
            "extra_nonreturn": nonreturn_profile(
                extras,
                degree,
                rank,
                states,
                roots,
                table,
                recurrent,
                adjacency,
                local_position,
            ),
        }
    if rank >= 7:
        stable_expected = {
            "degree_one": (40, 3),
            "degree_two": (85, 3),
            "degree_three": (47, 46, 3),
            "degree_four": (10, 9, 2),
            "degree_five": (0, 0, 0),
        }
        observed = {
            "degree_one": (
                result["degree_one"]["template_count"],
                result["degree_one"]["maximum_ordinary_support"],
            ),
            "degree_two": (
                result["degree_two"]["template_count"],
                result["degree_two"]["maximum_ordinary_support"],
            ),
            **{
                f"degree_{name}": (
                    result[f"degree_{degree}"]["template_count"],
                    result[f"degree_{degree}"][
                        "recurrent_template_count"
                    ],
                    result[f"degree_{degree}"].get(
                        "maximum_ordinary_support", 0
                    ),
                )
                for name, degree in (
                    ("three", 3),
                    ("four", 4),
                    ("five", 5),
                )
            },
        }
        if observed != stable_expected:
            raise AssertionError(
                ("stable template profile", observed, stable_expected)
            )
    return result


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "rank",
        type=int,
        nargs="?",
        default=7,
        help="Coxeter rank n; rank seven is the stable certificate",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    if args.rank < 4:
        raise ValueError("rank must be at least four")
    print(json.dumps(analyze(args.rank), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
