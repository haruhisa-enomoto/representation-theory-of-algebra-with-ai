"""Targeted exact profile audit for two one-triangle cluster-tilted A5 algebras.

These are the two terminal-ear configurations used to disprove any recursion
depending only on the Dynkin rank and number of oriented 3-cycles.  The trusted
QPA Hom-image/joint-kernel backend computes Fac(add) and Sub(add), so generation
by direct sums is retained.
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path

import networkx as nx

from subcat.nonsb_op_test import profiles
from subcat.paths import REPO_ROOT
from subcat.qpa_pipeline_lib import monomial_string_certificate


CASES = {
    "two_separate_ears": {
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "2", "4"),
            ("b", "4", "3"),
            ("c", "3", "2"),
            ("d", "2", "1"),
            ("e", "3", "0"),
        ],
        "mono": [["a", "b"], ["b", "c"], ["c", "a"]],
        "bi": [],
    },
    "two_edge_arm_sink": {
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "2", "4"),
            ("b", "4", "3"),
            ("c", "3", "2"),
            ("d", "3", "1"),
            ("e", "0", "1"),
        ],
        "mono": [["a", "b"], ["b", "c"], ["c", "a"]],
        "bi": [],
    },
}


EXPECTED = {
    "two_separate_ears": [
        1, 5, 15, 34, 62, 95, 125, 143, 143, 125, 95, 62, 34, 15, 5, 1
    ],
    "two_edge_arm_sink": [
        1, 5, 15, 33, 59, 89, 116, 132, 132, 116, 89, 59, 33, 15, 5, 1
    ],
}

Q_INTEGER_FACTORS = {
    "two_separate_ears": [3, 4, 4, 4, 5],
    "two_edge_arm_sink": [3, 3, 4, 5, 5],
}


def multiply(left: list[int], right: list[int]) -> list[int]:
    answer = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            answer[i + j] += a * b
    return answer


def q_integer_product(factors: list[int]) -> list[int]:
    answer = [1]
    for factor in factors:
        answer = multiply(answer, [1] * factor)
    return answer


def certificate_config(config: dict) -> dict:
    return {
        "vertices": len(config["vertices"]),
        "arrows": [
            {"name": name, "source": int(source) + 1, "target": int(target) + 1}
            for name, source, target in config["arrows"]
        ],
        "relations": [{"path": path} for path in config["mono"]],
    }


def quiver_self_opposite(config: dict) -> bool:
    graph = nx.DiGraph()
    graph.add_nodes_from(config["vertices"])
    graph.add_edges_from((source, target) for _, source, target in config["arrows"])
    return nx.is_isomorphic(graph, graph.reverse(copy=True))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--out",
        type=Path,
        default=REPO_ROOT / "data/gentle-op/cluster_tilted_a_profile_probe.json",
    )
    parser.add_argument("--timeout", type=int, default=300)
    args = parser.parse_args()

    rows = []
    for name, config in CASES.items():
        profile_q, profile_s, error = profiles(config, want_sub=True, timeout=args.timeout)
        if error or profile_q is None or profile_s is None:
            raise RuntimeError(f"{name}: {error}")
        if profile_q != EXPECTED[name] or profile_s != EXPECTED[name]:
            raise AssertionError(f"{name}: profile regression")
        if profile_q != q_integer_product(Q_INTEGER_FACTORS[name]):
            raise AssertionError(f"{name}: q-integer factorization regression")
        string_certificate = monomial_string_certificate(certificate_config(config))
        if not string_certificate["representation_finite_by_string_no_band"]:
            raise AssertionError(f"{name}: representation-finiteness certificate failed")
        row = {
            "case": name,
            "config": config,
            "quiver_isomorphic_to_opposite": quiver_self_opposite(config),
            "string_certificate": string_certificate,
            "n_indec": len(profile_q) - 1,
            "profile_Q": profile_q,
            "profile_S": profile_s,
            "graded_op_match": profile_q == profile_s,
            "closed_count": sum(profile_q),
            "q_integer_factors": Q_INTEGER_FACTORS[name],
        }
        rows.append(row)
        print(
            name,
            f"n={row['n_indec']}",
            f"closed={row['closed_count']}",
            f"match={row['graded_op_match']}",
            f"self-op={row['quiver_isomorphic_to_opposite']}",
            flush=True,
        )

    if rows[0]["profile_Q"] == rows[1]["profile_Q"]:
        raise AssertionError("the two one-triangle A5 profiles should differ")
    payload = {
        "schema": "gentle_op_cluster_tilted_a_profile_probe_v1",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "module_convention": "right modules",
        "closure_convention": "Fac(add C) and Sub(add C), including direct sums",
        "backend": "QPA Hom images and joint kernels plus exact Horn closure enumeration",
        "command": "bash tools/uv-run python experiments/gentle-op/cluster_tilted_a_profile_probe.py",
        "conclusion": (
            "Rank and number of oriented 3-cycles do not determine the quotient profile "
            "inside cluster-tilted type A."
        ),
        "rows": rows,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("WROTE", args.out)


if __name__ == "__main__":
    main()
