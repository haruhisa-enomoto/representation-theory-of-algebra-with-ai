"""Which recorded OP theorem already covers each verified census case?

The string and gentle OP censuses record positive checks of
`R_Q(A;q)=R_Q(A^op;q)` for several thousand bound-quiver presentations.  Much
of that is settled by theory: a self-opposite algebra satisfies OP trivially,
and the op-invariance claim catalog proves OP for several presentation-level
classes.  This script separates the census rows that carry genuinely new
evidence from the ones that do not.

Filters applied, all decidable from the presentation:

- `self-opposite`     `A ~= A^op`, so OP is trivial;
- `n<=9`              `op-invariance:7`;
- `Nakayama`          `op-invariance:1`, in- and out-degree at most one;
- `in-degree<=1`      `op-invariance:4`;
- `out-degree<=1`     `op-invariance:4` applied to `A^op`;
- `rad^2=0`           `op-invariance:2`;
- `Dynkin quotient`   `op-invariance:6`, acyclic with ADE underlying tree;
- `branch-separated`  `op-invariance:3`.

A residual case with an oriented cycle or a loop in its quiver is certainly not
representation-directed, since an oriented cycle produces a cycle of nonzero
non-isomorphisms between indecomposable projectives.  Such a case is therefore
outside `op-invariance:14` as well.  An acyclic residual case is a candidate
for `op-invariance:14` but carries no directedness certificate here.

Usage:

    uv run python experiments/op-invariance/op_theorem_coverage.py
"""
from __future__ import annotations

import argparse
import glob
import itertools
import json
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_JSON = REPO_ROOT / "data/op-invariance/op_theorem_coverage.json"
DEFAULT_MD = REPO_ROOT / "results/op-invariance/op_theorem_coverage.md"

STRATA = {
    "gentle, at most 4 simples": sorted(
        glob.glob(
            str(REPO_ROOT / "data/systematic_gentle_rank_v*_gentle_rank_le4_connected_2026-07-09.json")
        )
    ),
    "monomial string, rad^3=0, at most 3 simples": sorted(
        glob.glob(
            str(REPO_ROOT / "data/systematic_loewy_string_L3_rank_v*_connected_string_L3_rank_le4_2026-07-09.json")
        )
    ),
    "quadratic monomial string": [
        str(REPO_ROOT / "data/systematic_string_op_census_v2_a4_2026-07-07.json"),
        str(REPO_ROOT / "data/systematic_string_op_census_v3_a4_2026-07-07.json"),
    ],
    "long-relation monomial string": sorted(
        glob.glob(str(REPO_ROOT / "data/systematic_long_string_op_census_l*_2026-07-0*.json"))
    ),
}

# Presentations checked outside the censuses, entered by hand from their
# recorded probes.  Arrows are (source, target); a relation is the tuple of
# arrow indices of a path in traversal order.  Binomial relations are given as
# a pair of paths and only their support matters for the filters below, so the
# selfinjective entries record the monomial part plus the binomial pairs.
HAND_CASES = {
    "Asashiba nonstandard RFS Lambda(2), type (D_6,1/3,1)": {
        "arrows": [(1, 1), (1, 2), (2, 1)],  # rho, sigma1, sigma2
        "mono": [(1, 2, 1), (2, 1, 2)],
        "binom": [((0, 0), (1, 2)), ((2, 1), (2, 0, 1))],
        "n": 20,
        "record": "results/op-invariance/nonstandard_rfsi_op_probe.md",
    },
    "preprojective algebra of A_3": {
        "arrows": [(0, 1), (1, 0), (1, 2), (2, 1)],  # a, A, b, B
        "mono": [(0, 1), (3, 2)],
        "binom": [((1, 0), (2, 3))],
        "n": 12,
        "record": "results/op-invariance/chatgpt_counterexample_package_audit.md",
    },
    "three-edge Brauer line algebra": {
        "arrows": [(0, 1), (1, 0), (1, 2), (2, 1)],  # a, b, c, d
        "mono": [(0, 2), (3, 1)],
        "binom": [((1, 0), (2, 3))],
        "n": 12,
        "record": "results/op-invariance/chatgpt_counterexample_package_audit.md",
    },
}


def opposite(arrows, rels):
    return [(t, s) for (s, t) in arrows], [tuple(reversed(r)) for r in rels]


