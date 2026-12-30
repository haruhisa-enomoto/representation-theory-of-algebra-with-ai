#!/usr/bin/env python3
"""Exact arrow-lift and homogeneous-stabilizer cover orbits for D20 P1."""

from __future__ import annotations

import argparse
import functools
import itertools
import json
import sys
import time
from collections import Counter, deque
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
)
sys.path.insert(0, str(ROOT))
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from lib.cartan_rank_two import gf2_invertible_column_matrices  # noqa: E402
from structural import parameter_values, relation_records  # noqa: E402


LETTERS = ("a", "b", "c", "d")


class OrbitContext:
    def __init__(self, source_row, structural_row):
        self.orbit = int(source_row["orbit"])
        self.source_row = source_row
        self.assignments = tuple(source_row["pbw_flat_assignments"])
        self.assignment_set = set(self.assignments)
        self.values = {
            assignment: parameter_values(source_row, assignment)
            for assignment in self.assignments
        }
        self.structural = {
            int(row["assignment"]): row
            for row in structural_row["rows"]
        }

    def rewrite_rules(self, assignment):
        values = self.values[assignment]
        records = relation_records(self.orbit, values)
        answer = {}
        for row in records:
            lhs = row["leading"][0]
            rhs = set(row["leading"][1:])
            for name, word in row["tails"]:
                if values[name]:
                    if word in rhs:
                        rhs.remove(word)
                    else:
                        rhs.add(word)
            answer[lhs] = frozenset(rhs)
        return answer

    @functools.lru_cache(maxsize=None)
    def reduce_word(self, assignment, word):
        rules = self.rewrite_rules(assignment)
        hits = [
            (word.index(lhs), -len(lhs), lhs)
            for lhs in rules
            if lhs in word
        ]
        if not hits:
            if len(word) >= 9:
                raise RuntimeError(
                    f"orbit {self.orbit}: long normal word {word!r}"
                )
            return frozenset((word,))
        position, _negative_length, lhs = min(hits)
        prefix = word[:position]
        suffix = word[position + len(lhs) :]
        answer = set()
        for replacement in rules[lhs]:
            for normal in self.reduce_word(
                assignment, prefix + replacement + suffix
            ):
                if normal in answer:
                    answer.remove(normal)
                else:
                    answer.add(normal)
        return frozenset(answer)

    def reduce_polynomial(self, assignment, words):
        answer = set()
        for word in words:
            for normal in self.reduce_word(assignment, word):
                if normal in answer:
                    answer.remove(normal)
                else:
                    answer.add(normal)
        return frozenset(answer)

    def defining_relations(self, assignment):
        values = self.values[assignment]
        return tuple(
            frozenset(
                (
                    *row["leading"],
                    *(
                        word
                        for name, word in row["tails"]
                        if values[name]
                    ),
                )
            )
            for row in relation_records(self.orbit, values)
        )

    @staticmethod
    def substitute_word(word, substitution):
        answer = {""}
        for letter in word:
            next_answer = set()
            for prefix in answer:
                for replacement in substitution[letter]:
                    target = prefix + replacement
                    if target in next_answer:
                        next_answer.remove(target)
                    else:
                        next_answer.add(target)
            answer = next_answer
        return frozenset(answer)

    def map_is_valid(self, source, target, substitution):
        for relation in self.defining_relations(source):
            image = set()
            for word in relation:
                for substituted in self.substitute_word(word, substitution):
                    if substituted in image:
                        image.remove(substituted)
                    else:
                        image.add(substituted)
            if self.reduce_polynomial(target, image):
                return False
        return True

    def target_of_map(self, source, substitution):
        targets = [
            target
            for target in self.assignments
            if self.map_is_valid(source, target, substitution)
        ]
        if len(targets) != 1:
            raise RuntimeError(
                f"orbit {self.orbit}, source {source}: "
                f"arrow map has {len(targets)} targets"
            )
        return targets[0]


def linear_substitution(g0, g1):
    images = {}
    for names, columns in ((("a", "b"), g0), (("c", "d"), g1)):
        for index, name in enumerate(names):
            images[name] = frozenset(
                target
                for target_index, target in enumerate(names)
                if columns[index] >> target_index & 1
            )
    return images


def elementary_lifts():
    rows = []
    normal_by_start = {
        0: {3: "aca", 5: "acaca", 7: "acacaca"},
        1: {3: "cac", 5: "cacac", 7: "cacacac"},
    }
    for letter_index, letter in enumerate(LETTERS):
        start = 0 if letter_index < 2 else 1
        for degree, lift in normal_by_start[start].items():
            substitution = {
                source: frozenset((source,))
                for source in LETTERS
            }
            substitution[letter] = frozenset((letter, lift))
            rows.append(
                {
                    "name": f"{letter}_plus_{lift}",
                    "kind": "unipotent_arrow_lift",
                    "letter": letter,
                    "lift_degree": degree,
                    "lift_word": lift,
                    "substitution": substitution,
                }
            )
    return rows


