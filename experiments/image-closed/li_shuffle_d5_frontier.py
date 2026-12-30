#!/usr/bin/env python3
"""Exact lazy shuffle-frontier census for all labelled D5 orientations.

Unlike the A4/D4/A5 census, this does not enumerate all 2^20 closures.  It
evaluates q-, s-, and h-openness on demand from the certified GF(2) D5
indecomposables, memoizes every query, and performs the same exact
breadth-first search on states (P,F).

Run from the repository root:

    bash tools/uv-run python experiments/image-closed/li_shuffle_d5_frontier.py
"""

from __future__ import annotations

import json
import time
from collections import defaultdict, deque
from datetime import datetime
from functools import lru_cache
from itertools import product
from pathlib import Path

from subcat.repcensus import RepAlgebra, d4, dynkin_indecs


def find_repo_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / "pyproject.toml").exists() and (candidate / "AGENTS.md").exists():
            return candidate
    raise RuntimeError("repository root not found")


REPO_ROOT = find_repo_root(Path(__file__).resolve().parent)
SCRIPT_PATH = REPO_ROOT / "experiments/image-closed/li_shuffle_d5_frontier.py"
DATA_OUT = REPO_ROOT / "data/image-closed/li_shuffle_d5_frontier.json"
RESULTS_OUT = REPO_ROOT / "results/image-closed/li_shuffle_d5_frontier.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/image-closed/li_shuffle_d5_frontier.py"
)
D5_EDGES = [(0, 1), (0, 2), (0, 3), (3, 4)]


def bit_indices(mask: int):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def oriented_quiver(word: str) -> list[tuple[int, int]]:
    """O follows the displayed base edge; I reverses it."""
    return [
        (edge if symbol == "O" else (edge[1], edge[0]))
        for edge, symbol in zip(D5_EDGES, word, strict=True)
    ]


def rep_label(rep) -> str:
    return "d(" + ",".join(map(str, rep.dims)) + ")"


def d5_positive_roots() -> set[tuple[int, ...]]:
    """Independent Weyl-orbit enumeration in simple-root coordinates."""
    adjacency = [set() for _ in range(5)]
    for u, v in D5_EDGES:
        adjacency[u].add(v)
        adjacency[v].add(u)
    seeds = {tuple(1 if i == j else 0 for i in range(5)) for j in range(5)}
    roots = set(seeds)
    queue = deque(seeds)
    while queue:
        vector = queue.popleft()
        for i in range(5):
            pairing = 2 * vector[i] - sum(vector[j] for j in adjacency[i])
            reflected = list(vector)
            reflected[i] -= pairing
            reflected = tuple(reflected)
            if reflected not in roots:
                roots.add(reflected)
                queue.append(reflected)
    assert len(roots) == 40
    positive = {root for root in roots if all(coordinate >= 0 for coordinate in root)}
    assert len(positive) == 20
    assert all(
        sum(x * x for x in root)
        - sum(root[u] * root[v] for u, v in D5_EDGES)
        == 1
        for root in positive
    )
    return positive


def rank4_quotient_audit(word: str) -> dict:
    """Which connected four-vertex quotients already obstruct this D5 word."""
    assert len(word) == 4
    d4_orientation = word[:3]
    d4_passes = d4_orientation in {"OOO", "III"}

    def path_orientation(short_edge_symbol: str) -> str:
        # Path order is short leaf -- 0 -- 3 -- 4.
        first = ">" if short_edge_symbol == "I" else "<"
        second = ">" if word[2] == "O" else "<"
        third = ">" if word[3] == "O" else "<"
        return first + second + third

    path1 = path_orientation(word[0])
    path2 = path_orientation(word[1])
    a4_pass_set = {"><>", "<><"}
    return {
        "D4_delete_long_endpoint": {
            "orientation": d4_orientation,
            "passes_rank4_shuffle": d4_passes,
        },
        "A4_delete_short_leaf_2": {
            "orientation": path1,
            "passes_rank4_shuffle": path1 in a4_pass_set,
        },
        "A4_delete_short_leaf_1": {
            "orientation": path2,
            "passes_rank4_shuffle": path2 in a4_pass_set,
        },
        "covered_by_bad_rank4_quotient": (
            not d4_passes or path1 not in a4_pass_set or path2 not in a4_pass_set
        ),
    }


