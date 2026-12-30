#!/usr/bin/env python3
"""Replay only the recorded witnesses in the compact P3 certificate."""

from __future__ import annotations

import argparse
import json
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

from lib.cartan_rank_two import gf2_bipartite_qpa_quotient  # noqa: E402


DEFAULT_CERTIFICATE = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-direct-4x2-p3-cycle-certificate-gf2.json"
)
ARROWS = (4, 2)
NAMES_BY_START = (("a", "b", "c", "d"), ("x", "y"))
EXPECTED_WEIGHT = 63_866_880


def arrow_names(algebra: Any) -> list[str]:
    return [str(name) for _source, _target, name in algebra.quiver.arrows]


def build_quotient(presentation: dict[str, Any]):
    quotient = gf2_bipartite_qpa_quotient(
        presentation["relations"],
        ARROWS,
        names_by_start=NAMES_BY_START,
    )
    if int(quotient.dimension()) != 19:
        raise RuntimeError("presentation does not have dimension 19")
    if not bool(quotient.is_admissible):
        raise RuntimeError("presentation is not admissible")
    if int(quotient.loewy_length) != 5:
        raise RuntimeError("presentation has the wrong Loewy length")
    cartan = qpa.QuiverAlgebra.from_quotient_algebra(
        quotient
    ).cartan_matrix()
    if cartan != [[4, 7], [3, 5]]:
        raise RuntimeError("presentation has the wrong QPA Cartan matrix")
    if [list(row) for row in zip(*cartan, strict=True)] != [[4, 3], [7, 5]]:
        raise RuntimeError("repository Cartan transpose check failed")
    return quotient


def descriptor_key(descriptor: dict[str, Any]) -> str:
    return json.dumps(descriptor, separators=(",", ":"), sort_keys=True)


def module_from_descriptor(
    algebra,
    descriptor: dict[str, Any],
    templates: dict[str, dict[str, Any]],
):
    if descriptor["kind"] == "simple":
        return algebra.simple_modules()[int(descriptor["vertex_index"])]
    if descriptor["kind"] != "named_template":
        raise ValueError("unsupported module descriptor")
    template = templates[descriptor["template_id"]]
    names = arrow_names(algebra)
    if names != template["arrow_names"]:
        raise RuntimeError("template arrow order does not match the algebra")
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


