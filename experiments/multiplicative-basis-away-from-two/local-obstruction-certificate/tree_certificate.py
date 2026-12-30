#!/usr/bin/env python3
"""Complete occurrence-aware partition of the Section 4 and 6 tree tests.

For each fixed tree, the program derives every maximal branch comparison.
Each comparison is then either a named conclusion forced by the affine
occurrence or an obligation discharged by a stated human semantic package.
The data are kept at occurrence-edge level; grouping by target labels is a
reported quotient, never the enumeration boundary.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[3]
AUDIT = Path(__file__).with_name("tree_cases.py")
spec = spec_from_file_location("tree_cases", AUDIT)
assert spec and spec.loader
audit = module_from_spec(spec)
sys.modules[spec.name] = audit
spec.loader.exec_module(audit)


Signature = tuple[str, tuple[str, ...], str]


def sig(side: str, word: str, through: str) -> Signature:
    return side, tuple(word.split()), through


# These are the conclusions which the corresponding affine occurrence is
# designed to force.  Every comparison outside this set must be discharged by
# the semantic facts proved before that occurrence is invoked.
FORCED: dict[str, set[Signature]] = {
    "square of the target parameter": {
        sig("right", "rho", "alpha"),
        sig("right", "rho", "beta"),
    },
    "four incoming terminal rays": {
        sig("right", "alpha_rho", "alpha"),
        sig("right", "alpha_rho", "beta"),
        sig("right", "beta_rho", "alpha"),
        sig("right", "beta_rho", "beta"),
    },
    "state I, arms (3,3,1)": {
        sig("right", "gamma tau", "gamma"),
    },
    "state I, arms (2,5,1)": {
        sig("left", "delta", "xi"),
        sig("left", "gamma", "xi"),
        sig("left", "xi delta", "delta"),
        sig("left", "xi delta", "gamma"),
    },
    "state I, terminal three-arm star": {
        sig("left", "tau", "eta"),
        sig("left", "eta", "tau"),
    },
    "state II, arms (3,3,1)": {
        sig("right", "gamma phi", "delta"),
        sig("right", "beta rho", "alpha"),
    },
    "state II, arms (2,5,1)": {
        sig("left", "delta", "xi"),
        sig("left", "gamma", "xi"),
        sig("left", "xi gamma", "delta"),
        sig("left", "xi gamma", "gamma"),
        sig("right", "beta rho", "alpha"),
    },
    "first bitransit tree": {
        sig("right", "b lambda", "a"),
        sig("right", "d lambda", "a"),
    },
}


SEMANTIC_PACKAGE = {
    "opposite controls, nonzero product": "S4-opposite-control-second-layer",
    "opposite controls, zero product": "S4-opposite-control-third-layer",
    "reverse seam": "S4-relative-reverse-seam",
    "final critical seam": "S4-critical-seam-endpoint-package",
    "two singular pairs with a common first arrow": "S4-common-arrow-cross-factor",
    "square of the target parameter": "S6-terminal-arrow-and-interlacing",
    "four incoming terminal rays": "S6-four-terminal-ray-filter",
    "state I, arms (3,3,1)": "S6-state-I-exclusions",
    "state I, arms (2,5,1)": "S6-state-I-exclusions",
    "state I, terminal three-arm star": "S6-state-I-terminal-filter",
    "state II, arms (3,3,1)": "S6-state-II-exclusions",
    "state II, arms (2,5,1)": "S6-state-II-exclusions",
    "fold of order one": "S6-fold-interlacing-filter",
    "bridge exponent": "S6-bridge-power-filter",
    "fold order": "S6-fold-power-filter",
    "mixed fold star": "S6-fold-mixed-star-filter",
    "bridge with an internal object": "S6-bridge-internal-object-filter",
    "fold parameter is a loop": "S6-fold-parameter-filter",
    "remaining contour, terminal star": "S6-full-contour-terminal-filter",
    "remaining contour, source-return tree": "S6-full-contour-return-filter",
    "two folds with one base": "S6-distinct-fold-filter",
    "bridge endpoint parameter": "S6-bridge-endpoint-filter",
    "two bridges with a common target": "S6-bridge-branch-filter",
    "first bitransit tree": "S6-bitransit-first-tree-filter",
    "terminal diagram with two copies": "S6-no-additional-arrow-filter",
    "target parameter through the source": "S6-relative-arrow-filter",
}


ATOMIC_SPLIT = "atomic-or-relative-arrow-splits"
FULL_LAYER = "full-ray-becomes-a-proper-layer"
INTERLACING = "contour-interlacing"
ENDPOINT_LAYER = "endpoint-control-or-layer-index"
FORBIDDEN_ENDPOINT = "endpoint-parameter-factors-through-a-forbidden-side"
ZERO_OR_NILPOTENCE = "protected-ray-zero-or-nilpotence"
MISSING_ARROW = "forbidden-reverse-Hom-or-additional-relative-arrow"
PRIOR_EXCLUSION = "previous-local-exclusion"
CROSS_FACTOR = "singular-or-contour-cross-factor"

TERMINAL_KINDS = {
    ATOMIC_SPLIT,
    FULL_LAYER,
    INTERLACING,
    ENDPOINT_LAYER,
    FORBIDDEN_ENDPOINT,
    ZERO_OR_NILPOTENCE,
    MISSING_ARROW,
    PRIOR_EXCLUSION,
    CROSS_FACTOR,
}


def semantic_atom(name: str, signature: Signature) -> str:
    """Identify the conceptual terminal fact used by one branch test.

    There is intentionally no catch-all return.  Adding an occurrence or
    changing a label leaves an unclassified test until its mathematical
    reason is entered here.
    """

    side, word, through = signature
    if name == "opposite controls, nonzero product":
        if word in {("mu",), ("nu",)}:
            return FULL_LAYER
        if word == ("t",):
            return ENDPOINT_LAYER

    elif name == "opposite controls, zero product":
        if word in {("mu",), ("nu",)}:
            return FULL_LAYER
        if set(word) <= {"t", "mu", "nu"}:
            return ENDPOINT_LAYER

    elif name == "reverse seam":
        if len(word) == 1 and word[0] in {"alpha", "beta"}:
            return ATOMIC_SPLIT
        if set(word) <= {"alpha", "beta", "delta", "h"}:
            return CROSS_FACTOR

    elif name == "final critical seam":
        if len(word) == 1 and word[0] in {"alpha", "beta"}:
            return ATOMIC_SPLIT
        if len(word) == 1 and word[0] in {"sigma", "rho"}:
            return ENDPOINT_LAYER
        if set(word) <= {"alpha", "beta", "delta", "sigma", "rho"}:
            return CROSS_FACTOR if through in {"sigma", "rho"} else ENDPOINT_LAYER

    elif name == "two singular pairs with a common first arrow":
        if len(word) == 1:
            return ATOMIC_SPLIT
        if through == word[-1]:
            return ENDPOINT_LAYER
        return CROSS_FACTOR

    elif name == "square of the target parameter":
        if len(word) == 1 and word[0] in {"alpha", "beta"}:
            return ATOMIC_SPLIT if through == "rho" else INTERLACING

    elif name == "four incoming terminal rays":
        if len(word) == 1 and word[0] in {"alpha", "beta"}:
            return ATOMIC_SPLIT
        if len(word) == 1 and word[0] in {"alpha_rho", "beta_rho"}:
            return INTERLACING

    elif name == "state I, arms (3,3,1)":
        if set((word[0], through)) == {"gamma", "delta"}:
            return INTERLACING
        if word == ("alpha",):
            return ATOMIC_SPLIT
        if word == ("tau",):
            return FORBIDDEN_ENDPOINT
        if word == ("gamma",) and through == "tau":
            return ZERO_OR_NILPOTENCE
        if word == ("beta", "rho"):
            return PRIOR_EXCLUSION
        if word == ("gamma", "alpha"):
            return ZERO_OR_NILPOTENCE

    elif name == "state I, arms (2,5,1)":
        if len(word) == 1 and set((word[0], through)) == {"gamma", "delta"}:
            return INTERLACING
        if word == ("alpha",):
            return ATOMIC_SPLIT
        if word == ("tau",):
            return FORBIDDEN_ENDPOINT
        if set((word[0], through)) == {"gamma", "tau"}:
            return ZERO_OR_NILPOTENCE
        if word == ("beta", "rho"):
            return PRIOR_EXCLUSION

    elif name == "state I, terminal three-arm star":
        if "alpha" in {word[0], through}:
            return ATOMIC_SPLIT if word == ("alpha",) else FORBIDDEN_ENDPOINT

    elif name == "state II, arms (3,3,1)":
        if set((word[0], through)) == {"gamma", "delta"}:
            return INTERLACING
        if word == ("alpha",):
            return ATOMIC_SPLIT
        if word == ("phi",):
            return FORBIDDEN_ENDPOINT if through == "alpha" else PRIOR_EXCLUSION
        if word == ("delta",) and through == "phi":
            return ZERO_OR_NILPOTENCE
        if word == ("gamma", "alpha"):
            return ZERO_OR_NILPOTENCE

    elif name == "state II, arms (2,5,1)":
        if len(word) == 1 and set((word[0], through)) == {"gamma", "delta"}:
            return INTERLACING
        if word == ("alpha",):
            return ATOMIC_SPLIT
        if word == ("phi",):
            return FORBIDDEN_ENDPOINT if through == "alpha" else PRIOR_EXCLUSION
        if word == ("delta",) and through == "phi":
            return ZERO_OR_NILPOTENCE

    elif name == "fold of order one":
        return INTERLACING

    elif name == "bridge exponent":
        if len(word) == 1 and word[0] == "beta":
            return ATOMIC_SPLIT
        return INTERLACING

    elif name == "fold order":
        if len(word) == 1 and word[0] in {"beta", "delta"}:
            return ATOMIC_SPLIT
        return INTERLACING

    elif name == "mixed fold star":
        if len(word) == 1 and word[0] in {"beta", "delta"}:
            return ATOMIC_SPLIT
        return INTERLACING

    elif name == "bridge with an internal object":
        if len(word) == 1 and word[0] in {"alpha", "beta", "g"}:
            return FULL_LAYER
        return FORBIDDEN_ENDPOINT

    elif name == "fold parameter is a loop":
        if len(word) == 1 and word[0] in {"a", "b"}:
            return ATOMIC_SPLIT
        return FULL_LAYER

    elif name == "remaining contour, terminal star":
        if word == ("beta",):
            return ATOMIC_SPLIT
        if word == ("G",):
            return FULL_LAYER
        return FORBIDDEN_ENDPOINT

    elif name == "remaining contour, source-return tree":
        if word == ("beta",):
            return ATOMIC_SPLIT
        if word == ("a",) or word == ("G", "c"):
            return INTERLACING
        return FORBIDDEN_ENDPOINT

    elif name == "two folds with one base":
        if "rho" in {word[0], through}:
            return ATOMIC_SPLIT if word == ("rho",) else FULL_LAYER
        return INTERLACING

    elif name == "bridge endpoint parameter":
        if word == ("g",):
            return FULL_LAYER
        if word == ("t2",):
            return MISSING_ARROW
        return ENDPOINT_LAYER if through == "t2" else MISSING_ARROW

    elif name == "two bridges with a common target":
        if word == ("t",):
            return MISSING_ARROW
        if len(word) == 1 and word[0] in {"g1", "g2"}:
            return FULL_LAYER if through == "t" else MISSING_ARROW

    elif name == "first bitransit tree":
        if word == ("a",):
            return ATOMIC_SPLIT
        if len(word) == 1 and word[0] in {"b", "d"}:
            return ATOMIC_SPLIT

    elif name == "terminal diagram with two copies":
        if len(word) == 1 and word[0] in {"b", "d"}:
            return ATOMIC_SPLIT if through in {"b", "d"} else FULL_LAYER
        return MISSING_ARROW

    elif name == "target parameter through the source":
        return ATOMIC_SPLIT

    raise AssertionError((name, signature))


@dataclass(frozen=True)
class Row:
    case: str
    occurrence: tuple[str, tuple[int, ...], int]
    signature: Signature
    outcome: str


def check_underlying_tree(edges: tuple[tuple[str, str, str], ...]) -> None:
    vertices = audit.vertices(edges)
    assert len(edges) == len(vertices) - 1
    adjacency: dict[str, set[str]] = {vertex: set() for vertex in vertices}
    for source, target, _ in edges:
        adjacency[source].add(target)
        adjacency[target].add(source)
    seen: set[str] = set()
    frontier = [next(iter(vertices))]
    while frontier:
        vertex = frontier.pop()
        if vertex in seen:
            continue
        seen.add(vertex)
        frontier.extend(adjacency[vertex] - seen)
    assert seen == vertices


def main() -> None:
    rows: list[Row] = []
    signature_counts: Counter[str] = Counter()
    forced_counts: Counter[str] = Counter()
    semantic_counts: Counter[str] = Counter()
    hereditary_sources = 0

    for item in audit.CASES:
        check_underlying_tree(item.edges)
        value = audit.tits_value(item)
        if value is not None:
            assert value == 0
            hereditary_sources += 1
        assert item.name in SEMANTIC_PACKAGE
        occurrence = audit.occurrence_conditions(
            item.edges, audit.zero_paths_for(item)
        )
        signatures = {audit.label_signature(row, item.edges) for row in occurrence}
        forced = FORCED.get(item.name, set())
        assert forced <= signatures, (item.name, forced - signatures)
        assert len(signatures) == item.label_signatures
        signature_counts[item.section] += len(signatures)
        forced_counts[item.section] += len(forced)

        for comparison in occurrence:
            signature = audit.label_signature(comparison, item.edges)
            # An identical target ray on the two sides would admit the
            # ambient identity as a forbidden factorization.  Such a row was
            # the flaw in the former Lemma 4.2 source; it is never safe to
            # discard it as mere occurrence functoriality.
            assert signature[1] != (signature[2],), (item.name, comparison)
            if signature in forced:
                outcome = "forced-conclusion"
            else:
                atom = semantic_atom(item.name, signature)
                outcome = f"{SEMANTIC_PACKAGE[item.name]}::{atom}"
                semantic_counts[outcome] += 1
            rows.append(Row(item.name, comparison, signature, outcome))

    assert len(rows) == 182
    assert len({(row.case, row.occurrence) for row in rows}) == 182
    assert sum(signature_counts.values()) == 175
    assert sum(forced_counts.values()) == 22
    assert sum(row.outcome == "forced-conclusion" for row in rows) == 22
    assert sum(row.outcome != "forced-conclusion" for row in rows) == 160
    assert hereditary_sources == 24
    assert {
        row.outcome.split("::", 1)[1]
        for row in rows
        if "::" in row.outcome
    } == TERMINAL_KINDS

    for dimensions in audit.BOUND_DIMENSION_CHECKS.values():
        assert (
            dimensions["arrow_dimension"] - dimensions["relation_bound"]
            >= dimensions["group_dimension"]
        )
    bound_sources = {source.case_name: audit.bound_source_check(source) for source in audit.BOUND_SOURCES}
    assert set(bound_sources) == {
        "opposite controls, zero product",
        "final critical seam",
    }

    grouped: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for row in rows:
        grouped[row.case][row.outcome] += 1

    print(
        {
            "fixed_trees": len(audit.CASES),
            "occurrence_directed_tests": len(rows),
            "target_label_signatures": sum(signature_counts.values()),
            "retained_conclusion_signatures": sum(forced_counts.values()),
            "retained_conclusion_occurrences": sum(
                row.outcome == "forced-conclusion" for row in rows
            ),
            "terminal_hypothesis_occurrences": sum(
                row.outcome != "forced-conclusion" for row in rows
            ),
            "semantic_packages": len(set(SEMANTIC_PACKAGE.values())),
            "semantic_terminal_kinds": len(
                {row.outcome.split("::", 1)[1] for row in rows if "::" in row.outcome}
            ),
            "hereditary_null_root_checks": hereditary_sources,
            "orbit_dimension_checks": len(audit.BOUND_DIMENSION_CHECKS),
        }
    )
    for case, counts in grouped.items():
        print(case, dict(sorted(counts.items())))
    print("semantic_package_occurrences", dict(sorted(semantic_counts.items())))


if __name__ == "__main__":
    main()
