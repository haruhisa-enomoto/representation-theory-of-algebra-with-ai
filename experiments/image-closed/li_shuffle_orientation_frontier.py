#!/usr/bin/env python3
"""Exact shuffle-frontier census for hereditary A4, D4, and A5.

Prospective permanent location:
    experiments/image-closed/li_shuffle_orientation_frontier.py

The script recomputes q/s/h from first-principles GF(2) representation data
and explores the deterministic shuffle-frontier automaton exactly.  When run
from this scratch location it redirects its JSON/Markdown outputs beside the
draft, so preparing and testing it cannot modify permanent experiment paths.

Prospective usage from the repository root:
    bash tools/uv-run python experiments/image-closed/li_shuffle_orientation_frontier.py
"""

from __future__ import annotations

import json
import time
from collections import defaultdict, deque
from datetime import datetime
from itertools import product
from pathlib import Path

from subcat.gf2rep import GenCogenEngine, build_type_a
from subcat.repcensus import d4


def find_repo_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / "pyproject.toml").exists() and (candidate / "AGENTS.md").exists():
            return candidate
    raise RuntimeError("repository root not found")


REPO_ROOT = find_repo_root(Path(__file__).resolve().parent)

# Prospective permanent paths requested for the durable experiment package.
SCRIPT_PATH = REPO_ROOT / "experiments/image-closed/li_shuffle_orientation_frontier.py"
DATA_OUT = REPO_ROOT / "data/image-closed/li_shuffle_orientation_frontier.json"
RESULTS_OUT = REPO_ROOT / "results/image-closed/li_shuffle_orientation_frontier.md"

COMMAND = (
    "bash tools/uv-run python "
    "experiments/image-closed/li_shuffle_orientation_frontier.py"
)
CONVENTIONS = (
    "GF(2); left quiver representations; q(T)=ind Gen(add T), "
    "s(T)=ind Cogen(add T), h(T)=q(T) intersect s(T); a build-up support "
    "P is g-open iff its complement is g-closed; a shuffle colouring uses Q "
    "when the Q-coloured support remains q-open and S when the S-coloured "
    "support remains s-open. A-type orientation symbol '>' on edge v means "
    "v->v+1; for D4, hub=0 and I/O means leaf->hub/hub->leaf. Frontier BFS "
    "is exact on states (P,F), where F is the set of Q-supports of all "
    "surviving colourings; empty F is a non-shuffle prefix."
)

DRAFT_MODE = Path(__file__).resolve() != SCRIPT_PATH.resolve()
if DRAFT_MODE:
    ACTUAL_DATA_OUT = Path(__file__).with_suffix(".json")
    ACTUAL_RESULTS_OUT = Path(__file__).with_suffix(".md")
    EXECUTED_COMMAND = (
        "bash tools/uv-run python "
        ".research-scratch/image-closed/shuffle-probe/"
        "li_shuffle_orientation_frontier.py"
    )
else:
    ACTUAL_DATA_OUT = DATA_OUT
    ACTUAL_RESULTS_OUT = RESULTS_OUT
    EXECUTED_COMMAND = COMMAND


def bits(mask: int) -> list[int]:
    return [i for i in range(mask.bit_length()) if (mask >> i) & 1]


def arrows_from_word(word: str) -> list[tuple[int, int]]:
    return [
        ((v, v + 1) if symbol == ">" else (v + 1, v))
        for v, symbol in enumerate(word)
    ]


def quiver_text(arrows: list[tuple[int, int]]) -> str:
    return ", ".join(f"{source}->{target}" for source, target in arrows)


def a_instance(rank: int, orientation: str) -> dict:
    arrows = arrows_from_word(orientation)
    case = build_type_a(f"A{rank}_{orientation}", rank, arrows)
    engine = GenCogenEngine(case)
    assert engine.relations_hold()
    q, s, h = engine.closures()
    n = engine.n
    return {
        "case": case["name"],
        "orientation": orientation,
        "quiver": arrows,
        "names": [rep.name for rep in engine.inds],
        "lq": {mask for mask in range(1 << n) if q[mask] == mask},
        "ls": {mask for mask in range(1 << n) if s[mask] == mask},
        "li": {mask for mask in range(1 << n) if h[mask] == mask},
    }