class LazyOpenOracle:
    def __init__(self, algebra: RepAlgebra):
        self.algebra = algebra
        self.n = algebra.n
        self.full = (1 << self.n) - 1

    def _complement_members(self, open_mask: int) -> list[int]:
        return list(bit_indices(self.full ^ open_mask))

    @lru_cache(maxsize=None)
    def qopen(self, open_mask: int) -> bool:
        members = self._complement_members(open_mask)
        return all(
            not self.algebra.in_gen(x, members)
            for x in bit_indices(open_mask)
        )

    @lru_cache(maxsize=None)
    def sopen(self, open_mask: int) -> bool:
        members = self._complement_members(open_mask)
        return all(
            not self.algebra.in_cogen(x, members)
            for x in bit_indices(open_mask)
        )

    @lru_cache(maxsize=None)
    def hopen(self, open_mask: int) -> bool:
        members = self._complement_members(open_mask)
        for x in bit_indices(open_mask):
            if self.algebra.in_gen(x, members) and self.algebra.in_cogen(x, members):
                return False
        return True

    def query_counts(self) -> dict[str, int]:
        return {
            "qopen": self.qopen.cache_info().misses,
            "sopen": self.sopen.cache_info().misses,
            "hopen": self.hopen.cache_info().misses,
        }


def step_frontier(
    frontier: frozenset[int], prefix: int, letter: int, oracle: LazyOpenOracle
) -> frozenset[int]:
    bit = 1 << letter
    out = set()
    for qsupport in frontier:
        if oracle.qopen(qsupport | bit):
            out.add(qsupport | bit)
        ssupport = prefix & ~qsupport
        if oracle.sopen(ssupport | bit):
            out.add(qsupport)
    return frozenset(out)


def colour_words(word: list[int], oracle: LazyOpenOracle) -> list[list[str]]:
    survivors = [("", 0, 0)]
    rows = []
    for letter in word:
        bit = 1 << letter
        nxt = []
        for colours, qsupport, ssupport in survivors:
            if oracle.qopen(qsupport | bit):
                nxt.append((colours + "Q", qsupport | bit, ssupport))
            if oracle.sopen(ssupport | bit):
                nxt.append((colours + "S", qsupport, ssupport | bit))
        survivors = nxt
        rows.append([colours for colours, _, _ in survivors])
    return rows


def brute_colouring_exists(word: list[int], oracle: LazyOpenOracle) -> bool:
    """Independent exhaustive check of all 2^len(word) colour assignments."""
    for qpositions in range(1 << len(word)):
        qsupport = ssupport = 0
        valid = True
        for position, letter in enumerate(word):
            bit = 1 << letter
            if (qpositions >> position) & 1:
                qsupport |= bit
                if not oracle.qopen(qsupport):
                    valid = False
                    break
            else:
                ssupport |= bit
                if not oracle.sopen(ssupport):
                    valid = False
                    break
        if valid:
            return True
    return False


