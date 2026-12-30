"""Exact controls for the representation-directed n=13 boundary theorem.

The proof is in the accompanying thread note.  This script independently
checks the two exceptional five-simple bound quivers over GF(2) and GF(3):
module counts and dimension-vector injectivity, acyclicity of the nonzero-Hom
graph, direct-sum-safe quotient/submodule Horn profiles, and Tits 1-roots.

Run from the repository root with

    uv run python experiments/op-invariance/representation_directed_n13_boundary.py
"""
from __future__ import annotations

from datetime import datetime
import hashlib
import itertools
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.qpa_closure import gap_program_cfg, horn_profiles, parse_gap  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


OUT_JSON = ROOT / "data/op-invariance/representation_directed_n13_boundary.json"
OUT_MD = ROOT / "results/op-invariance/representation_directed_n13_boundary.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/representation_directed_n13_boundary.py"
)
CONVENTIONS = (
    "right modules; bound-quiver paths are written left-to-right; quotient "
    "closure uses traces from arbitrary direct sums; submodule closure uses "
    "joint kernels; QPA module indices are zero-based in the certificate"
)

ARROWS = [
    ("e", "4", "0"),
    ("a", "0", "1"),
    ("b", "0", "3"),
    ("c", "1", "2"),
    ("d", "3", "2"),
]

CASES = {
    "diamond_extra": {
        "description": (
            "commutative diamond, pendant source 4->0, and both pendant "
            "length-two composites zero"
        ),
        "vertices": ["4", "0", "1", "3", "2"],
        "arrows": ARROWS,
        "mono": [["e", "a"], ["e", "b"]],
        "bi": [(["a", "c"], ["b", "d"])],
        "expected_profile": [1, 5, 15, 32, 53, 72, 82, 80, 67, 48, 29, 14, 5, 1],
    },
    "leaf_path_extra": {
        "description": (
            "the sole nonzero length-two composite is 4->0->1; the other "
            "pendant composite and both diamond-arm composites are zero"
        ),
        "vertices": ["4", "0", "1", "3", "2"],
        "arrows": ARROWS,
        "mono": [["e", "b"], ["a", "c"], ["b", "d"]],
        "bi": [],
        "expected_profile": [1, 5, 15, 33, 57, 81, 96, 96, 81, 57, 33, 15, 5, 1],
    },
    "asymmetric_star_one_composite": {
        "description": (
            "one-in/three-out four-arm star with exactly one surviving "
            "composite; Tits screen eliminating the proposed n=13 star"
        ),
        "vertices": ["4", "0", "1", "2", "3"],
        "arrows": [
            ("e", "4", "0"),
            ("a", "0", "1"),
            ("b", "0", "2"),
            ("c", "0", "3"),
        ],
        "mono": [["e", "b"], ["e", "c"]],
        "bi": [],
        "expected_profile": None,
    },
}


def relation_endpoints(cfg: dict) -> list[tuple[int, int]]:
    vertices = cfg["vertices"]
    pos = {vertex: index for index, vertex in enumerate(vertices)}
    arrow = {name: (src, tgt) for name, src, tgt in cfg["arrows"]}
    endpoints = []
    for word in cfg.get("mono", []):
        endpoints.append((pos[arrow[word[0]][0]], pos[arrow[word[-1]][1]]))
    for left, _right in cfg.get("bi", []):
        endpoints.append((pos[arrow[left[0]][0]], pos[arrow[left[-1]][1]]))
    return endpoints


def tits_roots(cfg: dict, coordinate_cap: int = 4) -> list[tuple[int, ...]]:
    vertices = cfg["vertices"]
    pos = {vertex: index for index, vertex in enumerate(vertices)}
    edges = [(pos[src], pos[tgt]) for _name, src, tgt in cfg["arrows"]]
    relations = relation_endpoints(cfg)
    roots = []
    for vector in itertools.product(range(coordinate_cap + 1), repeat=len(vertices)):
        value = sum(entry * entry for entry in vector)
        value -= sum(vector[src] * vector[tgt] for src, tgt in edges)
        value += sum(vector[src] * vector[tgt] for src, tgt in relations)
        if value == 1:
            roots.append(vector)
    return roots