def serialized_substitution(substitution):
    return {
        letter: sorted(images)
        for letter, images in substitution.items()
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pbw", required=True, type=Path)
    parser.add_argument("--structural", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.perf_counter()
    pbw = json.loads(args.pbw.read_text())
    structural = json.loads(args.structural.read_text())
    structural_by_orbit = {
        int(row["orbit"]): row for row in structural["rows"]
    }
    output_rows = []
    totals = Counter()
    for source_row in pbw["rows"]:
        orbit = int(source_row["orbit"])
        if not source_row["pbw_flat_assignments"]:
            output_rows.append(
                {
                    "orbit": orbit,
                    "pbw_flat_assignment_count": 0,
                    "linear_stabilizer_size": 0,
                    "tested_arrow_maps": 0,
                    "effective_generator_count": 0,
                    "effective_generator_actions": 0,
                    "cover_orbit_count": 0,
                    "cover_orbit_size_distribution": {},
                    "cover_orbits": [],
                }
            )
            continue
        context = OrbitContext(
            source_row, structural_by_orbit[orbit]
        )
        zero = 0
        if zero not in context.assignment_set:
            raise RuntimeError("zero tail is unexpectedly not PBW-flat")

        stabilizer = []
        for g0, g1 in itertools.product(
            gf2_invertible_column_matrices(2), repeat=2
        ):
            substitution = linear_substitution(g0, g1)
            if context.map_is_valid(zero, zero, substitution):
                stabilizer.append(
                    {
                        "name": f"linear_{g0}_{g1}",
                        "kind": "homogeneous_linear_stabilizer",
                        "g0_columns": list(g0),
                        "g1_columns": list(g1),
                        "substitution": substitution,
                    }
                )
        generators = [*stabilizer, *elementary_lifts()]
        action_rows = []
        effective = []
        for generator in generators:
            action = {
                source: context.target_of_map(
                    source, generator["substitution"]
                )
                for source in context.assignments
            }
            if len(set(action.values())) != len(context.assignments):
                raise RuntimeError(
                    f"orbit {orbit}: an accepted arrow action is not bijective"
                )
            if any(source != target for source, target in action.items()):
                effective.append(action)
            action_rows.append(
                {
                    **{
                        key: value
                        for key, value in generator.items()
                        if key != "substitution"
                    },
                    "substitution": serialized_substitution(
                        generator["substitution"]
                    ),
                    "effective": any(
                        source != target
                        for source, target in action.items()
                    ),
                    "image_assignment_count": len(set(action.values())),
                }
            )

        unseen = set(context.assignments)
        cover_orbits = []
        while unseen:
            root = min(unseen)
            component = {root}
            queue = deque((root,))
            while queue:
                source = queue.popleft()
                for action in effective:
                    target = action[source]
                    if target not in component:
                        component.add(target)
                        queue.append(target)
            unseen.difference_update(component)
            source_structural = [
                context.structural[assignment]
                for assignment in component
            ]
            top = next(
                (
                    row
                    for row in source_structural
                    if int(row["top_side_mask"]) != 0
                ),
                None,
            )
            positive = next(
                (
                    row
                    for row in source_structural
                    if row["positive_weight"] is not None
                ),
                None,
            )
            guard = next(
                (
                    row
                    for row in source_structural
                    if row["guard_length"] is not None
                ),
                None,
            )
            if top is not None:
                status = "closed_by_top_socle"
                witness = {
                    "assignment": top["assignment"],
                    "top_test_dimensions": top[
                        "top_test_dimensions"
                    ],
                    "top_side_mask": top["top_side_mask"],
                }
            elif positive is not None:
                status = "closed_by_positive_grading"
                witness = {
                    "assignment": positive["assignment"],
                    "positive_weight": positive["positive_weight"],
                }
            elif guard is not None:
                status = "closed_by_saorin_guard"
                witness = {
                    "assignment": guard["assignment"],
                    "guard_length": guard["guard_length"],
                }
            else:
                status = "qpa_residual"
                witness = None
            totals[status] += 1
            cover_orbits.append(
                {
                    "canonical_assignment": min(component),
                    "size": len(component),
                    "status_before_qpa": status,
                    "structural_witness": witness,
                    "assignments": sorted(component),
                }
            )
        output_rows.append(
            {
                "orbit": orbit,
                "pbw_flat_assignment_count": len(context.assignments),
                "linear_stabilizer_size": len(stabilizer),
                "tested_arrow_maps": len(generators),
                "effective_generator_actions": len(effective),
                "cover_orbit_count": len(cover_orbits),
                "cover_orbit_size_distribution": dict(
                    sorted(
                        Counter(
                            row["size"] for row in cover_orbits
                        ).items()
                    )
                ),
                "generator_audit": action_rows,
                "cover_orbits": cover_orbits,
            }
        )
    output = {
        "schema": "rank2-d20-p1-gf2-arrow-orbits-v1",
        "status": "verified-computationally",
        "scope": (
            "all PBW-flat P1 assignments under the full homogeneous "
            "linear stabilizer and twelve explicit odd normal-path arrow "
            "lifts in each nonempty homogeneous orbit"
        ),
        "method": (
            "each proposed arrow map is applied to every defining relation "
            "and reduced by the target PBW basis; equal dimension plus "
            "invertible arrow linear part makes every accepted map an "
            "isomorphism"
        ),
        "counts": {
            "pbw_flat_assignments": sum(
                row["pbw_flat_assignment_count"]
                for row in output_rows
            ),
            "cover_orbits": sum(
                row["cover_orbit_count"] for row in output_rows
            ),
            "statuses_before_qpa": dict(sorted(totals.items())),
        },
        "rows": output_rows,
        "runtime_seconds": time.perf_counter() - started,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "counts": output["counts"],
                "orbits": [
                    {
                        key: row[key]
                        for key in (
                            "orbit",
                            "pbw_flat_assignment_count",
                            "linear_stabilizer_size",
                            "tested_arrow_maps",
                            "effective_generator_actions",
                            "cover_orbit_count",
                            "cover_orbit_size_distribution",
                        )
                    }
                    for row in output_rows
                ],
                "runtime_seconds": output["runtime_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