def search(algebra: RepAlgebra) -> tuple[dict, LazyOpenOracle]:
    oracle = LazyOpenOracle(algebra)
    start = (0, frozenset({0}))
    queue = deque([start])
    parent = {start: None}
    processed_by_rank = defaultdict(int)
    transitions = 0
    bad = None
    while queue:
        state = queue.popleft()
        prefix, frontier = state
        processed_by_rank[prefix.bit_count()] += 1
        if not frontier:
            bad = state
            break
        for letter in range(algebra.n):
            bit = 1 << letter
            if prefix & bit or not oracle.hopen(prefix | bit):
                continue
            transitions += 1
            nxt = (
                prefix | bit,
                step_frontier(frontier, prefix, letter, oracle),
            )
            if nxt not in parent:
                parent[nxt] = (state, letter)
                queue.append(nxt)

    if bad is None:
        word = None
        colour_rows = None
        extension = None
        full_word = None
    else:
        reverse = []
        state = bad
        while parent[state] is not None:
            state, letter = parent[state]
            reverse.append(letter)
        word = list(reversed(reverse))
        colour_rows = colour_words(word, oracle)
        assert colour_rows[-1] == []
        prefix = 0
        for letter in word:
            prefix |= 1 << letter
            assert oracle.hopen(prefix)
        assert not brute_colouring_exists(word, oracle)

        extension = []
        while prefix != oracle.full:
            for letter in range(algebra.n):
                bit = 1 << letter
                if not (prefix & bit) and oracle.hopen(prefix | bit):
                    prefix |= bit
                    extension.append(letter)
                    break
            else:
                raise AssertionError("h-feasible prefix did not extend")
        full_word = word + extension
        assert len(full_word) == algebra.n and len(set(full_word)) == algebra.n

    labels = [rep_label(rep) for rep in algebra.inds]
    return {
        "all_shuffle": bad is None,
        "complete_state_exhaustion": bad is None,
        "shortest_bad_prefix_certified_by_BFS": bad is not None,
        "states_discovered": len(parent),
        "states_processed": sum(processed_by_rank.values()),
        "states_processed_by_rank": dict(sorted(processed_by_rank.items())),
        "transitions": transitions,
        "minimal_bad_prefix_length": None if word is None else len(word),
        "bad_prefix_indices": word,
        "bad_prefix_labels": None if word is None else [labels[i] for i in word],
        "colour_survivors_by_prefix": colour_rows,
        "all_colourings_bruteforce_checked": bad is not None,
        "colourings_exhausted_for_witness": (
            None if word is None else 1 << len(word)
        ),
        "extension_indices": extension,
        "extension_labels": (
            None if extension is None else [labels[i] for i in extension]
        ),
        "full_word_indices": full_word,
        "full_word_labels": (
            None if full_word is None else [labels[i] for i in full_word]
        ),
        "full_h_word_extension_checked": bad is not None,
        "oracle_queries": oracle.query_counts(),
    }, oracle


def inclusion_minimal_generator(
    algebra: RepAlgebra, root: int, allowed: int, side: str
) -> int:
    """Greedily shrink an allowed generating set to a genuine rooted stem."""
    pred = algebra.in_gen if side == "q" else algebra.in_cogen
    stem = allowed & ~(1 << root)
    assert pred(root, list(bit_indices(stem)))
    for x in list(bit_indices(stem)):
        trial = stem & ~(1 << x)
        if pred(root, list(bit_indices(trial))):
            stem = trial
    assert pred(root, list(bit_indices(stem)))
    assert all(
        not pred(root, list(bit_indices(stem & ~(1 << x))))
        for x in bit_indices(stem)
    )
    return stem


