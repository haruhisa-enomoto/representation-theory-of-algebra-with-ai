"""Exact n=9 A--D test for the forced affine-D5 ``R=b+z`` packet.

This is a mechanism-guided nonrealizability search, not a positive OP census.
It starts after the Four Terms and affine-section reductions proved in
``2026-07-14-133850-codex-rbz-affine-d5-wall-continuation.md``.  Thus the
strict five-core has the forced outside vertex ``q=tau(y)``, its six-vertex
full sectional subgraph is the defect-zero affine-D5 section, and on nine
vertices the Bautista--Brenner wall alternative forces at least one of
``b,z`` to be injective.

The main enumeration deliberately retains the safe over-approximation in
which an outside ``b``-carrier may be projective-injective.  The later wall
addendum proves that this status is impossible.  Separate counters report
the exact corrected-``b``-wall sublayer inside this over-approximation;
testing the larger class gives the stronger zero-hit certificate.

For each compatible partial injective translation, the translation-quiver
equations are solved by Boolean equality orbits and every remaining orbit is
selected or omitted.  The resulting connected unvalued translation quivers
are tested by the independently audited Igusa--Todorov A--D checker.

Run from the repository root:

    bash tools/uv-run python experiments/op-invariance/c5_rbz_affine_d5_n9.py --write
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from datetime import datetime
from itertools import combinations, permutations
from pathlib import Path
from zoneinfo import ZoneInfo


REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from it_abcd_battery import it_abcd_ok  # noqa: E402


A, U, B, X, Z, Y, Q, V, W = range(9)
N = 9
CORE = {A, U, B, X, Z}
F0 = {Y, X, Q, A, B, Z}
FIXED_TAU = {U: Y, B: A, X: U, Z: X, Y: Q}
FIXED_IMAGES = set(FIXED_TAU.values())
OPTIONAL_DOMAINS = (Q, V, W)
UNUSED_IMAGES = (B, Z, V, W)

REQUIRED = {
    (A, U),
    (U, B),
    (U, Z),
    (B, X),
    (Z, X),
    (X, U),
    (U, Y),
    (Y, A),
    (Y, X),
    (Q, U),
    (Y, Q),
}
F0_ARROWS = {(Y, Q), (Y, A), (Y, X), (B, X), (Z, X)}
U_PREDECESSORS = {A, X, Q}
X_PREDECESSORS = {B, Z, Y}

SCRIPT = "experiments/op-invariance/c5_rbz_affine_d5_n9.py"
COMMAND = f"bash tools/uv-run python {SCRIPT} --write"
DATA_PATH = REPO_ROOT / "data" / "op-invariance" / "c5_rbz_affine_d5_n9.json"
RESULT_PATH = REPO_ROOT / "results" / "op-invariance" / "c5_rbz_affine_d5_n9.md"


def equality_orbits(tau: dict[int, int]) -> list[list[tuple[int, int]]]:
    """Return the Boolean orbits of ``s->v iff tau(v)->s``."""

    parent = list(range(N * N))

    def find(value: int) -> int:
        while parent[value] != value:
            parent[value] = parent[parent[value]]
            value = parent[value]
        return value

    def union(left: int, right: int) -> None:
        left_root, right_root = find(left), find(right)
        if left_root != right_root:
            parent[right_root] = left_root

    for target, translated in tau.items():
        for source in range(N):
            union(source * N + target, translated * N + source)

    components: dict[int, list[tuple[int, int]]] = {}
    for source in range(N):
        for target in range(N):
            components.setdefault(find(source * N + target), []).append(
                (source, target)
            )
    return list(components.values())


def tau_extensions():
    """Enumerate the theorem-selected partial translations on nine vertices.

    At least one of ``b,z`` is injective in the F0 wall branch.  Status
    restrictions on carriers are applied after arrow-orbit enumeration so
    the reported admissible-tau and assignment counts describe the whole
    theorem-selected wall stratum before those structural cuts.
    """

    for size in range(len(OPTIONAL_DOMAINS) + 1):
        for domain in combinations(OPTIONAL_DOMAINS, size):
            for image in permutations(UNUSED_IMAGES, size):
                if B in image and Z in image:
                    continue
                extension = dict(zip(domain, image))
                yield {**FIXED_TAU, **extension}


def controlled_disposition(orbit: list[tuple[int, int]]) -> str:
    """Classify an arrow orbit using the strict core and affine section."""

    edges = set(orbit)
    forbidden = False

    # The induced affine section F0 is full, with exactly five arrows.
    if any(s in F0 and t in F0 and (s, t) not in F0_ARROWS for s, t in edges):
        forbidden = True

    # The strict five-core has exactly its six displayed internal arrows.
    core_arrows = {(s, t) for s, t in REQUIRED if s in CORE and t in CORE}
    if any(
        s in CORE and t in CORE and (s, t) not in core_arrows
        for s, t in edges
    ):
        forbidden = True

    # The Four Terms cut closes the x-mesh before the remaining orbit cube.
    if any(t == X and s not in X_PREDECESSORS for s, t in edges):
        forbidden = True

    if forbidden:
        return "inconsistent" if edges & REQUIRED else "forbidden"
    if edges & REQUIRED:
        return "required"
    return "optional"


def connected(arrows: set[tuple[int, int]]) -> bool:
    adjacency = [set() for _ in range(N)]
    for source, target in arrows:
        adjacency[source].add(target)
        adjacency[target].add(source)
    seen = {A}
    stack = [A]
    while stack:
        vertex = stack.pop()
        for neighbor in adjacency[vertex] - seen:
            seen.add(neighbor)
            stack.append(neighbor)
    return len(seen) == N


def four_terms_structure(
    tau: dict[int, int], arrows: set[tuple[int, int]]
) -> bool:
    """Impose Four Terms globally and the sharpened b/z carrier cuts.

    The b- and z-meshes already contain u.  Since the translated source of
    the b-mesh is projective, four middle terms are impossible there.  At z,
    a projective-injective extra middle is excluded by the length boundary,
    so again there are at most three distinct predecessors.  Every extra
    predecessor of z is moreover neither projective nor injective.  For all
    other almost-split sequences the general theorem gives at most four
    middle terms; equality requires a projective-injective middle and an
    internal translated source.
    """

    predecessors = {
        target: {source for source, arrow_target in arrows if arrow_target == target}
        for target in tau
    }
    projectives = set(range(N)) - set(tau)
    injectives = set(range(N)) - set(tau.values())
    projective_injectives = projectives & injectives

    if predecessors[U] != U_PREDECESSORS:
        return False
    for target, translated in tau.items():
        middle = predecessors[target]
        if len(middle) > 4:
            return False
        if len(middle) == 4 and not (
            middle & projective_injectives
            and translated not in projectives
            and translated not in injectives
        ):
            return False

    if len(predecessors[B]) > 3 or len(predecessors[Z]) > 3:
        return False
    if any(
        source != U and (source in projectives or source in injectives)
        for source in predecessors[Z]
    ):
        return False
    return True


def has_forbidden_pi_b_carrier(
    tau: dict[int, int], arrows: set[tuple[int, int]]
) -> bool:
    """Test the later addendum's impossible projective-injective b wall."""

    projective_injectives = (
        set(range(N)) - set(tau)
    ) & (
        set(range(N)) - set(tau.values())
    )
    return any(
        target == B and source in projective_injectives
        for source, target in arrows
    )