def verify_edge(
    algebra,
    edge: dict[str, Any],
    templates: dict[str, dict[str, Any]],
    module_cache: dict[str, Any],
) -> None:
    def get(descriptor: dict[str, Any]):
        key = descriptor_key(descriptor)
        module = module_cache.get(key)
        if module is None:
            module = module_from_descriptor(algebra, descriptor, templates)
            if module.is_indecomposable is not True:
                raise RuntimeError("witness module is not indecomposable")
            if bool(module.is_projective):
                raise RuntimeError("witness module is projective")
            module_cache[key] = module
        return module

    source = get(edge["source"])
    target = get(edge["target"])
    omega_depth = int(edge["omega_depth"])
    if omega_depth <= 0:
        raise ValueError("witness syzygy depth must be positive")
    syzygy = source
    for _step in range(omega_depth):
        syzygy = syzygy.first_syzygy()
    if not bool(target.is_direct_summand_of(syzygy)):
        raise RuntimeError("recorded syzygy-summand edge failed")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--certificate",
        type=Path,
        default=DEFAULT_CERTIFICATE,
    )
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()

    certificate = json.loads(
        args.certificate.read_text(encoding="utf-8")
    )
    if certificate["format_version"] != 1:
        raise ValueError("unsupported certificate format")
    scope = certificate["scope"]
    expected_scope = {
        "field": "GF(2)",
        "module_side": "right",
        "path_multiplication": "left-to-right",
        "expected_dimension": 19,
        "expected_admissible": True,
        "expected_qpa_row_projective_cartan": [[4, 7], [3, 5]],
        "expected_repository_cartan": [[4, 3], [7, 5]],
        "expected_loewy_length": 5,
        "class_count": 22,
        "full_raw_flag_tail_weight": EXPECTED_WEIGHT,
    }
    if any(scope.get(key) != value for key, value in expected_scope.items()):
        raise ValueError("certificate scope metadata changed")
    classes = certificate["classes"]
    presentations = certificate["presentations"]
    templates = certificate["module_templates"]
    if (
        len(classes) != 22
        or [row["residual_index"] for row in classes] != list(range(1, 23))
    ):
        raise ValueError("certificate class list is incomplete")

    outcomes = Counter()
    simple_depths = Counter()
    verified_edges = 0
    total_weight = 0
    rows = []
    for row in classes:
        record_started = time.monotonic()
        quotient = build_quotient(
            presentations[int(row["presentation_index"])]
        )
        witness = row["witness"]
        if witness["side"] != "direct":
            raise ValueError("P3 certificate unexpectedly changed side")
        cycle_edges = witness["cycle_edges"]
        if not cycle_edges:
            raise ValueError("witness cycle is empty")
        for left, right in zip(cycle_edges, cycle_edges[1:]):
            if left["target"] != right["source"]:
                raise ValueError("witness edges are not a directed walk")
        if cycle_edges[-1]["target"] != cycle_edges[0]["source"]:
            raise ValueError("witness edges do not close")

        module_cache: dict[str, Any] = {}
        for edge_index, edge in enumerate(cycle_edges, start=1):
            try:
                verify_edge(quotient, edge, templates, module_cache)
            except Exception as error:
                raise RuntimeError(
                    f"residual {row['residual_index']} cycle edge "
                    f"{edge_index} failed: {edge}"
                ) from error
            verified_edges += 1
        outcomes[witness["layer"]] += 1
        if witness["layer"] == "simple_syzygy_cycle":
            simple_depths[int(cycle_edges[0]["omega_depth"])] += 1
        total_weight += int(row["full_raw_flag_tail_weight"])
        rows.append(
            {
                "residual_index": int(row["residual_index"]),
                "witness_layer": witness["layer"],
                "cycle_edge_count": len(cycle_edges),
                "distinct_witness_module_count": len(module_cache),
                "status": "verified",
                "elapsed_seconds": time.monotonic() - record_started,
            }
        )

    if outcomes != Counter(
        {
            "simple_syzygy_cycle": 12,
            "indecomposable_syzygy_summand_cycle": 10,
        }
    ):
        raise RuntimeError(f"witness distribution changed: {outcomes}")
    if total_weight != EXPECTED_WEIGHT:
        raise RuntimeError(f"certificate weight changed: {total_weight}")
    if simple_depths != Counter({2: 8, 3: 4}):
        raise RuntimeError(f"simple witness depths changed: {simple_depths}")
    result = {
        "artifact": "direct-(4,2) P3 compact cycle-certificate replay",
        "status": "verified-computationally",
        "run": {
            "date": datetime.now().astimezone().isoformat(),
            "python": platform.python_version(),
            "qpa_package": f"qpa-rust {version('qpa-rust')}",
            "engine": "qpa Python binding to the source-faithful Rust port",
            "program": str(Path(__file__).relative_to(ROOT)),
        },
        "scope": expected_scope,
        "verified_class_count": len(rows),
        "verified_edge_count": verified_edges,
        "witness_distribution": dict(sorted(outcomes.items())),
        "simple_cycle_omega_depth_distribution": {
            str(depth): count
            for depth, count in sorted(simple_depths.items())
        },
        "full_raw_flag_tail_weight": total_weight,
        "records": rows,
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        "verified compact P3 certificate: "
        f"{len(rows)} presentations, {verified_edges} witness edges, "
        f"residual weight {total_weight:,}"
    )


if __name__ == "__main__":
    main()