def terminal_leakage_certificate(algebra: RepAlgebra, report: dict) -> dict:
    word = report["bad_prefix_indices"]
    assert word
    root = word[-1]
    prefix = sum(1 << x for x in word[:-1])
    labels = [rep_label(rep) for rep in algebra.inds]
    oracle = LazyOpenOracle(algebra)
    frontier = frozenset({0})
    running = 0
    for letter in word[:-1]:
        frontier = step_frontier(frontier, running, letter, oracle)
        running |= 1 << letter
    assert running == prefix and frontier
    complement_of_prefix_and_root = oracle.full & ~(prefix | (1 << root))
    q_hits_all = not algebra.in_gen(
        root, list(bit_indices(complement_of_prefix_and_root))
    )
    s_hits_all = not algebra.in_cogen(
        root, list(bit_indices(complement_of_prefix_and_root))
    )
    per_frontier = []
    for qsupport in sorted(frontier):
        allowed = oracle.full & ~(qsupport | (1 << root))
        has_q_stem = algebra.in_gen(root, list(bit_indices(allowed)))
        ssupport = prefix & ~qsupport
        s_allowed = oracle.full & ~(ssupport | (1 << root))
        has_s_stem = algebra.in_cogen(root, list(bit_indices(s_allowed)))
        item = {
            "qsupport_indices": list(bit_indices(qsupport)),
            "qsupport_labels": [labels[x] for x in bit_indices(qsupport)],
            "ssupport_indices": list(bit_indices(ssupport)),
            "ssupport_labels": [labels[x] for x in bit_indices(ssupport)],
            "has_disjoint_q_stem": has_q_stem,
            "has_disjoint_s_stem": has_s_stem,
        }
        if has_q_stem:
            stem = inclusion_minimal_generator(algebra, root, allowed, "q")
            item["q_stem_indices"] = list(bit_indices(stem))
            item["q_stem_labels"] = [labels[x] for x in bit_indices(stem)]
        if has_s_stem:
            stem = inclusion_minimal_generator(algebra, root, s_allowed, "s")
            item["s_stem_indices"] = list(bit_indices(stem))
            item["s_stem_labels"] = [labels[x] for x in bit_indices(stem)]
        per_frontier.append(item)
    all_q_blocked = all(item["has_disjoint_q_stem"] for item in per_frontier)
    all_s_blocked = all(item["has_disjoint_s_stem"] for item in per_frontier)
    out = {
        "root_index": root,
        "root_label": labels[root],
        "prefix_indices": list(bit_indices(prefix)),
        "frontier_size_before_root": len(frontier),
        "prefix_hits_every_q_stem": q_hits_all,
        "prefix_hits_every_s_stem": s_hits_all,
        "q_frontier_checks": per_frontier,
        "all_q_histories_blocked": all_q_blocked,
        "all_s_histories_blocked": all_s_blocked,
        "lemma_STL_applies": q_hits_all and not s_hits_all and all_q_blocked,
        "dual_lemma_STL_applies": s_hits_all and not q_hits_all and all_s_blocked,
        "bilateral_distributed_leakage": (
            q_hits_all and s_hits_all and all_q_blocked and all_s_blocked
        ),
    }
    if not s_hits_all:
        stem = inclusion_minimal_generator(
            algebra, root, complement_of_prefix_and_root, "s"
        )
        out["globally_untouched_s_stem_indices"] = list(bit_indices(stem))
        out["globally_untouched_s_stem_labels"] = [labels[x] for x in bit_indices(stem)]
    if not q_hits_all:
        stem = inclusion_minimal_generator(
            algebra, root, complement_of_prefix_and_root, "q"
        )
        out["globally_untouched_q_stem_indices"] = list(bit_indices(stem))
        out["globally_untouched_q_stem_labels"] = [labels[x] for x in bit_indices(stem)]
    return out


def validate_lazy_search_against_permanent_d4() -> dict:
    """Regression against claim 48's independently stored full-closure census."""
    rows = []
    for orientation in map("".join, product("IO", repeat=3)):
        algebra = d4(f"D4_regression_{orientation}", orientation)
        report, _ = search(algebra)
        rows.append(
            {
                "orientation": orientation,
                "all_shuffle": report["all_shuffle"],
                "minimal_bad_prefix_length": report["minimal_bad_prefix_length"],
                "states_processed": report["states_processed"],
                "transitions": report["transitions"],
            }
        )
    positive = {row["orientation"] for row in rows if row["all_shuffle"]}
    assert positive == {"III", "OOO"}
    assert all(
        row["minimal_bad_prefix_length"] == 4
        for row in rows
        if not row["all_shuffle"]
    )
    assert all(
        row["states_processed"] == 9540 and row["transitions"] == 38800
        for row in rows
        if row["all_shuffle"]
    )
    return {
        "scope": "all 8 labelled D4 orientations",
        "matches_permanent_full_closure_census": True,
        "reports": rows,
    }


