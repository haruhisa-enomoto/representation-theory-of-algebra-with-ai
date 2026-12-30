#!/usr/bin/env python3
"""Classify bounded generator-cogenerators over preprojective A4.

Candidate enumeration and TSV handling are Python control flow. QPA performs
the algebra, module, Ext, endomorphism-algebra, resolution, decomposition, and
isomorphism computations through its Python binding.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import sys
import time
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.ar_map_qpa import classify_with_summand_cycles  # noqa: E402


DEFAULT_OUTPUT = Path(
    "data/ar-map-counterexample/gendo-preprojective-a4-single-pairs-gf2.tsv"
)
FIELD_DESCRIPTION = "GF(2)"
MODULE_LENGTH_BOUND = 5
BOUNDED_NONPROJECTIVE_COUNT = 30
AR_CLOSURE_NONPROJECTIVE_COUNT = 36


def build_preprojective_a4() -> tuple[qpa.QuiverAlgebra, qpa.QuotientAlgebra]:
    """Construct the preprojective algebra of Dynkin type A4 over GF(2)."""

    quiver = qpa.Quiver.indexed(
        4,
        [
            (1, 2, "a0"),
            (2, 1, "a1"),
            (2, 3, "a2"),
            (3, 2, "a3"),
            (3, 4, "a4"),
            (4, 3, "a5"),
        ],
    )
    parent = qpa.PathAlgebra(qpa.Field.prime(2), quiver)
    arrows = [parent.generator(f"a{index}") for index in range(6)]
    quotient = parent.quotient(
        [
            arrows[0] * arrows[1],
            arrows[1] * arrows[0] + arrows[2] * arrows[3],
            arrows[3] * arrows[2] + arrows[4] * arrows[5],
            arrows[5] * arrows[4],
        ]
    )
    return qpa.QuiverAlgebra.from_quotient_algebra(quotient), quotient


def nonprojective_indecomposables(
    algebra: qpa.QuiverAlgebra,
    projectives: list[qpa.MatrixModule],
) -> list[qpa.MatrixModule]:
    """Return QPA's bounded indecomposable list with projectives removed."""

    modules = algebra.all_indec_modules_of_length_at_most(MODULE_LENGTH_BOUND)
    answer = [
        module
        for module in modules
        if not any(
            module.dimension_vector == projective.dimension_vector
            and module.isomorphic_to(projective)
            for projective in projectives
        )
    ]
    if len(answer) != BOUNDED_NONPROJECTIVE_COUNT:
        raise RuntimeError(
            "expected "
            f"{BOUNDED_NONPROJECTIVE_COUNT} nonprojective indecomposables, "
            f"found {len(answer)}"
        )
    return answer


def module_class_index(
    representatives: list[qpa.MatrixModule], candidate: qpa.MatrixModule
) -> int | None:
    """Return the isomorphism-class index of ``candidate``, if already known."""

    for index, representative in enumerate(representatives):
        if (
            representative.dimension_vector == candidate.dimension_vector
            and representative.isomorphic_to(candidate)
        ):
            return index
    return None


def ar_neighbor_closure(
    seeds: list[qpa.MatrixModule], max_classes: int
) -> tuple[list[qpa.MatrixModule], bool]:
    """Close seeds under QPA-computed irreducible predecessors and successors."""

    representatives: list[qpa.MatrixModule] = []
    for seed in seeds:
        if module_class_index(representatives, seed) is None:
            representatives.append(seed)

    cursor = 0
    while cursor < len(representatives):
        module = representatives[cursor]
        neighbors = [
            morphism.source
            for morphism in module.irreducible_morphisms_ending_in()
        ]
        neighbors.extend(
            morphism.range
            for morphism in module.irreducible_morphisms_starting_in()
        )
        for neighbor in neighbors:
            if module_class_index(representatives, neighbor) is not None:
                continue
            if len(representatives) >= max_classes:
                return representatives, False
            representatives.append(neighbor)
        cursor += 1
    return representatives, True