def d4_instance(orientation: str) -> dict:
    algebra = d4(f"D4_{orientation}", orientation)
    lq, ls, li = algebra.scan()
    return {
        "case": algebra.name,
        "orientation": orientation,
        "quiver": list(algebra.quiver),
        "names": [rep.name for rep in algebra.inds],
        "lq": set(lq),
        "ls": set(ls),
        "li": set(li),
    }


def open_masks(n: int, closed: set[int]) -> list[bool]:
    full = (1 << n) - 1
    return [(full & ~support) in closed for support in range(1 << n)]


def step_frontier(
    frontier: frozenset[int],
    prefix: int,
    letter: int,
    qopen: list[bool],
    sopen: list[bool],
) -> frozenset[int]:
    letter_bit = 1 << letter
    next_frontier = set()
    for qsupport in frontier:
        if qopen[qsupport | letter_bit]:
            next_frontier.add(qsupport | letter_bit)
        ssupport = prefix & ~qsupport
        if sopen[ssupport | letter_bit]:
            next_frontier.add(qsupport)
    return frozenset(next_frontier)


def colouring_frontiers(
    word: list[int], qopen: list[bool], sopen: list[bool]
) -> list[list[str]]:
    survivors = [("", 0, 0)]
    rows = []
    for letter in word:
        letter_bit = 1 << letter
        next_survivors = []
        for colours, qsupport, ssupport in survivors:
            if qopen[qsupport | letter_bit]:
                next_survivors.append(
                    (colours + "Q", qsupport | letter_bit, ssupport)
                )
            if sopen[ssupport | letter_bit]:
                next_survivors.append(
                    (colours + "S", qsupport, ssupport | letter_bit)
                )
        rows.append([colours for colours, _, _ in next_survivors])
        survivors = next_survivors
    return rows


def brute_colouring_exists(
    word: list[int], qopen: list[bool], sopen: list[bool]
) -> bool:
    for qpositions in range(1 << len(word)):
        qsupport = ssupport = 0
        valid = True
        for position, letter in enumerate(word):
            letter_bit = 1 << letter
            if (qpositions >> position) & 1:
                qsupport |= letter_bit
                if not qopen[qsupport]:
                    valid = False
                    break
            else:
                ssupport |= letter_bit
                if not sopen[ssupport]:
                    valid = False
                    break
        if valid:
            return True
    return False


