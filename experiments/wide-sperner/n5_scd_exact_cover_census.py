"""Exact rank-5 SCD certificates on the existing n=5 string corpus.

Let P be a bounded graded rank-5 poset with Whitney vector
    (1, a, b, b, a, 1),  b >= a.
Then P has a symmetric chain decomposition exactly when the rank-2--rank-3
cover graph has a perfect matching with a marked set of a matching edges
which extend, vertex-disjointly, to saturated paths

    rank 1 -> rank 2 -> rank 3 -> rank 4

covering all of ranks 1 and 4.  The unmarked b-a matching edges are the
rank-2--rank-3 short chains.  Equivalently, the four nontrivial ranks admit
an exact cover by a long blocks and b-a short blocks of these two forms.

The compact binary feasibility model has variables
  m_yz : the perfect rank-2--rank-3 matching,
  h_yz : its marked edges,
  l_xy : rank-1 extensions of marked edges,
  r_zw : rank-4 extensions of marked edges.
It is solved by GLPK.  A pure-Python checker then verifies the returned
chain partition exactly from applet wide-member sets; --verify-only re-fetches
the algebra data and checks every stored certificate without invoking GLPK.

Algebra/module data come only from the owner's Kotlin FD-applet.  The source
is exactly the 183 applet-certified v=5, status=checked cases in the existing
quadratic-monomial special-biserial/string corpus.  All later processing is
ordinary finite-poset combinatorics.

Run at repo root:
  bash tools/uv-run python experiments/wide-sperner/n5_scd_exact_cover_census.py
  bash tools/uv-run python experiments/wide-sperner/n5_scd_exact_cover_census.py --verify-only
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import tempfile
import time
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

from subcat.paths import REPO_ROOT


BASE = "http://127.0.0.1:8080/api"
CID = "wide-n5-scd-exact-cover"
LABELS = "abcdefghij"
DATE = "2026-07-11"
NMP_PRIORITY = (83877, 134102, 158550)
SOURCE = Path(REPO_ROOT) / "data/wide-sperner/sb_zoo_sweep_v1.json"
RISK_SOURCE = (
    Path(REPO_ROOT) / "data/wide-sperner/n4n5_deviant_core_census_v1.json"
)
JSON_OUT = (
    Path(REPO_ROOT) / "data/wide-sperner/n5_scd_exact_cover_census_v1.json"
)
MD_OUT = (
    Path(REPO_ROOT) / "results/wide-sperner/n5_scd_exact_cover_census_v1.md"
)
SCRIPT = "experiments/wide-sperner/n5_scd_exact_cover_census.py"
COMMAND = f"bash tools/uv-run python {SCRIPT}"
VERIFY_COMMAND = f"bash tools/uv-run python {SCRIPT} --verify-only"


def post(path: str, body: dict) -> tuple[int, str]:
    req = urllib.request.Request(
        f"{BASE}{path}?client_id={CID}",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=180) as response:
        return response.status, response.read().decode()


def get_raw(path: str) -> tuple[int, str]:
    with urllib.request.urlopen(
        f"{BASE}{path}?client_id={CID}", timeout=180
    ) as response:
        return response.status, response.read().decode()


def get(path: str):
    return json.loads(get_raw(path)[1])


def algebra_body(case: dict) -> dict:
    return {
        "quiver": {
            "vertices": [str(i + 1) for i in range(case["v"])],
            "arrows": [
                {
                    "label": LABELS[t],
                    "from": str(source + 1),
                    "to": str(target + 1),
                }
                for t, (source, target) in enumerate(case["arrows"])
            ],
        },
        "monoRelations": case["mono_relations"],
        "biRelations": [],
    }


def canonical_wides(raw_wides: list[list[str]]) -> list[frozenset[str]]:
    wides = [frozenset(wide) for wide in raw_wides]
    if len(wides) != len(set(wides)):
        raise AssertionError("duplicate wide-member sets from applet")
    return sorted(wides, key=lambda wide: tuple(sorted(wide)))


def ranks_from_semibricks(
    wides: list[frozenset[str]], sbricks: list[frozenset[str]]
) -> list[int]:
    order = sorted(range(len(wides)), key=lambda i: len(wides[i]))
    ranks: list[int | None] = [None] * len(wides)
    for semibrick in sbricks:
        hits = [i for i in order if semibrick <= wides[i]]
        if not hits:
            raise AssertionError(f"semibrick has no containing wide: {semibrick}")
        index = hits[0]
        if ranks[index] is not None:
            raise AssertionError("semibrick-to-minimal-wide map is not injective")
        ranks[index] = len(semibrick)
    if len(sbricks) != len(wides) or any(rank is None for rank in ranks):
        raise AssertionError("semibrick-to-wide map is not a bijection")
    return [int(rank) for rank in ranks]


def poset_digest(wides: list[frozenset[str]], ranks: list[int]) -> str:
    payload = [
        {"members": sorted(wide), "rank": rank}
        for wide, rank in zip(wides, ranks, strict=True)
    ]
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def fetch_case_once(case: dict) -> tuple[list[frozenset[str]], list[int], str]:
    body = algebra_body(case)
    status, _ = post("/algebra", body)
    if status not in range(200, 300):
        raise AssertionError(f"POST /algebra returned {status}")
    status, _ = get_raw("/rf-algebra")
    if status != 201:
        raise AssertionError(f"GET /rf-algebra returned {status}")
    info = get("/algebra-info")
    class_name = info.get("className", "")
    if "Representation-finite" not in class_name:
        raise AssertionError(f"not applet-certified rep-finite: {class_name}")
    wides = canonical_wides(get("/subcat/wide"))
    sbricks = [frozenset(semibrick) for semibrick in get("/module/sbrick")]
    ranks = ranks_from_semibricks(wides, sbricks)
    return wides, ranks, class_name


def fetch_case(case: dict) -> tuple[list[frozenset[str]], list[int], str]:
    # The shared applet can occasionally return one stale endpoint payload
    # while several campaign clients are active.  Re-posting the algebra and
    # requiring the semibrick<->wide bijection makes this a strict validation
    # retry, not an acceptance of inconsistent data.
    errors: list[str] = []
    for attempt in range(1, 4):
        try:
            wides, ranks, class_name = fetch_case_once(case)
            _, whitney = levels_and_whitney(ranks)
            if len(wides) != case["n_wides"] or whitney != case["whitney"]:
                raise AssertionError(
                    "fresh wide data disagree with the certified source corpus"
                )
            return wides, ranks, class_name
        except AssertionError as error:
            errors.append(f"attempt {attempt}: {error}")
            if attempt < 3:
                time.sleep(0.2)
    raise AssertionError(
        f"owner-applet validation failed three times for case {case['idx']}: "
        + "; ".join(errors)
    )


def levels_and_whitney(ranks: list[int]) -> tuple[list[list[int]], list[int]]:
    if not ranks or min(ranks) != 0 or max(ranks) != 5:
        raise AssertionError("not a rank-5 poset")
    levels = [[i for i, rank in enumerate(ranks) if rank == k] for k in range(6)]
    whitney = [len(level) for level in levels]
    if whitney[0] != 1 or whitney[5] != 1:
        raise AssertionError(f"not bounded: {whitney}")
    if whitney[1] != whitney[4] or whitney[2] != whitney[3]:
        raise AssertionError(f"not rank-symmetric: {whitney}")
    if whitney[2] < whitney[1]:
        raise AssertionError(f"not rank-unimodal: {whitney}")
    return levels, whitney


def cover_edges(
    wides: list[frozenset[str]], left: list[int], right: list[int]
) -> list[tuple[int, int]]:
    # The endpoints have consecutive ranks, so strict inclusion is a cover.
    return [(x, y) for x in left for y in right if wides[x] < wides[y]]


def linear_expression(terms: list[tuple[int, str]]) -> str:
    if not terms:
        return "0"
    pieces: list[str] = []
    for index, (coefficient, variable) in enumerate(terms):
        if coefficient not in (-1, 1):
            raise ValueError("only unit coefficients are used")
        if index == 0:
            pieces.append(variable if coefficient == 1 else f"- {variable}")
        else:
            pieces.append(f"+ {variable}" if coefficient == 1 else f"- {variable}")
    return " ".join(pieces)


def build_model(
    wides: list[frozenset[str]], ranks: list[int]
) -> tuple[str, dict[str, tuple[str, int, int]], dict[str, int]]:
    levels, whitney = levels_and_whitney(ranks)
    e12 = cover_edges(wides, levels[1], levels[2])
    e23 = cover_edges(wides, levels[2], levels[3])
    e34 = cover_edges(wides, levels[3], levels[4])
    if not e12 or not e23 or not e34:
        raise AssertionError("an adjacent cover layer is empty")

    variables: dict[str, tuple[str, int, int]] = {}
    l_vars: dict[tuple[int, int], str] = {}
    m_vars: dict[tuple[int, int], str] = {}
    h_vars: dict[tuple[int, int], str] = {}
    r_vars: dict[tuple[int, int], str] = {}
    for index, edge in enumerate(e12):
        name = f"l{index}"
        l_vars[edge] = name
        variables[name] = ("left_extension", *edge)
    for index, edge in enumerate(e23):
        m_name, h_name = f"m{index}", f"h{index}"
        m_vars[edge] = m_name
        h_vars[edge] = h_name
        variables[m_name] = ("middle_matching", *edge)
        variables[h_name] = ("marked_middle", *edge)
    for index, edge in enumerate(e34):
        name = f"r{index}"
        r_vars[edge] = name
        variables[name] = ("right_extension", *edge)

    by_x12: dict[int, list[str]] = defaultdict(list)
    by_y12: dict[int, list[str]] = defaultdict(list)
    by_y23m: dict[int, list[str]] = defaultdict(list)
    by_z23m: dict[int, list[str]] = defaultdict(list)
    by_y23h: dict[int, list[str]] = defaultdict(list)
    by_z23h: dict[int, list[str]] = defaultdict(list)
    by_z34: dict[int, list[str]] = defaultdict(list)
    by_w34: dict[int, list[str]] = defaultdict(list)
    for (x, y), name in l_vars.items():
        by_x12[x].append(name)
        by_y12[y].append(name)
    for (y, z), name in m_vars.items():
        by_y23m[y].append(name)
        by_z23m[z].append(name)
    for (y, z), name in h_vars.items():
        by_y23h[y].append(name)
        by_z23h[z].append(name)
    for (z, w), name in r_vars.items():
        by_z34[z].append(name)
        by_w34[w].append(name)

    constraints: list[str] = []
    row = 0

    def add(terms: list[tuple[int, str]], relation: str) -> None:
        nonlocal row
        row += 1
        constraints.append(f" c{row}: {linear_expression(terms)} {relation}")

    # A perfect matching across the two middle levels.
    for y in levels[2]:
        add([(1, name) for name in by_y23m[y]], "= 1")
    for z in levels[3]:
        add([(1, name) for name in by_z23m[z]], "= 1")

    # Every outer vertex extends one marked middle edge.  Equality at each
    # middle endpoint makes the extensions injective and selects exactly the
    # endpoints of marked matching edges.
    for x in levels[1]:
        add([(1, name) for name in by_x12[x]], "= 1")
    for y in levels[2]:
        terms = [(1, name) for name in by_y12[y]]
        terms.extend((-1, name) for name in by_y23h[y])
        add(terms, "= 0")
    for w in levels[4]:
        add([(1, name) for name in by_w34[w]], "= 1")
    for z in levels[3]:
        terms = [(1, name) for name in by_z34[z]]
        terms.extend((-1, name) for name in by_z23h[z])
        add(terms, "= 0")

    # Marked edges must belong to the perfect middle matching.
    for edge in e23:
        add([(1, h_vars[edge]), (-1, m_vars[edge])], "<= 0")

    binary_names = list(variables)
    model = [
        "Minimize",
        f" obj: 0 {binary_names[0]}",
        "Subject To",
        *constraints,
        "Binary",
        *(f" {name}" for name in binary_names),
        "End",
        "",
    ]
    stats = {
        "rank12_edges": len(e12),
        "rank23_edges": len(e23),
        "rank34_edges": len(e34),
        "binary_variables": len(binary_names),
        "constraints": len(constraints),
        "a": whitney[1],
        "b": whitney[2],
    }
    return "\n".join(model), variables, stats


def parse_glpk_solution(problem_path: Path, solution_path: Path) -> dict[str, int]:
    index_to_name: dict[int, str] = {}
    for line in problem_path.read_text().splitlines():
        fields = line.split()
        if len(fields) >= 4 and fields[:2] == ["n", "j"]:
            index_to_name[int(fields[2])] = fields[3]

    status = None
    values: dict[int, int] = {}
    for line in solution_path.read_text().splitlines():
        fields = line.split()
        if not fields:
            continue
        if fields[0] == "s" and len(fields) >= 5:
            status = fields[4]
        elif fields[0] == "j" and len(fields) >= 3:
            value = float(fields[2])
            rounded = round(value)
            if abs(value - rounded) > 1e-7:
                raise AssertionError(f"nonintegral GLPK value {value}")
            values[int(fields[1])] = int(rounded)
    if status != "o":
        raise RuntimeError(f"GLPK did not return INTEGER OPTIMAL (status={status})")
    if set(index_to_name) != set(values):
        raise AssertionError("GLPK column map and solution columns disagree")
    return {index_to_name[index]: values[index] for index in index_to_name}


def solve_model(
    model: str,
    variables: dict[str, tuple[str, int, int]],
    time_limit_s: int,
) -> tuple[dict, dict]:
    if shutil.which("glpsol") is None:
        raise RuntimeError("glpsol is required for the exact-cover solve")
    with tempfile.TemporaryDirectory(prefix="wide-n5-scd-", dir="/tmp") as temp:
        directory = Path(temp)
        model_path = directory / "model.lp"
        problem_path = directory / "problem.glp"
        solution_path = directory / "solution.raw"
        log_path = directory / "glpk.log"
        model_path.write_text(model)
        start = time.time()
        completed = subprocess.run(
            [
                "glpsol",
                "--lp",
                str(model_path),
                "--tmlim",
                str(time_limit_s),
                "--wglp",
                str(problem_path),
                "--write",
                str(solution_path),
                "--log",
                str(log_path),
            ],
            check=False,
            capture_output=True,
            text=True,
            timeout=time_limit_s + 30,
        )
        elapsed = time.time() - start
        log = log_path.read_text() if log_path.exists() else completed.stdout
        if completed.returncode != 0 or not solution_path.exists():
            tail = "\n".join(log.splitlines()[-30:])
            raise RuntimeError(
                f"glpsol failed (exit={completed.returncode}):\n{tail}"
            )
        values = parse_glpk_solution(problem_path, solution_path)

    chosen: dict[str, list[tuple[int, int]]] = defaultdict(list)
    for name, value in values.items():
        if value == 1:
            kind, left, right = variables[name]
            chosen[kind].append((left, right))
        elif value != 0:
            raise AssertionError(f"nonbinary checked value for {name}: {value}")
    solve_meta = {
        "solver": "GLPK glpsol binary MIP",
        "elapsed_s": round(elapsed, 4),
        "integer_optimal": True,
    }
    return dict(chosen), solve_meta


def chosen_to_blocks(chosen: dict[str, list[tuple[int, int]]]) -> dict:
    matching = set(map(tuple, chosen.get("middle_matching", [])))
    marked = set(map(tuple, chosen.get("marked_middle", [])))
    left = set(map(tuple, chosen.get("left_extension", [])))
    right = set(map(tuple, chosen.get("right_extension", [])))
    left_by_y: dict[int, list[int]] = defaultdict(list)
    right_by_z: dict[int, list[int]] = defaultdict(list)
    for x, y in left:
        left_by_y[y].append(x)
    for z, w in right:
        right_by_z[z].append(w)

    long_blocks: list[list[int]] = []
    for y, z in sorted(marked):
        if len(left_by_y[y]) != 1 or len(right_by_z[z]) != 1:
            raise AssertionError("marked edge does not have unique outer extensions")
        long_blocks.append([left_by_y[y][0], y, z, right_by_z[z][0]])
    short_blocks = [list(edge) for edge in sorted(matching - marked)]
    return {"long_blocks": long_blocks, "short_blocks": short_blocks}


def verify_certificate(
    wides: list[frozenset[str]], ranks: list[int], certificate: dict
) -> dict:
    levels, whitney = levels_and_whitney(ranks)
    a, b = whitney[1], whitney[2]
    long_blocks = [list(map(int, block)) for block in certificate["long_blocks"]]
    short_blocks = [list(map(int, block)) for block in certificate["short_blocks"]]
    if len(long_blocks) != a or len(short_blocks) != b - a:
        raise AssertionError(
            f"wrong block counts: {len(long_blocks)}, {len(short_blocks)}"
        )

    for block in long_blocks:
        if len(block) != 4 or [ranks[v] for v in block] != [1, 2, 3, 4]:
            raise AssertionError(f"invalid long block ranks: {block}")
        if not all(wides[x] < wides[y] for x, y in zip(block, block[1:])):
            raise AssertionError(f"long block is not a saturated chain: {block}")
    for block in short_blocks:
        if len(block) != 2 or [ranks[v] for v in block] != [2, 3]:
            raise AssertionError(f"invalid short block ranks: {block}")
        if not wides[block[0]] < wides[block[1]]:
            raise AssertionError(f"short block is not a cover: {block}")

    nontrivial = [vertex for block in long_blocks + short_blocks for vertex in block]
    expected_nontrivial = [vertex for rank in range(1, 5) for vertex in levels[rank]]
    if Counter(nontrivial) != Counter(expected_nontrivial):
        raise AssertionError("blocks do not exactly cover ranks 1 through 4")

    bottom, top = levels[0][0], levels[5][0]
    chains = [[bottom, *long_blocks[0], top], *long_blocks[1:], *short_blocks]
    flat = [vertex for chain in chains for vertex in chain]
    if Counter(flat) != Counter(range(len(wides))):
        raise AssertionError("constructed SCD does not partition the whole poset")
    for chain in chains:
        chain_ranks = [ranks[vertex] for vertex in chain]
        if chain_ranks != list(range(chain_ranks[0], chain_ranks[-1] + 1)):
            raise AssertionError(f"chain is not saturated: {chain_ranks}")
        if chain_ranks[0] + chain_ranks[-1] != 5:
            raise AssertionError(f"chain is not symmetric: {chain_ranks}")
        if not all(wides[x] < wides[y] for x, y in zip(chain, chain[1:])):
            raise AssertionError(f"certificate contains a non-chain: {chain}")

    actual_profile = Counter(map(len, chains))
    expected_profile = Counter({6: 1, 4: a - 1, 2: b - a})
    if actual_profile != +expected_profile:
        raise AssertionError(f"wrong SCD profile: {actual_profile}")

    middle_matching = [
        (block[1], block[2]) for block in long_blocks
    ] + [tuple(block) for block in short_blocks]
    if len(middle_matching) != b:
        raise AssertionError("middle matching has wrong size")
    if {edge[0] for edge in middle_matching} != set(levels[2]):
        raise AssertionError("middle matching misses rank 2")
    if {edge[1] for edge in middle_matching} != set(levels[3]):
        raise AssertionError("middle matching misses rank 3")

    return {
        "verified": True,
        "profile": {str(length): count for length, count in sorted(actual_profile.items())},
        "long_blocks": len(long_blocks),
        "short_blocks": len(short_blocks),
        "middle_matching_size": len(middle_matching),
    }


def analyze(case: dict, risk: dict, time_limit_s: int) -> dict:
    case_start = time.time()
    wides, ranks, class_name = fetch_case(case)
    levels, whitney = levels_and_whitney(ranks)
    if whitney != case["whitney"] or len(wides) != case["n_wides"]:
        raise AssertionError("fresh wide data disagree with source corpus")
    model, variables, model_stats = build_model(wides, ranks)
    chosen, solve_meta = solve_model(model, variables, time_limit_s)
    certificate = chosen_to_blocks(chosen)
    verification = verify_certificate(wides, ranks, certificate)
    return {
        "idx": case["idx"],
        "key": case["key"],
        "className": class_name,
        "n_wides": len(wides),
        "whitney": whitney,
        "poset_digest_sha256": poset_digest(wides, ranks),
        "risk": {
            key: risk.get(key, 0)
            for key in ("cores", "deviant", "stuck_dev", "law3_viol")
        },
        "model": model_stats,
        "solver": solve_meta,
        "scd": True,
        "certificate": certificate,
        "verification": verification,
        "ms": round(1000 * (time.time() - case_start)),
    }


def load_cases() -> tuple[list[dict], dict[int, dict]]:
    source = json.loads(SOURCE.read_text())
    cases = [
        case
        for case in source["cases"]
        if case["status"] == "checked" and case["v"] == 5
    ]
    risk_data = json.loads(RISK_SOURCE.read_text())
    risk = {record["idx"]: record for record in risk_data["per_case"]}
    if len(cases) != 183:
        raise AssertionError(f"expected 183 n=5 cases, found {len(cases)}")
    if any(case["idx"] not in risk for case in cases):
        raise AssertionError("risk census does not cover the n=5 source cases")
    priority = {case_id: index for index, case_id in enumerate(NMP_PRIORITY)}
    cases.sort(
        key=lambda case: (
            0 if case["idx"] in priority else 1,
            priority.get(case["idx"], 0),
            -risk[case["idx"]].get("stuck_dev", 0),
            -risk[case["idx"]].get("deviant", 0),
            -case["n_wides"],
            case["idx"],
        )
    )
    return cases, risk


def glpk_version() -> str:
    completed = subprocess.run(
        ["glpsol", "--version"], check=True, capture_output=True, text=True
    )
    return completed.stdout.splitlines()[0].strip()


def write_summary(output: dict) -> None:
    records = output["records"]
    failures = [record for record in records if not record["scd"]]
    largest = max(records, key=lambda record: record["n_wides"])
    hardest = max(records, key=lambda record: record["solver"]["elapsed_s"])
    nmp = [record for record in records if record["idx"] in NMP_PRIORITY]
    lines = [
        "# Rank-5 SCD exact-cover census (v1)",
        "",
        f"- Date: {output['date']}  Agent: {output['agent']}  Thread: wide-sperner",
        f"- Script: `{output['script']}`",
        f"- Exact solve: `{output['command']}`",
        f"- Independent certificate rerun: `{output['verify_command']}`",
        f"- Source: `{output['source']}`",
        f"- Scope: {len(records)} applet-certified representation-finite "
        "quadratic-monomial special-biserial/string algebras with 5 simples",
        f"- Result: **{len(records) - len(failures)}/{len(records)} admit an "
        f"explicit symmetric chain decomposition; {len(failures)} failures**",
        f"- Full solve runtime: {output['elapsed_s']} seconds",
        "",
        "## Exact criterion",
        "",
        "For a bounded rank-5 poset with Whitney vector `(1,a,b,b,a,1)`, "
        "an SCD is equivalent to a perfect rank-2--rank-3 cover matching "
        "with exactly `a` marked matching edges which extend disjointly to "
        "cover every rank-1 and rank-4 vertex.  The marked edges give `a` "
        "long blocks `rank 1 -> 2 -> 3 -> 4`; the `b-a` unmarked edges give "
        "short blocks `rank 2 -> 3`.  Attach bottom and top to one long "
        "block.  The resulting forced profile is `1 x length 6, (a-1) x "
        "length 4, (b-a) x length 2`.",
        "",
        "The script solves the compact binary feasibility formulation and "
        "then checks every returned block against exact inclusion of the "
        "owner-applet wide-member sets.  `--verify-only` does not invoke the "
        "optimizer: it freshly reconstructs all 183 algebras through the "
        "applet, checks a canonical poset digest, and re-verifies every "
        "chain, cover, rank, vertex-disjointness condition, middle perfect "
        "matching, symmetry, and full partition.",
        "",
        "## Peck linkages versus the SCD compatibility strengthening",
        "",
        "By the symmetric-linkage/LGV criterion, Peckness in height 5 asks "
        "only for (i) an `a`-path unit-capacity linkage from rank 1 through "
        "ranks 2 and 3 to rank 4, and independently (ii) a `b`-edge perfect "
        "matching from rank 2 to rank 3.  The two certificates need not be "
        "compatible.  The SCD criterion above is the exact compatibility "
        "strengthening: the `a` middle edges used by the outer linkage must "
        "extend to the perfect middle matching.  Thus every stored SCD "
        "certificate also supplies both exact Peck/LGV linkages, while a "
        "future incompatibility would obstruct SCD but not Peckness.",
        "",
        "See `threads/wide-sperner/notes/"
        "2026-07-11-2348-codex-symmetric-linkage-peck-criterion.md` for the "
        "generic edge-variable/Lindstrom--Gessel--Viennot proof.",
        "",
        "## NMP failures (priority controls)",
        "",
    ]
    for record in sorted(nmp, key=lambda item: NMP_PRIORITY.index(item["idx"])):
        profile = record["verification"]["profile"]
        lines.append(
            f"- case {record['idx']}: Whitney `{record['whitney']}`; SCD "
            f"profile `{profile}`; optimizer {record['solver']['elapsed_s']} s."
        )
    lines.extend(
        [
            "",
            "## Stress cases",
            "",
            f"Largest poset: case {largest['idx']}, {largest['n_wides']} wides, "
            f"Whitney `{largest['whitney']}`, profile "
            f"`{largest['verification']['profile']}`.",
            "",
            f"Slowest exact solve: case {hardest['idx']}, "
            f"{hardest['solver']['elapsed_s']} seconds, "
            f"{hardest['model']['binary_variables']} binary variables and "
            f"{hardest['model']['constraints']} constraints.",
            "",
            "## Failures",
            "",
            "None." if not failures else json.dumps(failures, indent=2),
        ]
    )
    independent = output.get("independent_verification")
    if independent:
        lines[11:11] = [
            f"- Optimizer-free fresh verification: "
            f"**{independent['verified']}/{len(records)} certificates**, "
            f"{independent['elapsed_s']} seconds",
            "",
        ]
    MD_OUT.write_text("\n".join(lines) + "\n")


def verify_stored() -> None:
    output = json.loads(JSON_OUT.read_text())
    source_cases, _ = load_cases()
    source_by_idx = {case["idx"]: case for case in source_cases}
    records = output["records"]
    if len(records) != 183 or len({record["idx"] for record in records}) != 183:
        raise AssertionError("stored output is not the exact 183-case scope")
    start = time.time()
    for count, record in enumerate(records, 1):
        case = source_by_idx[record["idx"]]
        wides, ranks, _ = fetch_case(case)
        if poset_digest(wides, ranks) != record["poset_digest_sha256"]:
            raise AssertionError(f"poset digest mismatch for case {record['idx']}")
        result = verify_certificate(wides, ranks, record["certificate"])
        if result != record["verification"]:
            raise AssertionError(f"verification record mismatch for {record['idx']}")
        if count % 25 == 0 or count == len(records):
            print(f"verified {count}/{len(records)} stored SCD certificates")
    audit = {
        "command": VERIFY_COMMAND,
        "verified": len(records),
        "optimizer_invoked": False,
        "fresh_owner_applet_reconstruction": True,
        "elapsed_s": round(time.time() - start, 2),
    }
    output["independent_verification"] = audit
    JSON_OUT.write_text(json.dumps(output, indent=2) + "\n")
    write_summary(output)
    print(json.dumps(audit))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--verify-only",
        action="store_true",
        help="freshly re-fetch and verify stored certificates without GLPK",
    )
    parser.add_argument(
        "--only",
        help="comma-separated source case ids for a no-output smoke solve",
    )
    parser.add_argument("--time-limit-s", type=int, default=300)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.verify_only:
        verify_stored()
        return
    cases, risk = load_cases()
    smoke = args.only is not None
    if smoke:
        requested = {int(value) for value in args.only.split(",") if value}
        cases = [case for case in cases if case["idx"] in requested]
        if {case["idx"] for case in cases} != requested:
            raise AssertionError("--only includes an unknown/non-n=5 case")

    start = time.time()
    records = []
    for count, case in enumerate(cases, 1):
        record = analyze(case, risk[case["idx"]], args.time_limit_s)
        records.append(record)
        print(
            f"processed {count}/{len(cases)}: case {case['idx']} "
            f"profile={record['verification']['profile']} "
            f"solve={record['solver']['elapsed_s']}s",
            flush=True,
        )
    elapsed = round(time.time() - start, 2)
    if smoke:
        print(
            json.dumps(
                {
                    "smoke_cases": [record["idx"] for record in records],
                    "profiles": {
                        str(record["idx"]): record["verification"]["profile"]
                        for record in records
                    },
                    "elapsed_s": elapsed,
                },
                indent=2,
            )
        )
        return

    output = {
        "date": DATE,
        "agent": "codex",
        "thread": "wide-sperner",
        "script": SCRIPT,
        "command": COMMAND,
        "verify_command": VERIFY_COMMAND,
        "source": "data/wide-sperner/sb_zoo_sweep_v1.json",
        "risk_source": "data/wide-sperner/n4n5_deviant_core_census_v1.json",
        "applet": BASE,
        "client_id": CID,
        "solver_version": glpk_version(),
        "conventions": {
            "algebra_data": "owner Kotlin FD-applet only",
            "order": "wide subcategories ordered by inclusion of indecomposable-member sets",
            "rank": "cardinality of the corresponding semibrick",
            "criterion": "rank-5 SCD iff exact cover by long rank1-2-3-4 blocks and short rank2-3 blocks",
            "certificate_indices": "canonical lexicographic ordering of applet wide-member sets",
        },
        "scope": {
            "v": 5,
            "status": "checked",
            "cases": len(cases),
            "corpus_class": "existing quadratic-monomial special-biserial/string corpus",
            "priority": [
                "three exact normalized-matching failures",
                "decreasing T1-stuck deviant-core count",
                "decreasing total deviant-core count",
                "decreasing wide-poset size",
            ],
        },
        "elapsed_s": elapsed,
        "counts": {
            "passes": sum(record["scd"] for record in records),
            "failures": sum(not record["scd"] for record in records),
            "certificates_exactly_checked_during_solve": sum(
                record["verification"]["verified"] for record in records
            ),
        },
        "records": records,
    }
    JSON_OUT.write_text(json.dumps(output, indent=2) + "\n")
    write_summary(output)
    print(json.dumps({"counts": output["counts"], "elapsed_s": elapsed}))


if __name__ == "__main__":
    main()