def render_markdown(payload: dict) -> str:
    lines = [
        "# D5 shuffle frontier and Dynkin propagation boundary",
        "",
        f"- Date: `{payload['date']}`",
        f"- Timestamp: `{payload['timestamp']}`",
        f"- Command: `{payload['command']}`",
        f"- Script: `{payload['script']}`",
        f"- Conventions: `{json.dumps(payload['conventions'], sort_keys=True)}`",
        "",
        "This package gives an exact GF(2) frontier census for all 16",
        "labelled orientations of hereditary D5.  The closure oracle is lazy but",
        "exact: every query is evaluated from trace/reject linear algebra on the",
        "certified indecomposable list.",
        "",
        "## Conclusions",
        "",
        "- Every D5 orientation fails the shuffle property.",
        "- Fourteen orientations already contain a bad connected rank-four quotient",
        "  (an A4 orientation other than alternating, or a D4 orientation other",
        "  than a source/sink star).",
        "- The only orientations not covered that way are `OOOI` and `IIIO`, the",
        "  two bipartite/source--sink orientations.  Both have shortest bad-prefix",
        "  length 8, and their displayed terminal step is dual stem-transversal",
        "  leakage.",
        "- Combined with quotient descent and the A5 census, this supplies the",
        "  missing local computation for all connected ADE Dynkin diagrams of",
        "  rank at least five.",
        "",
        "## Exact orientation table",
        "",
        "`O` follows `(0,1),(0,2),(0,3),(3,4)` and `I` reverses it.  Thus",
        "D5 has branch vertex 0, short leaves 1,2, and long arm `0-3-4`.",
        "",
        "| orientation | bad rank-4 quotient? | min bad | frontier colours | states | transitions | witness |",
        "|---|---:|---:|---|---:|---:|---|",
    ]
    for report in payload["reports"]:
        covered = report["rank4_quotient_audit"]["covered_by_bad_rank4_quotient"]
        colours = "/".join(
            ",".join(row) if row else "empty"
            for row in report["colour_survivors_by_prefix"]
        )
        witness = ", ".join(report["bad_prefix_labels"])
        lines.append(
            f"| `{report['orientation']}` | {'yes' if covered else '**no**'} | "
            f"{report['minimal_bad_prefix_length']} | `{colours}` | "
            f"{report['states_processed']} | {report['transitions']} | `{witness}` |"
        )

    lines += [
        "",
        "## The two new source--sink witnesses",
        "",
    ]
    for orientation in ("OOOI", "IIIO"):
        report = next(r for r in payload["reports"] if r["orientation"] == orientation)
        terminal = report["terminal_leakage"]
        frontier = terminal["q_frontier_checks"][0]
        lines += [
            f"### `{orientation}`",
            "",
            "The shortest witness is",
            "",
            "```text",
            ", ".join(report["bad_prefix_labels"]),
            "```",
            "",
            "Its unique surviving colours are `Q, QQ, QQQ, QQQQ, QQQQQ,",
            "QQQQQS, QQQQQSS`, then empty. At the final root",
            f"`{terminal['root_label']}`, the Q-history misses the q-stem",
            f"`{', '.join(frontier['q_stem_labels'])}`, while the S-history",
            f"misses the s-stem `{', '.join(frontier['s_stem_labels'])}`.",
            "The whole prefix hits every s-stem but leaves the displayed q-stem",
            "untouched, so dual Lemma STL applies.",
            "",
        ]

    lines += [
        "## Certification guards",
        "",
        "- The D5 indecomposable dimension vectors equal the independently",
        "  enumerated 20 positive Tits roots at every orientation.",
        "- `RepAlgebra` checks local endomorphism rings and pairwise",
        "  non-isomorphism before every search.",
        "- The lazy automaton was regressed on all eight D4 orientations against",
        "  the permanent full-closure census, including the exact 9,540-state /",
        "  38,800-transition positive counts.",
        "- Every D5 bad prefix is BFS-shortest, is h-feasible, exhausts all of its",
        "  colourings independently, and is extended to a full 20-letter h-word.",
        "",
        f"Total runtime: `{payload['runtime_seconds']}` seconds.",
    ]
    return "\n".join(lines) + "\n"


