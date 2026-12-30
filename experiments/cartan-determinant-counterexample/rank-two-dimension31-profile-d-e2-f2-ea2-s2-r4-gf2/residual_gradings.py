#!/usr/bin/env python3
"""Exact positive-weight screen on the direct-validity residual classes."""

from __future__ import annotations

import argparse
import collections
import json
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    bipartite_words,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_filtered_tail_targets,
    gf2_minimal_bipartite_relation_layers,
    gf2_span,
    gf2_standard_basis,
    gf2_tensor_subspace,
    positive_integral_weight,
)


HERE = Path(__file__).resolve().parent
DATA = ROOT / "data/cartan-determinant-counterexample"
CONTEXT = GF2BipartiteCubicLineContext((2, 4))
ARROWS = (2, 4)
ARROW_COUNT = sum(ARROWS)
X = gf2_standard_basis(2)
A = (1,)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--flags",
        type=Path,
        default=(
            DATA
            / "rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2-"
            "homogeneous.json"
        ),
    )
    parser.add_argument(
        "--validity",
        type=Path,
        default=(
            DATA
            / "rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2-"
            "qpa-filter.json"
        ),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=(
            DATA
            / "rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2-"
            "residual-gradings.json"
        ),
    )
    return parser.parse_args()


def signature(q: int, row: dict[str, object]):
    e_space = tuple(int(value) for value in row["e_space"])
    f_space = tuple(int(value) for value in row["f_space"])
    p_space = tuple(int(value) for value in row["p_space"])
    w0 = gf2_tensor_subspace(A, (q,), 32)
    return (
        CONTEXT.h1,
        (e_space, f_space),
        (p_space, (q,)),
        (w0, gf2_tensor_subspace((q,), X, 2)),
        (gf2_tensor_subspace(w0, X, 2), ()),
    )


def arrow_count_vector(start: int, word: tuple[int, ...]):
    counts = [0] * ARROW_COUNT
    vertex = start
    for arrow in word:
        coordinate = arrow if vertex == 0 else ARROWS[0] + arrow
        counts[coordinate] += 1
        vertex = 1 - vertex
    return tuple(counts)


def path_weight_vectors(start: int, degree: int, bits: int):
    return tuple(
        arrow_count_vector(start, word)
        for index, word in enumerate(bipartite_words(ARROWS, start, degree))
        if bits >> index & 1
    )


def weight_equations(minimal, slots, tail_bits: int):
    targets = gf2_filtered_tail_targets(slots, tail_bits)
    equations = []
    for degree in range(2, len(minimal) + 1):
        for start in (0, 1):
            for relation_index, leading in enumerate(
                minimal[degree - 1][start]
            ):
                vectors = list(path_weight_vectors(start, degree, leading))
                tail = targets.get((degree, start, relation_index), 0)
                if tail:
                    vectors.extend(
                        path_weight_vectors(start, degree + 2, tail)
                    )
                if not vectors:
                    raise RuntimeError("minimal relation has empty support")
                base = vectors[0]
                equations.extend(
                    tuple(
                        vector[index] - base[index]
                        for index in range(ARROW_COUNT)
                    )
                    for vector in vectors[1:]
                )
    return tuple(equations)


def exact_positive_weight(minimal, slots, tail_bits: int):
    equations = weight_equations(minimal, slots, tail_bits)
    weight = positive_integral_weight(equations, ARROW_COUNT)
    if weight is not None:
        if any(value <= 0 for value in weight):
            raise RuntimeError("weight witness is not strictly positive")
        if any(
            sum(left * right for left, right in zip(row, weight, strict=True))
            for row in equations
        ):
            raise RuntimeError("weight witness fails an equality")
    return weight


def main() -> None:
    args = parse_args()
    started = time.perf_counter()
    flags = json.loads(args.flags.read_text())
    validity = json.loads(args.validity.read_text())
    flag_rows = {}
    flag_index = 0
    for cubic_row in flags["rows"]:
        q = int(cubic_row["q"])
        for flag_row in cubic_row["representatives"]:
            flag_index += 1
            flag_rows[flag_index] = (q, flag_row)

    counts: collections.Counter[str] = collections.Counter()
    witnesses = []
    ungraded = []
    for validity_row in validity["rows"]:
        residual = [
            int(value)
            for value in validity_row[
                "valid_residual_class_representatives"
            ]
        ]
        if not residual:
            continue
        current_index = int(validity_row["flag_index"])
        q, flag_row = flag_rows[current_index]
        sig = signature(q, flag_row)
        minimal = gf2_minimal_bipartite_relation_layers(sig[:3], ARROWS)
        slots = gf2_bipartite_tail_slots(sig, minimal, ARROWS)
        gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
            sig,
            ARROWS,
            slots,
        )
        gauge = tuple(sorted(gf2_span(gauge_basis)))
        for representative in residual:
            counts["valid_top_socle_residual_classes"] += 1
            witness = None
            for arrow_lift in gauge:
                tail = representative ^ arrow_lift
                weight = exact_positive_weight(minimal, slots, tail)
                counts["raw_arrow_lifts_checked"] += 1
                if weight is not None:
                    witness = {
                        "tail_bits": tail,
                        "positive_integral_weight": list(weight),
                    }
                    break
            if witness is None:
                counts["ungraded_classes"] += 1
                ungraded.append(
                    {
                        "flag_index": current_index,
                        "q": q,
                        "canonical_tail_bits": representative,
                        "arrow_gauge_class_size": len(gauge),
                    }
                )
            else:
                counts["positive_weight_classes"] += 1
                counts["path_length_classes"] += witness["tail_bits"] == 0
                witnesses.append(
                    {
                        "flag_index": current_index,
                        "q": q,
                        "canonical_tail_bits": representative,
                        "arrow_gauge_class_size": len(gauge),
                        "positive_weight_witness": witness,
                    }
                )

    expected_residual = validity["counts"]["valid_residual_classes"]
    if counts["valid_top_socle_residual_classes"] != expected_residual:
        raise RuntimeError("valid residual count changed")
    flags_schema = str(flags["schema"])
    if not flags_schema.endswith("-homogeneous-v1"):
        raise RuntimeError("homogeneous input has an incompatible schema")
    result = {
        "schema": (
            flags_schema.removesuffix("-homogeneous-v1") + "-gradings-v1"
        ),
        "status": "verified-computationally",
        "invariant_stratum": flags["invariant_stratum"],
        "inputs": [args.flags.name, args.validity.name],
        "criterion": (
            "strictly positive integral weights on the six arrows make every "
            "chosen minimal filtered relation homogeneous"
        ),
        "counts": dict(counts),
        "witnesses": witnesses,
        "ungraded": ungraded,
        "runtime_seconds": time.perf_counter() - started,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["counts"], indent=2))
    print(json.dumps({"runtime_seconds": result["runtime_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