def exact_frontier_search(instance: dict) -> dict:
    names = instance["names"]
    n = len(names)
    full = (1 << n) - 1
    qopen = open_masks(n, instance["lq"])
    sopen = open_masks(n, instance["ls"])
    hopen = open_masks(n, instance["li"])

    start = (0, frozenset({0}))
    queue = deque([start])
    parent: dict[
        tuple[int, frozenset[int]],
        tuple[tuple[int, frozenset[int]], int] | None,
    ] = {start: None}
    processed_by_rank: dict[int, int] = defaultdict(int)
    processed_states = transitions = 0
    max_frontier = 1
    bad_state = None

    while queue:
        state = queue.popleft()
        prefix, frontier = state
        processed_states += 1
        processed_by_rank[prefix.bit_count()] += 1
        max_frontier = max(max_frontier, len(frontier))
        if not frontier:
            bad_state = state
            break
        for letter in range(n):
            letter_bit = 1 << letter
            if prefix & letter_bit or not hopen[prefix | letter_bit]:
                continue
            transitions += 1
            next_state = (
                prefix | letter_bit,
                step_frontier(frontier, prefix, letter, qopen, sopen),
            )
            if next_state not in parent:
                parent[next_state] = (state, letter)
                queue.append(next_state)

    bad_word = None
    extension = None
    full_word = None
    colour_rows = None
    if bad_state is not None:
        reverse_word = []
        state = bad_state
        while parent[state] is not None:
            state, letter = parent[state]
            reverse_word.append(letter)
        bad_word = list(reversed(reverse_word))

        prefix = bad_state[0]
        extension = []
        while prefix != full:
            for letter in range(n):
                letter_bit = 1 << letter
                if not (prefix & letter_bit) and hopen[prefix | letter_bit]:
                    extension.append(letter)
                    prefix |= letter_bit
                    break
            else:
                raise AssertionError("h-feasible prefix did not extend")
        full_word = bad_word + extension
        colour_rows = colouring_frontiers(bad_word, qopen, sopen)

        # Certificate guards: every bad prefix is h-feasible, is genuinely
        # uncolourable, and the supplied extension is a full h-word.
        prefix = 0
        for letter in bad_word:
            prefix |= 1 << letter
            assert hopen[prefix]
        assert colour_rows[-1] == []
        assert not brute_colouring_exists(bad_word, qopen, sopen)
        assert len(set(full_word)) == n and len(full_word) == n
        prefix = 0
        for letter in full_word:
            prefix |= 1 << letter
            assert hopen[prefix]

    return {
        "all_shuffle": bad_state is None,
        "complete_state_exhaustion": bad_state is None,
        "search_mode": (
            "complete_reachable_state_exhaustion"
            if bad_state is None
            else "breadth_first_until_first_bad_prefix"
        ),
        "shortest_bad_prefix_certified": bad_state is not None,
        "witness_h_prefix_and_full_extension_checked": bad_state is not None,
        "witness_all_colourings_checked": bad_state is not None,
        "states_discovered": len(parent),
        "states_processed": processed_states,
        "states_processed_by_rank": dict(sorted(processed_by_rank.items())),
        "transitions_examined": transitions,
        "max_frontier_size": max_frontier,
        "minimal_bad_prefix_length": None if bad_word is None else len(bad_word),
        "bad_prefix_indices": bad_word,
        "bad_prefix_names": (
            None if bad_word is None else [names[index] for index in bad_word]
        ),
        "colour_survivors_by_prefix": colour_rows,
        "colourings_exhausted_for_witness": (
            None if bad_word is None else 1 << len(bad_word)
        ),
        "extension_indices": extension,
        "extension_names": (
            None if extension is None else [names[index] for index in extension]
        ),
        "full_word_indices": full_word,
        "full_word_names": (
            None if full_word is None else [names[index] for index in full_word]
        ),
    }


def analyze(instance: dict) -> dict:
    started = time.perf_counter()
    search = exact_frontier_search(instance)
    return {
        "case": instance["case"],
        "orientation": instance["orientation"],
        "quiver": [list(arrow) for arrow in instance["quiver"]],
        "quiver_text": quiver_text(instance["quiver"]),
        "n_ind": len(instance["names"]),
        "ind_names": instance["names"],
        "lattice_sizes": {
            "LQ": len(instance["lq"]),
            "LS": len(instance["ls"]),
            "LI": len(instance["li"]),
        },
        "search": search,
        "seconds": round(time.perf_counter() - started, 6),
    }


def closure_contains_root(closed: set[int], n: int, support: int, root: int) -> bool:
    root_bit = 1 << root
    # root lies in cl(support) exactly when every closed superset of support
    # contains root.
    return all(
        (support & ~closed_set) or (closed_set & root_bit)
        for closed_set in closed
    )


def minimal_stems(closed: set[int], n: int, root: int) -> list[int]:
    root_bit = 1 << root
    candidates = [
        support
        for support in range(1 << n)
        if not (support & root_bit)
        and closure_contains_root(closed, n, support, root)
    ]
    candidates.sort(key=lambda support: (support.bit_count(), support))
    kept = []
    for support in candidates:
        if not any(stem & ~support == 0 for stem in kept):
            kept.append(support)
    return kept


def stem_certificate(instance: dict, roots: list[str]) -> dict:
    names = instance["names"]
    n = len(names)
    name_to_index = {name: index for index, name in enumerate(names)}
    out = {}
    for root_name in roots:
        root = name_to_index[root_name]
        out[root_name] = {
            "q_stems": [
                [names[index] for index in bits(stem)]
                for stem in minimal_stems(instance["lq"], n, root)
            ],
            "s_stems": [
                [names[index] for index in bits(stem)]
                for stem in minimal_stems(instance["ls"], n, root)
            ],
        }
    return out