def relabelled_key(arrows, rels, perm):
    relab = [(perm[s], perm[t]) for (s, t) in arrows]
    order = sorted(range(len(relab)), key=lambda i: relab[i])
    pos = {old: new for new, old in enumerate(order)}
    return (
        tuple(relab[i] for i in order),
        tuple(sorted(tuple(pos[x] for x in rel) for rel in rels)),
    )


def canonical_key(arrows, rels):
    verts = sorted({v for a in arrows for v in a})
    return min(
        relabelled_key(arrows, rels, dict(zip(verts, p)))
        for p in itertools.permutations(verts)
    )


def is_self_opposite(arrows, rels):
    oa, orl = opposite(arrows, rels)
    return canonical_key(arrows, rels) == canonical_key(oa, orl)


def degrees(arrows, verts):
    ind = dict.fromkeys(verts, 0)
    outd = dict.fromkeys(verts, 0)
    for s, t in arrows:
        outd[s] += 1
        ind[t] += 1
    return ind, outd


def is_acyclic(arrows, verts):
    adj = defaultdict(list)
    for s, t in arrows:
        if s == t:
            return False
        adj[s].append(t)
    colour: dict = {}

    def visit(u):
        colour[u] = 1
        for v in adj[u]:
            if colour.get(v) == 1:
                return False
            if colour.get(v) is None and not visit(v):
                return False
        colour[u] = 2
        return True

    return all(colour.get(u) is not None or visit(u) for u in verts)


def underlying_is_dynkin(arrows, verts):
    edges = set()
    for s, t in arrows:
        if s == t:
            return False
        e = (min(s, t), max(s, t))
        if e in edges:
            return False
        edges.add(e)
    if len(edges) != len(verts) - 1:
        return False
    adj = defaultdict(list)
    for x, y in edges:
        adj[x].append(y)
        adj[y].append(x)
    deg = {v: len(adj[v]) for v in verts}
    if max(deg.values(), default=0) > 3:
        return False
    branch = [v for v in verts if deg[v] == 3]
    if not branch:
        return True
    if len(branch) > 1:
        return False
    arms = []
    for start in adj[branch[0]]:
        length, prev, cur = 1, branch[0], start
        while True:
            nxt = [w for w in adj[cur] if w != prev]
            if not nxt:
                break
            prev, cur = cur, nxt[0]
            length += 1
        arms.append(length)
    arms.sort()
    return arms[:2] == [1, 1] or arms in ([1, 2, 2], [1, 2, 3], [1, 2, 4])


def is_rad_square_zero(arrows, rels):
    if not all(len(r) == 2 for r in rels):
        return False
    relset = {tuple(r) for r in rels}
    for i, (_, t1) in enumerate(arrows):
        for j, (s2, _) in enumerate(arrows):
            if t1 == s2 and (i, j) not in relset:
                return False
    return True


def is_branch_separated(arrows, rels, verts):
    if not is_acyclic(arrows, verts):
        return False
    ind, outd = degrees(arrows, verts)
    if max(ind.values(), default=0) > 2 or max(outd.values(), default=0) > 2:
        return False
    relset = {tuple(r) for r in rels}
    branch = {u for u in verts if ind[u] == 2 or outd[u] == 2}
    for i, (_, t1) in enumerate(arrows):
        for j, (s2, _) in enumerate(arrows):
            if t1 == s2 and t1 in branch and (i, j) not in relset:
                return False
    return True


def coverage(arrows, rels, n_indec):
    verts = sorted({v for a in arrows for v in a})
    ind, outd = degrees(arrows, verts)
    tags = []
    if is_self_opposite(arrows, rels):
        tags.append("self-opposite")
    if n_indec is not None and n_indec <= 9:
        tags.append("n<=9")
    max_in = max(ind.values(), default=0)
    max_out = max(outd.values(), default=0)
    if max_in <= 1 and max_out <= 1:
        tags.append("Nakayama")
    if max_in <= 1:
        tags.append("in-degree<=1")
    if max_out <= 1:
        tags.append("out-degree<=1")
    if is_rad_square_zero(arrows, rels):
        tags.append("rad^2=0")
    acyclic = is_acyclic(arrows, verts)
    if acyclic and underlying_is_dynkin(arrows, verts):
        tags.append("Dynkin quotient")
    if is_branch_separated(arrows, rels, verts):
        tags.append("branch-separated")
    return tags, acyclic