def nonzero_hom_graph_is_acyclic(n: int, img: dict) -> bool:
    graph = {index: set() for index in range(n)}
    for (source, target), rows in img.items():
        if source != target and any(any(entry for entry in row) for row in rows):
            graph[source].add(target)
    color = {index: 0 for index in graph}

    def visit(vertex: int) -> bool:
        color[vertex] = 1
        for target in graph[vertex]:
            if color[target] == 1:
                return False
            if color[target] == 0 and not visit(target):
                return False
        color[vertex] = 2
        return True

    return all(color[index] != 0 or visit(index) for index in graph)


def horn_hash(img: dict) -> str:
    rows = []
    for key in sorted(img):
        rows.append(f"{key}:{img[key]}")
    return hashlib.sha256("\n".join(rows).encode()).hexdigest()


def qpa_record(cfg: dict, field: int) -> dict:
    status, output = run_gap_program(
        gap_program_cfg(cfg, want_ar=True, p=field, cap=40), 120
    )
    if status != "ok":
        raise RuntimeError((status, output[-2000:]))
    dvs, isproj, _tau, _mid, _radp, img = parse_gap(output)
    n = len(dvs)
    dimensions = [sum(dvs[index]) for index in range(n)]
    profile_q, profile_s = horn_profiles(field, img, dimensions)
    return {
        "field": field,
        "n": n,
        "dimension_vectors": [list(dvs[index]) for index in range(n)],
        "dimension_vectors_distinct": len(set(dvs.values())) == n,
        "projectives": sorted(isproj),
        "nonzero_hom_graph_acyclic": nonzero_hom_graph_is_acyclic(n, img),
        "profile_Q": profile_q,
        "profile_S": profile_s,
        "op_match": profile_q == profile_s,
        "hom_image_hash": horn_hash(img),
    }


def main() -> None:
    records = {}
    for name, cfg in CASES.items():
        roots = tits_roots(cfg)
        record = {
            "description": cfg["description"],
            "presentation": {
                "vertices": cfg["vertices"],
                "arrows": cfg["arrows"],
                "mono": cfg.get("mono", []),
                "bi": cfg.get("bi", []),
            },
            "tits_coordinate_cap": 4,
            "tits_roots_in_box": [list(root) for root in roots],
            "tits_root_count_in_box": len(roots),
            "fields": {},
        }
        for field in (2, 3):
            field_record = qpa_record(cfg, field)
            record["fields"][str(field)] = field_record
        expected = cfg["expected_profile"]
        if name == "asymmetric_star_one_composite":
            assert len(roots) == 15
            assert all(field_record["n"] == 15 for field_record in record["fields"].values())
        else:
            assert len(roots) == 13
            for field_record in record["fields"].values():
                assert field_record["n"] == 13
                assert field_record["dimension_vectors_distinct"]
                assert field_record["nonzero_hom_graph_acyclic"]
                assert field_record["profile_Q"] == expected
                assert field_record["profile_S"] == expected
        records[name] = record

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "the two exceptional five-simple n=13 presentations and the "
            "eliminated one-in/three-out star, over GF(2) and GF(3); Tits "
            "1-roots are scanned integrally in the box 0<=x_i<=4"
        ),
        "records": records,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Representation-directed n=13 boundary controls",
        "",
        f"Date: {now}",
        "",
        f"Command: `{COMMAND}`",
        "",
        f"Conventions: {CONVENTIONS}.",
        "",
        "| case | Tits 1-roots in `[0,4]^5` | indecomposables GF(2)/GF(3) | Hom graph | Q/S profile |",
        "|---|---:|---:|---|---|",
    ]
    for name, record in records.items():
        f2 = record["fields"]["2"]
        f3 = record["fields"]["3"]
        profile = (
            str(f2["profile_Q"])
            if f2["profile_Q"] == f2["profile_S"]
            else f"Q={f2['profile_Q']}; S={f2['profile_S']}"
        )
        lines.append(
            f"| `{name}` | {record['tits_root_count_in_box']} | {f2['n']}/{f3['n']} | "
            f"{'acyclic' if f2['nonzero_hom_graph_acyclic'] and f3['nonzero_hom_graph_acyclic'] else 'fails'} | {profile} |"
        )
    lines += [
        "",
        "The two thirteen-object cases have distinct dimension vectors and acyclic nonzero-Hom graphs in both fields, and their direct-sum-safe quotient/submodule profiles agree exactly. The star proposed as a possible thirteen-object case has fifteen roots already in the displayed box and fifteen indecomposables in both fields; the proof note gives a field-independent construction of fifteen actual modules.",
        "",
        "This certificate is a finite-field and integral-Tits verification. The accompanying proof note supplies the algebraically closed, field-independent classification and Horn arguments.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