def reports_by_orientation(reports: list[dict]) -> dict[str, dict]:
    return {report["orientation"]: report for report in reports}


def assert_scope(
    a4_reports: list[dict], d4_reports: list[dict], a5_reports: list[dict]
) -> dict:
    assert len(a4_reports) == 8
    assert len(d4_reports) == 8
    assert len(a5_reports) == 16
    assert len({report["orientation"] for report in a4_reports}) == 8
    assert len({report["orientation"] for report in d4_reports}) == 8
    assert len({report["orientation"] for report in a5_reports}) == 16

    assert all(
        report["lattice_sizes"]["LQ"] == 120
        and report["lattice_sizes"]["LS"] == 120
        for report in a4_reports
    )
    assert all(
        report["lattice_sizes"]["LQ"] == 192
        and report["lattice_sizes"]["LS"] == 192
        for report in d4_reports
    )
    assert all(
        report["lattice_sizes"]["LQ"] == 720
        and report["lattice_sizes"]["LS"] == 720
        for report in a5_reports
    )

    a4_positive = {
        report["orientation"]
        for report in a4_reports
        if report["search"]["all_shuffle"]
    }
    d4_positive = {
        report["orientation"]
        for report in d4_reports
        if report["search"]["all_shuffle"]
    }
    a5_positive = {
        report["orientation"]
        for report in a5_reports
        if report["search"]["all_shuffle"]
    }
    assert a4_positive == {"><>", "<><"}
    assert d4_positive == {"III", "OOO"}
    assert a5_positive == set()

    for report in a4_reports + d4_reports + a5_reports:
        search = report["search"]
        if search["all_shuffle"]:
            assert search["complete_state_exhaustion"]
            assert not search["shortest_bad_prefix_certified"]
        else:
            assert search["shortest_bad_prefix_certified"]
            assert search["witness_h_prefix_and_full_extension_checked"]
            assert search["witness_all_colourings_checked"]

    assert all(
        report["search"]["minimal_bad_prefix_length"] == 4
        for report in a4_reports
        if not report["search"]["all_shuffle"]
    )
    assert all(
        report["search"]["minimal_bad_prefix_length"] == 4
        for report in d4_reports
        if not report["search"]["all_shuffle"]
    )
    expected_a5_lengths = {
        ">>>>": 4,
        ">>><": 4,
        ">><>": 4,
        ">><<": 5,
        "><>>": 4,
        "><><": 5,
        "><<>": 4,
        "><<<": 4,
        "<>>>": 4,
        "<>><": 4,
        "<><>": 5,
        "<><<": 4,
        "<<>>": 5,
        "<<><": 4,
        "<<<>": 4,
        "<<<<": 4,
    }
    for report in a5_reports:
        assert report["search"]["minimal_bad_prefix_length"] == (
            expected_a5_lengths[report["orientation"]]
        )

    a4 = reports_by_orientation(a4_reports)
    d4r = reports_by_orientation(d4_reports)
    a5 = reports_by_orientation(a5_reports)
    assert a4[">>>"]["search"]["bad_prefix_names"] == [
        "M[1,3]", "M[2,3]", "M[2,4]", "M[2,2]"
    ]
    assert a4[">>>"]["search"]["colour_survivors_by_prefix"] == [
        ["S"], ["SS"], ["SSQ"], []
    ]
    assert d4r["IIO"]["search"]["bad_prefix_names"] == [
        "M123", "H2", "M13", "M1"
    ]
    assert d4r["IIO"]["search"]["colour_survivors_by_prefix"] == [
        ["S"], ["SS"], ["SSQ", "SSS"], []
    ]
    assert a5["><><"]["search"]["bad_prefix_names"] == [
        "M[1,2]", "M[1,4]", "M[1,5]", "M[3,5]", "M[2,5]"
    ]

    # Positive cases are certified by complete state-graph exhaustion, with
    # deterministic regression counts.  Failure witnesses are certified by
    # the per-case guards in exact_frontier_search.
    for orientation in ("><>", "<><"):
        search = a4[orientation]["search"]
        assert search["complete_state_exhaustion"]
        assert search["states_processed"] == 3096
        assert search["transitions_examined"] == 10788
    for orientation in ("III", "OOO"):
        search = d4r[orientation]["search"]
        assert search["complete_state_exhaustion"]
        assert search["states_processed"] == 9540
        assert search["transitions_examined"] == 38800

    assert {
        report["orientation"]: report["lattice_sizes"]["LI"]
        for report in d4_reports
    } == {
        "III": 2816,
        "IIO": 2128,
        "IOI": 2128,
        "IOO": 2128,
        "OII": 2128,
        "OIO": 2128,
        "OOI": 2128,
        "OOO": 2816,
    }

    return {
        "A4_orientation_count": 8,
        "D4_orientation_count": 8,
        "A5_orientation_count": 16,
        "A4_positive_orientations": sorted(a4_positive),
        "D4_positive_orientations": sorted(d4_positive),
        "A5_positive_orientations": sorted(a5_positive),
        "all_failure_witnesses_bruteforce_checked": True,
        "all_failure_witnesses_extended_to_full_h_words": True,
        "positive_cases_complete_frontier_state_exhaustion": True,
    }