def ar_closure_summary(
    projectives: list[qpa.MatrixModule],
    nonprojectives: list[qpa.MatrixModule],
    max_classes: int,
) -> dict[str, object]:
    """Summarize the AR-neighbor closure of the bounded seed list."""

    seeds = projectives + nonprojectives
    representatives, closed = ar_neighbor_closure(seeds, max_classes)
    seed_count = len(seeds)
    return {
        "seed_class_count": seed_count,
        "closure_class_count": len(representatives),
        "new_class_count": len(representatives) - seed_count,
        "class_bound": max_classes,
        "closed_under_qpa_irreducible_neighbors": closed,
        "class_counts_by_total_dimension": dict(
            sorted(Counter(module.dimension for module in representatives).items())
        ),
        "new_classes": [
            {
                "closure_index": index + 1,
                "dimension": module.dimension,
                "dimension_vector": module.dimension_vector,
                "is_projective": module.is_projective,
                "is_injective": module.is_injective,
            }
            for index, module in enumerate(
                representatives[seed_count:], start=seed_count
            )
        ],
    }


def candidate_selections(
    count: int, subset_size: int | None
) -> list[tuple[int, ...]]:
    """Use the same lexicographic zero-based subset order as the Rust driver."""

    if subset_size is not None:
        return list(itertools.combinations(range(count), subset_size))
    return [
        selection
        for first in range(count)
        for selection in (
            [(first,)]
            + [(first, second) for second in range(first + 1, count)]
        )
    ]


def rigid_compatibility(
    modules: list[qpa.MatrixModule],
) -> list[list[bool]]:
    """Compute the directed Ext^1-vanishing matrix through QPA."""

    return [
        [source.ext1(target).dimension == 0 for target in modules]
        for source in modules
    ]


def is_rigid_selection(
    selection: tuple[int, ...], compatibility: list[list[bool]]
) -> bool:
    return all(compatibility[source][target] for source in selection for target in selection)


def maximal_rigid_selections(
    compatibility: list[list[bool]],
) -> list[tuple[int, ...]]:
    """Enumerate inclusion-maximal rigid subsets by Bron--Kerbosch."""

    eligible = {
        vertex
        for vertex in range(len(compatibility))
        if compatibility[vertex][vertex]
    }
    neighbors = {
        vertex: {
            other
            for other in eligible
            if other != vertex
            and compatibility[vertex][other]
            and compatibility[other][vertex]
        }
        for vertex in eligible
    }
    answer: list[tuple[int, ...]] = []

    def visit(
        current: set[int], candidates: set[int], excluded: set[int]
    ) -> None:
        if not candidates and not excluded:
            answer.append(tuple(sorted(current)))
            return
        pivot_pool = candidates | excluded
        pivot = max(
            pivot_pool,
            key=lambda vertex: (len(candidates & neighbors[vertex]), -vertex),
        )
        for vertex in sorted(candidates - neighbors[pivot]):
            visit(
                current | {vertex},
                candidates & neighbors[vertex],
                excluded & neighbors[vertex],
            )
            candidates.remove(vertex)
            excluded.add(vertex)

    visit(set(), set(eligible), set())
    return sorted(answer, key=lambda selection: (len(selection), selection))


def maximal_rigid_summary(
    compatibility: list[list[bool]],
    maximal: list[tuple[int, ...]],
) -> dict[str, object]:
    """Cross-check maximal cliques by exhaustive subsets through their maximum."""

    if not maximal:
        raise RuntimeError("no nonempty maximal rigid selection found")
    maximum_size = max(len(selection) for selection in maximal)
    rigid_counts: Counter[int] = Counter()
    exhaustive_maximal: set[tuple[int, ...]] = set()
    for subset_size in range(1, maximum_size + 1):
        for selection in itertools.combinations(
            range(len(compatibility)), subset_size
        ):
            if not is_rigid_selection(selection, compatibility):
                continue
            rigid_counts[subset_size] += 1
            if all(
                not is_rigid_selection(
                    tuple(sorted((*selection, candidate))), compatibility
                )
                for candidate in range(len(compatibility))
                if candidate not in selection
            ):
                exhaustive_maximal.add(selection)

    maximal_set = set(maximal)
    if maximal_set != exhaustive_maximal:
        missing = sorted(exhaustive_maximal - maximal_set)
        extra = sorted(maximal_set - exhaustive_maximal)
        raise RuntimeError(
            "maximal-rigid cross-check failed: "
            f"missing={missing[:5]} extra={extra[:5]}"
        )

    maximal_counts = Counter(len(selection) for selection in maximal)
    return {
        "module_count": len(compatibility),
        "self_rigid_module_count": sum(
            compatibility[index][index] for index in range(len(compatibility))
        ),
        "maximum_rigid_size": maximum_size,
        "rigid_selection_counts_by_size": dict(sorted(rigid_counts.items())),
        "maximal_rigid_selection_count": len(maximal),
        "maximal_rigid_selection_counts_by_size": dict(
            sorted(maximal_counts.items())
        ),
        "bron_kerbosch_matches_exhaustive_subsets": True,
    }