def load_stratum(files):
    """canonical key -> (arrows, rels, n) for every verified row."""
    table = {}
    for path in files:
        try:
            data = json.load(open(path))
        except (OSError, ValueError):
            continue
        for row in data.get("rows", []):
            status = row.get("status")
            if status not in ("done", "theorem_skipped_self_opposite"):
                continue
            if status == "done" and str(row.get("op_ok")) not in ("True", "None"):
                continue
            ga, gr = row.get("generator_arrows"), row.get("generator_relations")
            if ga is None:
                continue
            if isinstance(ga, str):
                ga, gr = json.loads(ga), json.loads(gr)
            arrows = [tuple(a) for a in ga]
            rels = [tuple(x) for x in gr]
            n = row.get("n_indec") or row.get("string_module_count")
            n = int(n) if n not in (None, "None") else None
            table[canonical_key(arrows, rels)] = (arrows, rels, n)
    return table


def analyse(table):
    tags_count = Counter()
    residual = {}
    for key, (arrows, rels, n) in table.items():
        tags, acyclic = coverage(arrows, rels, n)
        for t in tags:
            tags_count[t] += 1
        if not tags:
            residual[key] = (arrows, rels, n, acyclic)
    pairs = set()
    for key, (arrows, rels, _, _) in residual.items():
        oa, orl = opposite(arrows, rels)
        pairs.add(frozenset({key, canonical_key(oa, orl)}))
    return {
        "verified_presentations": len(table),
        "covered": dict(tags_count.most_common()),
        "residual_presentations": len(residual),
        "residual_up_to_opposite": len(pairs),
        "residual_cyclic_quiver": sum(1 for v in residual.values() if not v[3]),
        "residual_acyclic_quiver": sum(1 for v in residual.values() if v[3]),
        "residual_acyclic_cases": [
            {"arrows": [list(a) for a in v[0]], "relations": [list(r) for r in v[1]], "n": v[2]}
            for v in residual.values()
            if v[3]
        ],
    }, residual


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    args = parser.parse_args()

    report = {"strata": {}, "hand_cases": {}}
    union = {}
    for label, files in STRATA.items():
        table = load_stratum(files)
        union.update(table)
        report["strata"][label] = analyse(table)[0]
    report["union"] = analyse(union)[0]

    for label, case in HAND_CASES.items():
        arrows = [tuple(a) for a in case["arrows"]]
        rels = [tuple(r) for r in case["mono"]] + [
            tuple(p) for pair in case.get("binom", []) for p in pair
        ]
        tags, acyclic = coverage(arrows, rels, case["n"])
        report["hand_cases"][label] = {
            "self_opposite": is_self_opposite(arrows, rels),
            "tags": tags,
            "acyclic_quiver": acyclic,
            "n": case["n"],
            "record": case["record"],
        }

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(report, indent=2) + "\n")

    lines = [
        "# Theorem coverage of the verified OP census cases",
        "",
        f"Command: `uv run python experiments/op-invariance/{Path(__file__).name}`",
        "",
        "Each verified presentation is tested against the presentation-level OP",
        "theorems in the op-invariance claim catalog and against self-oppositeness.",
        "A case tagged by at least one filter carries no new evidence.  Residual",
        "counts are also given up to passage to the opposite algebra, since OP for",
        "`A` and for `A^op` are the same statement.",
        "",
        "| stratum | verified | residual | up to opposite | cyclic quiver | acyclic quiver |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for label in list(STRATA) + ["union"]:
        s = report["strata"][label] if label in report["strata"] else report["union"]
        lines.append(
            "| %s | %d | %d | %d | %d | %d |"
            % (
                label,
                s["verified_presentations"],
                s["residual_presentations"],
                s["residual_up_to_opposite"],
                s["residual_cyclic_quiver"],
                s["residual_acyclic_quiver"],
            )
        )
    lines += ["", "## Filters that fire, union over all strata", "", "| filter | cases |", "|---|---:|"]
    for k, v in report["union"]["covered"].items():
        lines.append("| %s | %d |" % (k, v))
    lines += ["", "## Selected non-census cases", "", "| algebra | n | self-opposite | other filters |", "|---|---:|---|---|"]
    for label, h in report["hand_cases"].items():
        others = [t for t in h["tags"] if t != "self-opposite"]
        lines.append(
            "| %s | %d | %s | %s |"
            % (label, h["n"], "yes" if h["self_opposite"] else "no", ", ".join(others) or "none")
        )
    lines.append("")
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.write_text("\n".join(lines) + "\n")
    print(json.dumps(report["union"], indent=2))
    for label, h in report["hand_cases"].items():
        print(label, "-> self-opposite:", h["self_opposite"], h["tags"])


if __name__ == "__main__":
    main()