def format_word(names: list[str] | None) -> str:
    return "—" if names is None else ", ".join(names)


def render_markdown(payload: dict) -> str:
    lines = [
        "# Exact shuffle-frontier orientation census: A4, D4, A5",
        "",
        f"- Date: `{payload['date']}`",
        f"- Timestamp: `{payload['timestamp']}`",
        f"- Command: `{payload['command']}`",
        f"- Prospective permanent command: `{payload['prospective_command']}`",
        f"- Conventions: {payload['conventions']}",
        f"- Total runtime: `{payload['runtime_seconds']}` seconds",
        "",
        "## Conclusions",
        "",
        "- Among all 8 labelled A4 orientations, every L_I basic word is a "
        "shuffle exactly for the alternating orientations `><>` and `<><`. "
        "Every other orientation has a shortest non-shuffle prefix of length 4.",
        "- Among all 8 labelled D4 orientations, the property holds exactly "
        "for the source/sink stars `III` and `OOO`. Every mixed orientation "
        "has a shortest non-shuffle prefix of length 4.",
        "- All 16 labelled A5 orientations fail. Twelve first fail at length "
        "4; `>><<`, `><><`, `<><>`, and `<<>>` first fail at length 5. In "
        "particular, the alternating cases fail, so source/sink orientation "
        "is not a general hereditary criterion.",
        "",
        "Positive statements are exact exhaustion of the reachable frontier "
        "state graph. Every negative row includes a shortest BFS witness, an "
        "explicit extension to a full h-word, and an exhaustive brute-force "
        "check of all colourings of that witness.",
        "",
        "## Orientation results",
        "",
        "| Type | Orientation | Quiver | #LQ | #LS | #LI | Result | Min bad | "
        "Processed states | Discovered states | Transitions | Max frontier | "
        "Witness | Extension |",
        "|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|",
    ]
    for family in ("A4", "D4", "A5"):
        for report in payload["families"][family]["reports"]:
            search = report["search"]
            result = "all shuffle" if search["all_shuffle"] else "fails"
            min_bad = (
                "—" if search["minimal_bad_prefix_length"] is None
                else str(search["minimal_bad_prefix_length"])
            )
            lines.append(
                f"| {family} | `{report['orientation']}` | "
                f"`{report['quiver_text']}` | "
                f"{report['lattice_sizes']['LQ']} | "
                f"{report['lattice_sizes']['LS']} | "
                f"{report['lattice_sizes']['LI']} | {result} | {min_bad} | "
                f"{search['states_processed']} | {search['states_discovered']} | "
                f"{search['transitions_examined']} | {search['max_frontier_size']} | "
                f"{format_word(search['bad_prefix_names'])} | "
                f"{format_word(search['extension_names'])} |"
            )

    a4_certificate = payload["obstruction_certificates"]["A4_equioriented"]
    d4_certificate = payload["obstruction_certificates"]["D4_IIO"]
    lines += [
        "",
        "## Minimal equioriented A4 obstruction",
        "",
        "The five-letter prefix previously recorded in claim 45 shortens to "
        "the BFS-minimal four-letter prefix",
        "",
        f"`{format_word(a4_certificate['bad_prefix_names'])}`.",
        "",
        "Its colouring frontier is `S`, then `SS`, then `SSQ`, then empty. "
        "The relevant rooted-circuit stems are:",
        "",
        "```text",
        json.dumps(a4_certificate["stems"], indent=1),
        "```",
        "",
        "This is stem-transversal leakage: the global h-prefix removes every "
        "Q-blocker of the terminal module, but one necessary blocker was "
        "removed on the S-colour and is invisible to the Q-subword, while an "
        "S-blocker remains outside the prefix.",
        "",
        "## Representative mixed D4 obstruction",
        "",
        f"For `IIO`, the shortest prefix is "
        f"`{format_word(d4_certificate['bad_prefix_names'])}`. Its surviving "
        "frontiers are `S`, `SS`, `SSQ/SSS`, then empty. The relevant stems are:",
        "",
        "```text",
        json.dumps(d4_certificate["stems"], indent=1),
        "```",
        "",
        "## Verification guards",
        "",
        "```json",
        json.dumps(payload["assertions"], indent=1),
        "```",
    ]
    if payload["draft_mode"]:
        lines += [
            "",
            "Draft-mode note: this run redirected JSON and Markdown beside the "
            "scratch script. Copying the script to its prospective permanent "
            "location switches outputs to the prospective data/results paths.",
        ]
    return "\n".join(lines) + "\n"