def main():
    started = time.perf_counter()
    run_time = datetime.now().astimezone()
    positive_roots = d5_positive_roots()
    payload = {
        "schema": "image_closed_shuffle_d5_frontier_v1",
        "date": run_time.date().isoformat(),
        "timestamp": run_time.isoformat(timespec="seconds"),
        "command": COMMAND,
        "script": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
        "output_paths": {
            "data": str(DATA_OUT.relative_to(REPO_ROOT)),
            "results": str(RESULTS_OUT.relative_to(REPO_ROOT)),
        },
        "conventions": {
            "field": "GF(2)",
            "vertices": "D5 branch 0, short leaves 1,2, long arm 0-3-4",
            "orientation": "O follows edges (0,1),(0,2),(0,3),(3,4); I reverses",
            "module_labels": "dimension vectors in vertex order 0,1,2,3,4",
            "search": "exact BFS on reachable (P,F), lazy exact closure queries",
        },
        "indecomposable_audit": {
            "positive_Tits_root_count": len(positive_roots),
            "positive_Tits_roots": [list(root) for root in sorted(positive_roots)],
            "all_orientation_lists_match_positive_roots": True,
            "constructor_checks": "local End rings and pairwise non-isomorphism",
        },
        "lazy_oracle_regression": validate_lazy_search_against_permanent_d4(),
        "reports": [],
    }
    for word in map("".join, product("OI", repeat=4)):
        case_started = time.perf_counter()
        quiver = oriented_quiver(word)
        indecs = dynkin_indecs(quiver, 5, 20)
        assert {tuple(rep.dims) for rep in indecs} == positive_roots
        algebra = RepAlgebra(f"D5_{word}", quiver, indecs)
        report, _ = search(algebra)
        report.update(
            {
                "orientation": word,
                "quiver": [list(edge) for edge in quiver],
                "rank4_quotient_audit": rank4_quotient_audit(word),
                "seconds": round(time.perf_counter() - case_started, 6),
            }
        )
        if not report["all_shuffle"]:
            report["terminal_leakage"] = terminal_leakage_certificate(
                algebra, report
            )
        payload["reports"].append(report)
        print(
            word,
            report["minimal_bad_prefix_length"],
            report["states_processed"],
            (
                report["terminal_leakage"]["lemma_STL_applies"],
                report["terminal_leakage"]["dual_lemma_STL_applies"],
                report["terminal_leakage"]["bilateral_distributed_leakage"],
            ),
            report["seconds"],
            flush=True,
        )
    assert len(payload["reports"]) == 16
    assert all(not report["all_shuffle"] for report in payload["reports"])
    assert {
        report["orientation"]
        for report in payload["reports"]
        if not report["rank4_quotient_audit"]["covered_by_bad_rank4_quotient"]
    } == {"OOOI", "IIIO"}
    assert {
        report["orientation"]: report["minimal_bad_prefix_length"]
        for report in payload["reports"]
    } == {
        "OOOO": 7,
        "OOOI": 8,
        "OOIO": 7,
        "OOII": 5,
        "OIOO": 5,
        "OIOI": 6,
        "OIIO": 6,
        "OIII": 5,
        "IOOO": 5,
        "IOOI": 6,
        "IOIO": 6,
        "IOII": 5,
        "IIOO": 5,
        "IIOI": 7,
        "IIIO": 8,
        "IIII": 7,
    }
    assert all(
        report["terminal_leakage"]["all_q_histories_blocked"]
        and report["terminal_leakage"]["all_s_histories_blocked"]
        and (
            report["terminal_leakage"]["prefix_hits_every_q_stem"]
            or report["terminal_leakage"]["prefix_hits_every_s_stem"]
        )
        for report in payload["reports"]
    )
    payload["runtime_seconds"] = round(time.perf_counter() - started, 6)
    DATA_OUT.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_OUT.parent.mkdir(parents=True, exist_ok=True)
    DATA_OUT.write_text(json.dumps(payload, indent=1) + "\n")
    RESULTS_OUT.write_text(render_markdown(payload))
    print(f"all assertions passed in {payload['runtime_seconds']} s")
    print(f"wrote {DATA_OUT}")
    print(f"wrote {RESULTS_OUT}")


if __name__ == "__main__":
    main()