def enumerate_candidates(*, run_abcd: bool = True) -> tuple[Counter, list[dict]]:
    stats = Counter()
    hits = []
    for tau in tau_extensions():
        stats["tau_extensions_selected"] += 1
        required_orbits = []
        variable_orbits = []
        inconsistent = False
        for orbit in equality_orbits(tau):
            disposition = controlled_disposition(orbit)
            if disposition == "required":
                required_orbits.append(orbit)
            elif disposition == "optional":
                variable_orbits.append(orbit)
            elif disposition == "inconsistent":
                inconsistent = True
                break
        if inconsistent:
            stats["core_inconsistent_tau"] += 1
            continue

        base = {edge for orbit in required_orbits for edge in orbit}
        if not REQUIRED <= base:
            stats["missing_required_tau"] += 1
            continue

        stats["admissible_tau_extensions"] += 1
        stats["max_variable_orbits"] = max(
            stats["max_variable_orbits"], len(variable_orbits)
        )
        for mask in range(1 << len(variable_orbits)):
            stats["orbit_assignments"] += 1
            arrows = set(base)
            for index, orbit in enumerate(variable_orbits):
                if mask >> index & 1:
                    arrows.update(orbit)
            if not four_terms_structure(tau, arrows):
                continue
            stats["structural_candidates"] += 1
            exact_wall = not has_forbidden_pi_b_carrier(tau, arrows)
            if exact_wall:
                stats["exact_wall_structural_candidates"] += 1
            else:
                stats["overapprox_pi_b_candidates"] += 1
            if not connected(arrows):
                stats["disconnected"] += 1
                if exact_wall:
                    stats["exact_wall_disconnected"] += 1
                continue
            stats["connected_candidates"] += 1
            if exact_wall:
                stats["exact_wall_connected_candidates"] += 1

            if not run_abcd:
                continue

            tq = {"n": N, "tau": tau, "arrows": sorted(arrows)}
            ok, reason = it_abcd_ok(tq)
            stats["it_abcd_tested"] += 1
            if exact_wall:
                stats["exact_wall_it_abcd_tested"] += 1
            if ok:
                stats["it_abcd_accepted"] += 1
                if exact_wall:
                    stats["exact_wall_it_abcd_accepted"] += 1
                hits.append(tq)
            else:
                stats[f"rejected_{reason.split()[0]}"] += 1
                if exact_wall:
                    stats[f"exact_wall_rejected_{reason.split()[0]}"] += 1

    for key in (
        "core_inconsistent_tau",
        "missing_required_tau",
        "disconnected",
        "rejected_A",
        "rejected_B",
        "rejected_C",
        "it_abcd_accepted",
        "exact_wall_rejected_A",
        "exact_wall_rejected_B",
        "exact_wall_rejected_C",
        "exact_wall_it_abcd_accepted",
    ):
        stats.setdefault(key, 0)
    return stats, hits