def dimension_certificate(
    selection: tuple[int, ...], modules: list[qpa.MatrixModule]
) -> str:
    return ";".join(
        ",".join(str(entry) for entry in modules[index].dimension_vector)
        for index in selection
    )


def certificate_statuses(path: Path) -> dict[tuple[int, ...], str]:
    """Read selection-to-status data from a completed campaign TSV."""

    lines = [
        line
        for line in path.read_text(encoding="utf-8").splitlines()
        if not line.startswith("#")
    ]
    rows = csv.DictReader(lines, delimiter="\t")
    answer: dict[tuple[int, ...], str] = {}
    for row in rows:
        selection = tuple(
            int(module_index) - 1
            for module_index in row["selected_modules"].split(",")
        )
        if selection in answer:
            raise RuntimeError(f"duplicate selection {selection} in {path}")
        answer[selection] = row["status"]
    return answer


def incompatible_pair_count(
    selection: tuple[int, ...], compatibility: list[list[bool]]
) -> int:
    """Count unordered pairs that fail directed Ext^1 vanishing."""

    return sum(
        not (
            compatibility[source][target]
            and compatibility[target][source]
        )
        for source, target in itertools.combinations(selection, 2)
    )


def face_status_profile(
    selection: tuple[int, ...], statuses: dict[tuple[int, ...], str]
) -> Counter[str]:
    """Return the status multiset of the codimension-one faces."""

    profile: Counter[str] = Counter()
    for face in itertools.combinations(selection, len(selection) - 1):
        if face not in statuses:
            raise RuntimeError(f"face {face} is absent from the certificate")
        profile[statuses[face]] += 1
    return profile


def filtered_selection_summary(
    selections: list[tuple[int, ...]],
    compatibility: list[list[bool]] | None,
    face_status_map: dict[tuple[int, ...], str] | None,
) -> dict[str, object]:
    """Summarize a deterministic filtered candidate list."""

    result: dict[str, object] = {
        "selection_count": len(selections),
        "selection_counts_by_size": dict(
            sorted(Counter(len(selection) for selection in selections).items())
        ),
    }
    if compatibility is not None:
        result["selection_counts_by_incompatible_pair_count"] = dict(
            sorted(
                Counter(
                    incompatible_pair_count(selection, compatibility)
                    for selection in selections
                ).items()
            )
        )
    if face_status_map is not None:
        profiles: Counter[str] = Counter()
        for selection in selections:
            profile = face_status_profile(selection, face_status_map)
            key = ",".join(
                f"{status}:{count}" for status, count in sorted(profile.items())
            )
            profiles[key] += 1
        result["selection_counts_by_face_status_profile"] = dict(
            sorted(profiles.items())
        )
    encoded = [
        [module_index + 1 for module_index in selection]
        for selection in selections
    ]
    if len(encoded) <= 200:
        result["selected_modules"] = encoded
    else:
        result["selected_modules_preview"] = encoded[:20]
    return result


