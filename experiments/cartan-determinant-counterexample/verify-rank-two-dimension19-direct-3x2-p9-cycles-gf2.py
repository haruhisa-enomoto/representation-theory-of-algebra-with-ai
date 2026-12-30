#!/usr/bin/env python3
"""Replay only the recorded module-cycle witnesses in the compact P9 certificate."""

from __future__ import annotations

import argparse
import json
import multiprocessing
import platform
import sys
import time
from collections import Counter
from datetime import datetime
from importlib.metadata import version
from pathlib import Path
from typing import Any

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_qpa_quotient,
)


CERTIFICATE = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-direct-3x2-p9-cycle-certificate-gf2.json"
)
ARROWS = (3, 2)
NAMES_BY_START = (("a", "b", "c"), ("x", "y"))
EXPECTED_CLASSES = 2_183
EXPECTED_WEIGHT = 3_729_474
EXPECTED_QPA_CARTAN = [[4, 7], [3, 5]]
EXPECTED_REPOSITORY_CARTAN = [[4, 3], [7, 5]]
EXPECTED_LOEWY_LENGTH = 5
_CLASSES: list[dict[str, Any]] = []
_PRESENTATIONS: list[dict[str, Any]] = []
_TEMPLATES: dict[str, dict[str, Any]] = {}


def build_quotient(presentation: dict[str, Any]) -> Any:
    relations = tuple(
        tuple(
            (int(start), int(degree), int(bits))
            for start, degree, bits in components
        )
        for components in presentation["relations"]
    )
    quotient = gf2_bipartite_qpa_quotient(
        relations,
        ARROWS,
        names_by_start=NAMES_BY_START,
    )
    if int(quotient.dimension()) != 19:
        raise RuntimeError("certificate presentation is not dimension 19")
    if not bool(quotient.is_admissible):
        raise RuntimeError("certificate presentation is not admissible")
    quiver_algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    cartan = quiver_algebra.cartan_matrix()
    if cartan != EXPECTED_QPA_CARTAN:
        raise RuntimeError("certificate presentation has the wrong Cartan matrix")
    repository_cartan = [
        list(row) for row in zip(*cartan, strict=True)
    ]
    if repository_cartan != EXPECTED_REPOSITORY_CARTAN:
        raise RuntimeError("Cartan transpose convention check failed")
    if int(quotient.loewy_length) != EXPECTED_LOEWY_LENGTH:
        raise RuntimeError("certificate presentation has the wrong Loewy length")
    return quotient


def arrow_names(algebra: Any) -> list[str]:
    return [str(name) for _source, _target, name in algebra.quiver.arrows]


def module_from_descriptor(
    algebra: Any,
    descriptor: dict[str, Any],
) -> Any:
    kind = descriptor["kind"]
    if kind == "simple":
        vertex_index = int(descriptor["vertex_index"])
        simples = algebra.simple_modules()
        if vertex_index < 0 or vertex_index >= len(simples):
            raise ValueError("simple descriptor has an invalid vertex index")
        return simples[vertex_index]
    if kind == "scalar_line":
        names = arrow_names(algebra)
        bits = int(descriptor["arrow_values_bits"])
        if bits < 0 or bits >= 1 << len(names):
            raise ValueError("scalar module bits are out of range")
        return algebra.module_from_integer_matrices(
            [1, 1],
            [
                (name, [[bits >> index & 1]])
                for index, name in enumerate(names)
            ],
        )
    if kind == "named_template":
        template_id = descriptor["template_id"]
        template = _TEMPLATES.get(template_id)
        if template is None:
            raise ValueError("certificate references an unknown module template")
        names = arrow_names(algebra)
        if template["arrow_names"] != names:
            raise ValueError("named template has the wrong arrow order")
        return algebra.module_from_integer_matrices(
            template["dimension_vector"],
            list(
                zip(
                    names,
                    template["arrow_matrices"],
                    strict=True,
                )
            ),
        )
    raise ValueError(f"unsupported certificate module kind: {kind}")


def descriptor_key(descriptor: dict[str, Any]) -> str:
    return json.dumps(descriptor, separators=(",", ":"), sort_keys=True)


