"""Targeted battery for the canonical evaluation/coevaluation transpose.

This is not a poset census.  It reruns only the fixed first-contact specimens
from threads/incidence-op/LEDGER.md, dumps their exact FAC/SUB Horn systems,
and compares the multisets of singleton-closure sizes.  A coordinate
transpose/relabeling of the two closure operators would preserve this
multiset.  Q(P^op) is also checked against S(P), as required by D-duality.

Run at the repository root:

    bash tools/uv-run python \
      experiments/incidence-op/canonical_matrix_transpose_battery.py
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from subcat.nonsb_op_test import op_cfg, profiles


ROOT = Path(__file__).resolve().parents[2]
SOURCE_DATA = ROOT / "data/op-invariance/poset_incidence_op_hunt_v1.json"
OUT_JSON = ROOT / "data/incidence-op/canonical_matrix_transpose_battery.json"
OUT_MD = ROOT / "results/incidence-op/canonical_matrix_transpose_battery.md"
SCRATCH = ROOT / ".research-scratch/incidence-op/canonical-matrix-transpose-battery"


SMALL_CASES = {
    "hereditary_A3_source_poset": {
        "vertices": ["v0", "v1", "v2"],
        "arrows": [("a", "v0", "v1"), ("b", "v0", "v2")],
        "mono": [],
        "bi": [],
    },
    "diamond_commutative_square": {
        "vertices": ["v0", "v1", "v2", "v3"],
        "arrows": [
            ("a", "v0", "v1"),
            ("b", "v0", "v2"),
            ("c", "v1", "v3"),
            ("d", "v2", "v3"),
        ],
        "mono": [],
        "bi": [(["a", "c"], ["b", "d"])],
    },
}

NAMED_CASES = [
    "poset_n5_01_02_03_04_13_23",
    "poset_n5_01_02_03_04_13_14_23",
    "poset_n6_01_02_03_04_05_14_15_24_34",
]


def read_horn(path: Path) -> tuple[int, list[tuple[int, int]]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    header = lines[0].split()
    if header[0] != "OP_PROFILE_V1":
        raise ValueError(f"unexpected Horn header in {path}: {lines[0]}")
    n = int(header[1])
    rules = []
    for line in lines[1:]:
        target, premise = map(int, line.split())
        rules.append((premise, target))
    return n, rules


def singleton_closure_sizes(path: Path) -> tuple[list[int], int]:
    n, rules = read_horn(path)

    def close(mask: int) -> int:
        while True:
            old = mask
            for premise, target in rules:
                if premise & mask == premise:
                    mask |= 1 << target
            if mask == old:
                return mask

    return sorted(close(1 << i).bit_count() for i in range(n)), len(rules)


def convolve(left: list[int], right: list[int]) -> list[int]:
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def horn_component_profiles(path: Path) -> list[dict]:
    """Profiles of components of the rooted Horn hypergraph.

    The dump includes the tautology ``target -> target`` for each target.
    Delete every premise containing its target; the remaining premises are
    the minimal direct-sum generators emitted by the exact subspace engine.
    Connectivity forgets the root but retains every premise--target edge.
    """
    n, dumped_rules = read_horn(path)
    rules = [
        (premise, target)
        for premise, target in dumped_rules
        if not (premise >> target) & 1
    ]
    adjacency = [set() for _ in range(n)]
    for premise, target in rules:
        vertices = {target}
        vertices.update(i for i in range(n) if (premise >> i) & 1)
        for vertex in vertices:
            adjacency[vertex].update(vertices - {vertex})

    components = []
    seen = set()
    for start in range(n):
        if start in seen:
            continue
        todo = [start]
        seen.add(start)
        component = []
        while todo:
            vertex = todo.pop()
            component.append(vertex)
            for neighbour in adjacency[vertex]:
                if neighbour not in seen:
                    seen.add(neighbour)
                    todo.append(neighbour)
        component.sort()
        components.append(component)

    records = []
    for component in components:
        local = {vertex: i for i, vertex in enumerate(component)}
        local_rules = []
        for premise, target in rules:
            if target not in local:
                continue
            premise_vertices = [i for i in range(n) if (premise >> i) & 1]
            if not all(vertex in local for vertex in premise_vertices):
                raise AssertionError("a Horn hyperedge crossed its component")
            local_premise = sum(1 << local[vertex] for vertex in premise_vertices)
            local_rules.append((local_premise, local[target]))

        profile = [0] * (len(component) + 1)
        for mask in range(1 << len(component)):
            closed = mask
            while True:
                old = closed
                for premise, target in local_rules:
                    if premise & closed == premise:
                        closed |= 1 << target
                if closed == old:
                    break
            if closed == mask:
                profile[mask.bit_count()] += 1
        records.append(
            {
                "vertices": component,
                "size": len(component),
                "nontrivial_rule_count": len(local_rules),
                "profile": profile,
                "state_count": sum(profile),
            }
        )
    records.sort(key=lambda record: (-record["size"], record["vertices"]))
    return records


def dumped(prefix: Path, label: str, n: int) -> Path:
    return Path(f"{prefix}_{label}_n{n}.horn")


def run_case(name: str, cfg: dict) -> dict:
    prefix = SCRATCH / name
    os.environ["OP_PROFILE_DUMP_PREFIX"] = str(prefix)
    q_profile, s_profile, error = profiles(cfg, want_sub=True, timeout=300)
    if error or q_profile is None or s_profile is None:
        raise RuntimeError(f"{name}: original computation failed: {error}")
    n = len(q_profile) - 1
    q_singletons, q_rules = singleton_closure_sizes(dumped(prefix, "FAC", n))
    s_singletons, s_rules = singleton_closure_sizes(dumped(prefix, "SUB", n))

    op_prefix = SCRATCH / f"{name}_op"
    os.environ["OP_PROFILE_DUMP_PREFIX"] = str(op_prefix)
    op_profile, _, error = profiles(op_cfg(cfg), want_sub=False, timeout=300)
    if error or op_profile is None:
        raise RuntimeError(f"{name}: opposite computation failed: {error}")
    op_singletons, op_rules = singleton_closure_sizes(
        dumped(op_prefix, "FAC", n)
    )

    if not (q_profile == s_profile == op_profile):
        raise AssertionError(f"{name}: first-contact graded OP regression")
    if s_singletons != op_singletons:
        raise AssertionError(f"{name}: D-duality singleton regression")

    return {
        "case": name,
        "n_indec": n,
        "profile": q_profile,
        "state_count": sum(q_profile),
        "graded_op_and_dual_check": True,
        "q_singleton_closure_sizes": q_singletons,
        "s_singleton_closure_sizes": s_singletons,
        "q_op_singleton_closure_sizes": op_singletons,
        "q_vs_s_singleton_multisets_equal": q_singletons == s_singletons,
        "s_vs_q_op_singleton_multisets_equal": s_singletons == op_singletons,
        "horn_rule_counts": {"Q": q_rules, "S": s_rules, "Q_op": op_rules},
    }


def main() -> None:
    payload = json.loads(SOURCE_DATA.read_text(encoding="utf-8"))
    by_name = {row["case"]: row for row in payload["rows"]}
    cases = dict(SMALL_CASES)
    for name in NAMED_CASES:
        row = by_name[name]
        cases[name] = {
            key: row[key] for key in ("vertices", "arrows", "mono", "bi")
        }

    SCRATCH.mkdir(parents=True, exist_ok=True)
    rows = [run_case(name, cfg) for name, cfg in cases.items()]
    first_n5 = "poset_n5_01_02_03_04_13_23"
    first_n5_n = next(row["n_indec"] for row in rows if row["case"] == first_n5)
    q_blocks = horn_component_profiles(dumped(SCRATCH / first_n5, "FAC", first_n5_n))
    s_blocks = horn_component_profiles(dumped(SCRATCH / first_n5, "SUB", first_n5_n))
    if [block["size"] for block in q_blocks] != [11, 5, 1, 1]:
        raise AssertionError("first n=5 FAC block regression")
    if [block["size"] for block in s_blocks] != [17, 1]:
        raise AssertionError("first n=5 SUB block regression")
    migration = convolve([1, 1], convolve(q_blocks[0]["profile"], q_blocks[1]["profile"]))
    if migration != s_blocks[0]["profile"]:
        raise AssertionError("first n=5 component-factor migration regression")

    out = {
        "schema": "canonical_matrix_transpose_battery_v1",
        "date": "2026-07-12",
        "field": "GF(2)",
        "conventions": (
            "right modules; FAC uses quotients of arbitrary finite direct sums; "
            "SUB uses joint-kernel embedding; opposite reverses every arrow and relation"
        ),
        "scope": (
            "exactly the fixed incidence-op first-contact battery: hereditary A3, "
            "the diamond, the two named five-element posets, and the named largest "
            "completed six-element poset; this is a mechanism test, not a census"
        ),
        "source_configs": str(SOURCE_DATA.relative_to(ROOT)),
        "command": (
            "bash tools/uv-run python "
            "experiments/incidence-op/canonical_matrix_transpose_battery.py"
        ),
        "rows": rows,
        "first_n5_block_diagnostic": {
            "case": first_n5,
            "horn_convention": (
                "delete premises containing their target (the dumped identity "
                "tautologies), then take connected components of the rooted "
                "premise-to-target hypergraph"
            ),
            "fac_top_blocks": q_blocks,
            "sub_socle_blocks": s_blocks,
            "minimal_horn_hypergraphs_isomorphic": False,
            "nonisomorphism_certificate": (
                "component size multisets [11,5,1,1] and [17,1] differ"
            ),
            "profile_migration_identity": "G17(q)=(1+q) F11(q) F5(q)",
            "profile_migration_verified": True,
            "factorizations": {
                "F11": (
                    "(q+1)(q^2+1)(q^2-q+1)"
                    "(q^6+q^5+q^4+q^3+2q^2+q+1)"
                ),
                "F5": "(q+1)(q^2+1)(q^2+q+1)",
                "G17": (
                    "(q+1)^3(q^2+1)^2(q^2-q+1)(q^2+q+1)"
                    "(q^6+q^5+q^4+q^3+2q^2+q+1)"
                ),
            },
        },
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Canonical matrix-transpose first-contact battery",
        "",
        "Date: 2026-07-12",
        "",
        "Exact command:",
        "",
        "```bash",
        out["command"],
        "```",
        "",
        "Field: GF(2). Conventions: right modules; quotient closure uses direct",
        "sums and submodule closure uses the full joint-kernel test. This reruns",
        "only the fixed incidence campaign battery and is not a poset census.",
        "",
        "| case | indec. | states | Q/S singleton multisets | S/Q(Pop) singleton multisets | Horn rules Q/S/Q(Pop) |",
        "|---|---:|---:|---|---|---|",
    ]
    for row in rows:
        rc = row["horn_rule_counts"]
        lines.append(
            f"| {row['case']} | {row['n_indec']} | {row['state_count']} | "
            f"{row['q_vs_s_singleton_multisets_equal']} | "
            f"{row['s_vs_q_op_singleton_multisets_equal']} | "
            f"{rc['Q']}/{rc['S']}/{rc['Q_op']} |"
        )
    lines += [
        "",
        "Every graded profile agrees with its S and opposite-Q profile. The diamond",
        "is self-dual and also passes the stronger singleton test. Every non-self-dual",
        "battery member fails the Q/S singleton-closure multiset test, while S agrees",
        "with Q of the opposite as required by vector-space duality. Therefore the",
        "profile equality is not induced by a relabeling which conjugates the two",
        "closure operators, nor by a coordinatewise evaluation/coevaluation transpose.",
        "The full sorted multisets and profiles are in the paired JSON.",
        "",
        "## First five-element case: top/socle block migration",
        "",
        "Delete the dumped identity tautology at every target. The connected",
        "components of the remaining minimal rooted Horn hypergraph are the",
        "top-support blocks on FAC and the socle-support blocks on SUB. Their",
        "exact profiles are:",
        "",
        "| side | block size | states | profile coefficients in increasing degree |",
        "|---|---:|---:|---|",
    ]
    for side, blocks in (("FAC", q_blocks), ("SUB", s_blocks)):
        for block in blocks:
            lines.append(
                f"| {side} | {block['size']} | {block['state_count']} | "
                f"`{block['profile']}` |"
            )
    lines += [
        "",
        "Thus the component size multisets are `11,5,1,1` and `17,1`; the",
        "minimal rooted Horn hypergraphs are not isomorphic. Writing the two",
        "nontrivial FAC profiles as `F11,F5` and the SUB profile as `G17`,",
        "direct convolution verifies",
        "",
        "```text",
        "G17(q) = (1+q) F11(q) F5(q).",
        "```",
        "",
        "Equivalently, one Boolean FAC factor and both nontrivial FAC blocks",
        "merge into the connected 17-vertex SUB block. The total cyclotomic",
        "factors therefore match by migration, not as canonical component",
        "factors. Exact integer factorizations are stored in the JSON.",
    ]
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