def default_output(
    subset_size: int | None,
    maximal_rigid_only: bool,
    ar_closure_pool: bool,
    require_new_module: bool,
) -> Path:
    if ar_closure_pool:
        size = "single-pairs" if subset_size is None else f"size-{subset_size}"
        qualifier = "-new" if require_new_module else ""
        return Path(
            "data/ar-map-counterexample/"
            f"gendo-preprojective-a4-ar-closure-{size}{qualifier}-gf2.tsv"
        )
    if maximal_rigid_only:
        size = "all" if subset_size is None else str(subset_size)
        return Path(
            "data/ar-map-counterexample/"
            f"gendo-preprojective-a4-maximal-rigid-size-{size}-gf2.tsv"
        )
    if subset_size == 3:
        return Path("data/ar-map-counterexample/gendo-preprojective-a4-triples-gf2.tsv")
    if subset_size is not None:
        return Path(
            f"data/ar-map-counterexample/gendo-preprojective-a4-size-{subset_size}-gf2.tsv"
        )
    return DEFAULT_OUTPUT


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start-index", type=int, default=0)
    parser.add_argument("--end-index", type=int)
    parser.add_argument("--subset-size", type=int)
    parser.add_argument(
        "--sample-count",
        type=int,
        help="use this many evenly spaced candidates from the filtered order",
    )
    parser.add_argument(
        "--ar-closure-summary",
        action="store_true",
        help=(
            "close the bounded seed list under QPA irreducible neighbors "
            "and report the resulting module classes"
        ),
    )
    parser.add_argument(
        "--ar-class-bound",
        type=int,
        default=128,
        help="maximum number of module classes in --ar-closure-summary mode",
    )
    parser.add_argument(
        "--ar-closure-pool",
        action="store_true",
        help="use the full QPA AR-neighbor closure as the nonprojective pool",
    )
    parser.add_argument(
        "--require-new-module",
        action="store_true",
        help="retain only selections meeting the AR closure beyond the bounded pool",
    )
    selection_group = parser.add_mutually_exclusive_group()
    selection_group.add_argument("--rigid-only", action="store_true")
    selection_group.add_argument("--maximal-rigid-only", action="store_true")
    parser.add_argument(
        "--selection-summary",
        action="store_true",
        help="report the selected stratum instead of classifying it",
    )
    parser.add_argument(
        "--with-compatibility-summary",
        action="store_true",
        help="compute Ext1 compatibility for summaries without filtering",
    )
    parser.add_argument(
        "--selection-summary-output",
        type=Path,
        help="also write the selected-stratum summary as JSON",
    )
    parser.add_argument(
        "--incompatible-pair-count",
        type=int,
        help="retain subsets with exactly this many non-rigid unordered pairs",
    )
    parser.add_argument(
        "--face-certificate",
        type=Path,
        help="completed TSV classifying every codimension-one face",
    )
    parser.add_argument(
        "--require-all-face-status",
        help="retain subsets whose codimension-one faces all have this status",
    )
    parser.add_argument(
        "--require-face-status-count",
        action="append",
        default=[],
        metavar="STATUS=COUNT",
        help="retain subsets having exactly COUNT faces with STATUS",
    )
    parser.add_argument(
        "--require-nonrigid-face-status",
        help="retain subsets containing a nonrigid face with this status",
    )
    parser.add_argument("--conversion-bound", type=int, default=8)
    parser.add_argument("--resolution-bound", type=int, default=2)
    parser.add_argument("--periodicity-bound", type=int, default=2)
    parser.add_argument("--summand-class-bound", type=int, default=64)
    parser.add_argument("--output", type=Path)
    parser.add_argument(
        "--audit-certificate",
        type=Path,
        help="audit a completed TSV against the QPA-generated candidate order",
    )
    args = parser.parse_args()
    maximum_subset_size = 36 if args.ar_closure_pool else 30
    if (
        args.subset_size is not None
        and not 1 <= args.subset_size <= maximum_subset_size
    ):
        parser.error(
            "--subset-size must satisfy "
            f"1 <= size <= {maximum_subset_size}"
        )
    for name in (
        "start_index",
        "conversion_bound",
        "resolution_bound",
        "periodicity_bound",
        "summand_class_bound",
        "ar_class_bound",
    ):
        if getattr(args, name) < 0:
            parser.error(f"--{name.replace('_', '-')} must be nonnegative")
    if args.conversion_bound == 0:
        parser.error("--conversion-bound must be positive")
    if args.ar_class_bound == 0:
        parser.error("--ar-class-bound must be positive")
    if args.require_new_module and not args.ar_closure_pool:
        parser.error("--require-new-module requires --ar-closure-pool")
    if args.sample_count is not None and args.sample_count <= 0:
        parser.error("--sample-count must be positive")
    if args.sample_count is not None and (
        args.start_index != 0 or args.end_index is not None
    ):
        parser.error("--sample-count cannot be combined with an index interval")
    if args.selection_summary_output is not None and not args.selection_summary:
        parser.error("--selection-summary-output requires --selection-summary")
    if args.incompatible_pair_count is not None:
        if args.incompatible_pair_count < 0:
            parser.error("--incompatible-pair-count must be nonnegative")
        if args.subset_size is None:
            parser.error("--incompatible-pair-count requires --subset-size")
        if args.rigid_only or args.maximal_rigid_only:
            parser.error(
                "--incompatible-pair-count cannot be combined with a rigid selector"
            )
    if args.face_certificate is not None and (
        args.subset_size is None or args.subset_size < 2
    ):
        parser.error("--face-certificate requires --subset-size of at least two")
    if args.require_all_face_status is not None and args.face_certificate is None:
        parser.error("--require-all-face-status requires --face-certificate")
    required_face_status_counts: Counter[str] = Counter()
    for requirement in args.require_face_status_count:
        status, separator, encoded_count = requirement.rpartition("=")
        if not separator or not status:
            parser.error(
                "--require-face-status-count must have the form STATUS=COUNT"
            )
        try:
            count = int(encoded_count)
        except ValueError:
            parser.error(
                "--require-face-status-count must have an integer COUNT"
            )
        if count < 0:
            parser.error("face-status counts must be nonnegative")
        if status in required_face_status_counts:
            parser.error(f"duplicate face-status requirement for {status}")
        required_face_status_counts[status] = count
    if required_face_status_counts and args.face_certificate is None:
        parser.error("--require-face-status-count requires --face-certificate")
    if (
        args.require_nonrigid_face_status is not None
        and args.face_certificate is None
    ):
        parser.error(
            "--require-nonrigid-face-status requires --face-certificate"
        )
    args.required_face_status_counts = required_face_status_counts
    if args.output is None:
        args.output = default_output(
            args.subset_size,
            args.maximal_rigid_only,
            args.ar_closure_pool,
            args.require_new_module,
        )
    return args