def verify_record(record_index: int) -> dict[str, Any]:
    started = time.monotonic()
    row = _CLASSES[record_index]
    presentation = _PRESENTATIONS[int(row["presentation_index"])]
    quotient = build_quotient(presentation)
    witness = row["witness"]
    side = witness["side"]
    if side == "direct":
        algebra = quotient
    elif side == "opposite":
        algebra = quotient.opposite()
    else:
        raise ValueError("witness has an invalid side")

    edges = witness["cycle_edges"]
    if not edges:
        raise ValueError("witness has no cycle edges")
    for left, right in zip(edges, edges[1:], strict=False):
        if left["target"] != right["source"]:
            raise ValueError("recorded witness is not a directed walk")
    if edges[-1]["target"] != edges[0]["source"]:
        raise ValueError("recorded witness does not close")

    modules: dict[str, Any] = {}
    nonprojective_checks = 0
    indecomposable_checks = 0

    def get_module(descriptor: dict[str, Any]) -> Any:
        nonlocal nonprojective_checks, indecomposable_checks
        key = descriptor_key(descriptor)
        module = modules.get(key)
        if module is None:
            module = module_from_descriptor(algebra, descriptor)
            if module.is_indecomposable is not True:
                raise RuntimeError("witness module is not indecomposable")
            indecomposable_checks += 1
            if module.is_projective:
                raise RuntimeError("witness module is projective")
            nonprojective_checks += 1
            modules[key] = module
        return module

    direct_summand_checks = 0
    for edge in edges:
        source = get_module(edge["source"])
        target = get_module(edge["target"])
        omega_depth = int(edge["omega_depth"])
        if omega_depth <= 0:
            raise ValueError("syzygy depth must be positive")
        syzygy = source
        for _step in range(omega_depth):
            syzygy = syzygy.first_syzygy()
        if not target.is_direct_summand_of(syzygy):
            raise RuntimeError("recorded syzygy-summand edge failed")
        direct_summand_checks += 1

    return {
        "residual_index": int(row["residual_index"]),
        "expanded_labeled_flag_tail_count": int(
            row["expanded_labeled_flag_tail_count"]
        ),
        "witness_layer": witness["layer"],
        "witness_side": side,
        "cycle_length": len(edges),
        "nonprojective_checks": nonprojective_checks,
        "indecomposable_checks": indecomposable_checks,
        "direct_summand_checks": direct_summand_checks,
        "structural_presentation_checks": 1,
        "status": "verified",
        "elapsed_seconds": time.monotonic() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--certificate", type=Path, default=CERTIFICATE)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--max-records", type=int)
    parser.add_argument("--indices")
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
    )
    args = parser.parse_args()
    if args.workers <= 0:
        parser.error("--workers must be positive")
    if args.max_records is not None and args.max_records <= 0:
        parser.error("--max-records must be positive")

    started = time.monotonic()
    certificate = json.loads(args.certificate.read_text(encoding="utf-8"))
    if certificate["format_version"] != 1:
        raise ValueError("unsupported certificate format")
    scope = certificate["scope"]
    if (
        int(scope["class_count"]) != EXPECTED_CLASSES
        or int(scope["expanded_labeled_flag_tail_count"]) != EXPECTED_WEIGHT
    ):
        raise ValueError("certificate scope totals are incorrect")
    expected_quiver = [
        ["v0", "v1", "a"],
        ["v0", "v1", "b"],
        ["v0", "v1", "c"],
        ["v1", "v0", "x"],
        ["v1", "v0", "y"],
    ]
    if scope["quiver_arrows"] != expected_quiver:
        raise ValueError("certificate uses an unexpected quiver")
    expected_structural_scope = {
        "expected_dimension": 19,
        "expected_admissible": True,
        "expected_qpa_row_projective_cartan": EXPECTED_QPA_CARTAN,
        "expected_repository_cartan": EXPECTED_REPOSITORY_CARTAN,
        "expected_loewy_length": EXPECTED_LOEWY_LENGTH,
    }
    if any(
        scope.get(key) != value
        for key, value in expected_structural_scope.items()
    ):
        raise ValueError("certificate structural scope is incorrect")

    global _CLASSES
    global _PRESENTATIONS
    global _TEMPLATES
    _CLASSES = certificate["classes"]
    _PRESENTATIONS = certificate["presentations"]
    _TEMPLATES = certificate["module_templates"]
    if len(_CLASSES) != EXPECTED_CLASSES:
        raise ValueError("certificate class list is incomplete")
    if any(
        int(row["residual_index"]) != index
        for index, row in enumerate(_CLASSES, start=1)
    ):
        raise ValueError("certificate classes are not in canonical order")
    if args.indices:
        selected = [int(value) for value in args.indices.split(",")]
        if any(index < 1 or index > len(_CLASSES) for index in selected):
            parser.error("--indices contains an out-of-range class")
        record_indices = [index - 1 for index in selected]
    else:
        record_indices = list(range(len(_CLASSES)))
    if args.max_records is not None:
        record_indices = record_indices[: args.max_records]

    batch_started = time.monotonic()
    if args.workers == 1:
        records = [verify_record(index) for index in record_indices]
    else:
        context = multiprocessing.get_context("fork")
        with context.Pool(processes=args.workers) as pool:
            records = list(
                pool.imap(verify_record, record_indices, chunksize=4)
            )
    batch_seconds = time.monotonic() - batch_started
    records.sort(key=lambda row: int(row["residual_index"]))

    verified_weight = sum(
        int(row["expanded_labeled_flag_tail_count"]) for row in records
    )
    layer_distribution = Counter(
        row["witness_layer"] for row in records
    )
    side_distribution = Counter(row["witness_side"] for row in records)
    cycle_lengths = Counter(int(row["cycle_length"]) for row in records)
    result = {
        "run": {
            "date": datetime.now().astimezone().isoformat(),
            "python": platform.python_version(),
            "qpa_package": f"qpa-rust {version('qpa-rust')}",
            "engine": "qpa Python binding to the source-faithful Rust port",
        },
        "scope": {
            "field": "GF(2)",
            "module_side": "right",
            "path_multiplication": "left-to-right",
            "certificate_class_count": len(_CLASSES),
            "selected_class_count": len(records),
            "worker_processes": args.workers,
            "verification_method": (
                "rebuild each recorded presentation; check admissibility, "
                "dimension, Cartan matrix, and Loewy length; reconstruct only "
                "the labeled witness modules; check indecomposability, "
                "nonprojectivity, and every stated QPA direct-summand edge"
            ),
            "broad_module_enumeration_or_cycle_search": False,
        },
        "verified_class_count": len(records),
        "verified_expanded_labeled_flag_tail_count": verified_weight,
        "witness_layer_distribution": dict(
            sorted(layer_distribution.items())
        ),
        "witness_side_distribution": dict(
            sorted(side_distribution.items())
        ),
        "cycle_length_distribution": {
            str(length): count
            for length, count in sorted(cycle_lengths.items())
        },
        "total_nonprojective_checks": sum(
            int(row["nonprojective_checks"]) for row in records
        ),
        "total_indecomposable_checks": sum(
            int(row["indecomposable_checks"]) for row in records
        ),
        "total_direct_summand_checks": sum(
            int(row["direct_summand_checks"]) for row in records
        ),
        "verified_structural_presentation_count": sum(
            int(row["structural_presentation_checks"]) for row in records
        ),
        "unverified_residual_indices": sorted(
            set(range(1, len(_CLASSES) + 1))
            - {int(row["residual_index"]) for row in records}
        ),
        "batch_seconds": batch_seconds,
        "elapsed_seconds": time.monotonic() - started,
        "records": records,
    }
    if len(records) == EXPECTED_CLASSES:
        if verified_weight != EXPECTED_WEIGHT:
            raise RuntimeError("full verification does not recover total weight")
        if result["unverified_residual_indices"]:
            raise RuntimeError("full verification left an uncovered class")
        result["status"] = "full_certificate_verified"
    else:
        result["status"] = "selected_certificate_records_verified"
    args.output.write_text(
        json.dumps(result, separators=(",", ":"), sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                key: result[key]
                for key in (
                    "run",
                    "scope",
                    "status",
                    "verified_class_count",
                    "verified_expanded_labeled_flag_tail_count",
                    "witness_layer_distribution",
                    "witness_side_distribution",
                    "cycle_length_distribution",
                    "total_nonprojective_checks",
                    "total_indecomposable_checks",
                    "total_direct_summand_checks",
                    "verified_structural_presentation_count",
                    "batch_seconds",
                    "elapsed_seconds",
                )
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
