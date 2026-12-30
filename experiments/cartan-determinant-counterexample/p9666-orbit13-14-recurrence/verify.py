#!/usr/bin/env python3
"""Reproduce or audit the exact P9666 orbit-13/14 recurrence certificate."""

from __future__ import annotations

import argparse
from importlib import metadata
import json
from pathlib import Path
import platform
import sys
import time
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.gf2 import gf2_canonical_basis  # noqa: E402
from lib.cartan_rank_two.qpa import (  # noqa: E402
    gf2_multi_filtered_bipartite_qpa_quotient,
)

import fixture  # noqa: E402
import symbolic_rank  # noqa: E402


def _bit(value: Any) -> int:
    representative = value.representative
    if representative not in (0, 1):
        raise RuntimeError(f"unexpected GF(2) scalar {value!r}")
    return int(representative)


def _matrices(value: Any) -> list[list[list[int]]]:
    return [
        [[_bit(entry) for entry in row] for row in matrix]
        for matrix in value
    ]


def _composition_pairing_rank(module: Any, target: Any) -> tuple[int, int, int]:
    forward = module.hom_basis_to(target)
    backward = target.hom_basis_to(module)
    if forward is None or backward is None:
        raise RuntimeError("QPA rejected a Hom calculation")
    identity = _matrices(module.identity().vertex_matrices)
    zero = _matrices(module.identity().zero().vertex_matrices)
    rows = []
    for embedding in forward:
        encoded = 0
        for index, retraction in enumerate(backward):
            composition = _matrices(
                embedding.compose(retraction).vertex_matrices
            )
            if composition == zero:
                value = 0
            elif composition == identity:
                value = 1
            else:
                raise RuntimeError(
                    "a composition left End(M_x1)=GF(2)"
                )
            encoded |= value << index
        rows.append(encoded)
    return len(forward), len(backward), len(gf2_canonical_basis(rows))


def _qpa_oracle(orbit: int) -> dict[str, object]:
    quotient = gf2_multi_filtered_bipartite_qpa_quotient(
        fixture.MINIMAL_RELATION_LAYERS[orbit],
        (),
        0,
        fixture.ARROWS,
    )
    module = quotient.module_from_integer_matrices(
        [1, 1],
        [
            ("x0", [[0]]),
            ("x1", [[1]]),
            ("y0", [[0]]),
            ("y1", [[0]]),
            ("y2", [[0]]),
            ("y3", [[0]]),
        ],
    )
    endomorphisms = module.hom_basis_to(module)
    if endomorphisms is None:
        raise RuntimeError("QPA rejected End(M_x1)")
    cover0 = module.projective_cover()
    omega1 = cover0.kernel()
    cover1 = omega1.projective_cover()
    omega2 = cover1.kernel()
    hom_forward, hom_backward, pairing_rank = _composition_pairing_rank(
        module,
        omega2,
    )
    expected_hom = {
        13: (4, 4),
        14: (3, 4),
    }[orbit]
    if (
        int(quotient.dimension()) != 36
        or [int(value) for value in module.dimension_vector] != [1, 1]
        or len(endomorphisms) != 1
        or [int(value) for value in cover0.source.dimension_vector]
        != [8, 9]
        or [int(value) for value in omega1.dimension_vector] != [7, 8]
        or [int(value) for value in cover1.source.dimension_vector]
        != [17, 19]
        or [int(value) for value in omega2.dimension_vector] != [10, 11]
        or (hom_forward, hom_backward) != expected_hom
        or pairing_rank != 3
    ):
        raise RuntimeError(f"the orbit-{orbit} homogeneous QPA oracle changed")
    return {
        "orbit_index": orbit,
        "quotient_dimension": 36,
        "module_dimension_vector": [1, 1],
        "endomorphism_dimension": 1,
        "P0_dimension_vector": [8, 9],
        "omega1_dimension_vector": [7, 8],
        "P1_dimension_vector": [17, 19],
        "omega2_dimension_vector": [10, 11],
        "hom_dimensions": [hom_forward, hom_backward],
        "composition_pairing_rank": pairing_rank,
    }


