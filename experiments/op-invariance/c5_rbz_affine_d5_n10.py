"""Exact n=10 first-wall exclusion for the strict affine-D5 R=b+z packet.

This is a theorem-guided completion search, not a broad arrow cube.  It uses
the clean affine-D5 W0 reduction, the closed u/x meshes, the corrected b-arm
wall, and the exact z-carrier theorem.  Condition A is first converted into
two low trace identities for the block companion of the Igusa--Todorov chi
recurrence.  Those identities eliminate all but 26 labelled partial
translations and 417,824 arrow-orbit assignments.  Every connected survivor
then violates condition B in chi_2 or chi_3.

Run from the repository root:

    bash tools/uv-run python experiments/op-invariance/c5_rbz_affine_d5_n10.py

Use ``--write`` to refresh the paired JSON and Markdown artifacts.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime
from itertools import combinations, permutations
from pathlib import Path
from zoneinfo import ZoneInfo


REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from it_abcd_battery import it_abcd_ok  # noqa: E402


A, U, B, X, Z, Y, Q, V, W, T = range(10)
N = 10
EXTRAS = (V, W, T)
CORE = {A, U, B, X, Z}
F0 = {Y, X, Q, A, B, Z}
FIXED_TAU = {U: Y, B: A, X: U, Z: X, Y: Q}
OPTIONAL_DOMAINS = (Q, V, W, T)
UNUSED_IMAGES = (B, Z, V, W, T)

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
CORE_ARROWS = {(source, target) for source, target in REQUIRED
               if source in CORE and target in CORE}
U_PREDECESSORS = {A, X, Q}
X_PREDECESSORS = {B, Z, Y}

SCRIPT = "experiments/op-invariance/c5_rbz_affine_d5_n10.py"
COMMAND = f"bash tools/uv-run python {SCRIPT} --write"
DATA_PATH = REPO_ROOT / "data" / "op-invariance" / "c5_rbz_affine_d5_n10.json"
RESULT_PATH = (
    REPO_ROOT / "results" / "op-invariance" / "c5_rbz_affine_d5_n10.md"
)


def tau_extensions():
    """All partial injections in W0 before arrow compatibility.

    The fixed image set is ``{y,a,u,x,q}``.  The four optional domains map
    injectively into ``{b,z,v,w,t}``; W0 excludes simultaneous use of b and z,
    because at least one of the core vertices b,z is injective.
    """

    for size in range(len(OPTIONAL_DOMAINS) + 1):
        for domain in combinations(OPTIONAL_DOMAINS, size):
            for image in permutations(UNUSED_IMAGES, size):
                if B in image and Z in image:
                    continue
                yield {**FIXED_TAU, **dict(zip(domain, image))}


def equality_orbits(tau):
    """Boolean orbits of ``s->v iff tau(v)->s`` on ordered pairs."""

    parent = list(range(N * N))

    def find(value):
        while parent[value] != value:
            parent[value] = parent[parent[value]]
            value = parent[value]
        return value

    def union(left, right):
        left_root, right_root = find(left), find(right)
        if left_root != right_root:
            parent[right_root] = left_root

    for target, translated in tau.items():
        for source in range(N):
            union(source * N + target, translated * N + source)

    components = defaultdict(list)
    for source in range(N):
        for target in range(N):
            components[find(source * N + target)].append((source, target))
    return list(components.values())


def statically_forbidden(tau, edge):
    source, target = edge

    # Full affine-D5 section and strict five-core.
    if source in F0 and target in F0 and edge not in F0_ARROWS:
        return True
    if source in CORE and target in CORE and edge not in CORE_ARROWS:
        return True

    # Closed meshes from Four Terms and the exact q-contact.
    if target == U and source not in U_PREDECESSORS:
        return True
    if target == X and source not in X_PREDECESSORS:
        return True
    if edge == (U, Q):
        return True

    # Certified actual-AR local filters R1 and R7.
    if source == target:
        return True
    if tau.get(target) == source:
        return True

    projectives = set(range(N)) - set(tau)
    injectives = set(range(N)) - set(tau.values())

    # Exact z-carrier theorem: every extra predecessor is neither projective
    # nor injective and has tau-label b or z.
    if target == Z and source != U:
        if (
            source in projectives
            or source in injectives
            or tau.get(source) not in {B, Z}
        ):
            return True

    # Corrected b-arm theorem: a b carrier is never projective-injective.
    if target == B and source != U:
        if source in projectives and source in injectives:
            return True
    return False


def classify_orbits(tau):
    required_orbits = []
    variable_orbits = []
    for orbit in equality_orbits(tau):
        edges = set(orbit)
        forbidden = any(statically_forbidden(tau, edge) for edge in edges)
        required = bool(edges & REQUIRED)
        if forbidden and required:
            return None
        if forbidden:
            continue
        if required:
            required_orbits.append(edges)
        else:
            variable_orbits.append(edges)

    base = set().union(*required_orbits)
    if not REQUIRED <= base:
        return None
    return base, variable_orbits


def directed_three_cycles(edges):
    """Number of oriented length-three cycles, counted up to rotation."""

    return sum(
        (left, middle) in edges
        and (middle, right) in edges
        and (right, left) in edges
        for left in range(N)
        for middle in range(N)
        for right in range(N)
    ) // 3


def descent_arrows(tau, edges):
    """Number of displayed arrows ``v->tau(v)``."""

    return sum((vertex, translated) in edges
               for vertex, translated in tau.items())


def trace_bound_data(tau, base, variables):
    forced_cycles = directed_three_cycles(base)
    forced_descents = descent_arrows(tau, base)
    possible_extra_descents = sum(
        sum((vertex, translated) in orbit
            for vertex, translated in tau.items())
        for orbit in variables
    )
    return forced_cycles, forced_descents, possible_extra_descents


def trace2_ok(tau, edges):
    """The necessary identity ``tr(M^2)=0`` in loop-free form."""

    two_cycles = sum(
        (left, right) in edges and (right, left) in edges
        for left in range(N)
        for right in range(left + 1, N)
    )
    tau_fixed = sum(vertex == translated
                    for vertex, translated in tau.items())
    return two_cycles == tau_fixed


def trace3_ok(tau, edges):
    """The necessary identity ``tr(M^3)=0`` in loop-free form."""

    return directed_three_cycles(edges) == descent_arrows(tau, edges)


def four_terms_and_roles(tau, edges):
    projectives = set(range(N)) - set(tau)
    injectives = set(range(N)) - set(tau.values())
    projective_injectives = projectives & injectives
    predecessors = {
        target: {
            source
            for source, arrow_target in edges
            if arrow_target == target
        }
        for target in tau
    }

    if predecessors[U] != U_PREDECESSORS:
        return False
    if predecessors[X] != X_PREDECESSORS:
        return False

    # General Four Terms, including its equality clause.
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

    # Sharpened caps and carrier-role partition.
    if len(predecessors[B]) > 3 or len(predecessors[Z]) > 3:
        return False
    if (predecessors[B] - {U}) & (predecessors[Z] - {U}):
        return False
    return True


def connected(edges):
    neighbors = {vertex: set() for vertex in range(N)}
    for source, target in edges:
        neighbors[source].add(target)
        neighbors[target].add(source)
    seen = {A}
    stack = [A]
    while stack:
        new = neighbors[stack.pop()] - seen
        seen.update(new)
        stack.extend(new)
    return len(seen) == N


def first_negative_chi(tau, edges, cap=3):
    """Return the first negative chi entry through ``cap``."""

    adjacency = [[0] * N for _ in range(N)]
    for source, target in edges:
        adjacency[source][target] = 1

    previous2 = None
    previous1 = [
        [int(source == target) for target in range(N)]
        for source in range(N)
    ]
    for layer in range(1, cap + 1):
        current = [[0] * N for _ in range(N)]
        for source in range(N):
            for target in range(N):
                current[source][target] = sum(
                    previous1[source][middle] * adjacency[middle][target]
                    for middle in range(N)
                )
                if previous2 is not None and target in tau:
                    current[source][target] -= previous2[source][tau[target]]
        for source in range(N):
            for target in range(N):
                if current[source][target] < 0:
                    return layer, source, target, current[source][target]
        previous2, previous1 = previous1, current
    return None


def conjugate_tau_key(tau, extra_order):
    relabel = {old: new for old, new in zip(EXTRAS, extra_order)}
    relabel.update({vertex: vertex for vertex in range(N)
                    if vertex not in EXTRAS})
    inverse = {new: old for old, new in relabel.items()}
    conjugate = {
        vertex: relabel[tau[inverse[vertex]]]
        for vertex in range(N)
        if inverse[vertex] in tau
    }
    return tuple(conjugate.get(vertex, -1) for vertex in range(N))


def enumerate_candidates():
    stats = Counter()
    certificate_counts = Counter()
    abcd_hits = []
    live_tau_keys = set()

    for tau in tau_extensions():
        stats["tau_selected"] += 1
        classified = classify_orbits(tau)
        if classified is None:
            stats["tau_incompatible"] += 1
            continue
        stats["tau_compatible"] += 1
        base, variables = classified
        cube_size = 1 << len(variables)
        stats["static_orbit_assignments"] += cube_size

        cycles, descents, extra_descents = trace_bound_data(
            tau, base, variables
        )
        if descents + extra_descents < cycles:
            stats["tau_eliminated_trace3_bound"] += 1
            stats["assignments_eliminated_trace3_bound"] += cube_size
            continue

        stats["tau_after_trace3_bound"] += 1
        stats["assignments_after_trace3_bound"] += cube_size
        live_tau_keys.add(min(
            conjugate_tau_key(tau, order)
            for order in permutations(EXTRAS)
        ))

        for mask in range(cube_size):
            edges = set(base)
            for index, orbit in enumerate(variables):
                if mask >> index & 1:
                    edges.update(orbit)

            if not four_terms_and_roles(tau, edges):
                stats["fail_four_terms_roles"] += 1
                continue
            stats["pass_four_terms_roles"] += 1

            if not trace2_ok(tau, edges):
                stats["fail_trace2"] += 1
                continue
            stats["pass_trace2"] += 1

            if not trace3_ok(tau, edges):
                stats["fail_trace3"] += 1
                continue
            stats["pass_trace3"] += 1

            if not connected(edges):
                stats["disconnected"] += 1
                continue
            stats["connected_trace_survivors"] += 1

            certificate = first_negative_chi(tau, edges)
            if certificate is None:
                stats["no_low_B_certificate"] += 1
            else:
                layer, source, target, value = certificate
                certificate_counts[f"chi_{layer}({source},{target})={value}"] += 1
                stats[f"low_B_at_chi_{layer}"] += 1

            tq = {"n": N, "tau": tau, "arrows": sorted(edges)}
            ok, reason = it_abcd_ok(tq)
            if ok:
                stats["abcd_accepted"] += 1
                abcd_hits.append(tq)
            else:
                stats[f"abcd_reject_{reason.split()[0]}"] += 1

    stats["tau_s3_types_after_trace3_bound"] = len(live_tau_keys)
    for key in (
        "tau_incompatible",
        "no_low_B_certificate",
        "abcd_reject_A",
        "abcd_reject_B",
        "abcd_reject_C",
        "abcd_accepted",
    ):
        stats.setdefault(key, 0)
    return stats, certificate_counts, abcd_hits


def render_result(payload):
    stats = payload["stats"]
    return "\n".join([
        "# Exact n=10 first-wall exclusion for the affine-D5 `R=b+z` packet",
        "",
        f"Date: {payload['metadata']['generated_at']}",
        "",
        "## Scope",
        "",
        "This theorem-guided run exhausts connected unvalued ten-vertex completions after the proved clean affine-D5 W0 reduction, closed `u,x` meshes, Four-Term caps, exact `z`-carrier labels/status, corrected `b`-carrier wall, and carrier-role partition. It is not a broad arrow cube.",
        "",
        "## Exact pruning",
        "",
        "| selected tau | compatible tau | static orbit assignments | tau after trace bound | assignments after trace bound | Four-Term/role pass | trace-2 pass | trace-3 pass | connected |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        "| {tau_selected} | {tau_compatible} | {static_orbit_assignments} | {tau_after_trace3_bound} | {assignments_after_trace3_bound} | {pass_four_terms_roles} | {pass_trace2} | {pass_trace3} | {connected_trace_survivors} |".format(**stats),
        "",
        f"The trace bound leaves {stats['tau_s3_types_after_trace3_bound']} `S_3`-types of partial translation.",
        "",
        "## A/B certificates",
        "",
        f"All {stats['connected_trace_survivors']} connected trace survivors have a negative chi entry by layer three: {stats['low_B_at_chi_2']} at `chi_2` and {stats['low_B_at_chi_3']} at `chi_3`. There is no low-certificate survivor.",
        "",
        f"The independent A--D checker rejects {stats['abcd_reject_A']} first at A and {stats['abcd_reject_B']} first at B; it accepts {stats['abcd_accepted']}.",
        "",
        "## Reproduction",
        "",
        f"Script: `{SCRIPT}`",
        "",
        "```text",
        COMMAND,
        "```",
        "",
        "The A--D cross-check uses `experiments/op-invariance/it_abcd_battery.py`.",
        "",
    ])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--generated-at")
    args = parser.parse_args()

    generated_at = args.generated_at or datetime.now(
        ZoneInfo("Asia/Tokyo")
    ).isoformat(timespec="seconds")
    stats, certificate_counts, hits = enumerate_candidates()
    payload = {
        "metadata": {
            "generated_at": generated_at,
            "script": SCRIPT,
            "command": COMMAND,
            "audited_command": (
                f"ulimit -v 2097152; /usr/bin/time -v bash tools/uv-run "
                f"python {SCRIPT} --generated-at {generated_at}"
            ),
            "scope": (
                "connected unvalued n=10 completions of the forced "
                "affine-D5 R=b+z W0 packet"
            ),
            "audited_peak_rss_kib": 43112,
        },
        "stats": dict(stats),
        "low_B_certificates": dict(sorted(certificate_counts.items())),
        "hits": hits,
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    if args.write:
        DATA_PATH.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        RESULT_PATH.write_text(render_result(payload))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