def main() -> None:
    total_started = time.perf_counter()
    run_time = datetime.now().astimezone()
    print(__doc__)
    print(f"draft_mode={DRAFT_MODE}")
    print(f"conventions={CONVENTIONS}")

    a4_reports = []
    a4_instances = {}
    for orientation in map("".join, product("><", repeat=3)):
        case_started = time.perf_counter()
        instance = a_instance(4, orientation)
        a4_instances[orientation] = instance
        report = analyze(instance)
        report["seconds"] = round(time.perf_counter() - case_started, 6)
        a4_reports.append(report)
        print(
            f"A4 {orientation}: all_shuffle={report['search']['all_shuffle']} "
            f"min_bad={report['search']['minimal_bad_prefix_length']} "
            f"states={report['search']['states_processed']}"
        )

    d4_reports = []
    d4_instances = {}
    for orientation in map("".join, product("IO", repeat=3)):
        case_started = time.perf_counter()
        instance = d4_instance(orientation)
        d4_instances[orientation] = instance
        report = analyze(instance)
        report["seconds"] = round(time.perf_counter() - case_started, 6)
        d4_reports.append(report)
        print(
            f"D4 {orientation}: all_shuffle={report['search']['all_shuffle']} "
            f"min_bad={report['search']['minimal_bad_prefix_length']} "
            f"states={report['search']['states_processed']}"
        )

    a5_reports = []
    for orientation in map("".join, product("><", repeat=4)):
        case_started = time.perf_counter()
        instance = a_instance(5, orientation)
        report = analyze(instance)
        report["seconds"] = round(time.perf_counter() - case_started, 6)
        a5_reports.append(report)
        print(
            f"A5 {orientation}: all_shuffle={report['search']['all_shuffle']} "
            f"min_bad={report['search']['minimal_bad_prefix_length']} "
            f"states={report['search']['states_processed']}"
        )

    assertions = assert_scope(a4_reports, d4_reports, a5_reports)
    a4_by_orientation = reports_by_orientation(a4_reports)
    d4_by_orientation = reports_by_orientation(d4_reports)
    a4_bad = a4_by_orientation[">>>"]["search"]
    d4_bad = d4_by_orientation["IIO"]["search"]

    a4_stems = stem_certificate(
        a4_instances[">>>"],
        ["M[1,3]", "M[2,3]", "M[2,4]", "M[2,2]"],
    )
    d4_stems = stem_certificate(
        d4_instances["IIO"], ["M123", "H2", "M13", "M1"]
    )
    assert a4_stems == {
        "M[1,3]": {"q_stems": [["M[1,4]"]], "s_stems": []},
        "M[2,3]": {
            "q_stems": [["M[2,4]"]],
            "s_stems": [["M[1,3]"]],
        },
        "M[2,4]": {"q_stems": [], "s_stems": [["M[1,4]"]]},
        "M[2,2]": {
            "q_stems": [["M[2,3]"], ["M[2,4]"]],
            "s_stems": [["M[1,2]"]],
        },
    }
    assert d4_stems["M1"] == {
        "q_stems": [["M13"], ["H2"]],
        "s_stems": [["M12"]],
    }
    assertions["A4_stem_certificate_exact"] = True
    assertions["D4_IIO_stem_certificate_exact"] = True

    payload = {
        "schema": "image_closed_shuffle_orientation_frontier_v1",
        "date": run_time.date().isoformat(),
        "timestamp": run_time.isoformat(timespec="seconds"),
        "command": EXECUTED_COMMAND,
        "prospective_command": COMMAND,
        "conventions": CONVENTIONS,
        "draft_mode": DRAFT_MODE,
        "prospective_paths": {
            "script": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
            "data": str(DATA_OUT.relative_to(REPO_ROOT)),
            "results": str(RESULTS_OUT.relative_to(REPO_ROOT)),
        },
        "actual_output_paths": {
            "data": str(ACTUAL_DATA_OUT.relative_to(REPO_ROOT)),
            "results": str(ACTUAL_RESULTS_OUT.relative_to(REPO_ROOT)),
        },
        "families": {
            "A4": {
                "orientation_convention": "> on edge v means v->v+1",
                "reports": a4_reports,
            },
            "D4": {
                "orientation_convention": "I=leaf->hub, O=hub->leaf",
                "reports": d4_reports,
            },
            "A5": {
                "orientation_convention": "> on edge v means v->v+1",
                "reports": a5_reports,
            },
        },
        "obstruction_certificates": {
            "A4_equioriented": {
                "orientation": ">>>",
                "bad_prefix_indices": a4_bad["bad_prefix_indices"],
                "bad_prefix_names": a4_bad["bad_prefix_names"],
                "colour_survivors_by_prefix": a4_bad[
                    "colour_survivors_by_prefix"
                ],
                "extension_indices": a4_bad["extension_indices"],
                "extension_names": a4_bad["extension_names"],
                "stems": a4_stems,
            },
            "D4_IIO": {
                "orientation": "IIO",
                "bad_prefix_indices": d4_bad["bad_prefix_indices"],
                "bad_prefix_names": d4_bad["bad_prefix_names"],
                "colour_survivors_by_prefix": d4_bad[
                    "colour_survivors_by_prefix"
                ],
                "extension_indices": d4_bad["extension_indices"],
                "extension_names": d4_bad["extension_names"],
                "stems": d4_stems,
            },
        },
        "assertions": assertions,
        "runtime_seconds": round(time.perf_counter() - total_started, 6),
    }

    ACTUAL_DATA_OUT.parent.mkdir(parents=True, exist_ok=True)
    ACTUAL_RESULTS_OUT.parent.mkdir(parents=True, exist_ok=True)
    ACTUAL_DATA_OUT.write_text(json.dumps(payload, indent=1) + "\n")
    ACTUAL_RESULTS_OUT.write_text(render_markdown(payload))
    print(f"all assertions passed; runtime={payload['runtime_seconds']} seconds")
    print(f"wrote {ACTUAL_DATA_OUT}")
    print(f"wrote {ACTUAL_RESULTS_OUT}")


if __name__ == "__main__":
    main()