def audit_certificate(
    path: Path,
    selections: list[tuple[int, ...]],
    start_index: int,
    modules: list[qpa.MatrixModule],
    conversion_bound: int,
    compatibility: list[list[bool]] | None,
    face_status_map: dict[tuple[int, ...], str] | None,
    check_rigid_extensions: bool,
) -> dict[str, object]:
    """Audit exact coverage and row encodings without repeating classifications."""

    lines = [
        line
        for line in path.read_text(encoding="utf-8").splitlines()
        if not line.startswith("#")
    ]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    errors: list[str] = []
    if len(rows) != len(selections):
        errors.append(f"expected {len(selections)} rows, found {len(rows)}")
    indices = [int(row["index"]) for row in rows]
    expected_indices = list(range(start_index, start_index + len(selections)))
    if indices != expected_indices:
        errors.append("row indices are not the exact contiguous candidate interval")

    counts: Counter[str] = Counter()
    face_profile_classifications: dict[str, Counter[str]] = {}
    incompatibility_classifications: dict[int, Counter[str]] = {}
    for expected_index, (row, selection) in enumerate(
        zip(rows, selections), start=start_index
    ):
        expected_modules = ",".join(str(index + 1) for index in selection)
        expected_dimensions = dimension_certificate(selection, modules)
        if row["selected_modules"] != expected_modules:
            errors.append(f"index {expected_index}: selected-module encoding differs")
        if row["selected_dimension_vectors"] != expected_dimensions:
            errors.append(f"index {expected_index}: dimension certificate differs")
        if int(row["end_vertices"]) != 4 + len(selection):
            errors.append(f"index {expected_index}: unexpected end-algebra vertex count")
        if int(row["relation_search_bound"]) != conversion_bound:
            errors.append(f"index {expected_index}: conversion bound differs")
        if int(row["relation_final_length"]) > conversion_bound:
            errors.append(f"index {expected_index}: relation search exceeded its bound")
        counts[row["status"]] += 1
        if compatibility is not None:
            incompatibility = incompatible_pair_count(selection, compatibility)
            incompatibility_classifications.setdefault(
                incompatibility, Counter()
            )[row["status"]] += 1
        if face_status_map is not None:
            profile = face_status_profile(selection, face_status_map)
            profile_key = ",".join(
                f"{status}:{count}" for status, count in sorted(profile.items())
            )
            face_profile_classifications.setdefault(
                profile_key, Counter()
            )[row["status"]] += 1

    if errors:
        preview = "; ".join(errors[:10])
        remainder = "" if len(errors) <= 10 else f"; and {len(errors) - 10} more"
        raise RuntimeError(f"certificate audit failed: {preview}{remainder}")

    extensions: set[tuple[int, ...]] | None = None
    if check_rigid_extensions and compatibility is not None and selections:
        extensions = {
            tuple(sorted((*selection, candidate)))
            for selection in selections
            for candidate in range(len(modules))
            if candidate not in selection
            and is_rigid_selection(
                tuple(sorted((*selection, candidate))), compatibility
            )
        }

    result: dict[str, object] = {
        "certificate": str(path),
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "selection_count": len(selections),
        "row_count": len(rows),
        "index_interval": [start_index, start_index + len(rows)],
        "counts": dict(sorted(counts.items())),
        "unresolved": counts["RESOLUTION_BOUND"],
        "counterexamples": counts["COUNTEREXAMPLE"],
        "coverage_and_encodings_verified": True,
    }
    if extensions is not None:
        result["rigid_extensions_to_next_size"] = len(extensions)
    if face_profile_classifications:
        result["classification_counts_by_face_status_profile"] = {
            profile: dict(sorted(classifications.items()))
            for profile, classifications in sorted(
                face_profile_classifications.items()
            )
        }
    if incompatibility_classifications:
        result["classification_counts_by_incompatible_pair_count"] = {
            count: dict(sorted(classifications.items()))
            for count, classifications in sorted(
                incompatibility_classifications.items()
            )
        }
    return result


