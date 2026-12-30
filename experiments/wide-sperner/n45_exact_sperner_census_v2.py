"""Independent exact strong-Sperner census for the complete n=4,5 string zoo.

Thread: wide-sperner full-proof campaign (owner-approved 2026-07-11).

Algebra data come only from the owner's Kotlin FD-applet.  The input corpus is
the 654 four-vertex plus 183 five-vertex cases certified representation-finite
in ``sb_zoo_sweep_v1.json``.  Cases are reloaded into the applet and processed
in decreasing structural-risk order (T1-stuck deviant cores, rank-one stuck
cores, doubly-deviant cores, all deviant cores, then poset size), using risk
counts from ``n4n5_deviant_core_census_v1.json``.

For each wide-subcategory inclusion poset this script computes every Greene--
Kleitman d_k exactly with ``subcat.sperner``.  The min-cost-flow answer is
independently cross-checked by the P x C_k matching algorithm for every k.
The largest product in this corpus has 704*6 = 4224 vertices, below the
checker's 6000-vertex cross-check cutoff.

Because a graded poset that passes strong Sperner necessarily has d_k equal to
the sum of its k largest rank sizes, ordinary numerical ``slack`` is always
zero.  As a sharper structural stress invariant, the script also computes:

* exact adjacent-rank normalized-matching max-flow deficits, with a min-cut
  witness (|A|, |N(A)|) on every failure; and
* exact adjacent-rank ordinary matching deficits (failure of saturating the
  smaller rank).

These are risk diagnostics, not substitutes for the d_k verdict.

Run from the repository root, with the owner applet already listening:

  bash tools/uv-run python \
    experiments/wide-sperner/n45_exact_sperner_census_v2.py

Outputs:
  data/wide-sperner/n45_exact_sperner_census_v2.json
  results/wide-sperner/n45_exact_sperner_census_v2.md
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict, deque
from fractions import Fraction
from pathlib import Path

from subcat.paths import REPO_ROOT
from subcat.sperner import (
    cover_reduction,
    ranks_and_whitney,
    strongly_sperner_report,
)


DATE = "2026-07-11"
AGENT = "codex"
THREAD = "wide-sperner"
SCRIPT = "experiments/wide-sperner/n45_exact_sperner_census_v2.py"
SOURCE = Path(REPO_ROOT) / "data/wide-sperner/sb_zoo_sweep_v1.json"
RISK_SOURCE = Path(REPO_ROOT) / "data/wide-sperner/n4n5_deviant_core_census_v1.json"
JSON_OUT = Path(REPO_ROOT) / "data/wide-sperner/n45_exact_sperner_census_v2.json"
MD_OUT = Path(REPO_ROOT) / "results/wide-sperner/n45_exact_sperner_census_v2.md"
BASE = os.environ.get("FD_APPLET_URL", "http://127.0.0.1:8080/api")
CID = "wsp-codex-n45-exact-v2"
LABELS = "abcdefghij"
CONVENTIONS = (
    "wide(Lambda) is ordered by inclusion of its indecomposable-member set; "
    "rank is |semibrick| (cross-gated here by graded inclusion rank and by the "
    "source census's semibrick<->wide bijection); d_k is the maximum union of "
    "k antichains; strong Sperner means d_k equals the sum of the k largest "
    "Whitney numbers for every k. Algebra enumeration is solely by the owner's "
    "Kotlin FD-applet; field is the applet default."
)


def atomic_write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text)
    tmp.replace(path)


def request(path: str, data: dict | list | None = None, timeout: float = 300.0):
    url = f"{BASE}{path}?client_id={CID}"
    raw = None if data is None else json.dumps(data).encode()
    req = urllib.request.Request(
        url,
        data=raw,
        headers={"Content-Type": "application/json"} if raw is not None else {},
    )
    last = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as response:
                return response.status, response.read().decode()
        except urllib.error.HTTPError as error:
            return error.code, error.read().decode(errors="replace")
        except (urllib.error.URLError, OSError) as error:
            last = error
            if attempt < 2:
                time.sleep(1.0)
    raise RuntimeError(f"request failed after 3 attempts: {path}: {last}")


def get_json(path: str):
    status, body = request(path)
    if status // 100 != 2:
        raise RuntimeError(f"GET {path} -> HTTP {status}: {body[:300]}")
    return json.loads(body)


def case_body(case: dict) -> dict:
    v = case["v"]
    return {
        "quiver": {
            "vertices": [str(i + 1) for i in range(v)],
            "arrows": [
                {
                    "label": LABELS[i],
                    "from": str(source + 1),
                    "to": str(target + 1),
                }
                for i, (source, target) in enumerate(case["arrows"])
            ],
        },
        "monoRelations": case["mono_relations"],
        "biRelations": [],
    }


def applet_wides(case: dict) -> tuple[str, list[list[str]]]:
    body = case_body(case)
    status, text = request("/algebra", body)
    if status // 100 != 2:
        raise RuntimeError(f"POST /algebra -> HTTP {status}: {text[:300]}")
    status, text = request("/rf-algebra")
    if status // 100 != 2:
        raise RuntimeError(f"GET /rf-algebra -> HTTP {status}: {text[:300]}")
    info = get_json("/algebra-info")
    class_name = str(info.get("className", ""))
    if "Representation-finite" not in class_name:
        raise RuntimeError(f"applet no longer certifies representation-finite: {class_name}")
    wides = [sorted(map(str, wide)) for wide in get_json("/subcat/wide")]
    return class_name, wides


def wide_poset(wides: list[list[str]]) -> tuple[list[frozenset[str]], list[tuple[int, int]]]:
    sets = [frozenset(wide) for wide in wides]
    if len(set(sets)) != len(sets):
        raise RuntimeError("duplicate wide-subcategory member sets from applet")
    sets.sort(key=lambda wide: (len(wide), sorted(wide)))
    relations = [
        (i, j)
        for i, lower in enumerate(sets)
        for j, upper in enumerate(sets)
        if i != j and lower < upper
    ]
    return sets, relations


class Dinic:
    """Small exact integer max-flow for the poset-level diagnostics."""

    def __init__(self, n: int):
        self.n = n
        self.adj: list[list[list[int]]] = [[] for _ in range(n)]

    def add(self, source: int, target: int, capacity: int) -> None:
        forward = [target, capacity, len(self.adj[target])]
        reverse = [source, 0, len(self.adj[source])]
        self.adj[source].append(forward)
        self.adj[target].append(reverse)

    def maxflow(self, source: int, target: int) -> int:
        total = 0
        while True:
            level = [-1] * self.n
            level[source] = 0
            queue = deque([source])
            while queue:
                v = queue.popleft()
                for w, capacity, _ in self.adj[v]:
                    if capacity and level[w] < 0:
                        level[w] = level[v] + 1
                        queue.append(w)
            if level[target] < 0:
                return total
            ptr = [0] * self.n

            def dfs(v: int, amount: int) -> int:
                if v == target:
                    return amount
                while ptr[v] < len(self.adj[v]):
                    edge = self.adj[v][ptr[v]]
                    w, capacity, rev = edge
                    if capacity and level[w] == level[v] + 1:
                        sent = dfs(w, min(amount, capacity))
                        if sent:
                            edge[1] -= sent
                            self.adj[w][rev][1] += sent
                            return sent
                    ptr[v] += 1
                return 0

            while True:
                sent = dfs(source, 10**30)
                if not sent:
                    break
                total += sent

    def reachable(self, source: int) -> set[int]:
        seen = {source}
        queue = deque([source])
        while queue:
            v = queue.popleft()
            for w, capacity, _ in self.adj[v]:
                if capacity and w not in seen:
                    seen.add(w)
                    queue.append(w)
        return seen


def adjacent_diagnostics(
    n: int, relations: list[tuple[int, int]]
) -> tuple[list[dict], int]:
    ranks, whitney, graded = ranks_and_whitney(n, relations)
    if not graded:
        raise RuntimeError("wide inclusion poset is not graded")
    covers = cover_reduction(n, relations)
    by_rank: dict[int, list[int]] = defaultdict(list)
    for vertex, rank in enumerate(ranks):
        by_rank[rank].append(vertex)
    cover_set = set(covers)
    rows = []
    for rank in range(len(whitney) - 1):
        lower = by_rank[rank]
        upper = by_rank[rank + 1]
        lower_index = {vertex: i for i, vertex in enumerate(lower)}
        upper_index = {vertex: i for i, vertex in enumerate(upper)}
        edges = [
            (lower_index[a], upper_index[b])
            for a, b in cover_set
            if a in lower_index and b in upper_index
        ]
        nl, nu = len(lower), len(upper)

        # Normalized matching: each lower vertex supplies nu units, each upper
        # vertex accepts nl units.  Failure has exact witness
        # nu*|A| > nl*|N(A)| from the residual min cut.
        source, lo0, up0, sink = 0, 1, 1 + nl, 1 + nl + nu
        network = Dinic(sink + 1)
        total_capacity = nl * nu
        for i in range(nl):
            network.add(source, lo0 + i, nu)
        for i, j in edges:
            network.add(lo0 + i, up0 + j, total_capacity + 1)
        for j in range(nu):
            network.add(up0 + j, sink, nl)
        flow = network.maxflow(source, sink)
        deficit = total_capacity - flow
        witness = None
        if deficit:
            reachable = network.reachable(source)
            set_a = [i for i in range(nl) if lo0 + i in reachable]
            set_n = [j for j in range(nu) if up0 + j in reachable]
            witness_deficit = nu * len(set_a) - nl * len(set_n)
            if witness_deficit != deficit:
                raise AssertionError(
                    f"normalized-matching cut mismatch: {witness_deficit} != {deficit}"
                )
            witness = {
                "A_size": len(set_a),
                "N_A_size": len(set_n),
                "A_vertices": [lower[i] for i in set_a],
                "N_A_vertices": [upper[j] for j in set_n],
                "inequality": f"{nu}*{len(set_a)} > {nl}*{len(set_n)}",
            }

        # Ordinary adjacent Hall matching: can the smaller rank be saturated?
        left_is_lower = nl <= nu
        left_size, right_size = (nl, nu) if left_is_lower else (nu, nl)
        msource, left0, right0, msink = 0, 1, 1 + left_size, 1 + left_size + right_size
        matching = Dinic(msink + 1)
        for i in range(left_size):
            matching.add(msource, left0 + i, 1)
        for i, j in edges:
            left, right = (i, j) if left_is_lower else (j, i)
            matching.add(left0 + left, right0 + right, 1)
        for j in range(right_size):
            matching.add(right0 + j, msink, 1)
        matching_size = matching.maxflow(msource, msink)
        rows.append(
            {
                "lower_rank": rank,
                "lower_size": nl,
                "upper_size": nu,
                "cover_edges": len(edges),
                "normalized_flow": flow,
                "normalized_total": total_capacity,
                "normalized_deficit": deficit,
                "normalized_deficit_fraction": str(
                    Fraction(deficit, total_capacity) if total_capacity else Fraction(0)
                ),
                "normalized_witness": witness,
                "ordinary_matching_size": matching_size,
                "ordinary_matching_target": min(nl, nu),
                "ordinary_matching_deficit": min(nl, nu) - matching_size,
            }
        )
    return rows, len(covers)


def load_cases() -> tuple[list[dict], dict[int, dict]]:
    source = json.loads(SOURCE.read_text())
    if source.get("partial"):
        raise RuntimeError(f"source corpus is partial: {SOURCE}")
    cases = [
        case
        for case in source["cases"]
        if case.get("status") == "checked" and case.get("v") in (4, 5)
    ]
    counts = Counter(case["v"] for case in cases)
    if counts != Counter({4: 654, 5: 183}):
        raise RuntimeError(f"unexpected source scope: {dict(counts)}")

    census = json.loads(RISK_SOURCE.read_text())
    if census.get("partial"):
        raise RuntimeError(f"risk census is partial: {RISK_SOURCE}")
    risk = {row["idx"]: dict(row) for row in census["per_case"]}
    stuck_rank1 = Counter(
        row["case_idx"]
        for row in census["flagged"]["stuck_deviant_cores"]
        if row["rk"] == 1
    )
    doubly_deviant = Counter(
        row["case_idx"] for row in census["flagged"]["doubly_deviant"]
    )
    for case in cases:
        row = risk.get(case["idx"])
        if row is None:
            raise RuntimeError(f"missing risk row for case {case['idx']}")
        row["stuck_rank1"] = stuck_rank1[case["idx"]]
        row["doubly_deviant"] = doubly_deviant[case["idx"]]
    cases.sort(
        key=lambda case: (
            -risk[case["idx"]]["stuck_dev"],
            -risk[case["idx"]]["stuck_rank1"],
            -risk[case["idx"]]["doubly_deviant"],
            -risk[case["idx"]]["deviant"],
            -case["n_wides"],
            case["idx"],
        )
    )
    return cases, risk


def render_md(state: dict) -> str:
    records = state["cases"]
    complete = not state["partial"]
    by_v = Counter(row["v"] for row in records)
    passes = Counter(row["v"] for row in records if row["strongly_sperner"])
    nmp_fail_cases = [row for row in records if row["nmp_failure_pairs"]]
    matching_fail_cases = [row for row in records if row["matching_failure_pairs"]]
    nmp_rows = [
        (row, diagnostic)
        for row in records
        for diagnostic in row["adjacent_diagnostics"]
        if diagnostic["normalized_deficit"]
    ]
    nmp_rows.sort(
        key=lambda item: Fraction(
            item[1]["normalized_deficit"], item[1]["normalized_total"]
        ),
        reverse=True,
    )
    high_risk = sorted(
        records,
        key=lambda row: (
            -row["risk"]["stuck_dev"],
            -row["risk"]["stuck_rank1"],
            -row["risk"]["doubly_deviant"],
            -row["risk"]["deviant"],
            -row["n_wides"],
        ),
    )[:15]
    largest = sorted(records, key=lambda row: (-row["n_wides"], row["idx"]))[:10]

    lines = [
        "# Exact n=4,5 strong-Sperner census (risk-prioritized independent rerun)",
        "",
        f"- Date: {state['date']}  Agent: {state['agent']}  Thread: {state['thread']}",
        f"- Status: {'complete' if complete else 'partial'}",
        f"- Script: `{state['script']}`",
        f"- Command: `{state['command']}`",
        f"- Data: `data/wide-sperner/n45_exact_sperner_census_v2.json`",
        f"- Source corpus: `{state['source_corpus']}`",
        f"- Risk source: `{state['risk_source']}`",
        f"- Owner applet: `{state['applet']}` (client `{state['client_id']}`)",
        "",
        "## Conventions and exactness",
        "",
        state["conventions"],
        "",
        "For every case and every k, the Greene--Kleitman min-cost-flow d_k "
        "was independently cross-checked as width(P x C_k) by Hopcroft--Karp. "
        "All products lie below the checker's cutoff; the largest was 704*6 = "
        "4224 vertices. Every newly computed Whitney vector and d_k list was "
        "also compared with the earlier zoo record.",
        "",
        "## Exact verdict",
        "",
        "| vertices | cases rerun | exact strong-Sperner passes | failures | source disagreements |",
        "|---:|---:|---:|---:|---:|",
    ]
    for v in (4, 5):
        disagreements = sum(row["v"] == v and not row["source_agreement"] for row in records)
        lines.append(
            f"| {v} | {by_v[v]} | {passes[v]} | {by_v[v] - passes[v]} | {disagreements} |"
        )
    lines.extend(
        [
            "",
            "No d_k failure was found." if complete and all(row["strongly_sperner"] for row in records)
            else "See the JSON for failures or unfinished cases.",
            "",
            "## Highest structural-risk cases (processed first)",
            "",
            "Risk counts are inherited only as ordering/diagnostic metadata from the "
            "independent deviant-core census; the d_k values here are fresh applet reruns.",
            "",
            "| idx | n | wides | stuck deviant | rank-1 stuck | doubly deviant | all deviant | Whitney | d_k |",
            "|---:|---:|---:|---:|---:|---:|---:|---|---|",
        ]
    )
    for row in high_risk:
        risk = row["risk"]
        lines.append(
            f"| {row['idx']} | {row['v']} | {row['n_wides']} | {risk['stuck_dev']} | "
            f"{risk['stuck_rank1']} | {risk['doubly_deviant']} | {risk['deviant']} | "
            f"{row['whitney']} | {[entry[1] for entry in row['d_k']]} |"
        )
    lines.extend(
        [
            "",
            "## Largest wide posets",
            "",
            "| idx | n | wides | stuck deviant | Whitney |",
            "|---:|---:|---:|---:|---|",
        ]
    )
    for row in largest:
        lines.append(
            f"| {row['idx']} | {row['v']} | {row['n_wides']} | "
            f"{row['risk']['stuck_dev']} | {row['whitney']} |"
        )
    lines.extend(
        [
            "",
            "## Sharpest near-failure diagnostic",
            "",
            "There is no useful d_k slack among passes: graded rank levels give the "
            "lower bound, so a pass forces d_k to equal the Whitney bound exactly. "
            "The recorded stress invariant is therefore the exact adjacent-rank "
            "normalized-matching defect. It measures failure of the standard NMP "
            "certificate, not failure of strong Sperner.",
            "",
            f"- Cases failing NMP at some adjacent rank: {len(nmp_fail_cases)}/{len(records)}",
            f"- Failing adjacent rank pairs: {len(nmp_rows)}",
            f"- Cases failing even an ordinary matching saturating the smaller adjacent rank: {len(matching_fail_cases)}/{len(records)}",
        ]
    )
    if nmp_rows:
        lines.extend(
            [
                "",
                "Worst exact normalized defects:",
                "",
                "| idx | n | ranks | sizes | max-flow / total | deficit fraction | min-cut witness | stuck deviant |",
                "|---:|---:|---|---|---|---|---|---:|",
            ]
        )
        for row, diagnostic in nmp_rows[:15]:
            witness = diagnostic["normalized_witness"]
            lines.append(
                f"| {row['idx']} | {row['v']} | {diagnostic['lower_rank']}--{diagnostic['lower_rank'] + 1} | "
                f"{diagnostic['lower_size']}--{diagnostic['upper_size']} | "
                f"{diagnostic['normalized_flow']} / {diagnostic['normalized_total']} | "
                f"{diagnostic['normalized_deficit_fraction']} | "
                f"A={witness['A_size']}, N(A)={witness['N_A_size']} | "
                f"{row['risk']['stuck_dev']} |"
            )
    lines.extend(
        [
            "",
            "## Scope and limitation",
            "",
            "This is an exact full check of the existing 837-case corpus, not an "
            "exhaustive classification of all representation-finite algebras on four "
            "or five simples. The source generator is the sampled quadratic-monomial "
            "special-biserial/string zoo described in "
            "`results/wide-sperner/sb_zoo_sweep_v1.md`. Bounded verification does not "
            "complete the full-proof campaign.",
            "",
            "## Timing",
            "",
        ]
    )
    for key in sorted(state["timing"]):
        lines.append(f"- {key}: {state['timing'][key]}")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=None, help="risk-ordered smoke subset")
    args = parser.parse_args()
    start = time.monotonic()
    cases, risk = load_cases()
    expected_scope = {"4": 654, "5": 183}
    if args.limit is not None:
        cases = cases[: args.limit]

    state = {
        "date": DATE,
        "agent": AGENT,
        "thread": THREAD,
        "script": SCRIPT,
        "command": "bash tools/uv-run python " + " ".join([SCRIPT] + sys.argv[1:]),
        "conventions": CONVENTIONS,
        "source_corpus": str(SOURCE.relative_to(REPO_ROOT)),
        "risk_source": str(RISK_SOURCE.relative_to(REPO_ROOT)),
        "applet": BASE,
        "client_id": CID,
        "scope_expected": expected_scope,
        "risk_order": [
            "stuck_deviant desc",
            "rank1_stuck desc",
            "doubly_deviant desc",
            "all_deviant desc",
            "n_wides desc",
            "idx asc",
        ],
        "cases": [],
        "failures": [],
        "errors": [],
        "partial": True,
        "timing": {},
    }

    def flush() -> None:
        state["timing"]["elapsed_s"] = round(time.monotonic() - start, 2)
        atomic_write(JSON_OUT, json.dumps(state, indent=1))
        atomic_write(MD_OUT, render_md(state))

    for position, case in enumerate(cases, start=1):
        case_start = time.monotonic()
        try:
            class_name, wides = applet_wides(case)
            sets, relations = wide_poset(wides)
            report = strongly_sperner_report(len(sets), relations)
            diagnostics, n_covers = adjacent_diagnostics(len(sets), relations)
            for diagnostic in diagnostics:
                witness = diagnostic["normalized_witness"]
                if witness is not None:
                    witness["A_wides"] = [
                        sorted(sets[vertex]) for vertex in witness["A_vertices"]
                    ]
                    witness["N_A_wides"] = [
                        sorted(sets[vertex]) for vertex in witness["N_A_vertices"]
                    ]
            d_k = [[row["k"], row["d_k"], row["bound"]] for row in report["rows"]]
            source_agreement = (
                len(sets) == case["n_wides"]
                and report["whitney"] == case["whitney"]
                and d_k == case["dk"]
                and report["strongly_sperner"] == case["strongly_sperner"]
            )
            if not source_agreement:
                raise RuntimeError("fresh wide-poset invariants disagree with source record")
            if not all(row["cross_checked"] for row in report["rows"]):
                raise RuntimeError("not every d_k received the independent matching cross-check")
            rec = {
                "idx": case["idx"],
                "v": case["v"],
                "a": case["a"],
                "key": case["key"],
                "className": class_name,
                "n_wides": len(sets),
                "n_covers": n_covers,
                "whitney": report["whitney"],
                "graded": report["graded"],
                "d_k": d_k,
                "cross_checked_all": True,
                "strongly_sperner": report["strongly_sperner"],
                "source_agreement": source_agreement,
                "risk": {
                    key: risk[case["idx"]][key]
                    for key in (
                        "sb",
                        "cores",
                        "deviant",
                        "stuck_dev",
                        "stuck_rank1",
                        "doubly_deviant",
                        "law3_viol",
                    )
                },
                "adjacent_diagnostics": diagnostics,
                "nmp_failure_pairs": sum(
                    row["normalized_deficit"] > 0 for row in diagnostics
                ),
                "matching_failure_pairs": sum(
                    row["ordinary_matching_deficit"] > 0 for row in diagnostics
                ),
                "ms": int(1000 * (time.monotonic() - case_start)),
            }
            if rec["nmp_failure_pairs"]:
                rec["nmp_certificate_context"] = {
                    "algebra_body": case_body(case),
                    "vertex_labels": (
                        "wide poset vertices are indexed by sorting indecomposable-member "
                        "sets by (cardinality, lexicographic member list)"
                    ),
                }
            state["cases"].append(rec)
            if not report["strongly_sperner"]:
                state["failures"].append(
                    {
                        "idx": case["idx"],
                        "algebra_body": case_body(case),
                        "wides": [sorted(wide) for wide in sets],
                        "report": report,
                    }
                )
        except Exception as error:
            state["errors"].append(
                {
                    "idx": case["idx"],
                    "v": case["v"],
                    "message": f"{type(error).__name__}: {error}",
                }
            )
            flush()
            raise
        if position % 25 == 0 or position == len(cases):
            flush()
            print(
                f"[{position}/{len(cases)}] failures={len(state['failures'])} "
                f"nmp-fail-cases={sum(bool(row['nmp_failure_pairs']) for row in state['cases'])} "
                f"elapsed={time.monotonic() - start:.1f}s",
                flush=True,
            )

    state["partial"] = args.limit is not None
    state["scope_actual"] = dict(Counter(str(row["v"]) for row in state["cases"]))
    state["timing"]["total_wall_s"] = round(time.monotonic() - start, 2)
    state["timing"]["avg_s_per_case"] = round(
        (time.monotonic() - start) / max(1, len(state["cases"])), 4
    )
    flush()
    return 0 if not state["failures"] and not state["errors"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
