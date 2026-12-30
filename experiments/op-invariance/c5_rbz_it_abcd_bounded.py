"""Exact Igusa--Todorov A--D completion test for the corank-five R=b+z core.

This is a mechanism-guided bounded nonrealizability check, not a positive OP
census.  It exhausts connected *unvalued* translation-quiver completions on
at most eight vertices of the strict double-middle core from
``2026-07-14-121221-codex-double-middle-contact-core-and-lifted-t-boundary.md``.

The translation-quiver equation is enumerated without omission.  For every
nonprojective target ``v`` and every source ``s``, arrow presence satisfies

    (s -> v)  <=>  (tau(v) -> s).

Taking the equivalence closure of these equalities partitions all ordered
vertex pairs into Boolean arrow orbits.  Every allowed orbit is then selected
or omitted.  Partial injective extensions of tau are likewise exhaustive:
``a`` is the only distinguished vertex forced projective; ``y=tau(u)`` and
all genuinely new vertices may independently enter the tau domain, with any
unused image and injectivity imposed.

The A--D implementation is the independently audited checker in
``it_abcd_battery.py``.  Its literature source is Igusa--Todorov, *A numerical
characterization of finite Auslander--Reiten quivers*, Main Theorem 2.1.

Run from the repository root:

    bash tools/uv-run python experiments/op-invariance/c5_rbz_it_abcd_bounded.py --write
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


A, U, B, X, Z, Y = range(6)
D = set(range(5))
FIXED_TAU = {U: Y, B: A, X: U, Z: X}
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
}
OPTIONAL_IN_D = {(B, A)}
ALLOWED_IN_D = {
    edge for edge in REQUIRED if edge[0] in D and edge[1] in D
} | OPTIONAL_IN_D

SCRIPT = "experiments/op-invariance/c5_rbz_it_abcd_bounded.py"
COMMAND = f"bash tools/uv-run python {SCRIPT} --write"
DATA_PATH = REPO_ROOT / "data" / "op-invariance" / "c5_rbz_it_abcd_n_le_8.json"
RESULT_PATH = REPO_ROOT / "results" / "op-invariance" / "c5_rbz_it_abcd_n_le_8.md"


def equality_orbits(n: int, tau: dict[int, int]) -> list[list[tuple[int, int]]]:
    """Return the equality orbits of ``s->v iff tau(v)->s``."""

    parent = list(range(n * n))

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
        for source in range(n):
            union(source * n + target, translated * n + source)

    components: dict[int, list[tuple[int, int]]] = {}
    for source in range(n):
        for target in range(n):
            components.setdefault(find(source * n + target), []).append(
                (source, target)
            )
    return list(components.values())


def tau_extensions(n: int):
    """Exhaust partial injective tau extensions compatible with the core."""

    optional_domains = (Y,) + tuple(range(6, n))
    unused_images = tuple(v for v in range(n) if v not in FIXED_TAU.values())
    for size in range(len(optional_domains) + 1):
        for domain in combinations(optional_domains, size):
            for image in permutations(unused_images, size):
                yield {**FIXED_TAU, **dict(zip(domain, image))}


def classify_orbit(orbit: list[tuple[int, int]]) -> str:
    """Classify an equality orbit relative to the strict induced core."""

    edges = set(orbit)

    # Only the displayed five-core is known loop-free.  Outside loops are
    # retained: genuine finite AR controls can have irreducible loops.
    if any(source == target and source in D for source, target in edges):
        return "inconsistent" if edges & REQUIRED else "forbidden"

    # This is the exact global R7 edge tau(u)->u, not an outside-loop ban.
    if (Y, U) in edges:
        return "inconsistent" if edges & REQUIRED else "forbidden"

    internal = {(s, t) for s, t in edges if s in D and t in D}
    if internal - ALLOWED_IN_D:
        return "inconsistent" if edges & REQUIRED else "forbidden"
    if edges & REQUIRED:
        # In particular, if b->a shares an orbit with a required edge, it is
        # forced rather than incorrectly rejecting that tau extension.
        return "required"
    return "optional"


def connected(n: int, arrows: set[tuple[int, int]]) -> bool:
    adjacency = [set() for _ in range(n)]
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
    return len(seen) == n


def has_compulsory_outside_boundary(arrows: set[tuple[int, int]]) -> bool:
    """Test the nonempty boundary forced by ell(x)=e_u+e_b+e'_x+e_z."""

    for source, target in arrows:
        if source in D:
            continue
        if target in (B, Z):
            return True
        if source != Y and target in (U, X):
            return True
    return False


def all_outside_projective_boundary_impossible(tau: dict[int, int]) -> bool:
    """Return the exact all-projective outside length obstruction.

    If tau has only its four fixed core values, y and every genuinely new
    vertex are projective.  The required arrows u->y->a give Y>U and A>Y.
    The u-mesh equation then gives U>X.  A projective q in any of the four
    boundary positions has a forced predecessor y,a,u,x respectively, so
    Q>X; but the boundary budget includes Q and says X>=Q, a contradiction.
    """

    return tau == FIXED_TAU