def main() -> int:
    args = parse_args()
    algebra, quotient = build_preprojective_a4()
    projectives = quotient.indecomposable_projectives()
    bounded_nonprojectives = nonprojective_indecomposables(algebra, projectives)
    if args.ar_closure_summary:
        summary = ar_closure_summary(
            projectives, bounded_nonprojectives, args.ar_class_bound
        )
        summary.update(
            {
                "engine": f"qpa-rust Python binding {version('qpa-rust')}",
                "field": FIELD_DESCRIPTION,
                "module_length_seed_bound": MODULE_LENGTH_BOUND,
                "module_side": "right",
            }
        )
        print(json.dumps(summary, indent=2, sort_keys=True))
        return 0
    if args.ar_closure_pool:
        closure, closed = ar_neighbor_closure(
            projectives + bounded_nonprojectives, args.ar_class_bound
        )
        if not closed:
            raise RuntimeError(
                "the AR-neighbor closure reached the class bound "
                f"{args.ar_class_bound}"
            )
        nonprojectives = [module for module in closure if not module.is_projective]
        if len(nonprojectives) != AR_CLOSURE_NONPROJECTIVE_COUNT:
            raise RuntimeError(
                "expected "
                f"{AR_CLOSURE_NONPROJECTIVE_COUNT} nonprojective classes in "
                f"the AR-neighbor closure, found {len(nonprojectives)}"
            )
    else:
        nonprojectives = bounded_nonprojectives
    compatibility = None
    if (
        args.rigid_only
        or args.maximal_rigid_only
        or args.with_compatibility_summary
        or args.incompatible_pair_count is not None
        or args.require_nonrigid_face_status is not None
    ):
        compatibility = rigid_compatibility(nonprojectives)
    if args.maximal_rigid_only:
        assert compatibility is not None
        all_maximal = maximal_rigid_selections(compatibility)
        if args.selection_summary:
            summary = maximal_rigid_summary(compatibility, all_maximal)
            summary.update(
                {
                    "engine": f"qpa-rust Python binding {version('qpa-rust')}",
                    "field": FIELD_DESCRIPTION,
                    "module_length_bound": MODULE_LENGTH_BOUND,
                    "module_pool": (
                        "ar-neighbor-closure"
                        if args.ar_closure_pool
                        else "bounded"
                    ),
                    "module_count": len(nonprojectives),
                    "module_side": "right",
                }
            )
            encoded = json.dumps(summary, indent=2, sort_keys=True) + "\n"
            if args.selection_summary_output is not None:
                args.selection_summary_output.parent.mkdir(
                    parents=True, exist_ok=True
                )
                args.selection_summary_output.write_text(encoded, encoding="utf-8")
            print(encoded, end="")
            return 0
        selections = [
            selection
            for selection in all_maximal
            if args.subset_size is None or len(selection) == args.subset_size
        ]
    else:
        selections = candidate_selections(len(nonprojectives), args.subset_size)
    if args.require_new_module:
        selections = [
            selection
            for selection in selections
            if any(
                index >= BOUNDED_NONPROJECTIVE_COUNT for index in selection
            )
        ]
    if args.rigid_only:
        assert compatibility is not None
        selections = [
            selection
            for selection in selections
            if is_rigid_selection(selection, compatibility)
        ]

    if args.incompatible_pair_count is not None:
        assert compatibility is not None
        selections = [
            selection
            for selection in selections
            if incompatible_pair_count(selection, compatibility)
            == args.incompatible_pair_count
        ]

    face_status_map = None
    if args.face_certificate is not None:
        face_status_map = certificate_statuses(args.face_certificate)
    if args.require_all_face_status is not None:
        assert face_status_map is not None
        selections = [
            selection
            for selection in selections
            if face_status_profile(selection, face_status_map)
            == Counter({args.require_all_face_status: len(selection)})
        ]
    if args.required_face_status_counts:
        assert face_status_map is not None
        selections = [
            selection
            for selection in selections
            if all(
                face_status_profile(selection, face_status_map)[status] == count
                for status, count in args.required_face_status_counts.items()
            )
        ]

    qualifying_nonrigid_faces: set[tuple[int, ...]] = set()
    if args.require_nonrigid_face_status is not None:
        assert compatibility is not None
        assert face_status_map is not None
        qualifying_nonrigid_faces = {
            face
            for face, status in face_status_map.items()
            if len(face) == args.subset_size - 1
            and status == args.require_nonrigid_face_status
            and not is_rigid_selection(face, compatibility)
        }
        selections = [
            selection
            for selection in selections
            if any(
                face in qualifying_nonrigid_faces
                for face in itertools.combinations(
                    selection, len(selection) - 1
                )
            )
        ]

    pre_sampling_selection_count = len(selections)
    sampling_source_indices: list[int] | None = None
    if args.sample_count is not None:
        if args.sample_count > len(selections):
            raise ValueError(
                f"sample count {args.sample_count} exceeds "
                f"the {len(selections)} filtered candidates"
            )
        if args.sample_count == 1:
            sampling_source_indices = [0]
        else:
            sampling_source_indices = [
                sample_index * (len(selections) - 1) // (args.sample_count - 1)
                for sample_index in range(args.sample_count)
            ]
        selections = [selections[index] for index in sampling_source_indices]

    if args.selection_summary:
        summary = filtered_selection_summary(
            selections, compatibility, face_status_map
        )
        summary.update(
            {
                "engine": f"qpa-rust Python binding {version('qpa-rust')}",
                "field": FIELD_DESCRIPTION,
                "module_length_bound": MODULE_LENGTH_BOUND,
                "module_pool": (
                    "ar-neighbor-closure"
                    if args.ar_closure_pool
                    else "bounded"
                ),
                "module_count": len(nonprojectives),
                "module_side": "right",
            }
        )
        if args.require_nonrigid_face_status is not None:
            summary["qualifying_nonrigid_face_count"] = len(
                qualifying_nonrigid_faces
            )
        if sampling_source_indices is not None:
            summary["pre_sampling_selection_count"] = pre_sampling_selection_count
            summary["sampling_source_indices"] = sampling_source_indices
        encoded = json.dumps(summary, indent=2, sort_keys=True) + "\n"
        if args.selection_summary_output is not None:
            args.selection_summary_output.parent.mkdir(parents=True, exist_ok=True)
            args.selection_summary_output.write_text(encoded, encoding="utf-8")
        print(encoded, end="")
        return 0

    if args.audit_certificate is not None:
        audit_end_index = (
            len(selections) if args.end_index is None else args.end_index
        )
        if not 0 <= args.start_index < audit_end_index <= len(selections):
            raise ValueError(
                "audit interval must satisfy "
                f"0 <= start < end <= {len(selections)}, got "
                f"[{args.start_index},{audit_end_index})"
            )
        print(
            json.dumps(
                audit_certificate(
                    args.audit_certificate,
                    selections[args.start_index:audit_end_index],
                    args.start_index,
                    nonprojectives,
                    args.conversion_bound,
                    compatibility,
                    face_status_map,
                    args.rigid_only or args.maximal_rigid_only,
                ),
                indent=2,
                sort_keys=True,
            )
        )
        return 0

    end_index = len(selections) if args.end_index is None else args.end_index
    if not 0 <= args.start_index < end_index <= len(selections):
        raise ValueError(
            "index interval must satisfy "
            f"0 <= start < end <= {len(selections)}, got "
            f"[{args.start_index},{end_index})"
        )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    counts: Counter[str] = Counter()
    with args.output.open("w", newline="", encoding="utf-8") as stream:
        stream.write(f"# field={FIELD_DESCRIPTION}\n")
        stream.write(
            f"# engine=qpa-rust Python binding {version('qpa-rust')}\n"
        )
        stream.write("# module_side=right\n")
        subset_sizes = "1,2" if args.subset_size is None else str(args.subset_size)
        stream.write(
            "# base=preprojective-A4 "
            f"module_length_bound={MODULE_LENGTH_BOUND} "
            "module_pool="
            f"{'ar-neighbor-closure' if args.ar_closure_pool else 'bounded'} "
            f"module_count={len(nonprojectives)} "
            f"require_new_module={str(args.require_new_module).lower()} "
            f"subset_sizes={subset_sizes} rigid_only={str(args.rigid_only).lower()} "
            f"maximal_rigid_only={str(args.maximal_rigid_only).lower()} "
            f"incompatible_pair_count={args.incompatible_pair_count} "
            f"face_certificate={args.face_certificate} "
            f"require_all_face_status={args.require_all_face_status} "
            "require_face_status_counts="
            f"{dict(sorted(args.required_face_status_counts.items()))} "
            "require_nonrigid_face_status="
            f"{args.require_nonrigid_face_status} "
            f"pre_sampling_selection_count={pre_sampling_selection_count} "
            f"sample_count={args.sample_count} "
            f"sampling_source_indices={sampling_source_indices} "
            f"selection_count={len(selections)} "
            f"interval=[{args.start_index},{end_index}) "
            f"conversion_bound={args.conversion_bound} "
            f"resolution_bound={args.resolution_bound} "
            f"periodicity_bound={args.periodicity_bound} "
            f"summand_class_bound={args.summand_class_bound}\n"
        )
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(
            [
                "index",
                "selected_modules",
                "selected_dimension_vectors",
                "end_vertices",
                "relation_search_bound",
                "relation_final_length",
                "status",
                "detail",
                "elapsed_ms",
            ]
        )

        total = end_index - args.start_index
        for offset, selection_index in enumerate(
            range(args.start_index, end_index), start=1
        ):
            started = time.perf_counter()
            selection = selections[selection_index]
            summands = projectives + [nonprojectives[index] for index in selection]
            converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
                summands, args.conversion_bound
            )
            if converted.relations_may_be_incomplete:
                raise RuntimeError(
                    f"index {selection_index}: relation search may be incomplete "
                    f"at bound {args.conversion_bound}"
                )
            classification = classify_with_summand_cycles(
                converted.algebra,
                args.resolution_bound,
                args.periodicity_bound,
                args.summand_class_bound,
            )
            counts[classification.name] += 1
            writer.writerow(
                [
                    selection_index,
                    ",".join(str(index + 1) for index in selection),
                    dimension_certificate(selection, nonprojectives),
                    converted.quiver.number_of_vertices,
                    converted.search_bound,
                    converted.final_search_length,
                    classification.name,
                    classification.detail,
                    int((time.perf_counter() - started) * 1000),
                ]
            )
            stream.flush()
            if offset % 25 == 0 or offset == total:
                print(
                    f"checked={offset}/{total} index={selection_index} "
                    f"counts={dict(sorted(counts.items()))}",
                    file=sys.stderr,
                )
        stream.write(f"# counts={dict(sorted(counts.items()))}\n")

    print(f"output={args.output} counts={dict(sorted(counts.items()))}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