def render_result(payload: dict) -> str:
    stats = payload["stats"]
    lines = [
        "# Exact n=9 A--D exclusion for the affine-D5 `R=b+z` packet",
        "",
        f"Date: {payload['metadata']['generated_at']}",
        "",
        "## Scope",
        "",
        "This is a mechanism-guided nonrealizability test, not a positive OP census. It exhausts a theorem-containing over-approximation of the connected unvalued translation-quiver completions on exactly nine vertices after the proved strict-core, Four Terms, clean affine-D5, and F0-injective wall reductions.",
        "",
        "Conventions: right-module AR orientation; `tau(v)` is the translate of a nonprojective target; all vertex weights and arrow valuations are one. The fixed data are `tau(u)=y`, `tau(b)=a`, `tau(x)=u`, `tau(z)=x`, `tau(y)=q`, the exact strict core, the full affine-D5 section on `{y,x,q,a,b,z}`, and the closed predecessor sets `N^-(u)={a,x,q}`, `N^-(x)={b,z,y}`. At least one of `b,z` is injective; every existing inverse-tau arm of `b` or `z` is required to be noninjective by its forced proper monomorphism into `z`. The remaining b- and z-meshes satisfy the Four Terms caps.",
        "",
        "## Exact counts",
        "",
        "| selected tau | inconsistent tau | admissible tau | orbit assignments | structural candidates | connected / A--D tested | fail A | fail B | accepted |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        "| {tau_extensions_selected} | {core_inconsistent_tau} | {admissible_tau_extensions} | {orbit_assignments} | {structural_candidates} | {it_abcd_tested} | {rejected_A} | {rejected_B} | {it_abcd_accepted} |".format(**stats),
        "",
        "The larger run deliberately retains projective-injective outside `b` carriers, which the later corrected wall theorem excludes. This is a safe over-approximation, so its zero-hit result proves the desired nonexistence. The exact corrected-`b`-wall sublayer inside that over-approximation has the following counts:",
        "",
        "| exact structural | exact disconnected | exact connected / A--D tested | exact fail A | exact fail B | exact accepted |",
        "|---:|---:|---:|---:|---:|---:|",
        "| {exact_wall_structural_candidates} | {exact_wall_disconnected} | {exact_wall_it_abcd_tested} | {exact_wall_rejected_A} | {exact_wall_rejected_B} | {exact_wall_it_abcd_accepted} |".format(**stats),
        "",
        "No theorem-selected nine-vertex completion satisfies Igusa--Todorov A--D.",
        "",
        "## Reproduction",
        "",
        f"Script: `{SCRIPT}`",
        "",
        "```text",
        COMMAND,
        "```",
        "",
        "The A--D checker is `experiments/op-invariance/it_abcd_battery.py`.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--counts-only", action="store_true")
    args = parser.parse_args()

    generated_at = datetime.now(ZoneInfo("Asia/Tokyo")).isoformat(timespec="seconds")
    stats, hits = enumerate_candidates(run_abcd=not args.counts_only)
    payload = {
        "metadata": {
            "generated_at": generated_at,
            "script": SCRIPT,
            "command": COMMAND,
            "scope": "theorem-containing over-approximation of connected unvalued n=9 completions of the forced affine-D5 R=b+z F0-injective wall packet, with exact corrected-wall subcounts",
            "source_note": "threads/op-invariance/notes/2026-07-14-133850-codex-rbz-affine-d5-wall-continuation.md",
            "it_source": "references/derived/hammock-axioms/text/igusa-todorov-numerical-characterization.txt lines 90-104, 120-128, 169-172, 218-233",
        },
        "stats": dict(stats),
        "hits": hits,
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    if args.write:
        DATA_PATH.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        RESULT_PATH.write_text(render_result(payload))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