def _audit_symbolic(path: Path) -> dict[str, object]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if (
        data.get("schema")
        != "p9666-orbit13-14-symbolic-recurrence-v1"
        or data.get("status") != "verified-computationally"
        or data.get("conclusion")
        != {
            "orbits": [13, 14],
            "all_flat_tails_have_positive_coordinate_pairing": True,
            "all_algebras_in_both_families_have_infinite_global_dimension": (
                True
            ),
        }
        or len(data.get("records", ())) != 2
    ):
        raise RuntimeError("the symbolic recurrence artifact changed")
    by_orbit = {
        int(record["source"]["homogeneous_orbit_index"]): record
        for record in data["records"]
    }
    if set(by_orbit) != {13, 14}:
        raise RuntimeError("the symbolic artifact has the wrong orbit scope")
    for orbit in (13, 14):
        symbolic_rank._assert_exact_record(by_orbit[orbit])
    return data


def _software() -> dict[str, str]:
    try:
        qpa_version = metadata.version("qpa-rust")
    except metadata.PackageNotFoundError:
        qpa_version = "importable-unversioned"
    return {
        "python": platform.python_version(),
        "qpa_engine": "qpa Python binding; source-faithful Rust port",
        "qpa_package": qpa_version,
    }


def verify(output_dir: Path, *, reuse: bool) -> Path:
    started = time.perf_counter()
    symbolic_path = output_dir / "symbolic_rank.json"
    if not reuse:
        symbolic_path = symbolic_rank.write_output(output_dir)
    elif not symbolic_path.is_file():
        raise FileNotFoundError(
            f"--reuse requires the existing artifact {symbolic_path}"
        )
    symbolic = _audit_symbolic(symbolic_path)
    qpa_records = [_qpa_oracle(orbit) for orbit in (13, 14)]
    certificate = {
        "schema": "p9666-orbit13-14-recurrence-certificate-v1",
        "status": "verified-computationally",
        "field": "GF(2)",
        "module": "M_x1",
        "module_side": "right",
        "path_multiplication": "left-to-right",
        "symbolic_artifact": str(symbolic_path.resolve()),
        "symbolic_schema": symbolic["schema"],
        "reuse": reuse,
        "symbolic_generation_seconds": sum(
            float(record["seconds"]) for record in symbolic["records"]
        ),
        "qpa_homogeneous_oracles": qpa_records,
        "software": _software(),
        "verification_program": str(Path(__file__).resolve()),
        "exact_command": (
            "uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-orbit13-14-recurrence/verify.py"
        ),
        "conclusion": {
            "orbit_13_flat_tail_count": 1 << 21,
            "orbit_13_pairing_rank_lower_bound": 2,
            "orbit_13_pairing_rank_distribution": {
                "2": 1 << 20,
                "3": 1 << 20,
            },
            "orbit_14_flat_tail_count": 1 << 24,
            "orbit_14_pairing_rank_lower_bound": 1,
            "orbit_14_pairing_rank_distribution": {
                "1": 7 << 20,
                "2": 1 << 23,
                "3": 1 << 20,
            },
            "all_algebras_in_both_families_have_infinite_global_dimension": (
                True
            ),
        },
        "verification_seconds": time.perf_counter() - started,
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "certificate.json"
    path.write_text(
        json.dumps(certificate, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=symbolic_rank.DEFAULT_OUTPUT_DIR,
    )
    parser.add_argument(
        "--reuse",
        action="store_true",
        help="audit an existing symbolic artifact instead of recomputing it",
    )
    args = parser.parse_args()
    path = verify(args.output_dir, reuse=args.reuse)
    print(path)


if __name__ == "__main__":
    main()