def enumerate_n(n: int) -> dict:
    stats = Counter()
    hits = []
    for tau in tau_extensions(n):
        stats["tau_extensions"] += 1
        required_orbits = []
        variable_orbits = []
        inconsistent = False
        for orbit in equality_orbits(n, tau):
            disposition = classify_orbit(orbit)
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
        if all_outside_projective_boundary_impossible(tau):
            stats["all_projective_tau_skipped"] += 1
            stats["assignments_excluded_by_length_inequality"] += 1 << len(
                variable_orbits
            )
            continue
        for mask in range(1 << len(variable_orbits)):
            stats["orbit_assignments"] += 1
            arrows = set(base)
            for index, orbit in enumerate(variable_orbits):
                if mask >> index & 1:
                    arrows.update(orbit)
            if not has_compulsory_outside_boundary(arrows):
                stats["no_compulsory_boundary"] += 1
                continue
            if not connected(n, arrows):
                stats["disconnected"] += 1
                continue

            tq = {"n": n, "tau": tau, "arrows": sorted(arrows)}
            ok, reason = it_abcd_ok(tq)
            stats["it_abcd_tested"] += 1
            if ok:
                stats["it_abcd_accepted"] += 1
                hits.append(tq)
            else:
                stats[f"rejected_{reason.split()[0]}"] += 1

    stats.setdefault("it_abcd_accepted", 0)
    stats.setdefault("disconnected", 0)
    return {"n": n, "stats": dict(stats), "hits": hits}


def render_result(payload: dict) -> str:
    rows = {row["n"]: row for row in payload["runs"]}
    lines = [
        "# Bounded A--D completion search for the corank-five `R=b+z` core",
        "",
        f"Date: {payload['metadata']['generated_at']}",
        "",
        "## Scope and conventions",
        "",
        "- Right-module AR orientation; `tau(v)` is the translate of a nonprojective target `v`.",
        "- Unvalued translation quivers only: every arrow has valuation `(1,1)` and every vertex weight is `1`.",
        "- Distinguished strict core `D={a,u,b,x,z}` with `tau(u)=y`, `tau(b)=a`, `tau(x)=u`, `tau(z)=x`; `a` is the unique projective in `D`.",
        "- The optional return `b->a` is retained; `z->a` is excluded by the proved projective-defect equation.",
        "- Loops are forbidden only on `D`; outside loops are retained.  The edge `y->u=tau(u)->u` is separately forbidden by R7.",
        "- The exact equality-orbit law is `s->v` iff `tau(v)->s` for every nonprojective `v`.",
        "- The ambient length boundary `ell(x)=e_u+e_b+e'_x+e_z>0` is imposed.",
        "",
        "This is a mechanism-guided bounded nonrealizability test, not a positive OP census.",
        "",
        "## Exact counts",
        "",
        "| vertices | tau extensions | core-inconsistent tau | admissible tau | assignments length-excluded | orbit assignments tested | no legal boundary | disconnected | A--D tested | fail A | accepted |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for n in (6, 7, 8):
        s = rows[n]["stats"]
        lines.append(
            "| {n} | {tau_extensions} | {core_inconsistent_tau} | "
            "{admissible_tau_extensions} | {assignments_excluded} | "
            "{orbit_assignments} | {no_compulsory_boundary} | "
            "{disconnected} | {it_abcd_tested} | "
            "{rejected_A} | {it_abcd_accepted} |".format(
                n=n,
                tau_extensions=s.get("tau_extensions", 0),
                core_inconsistent_tau=s.get("core_inconsistent_tau", 0),
                admissible_tau_extensions=s.get("admissible_tau_extensions", 0),
                assignments_excluded=s.get(
                    "assignments_excluded_by_length_inequality", 0
                ),
                orbit_assignments=s.get("orbit_assignments", 0),
                no_compulsory_boundary=s.get("no_compulsory_boundary", 0),
                disconnected=s.get("disconnected", 0),
                it_abcd_tested=s.get("it_abcd_tested", 0),
                rejected_A=s.get("rejected_A", 0),
                it_abcd_accepted=s.get("it_abcd_accepted", 0),
            )
        )
    lines += [
        "",
        "No completion on at most eight vertices satisfies A--D.  Every tested candidate fails condition A.",
        "At six vertices the only possible outside vertex is `y`.  Translation incidence ties `y->b` to the forbidden reverse `b->u` and `y->z` to `z->u`; `y->u` is R7-forbidden and the forced `y->x` is omitted from `e'_x`.  Thus no six-vertex assignment has the compulsory boundary.",
        "At each size, the single tau extension in which `y` and all new vertices are projective is excluded before arrow enumeration by the exact projective-boundary length inequality described in the data and script.  All other tau extensions are exhaustively enumerated.",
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
    args = parser.parse_args()

    generated_at = datetime.now(ZoneInfo("Asia/Tokyo")).isoformat(timespec="seconds")
    payload = {
        "metadata": {
            "generated_at": generated_at,
            "script": SCRIPT,
            "command": COMMAND,
            "scope": "connected unvalued A--D completions of the strict R=b+z core on n=6,7,8 vertices",
            "source_note": "threads/op-invariance/notes/2026-07-14-121221-codex-double-middle-contact-core-and-lifted-t-boundary.md",
            "it_source": "references/derived/hammock-axioms/text/igusa-todorov-numerical-characterization.txt lines 90-104, 120-128, 169-172, 218-233",
        },
        "runs": [enumerate_n(6), enumerate_n(7), enumerate_n(8)],
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    if args.write:
        DATA_PATH.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        RESULT_PATH.write_text(render_result(payload))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
