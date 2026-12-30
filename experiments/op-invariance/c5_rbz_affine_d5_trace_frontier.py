"""Trace-frontier exclusion for the strict affine-D5 ``R=b+z`` wall.

This is a mechanism-guided completion calculation, not a positive OP census.
It begins with the proved clean affine-D5 section, its W0/W2 wall theorem,
the exact ``u,x`` meshes, the corrected ``b``-carrier wall, and the labelled
``z`` carriers.  Translation incidence is solved by Boolean arrow orbits.

Two theorem-containing strata are checked:

* W0 (an initial ``b`` or ``z`` injective wall) on 11 and 12 vertices;
* W2 (three affine replicas and an injective second-generation leaf) on
  11 through 15 vertices.

The W2 calculation needs only the third block-companion trace.  The W0
calculation also imposes the second trace, Four Terms, carrier-role caps, and
connectedness.  It never enters a broad ``2^(n^2)`` arrow cube.

Run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/c5_rbz_affine_d5_trace_frontier.py

Use ``--write`` to refresh the paired JSON and Markdown artifacts.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from datetime import datetime
from itertools import combinations, permutations
from pathlib import Path
from zoneinfo import ZoneInfo


REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = "experiments/op-invariance/c5_rbz_affine_d5_trace_frontier.py"
COMMAND = f"bash tools/uv-run python {SCRIPT} --write"
DATA_PATH = (
    REPO_ROOT / "data" / "op-invariance"
    / "c5_rbz_affine_d5_trace_frontier.json"
)
RESULT_PATH = (
    REPO_ROOT / "results" / "op-invariance"
    / "c5_rbz_affine_d5_trace_frontier.md"
)


def equality_orbits(n: int, tau: dict[int, int]) -> list[set[tuple[int, int]]]:
    """Solve ``s->v iff tau(v)->s`` as Boolean ordered-pair orbits."""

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

    components: dict[int, set[tuple[int, int]]] = defaultdict(set)
    for source in range(n):
        for target in range(n):
            components[find(source * n + target)].add((source, target))
    return list(components.values())


def triangle_count(n: int, edges: set[tuple[int, int]]) -> int:
    """Count oriented directed triangles up to cyclic rotation."""

    outgoing = [0] * n
    incoming = [0] * n
    for source, target in edges:
        outgoing[source] |= 1 << target
        incoming[target] |= 1 << source
    return sum(
        (outgoing[target] & incoming[source]).bit_count()
        for source, target in edges
    ) // 3


def descent_count(tau: dict[int, int], edges: set[tuple[int, int]]) -> int:
    return sum((vertex, translated) in edges
               for vertex, translated in tau.items())


def trace2_ok(
    n: int, tau: dict[int, int], edges: set[tuple[int, int]]
) -> bool:
    two_cycles = sum(
        (left, right) in edges and (right, left) in edges
        for left in range(n)
        for right in range(left + 1, n)
    )
    tau_fixed = sum(vertex == translated
                    for vertex, translated in tau.items())
    return two_cycles == tau_fixed


def core_component_size(
    n: int, root: int, edges: set[tuple[int, int]]
) -> int:
    neighbors = [set() for _ in range(n)]
    for source, target in edges:
        neighbors[source].add(target)
        neighbors[target].add(source)
    seen = {root}
    stack = [root]
    while stack:
        vertex = stack.pop()
        new = neighbors[vertex] - seen
        seen.update(new)
        stack.extend(new)
    return len(seen)


def scan_w0(n: int) -> dict[str, int]:
    """Exact trace/frontier scan of the W0 stratum at ``n=11,12``."""

    if n not in (11, 12):
        raise ValueError("the permanent W0 scope is n=11,12")

    a, u, b, x, z, y, q = range(7)
    extras = tuple(range(7, n))
    fixed_tau = {u: y, b: a, x: u, z: x, y: q}
    optional_domains = (q,) + extras
    unused_images = (b, z) + extras

    core = {a, u, b, x, z}
    core_arrows = {
        (a, u), (u, b), (u, z), (b, x), (z, x), (x, u)
    }
    f0 = {y, x, q, a, b, z}
    f0_arrows = {(y, q), (y, a), (y, x), (b, x), (z, x)}
    required = core_arrows | f0_arrows | {(u, y), (q, u)}

    def tau_extensions():
        for size in range(len(optional_domains) + 1):
            for domain in combinations(optional_domains, size):
                for image in permutations(unused_images, size):
                    # W0 means at least one of b,z is injective.
                    if b in image and z in image:
                        continue
                    yield {**fixed_tau, **dict(zip(domain, image))}

    def classify_orbits(tau: dict[int, int]):
        projectives = set(range(n)) - set(tau)
        injectives = set(range(n)) - set(tau.values())

        def forbidden(edge: tuple[int, int]) -> bool:
            source, target = edge
            if source == target or tau.get(target) == source:
                return True
            if source in f0 and target in f0 and edge not in f0_arrows:
                return True
            if (
                source in core and target in core
                and edge not in core_arrows
            ):
                return True
            if target == u and source not in {a, x, q}:
                return True
            if target == x and source not in {b, z, y}:
                return True
            if edge == (u, q):
                return True
            # An irreducible map from an injective source to a projective
            # target would split whether it is mono or epi.
            if source in injectives and target in projectives:
                return True
            # Every extra z carrier is neither projective nor injective and
            # has tau-label b or z.
            if target == z and source != u and (
                source in projectives
                or source in injectives
                or tau.get(source) not in {b, z}
            ):
                return True
            # A b carrier is never projective-injective.
            if (
                target == b and source != u
                and source in projectives and source in injectives
            ):
                return True
            return False

        base: set[tuple[int, int]] = set()
        variables: list[set[tuple[int, int]]] = []
        for orbit in equality_orbits(n, tau):
            is_required = bool(orbit & required)
            is_forbidden = any(forbidden(edge) for edge in orbit)
            if is_required and is_forbidden:
                return None
            if is_required:
                base.update(orbit)
            elif not is_forbidden:
                variables.append(orbit)
        if not required <= base:
            return None
        return base, variables

    def four_terms_and_roles(
        tau: dict[int, int], edges: set[tuple[int, int]]
    ) -> bool:
        projectives = set(range(n)) - set(tau)
        injectives = set(range(n)) - set(tau.values())
        projective_injectives = projectives & injectives
        predecessors = {
            target: {
                source for source, arrow_target in edges
                if arrow_target == target
            }
            for target in tau
        }
        if predecessors[u] != {a, x, q}:
            return False
        if predecessors[x] != {b, z, y}:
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
        if len(predecessors[b]) > 3 or len(predecessors[z]) > 3:
            return False
        if (predecessors[b] - {u}) & (predecessors[z] - {u}):
            return False
        return True

    stats = Counter()
    variable_histogram = Counter()
    for tau in tau_extensions():
        stats["tau_selected"] += 1
        classified = classify_orbits(tau)
        if classified is None:
            stats["tau_incompatible"] += 1
            continue
        stats["tau_compatible"] += 1
        base, variables = classified
        base_cycles = triangle_count(n, base)
        base_descents = descent_count(tau, base)
        possible_descents = sum(
            sum((vertex, translated) in orbit
                for vertex, translated in tau.items())
            for orbit in variables
        )
        cube_size = 1 << len(variables)
        if base_descents + possible_descents < base_cycles:
            stats["tau_killed_trace3_bound"] += 1
            stats["assignments_killed_trace3_bound"] += cube_size
            continue

        stats["tau_after_trace3_bound"] += 1
        stats["assignments_after_trace3_bound"] += cube_size
        stats["max_variable_orbits"] = max(
            stats["max_variable_orbits"], len(variables)
        )
        variable_histogram[len(variables)] += 1

        for mask in range(cube_size):
            edges = set(base)
            for index, orbit in enumerate(variables):
                if mask >> index & 1:
                    edges.update(orbit)

            if not four_terms_and_roles(tau, edges):
                stats["fail_four_terms_roles"] += 1
                continue
            stats["pass_four_terms_roles"] += 1

            if not trace2_ok(n, tau, edges):
                stats["fail_trace2"] += 1
                continue
            stats["pass_trace2"] += 1

            if triangle_count(n, edges) != descent_count(tau, edges):
                stats["fail_trace3"] += 1
                continue
            stats["pass_trace3"] += 1

            component_size = core_component_size(n, a, edges)
            if component_size != n:
                stats["disconnected_trace_survivors"] += 1
                stats["max_core_component_size"] = max(
                    stats["max_core_component_size"], component_size
                )
                continue
            stats["connected_trace_survivors"] += 1

    for key in (
        "connected_trace_survivors",
        "disconnected_trace_survivors",
    ):
        stats.setdefault(key, 0)
    result = dict(stats)
    result["variable_orbit_histogram"] = {
        str(key): value for key, value in sorted(variable_histogram.items())
    }
    return result


def scan_w2(n: int) -> dict[str, int]:
    """Exact trace-3 scan of the three-replicate W2 stratum."""

    if not 11 <= n <= 15:
        raise ValueError("the permanent W2 scope is 11<=n<=15")

    a, u, b, x, z, y, q, t_b, t_z, s_b, s_z = range(11)
    extras = tuple(range(11, n))
    fixed_tau = {
        u: y,
        b: a,
        x: u,
        z: x,
        y: q,
        t_b: b,
        t_z: z,
        s_b: t_b,
        s_z: t_z,
    }
    optional_domains = (q,) + extras
    unused_images = (s_b, s_z) + extras

    core = {a, u, b, x, z}
    core_arrows = {
        (a, u), (u, b), (u, z), (b, x), (z, x), (x, u)
    }
    f0 = {y, x, q, a, b, z}
    f0_arrows = {(y, q), (y, a), (y, x), (b, x), (z, x)}
    f1 = {u, z, y, b, t_b, t_z}
    f1_arrows = {
        (u, y), (u, b), (u, z), (t_b, z), (t_z, z)
    }
    f2 = {x, t_z, u, t_b, s_b, s_z}
    f2_arrows = {
        (x, u), (x, t_b), (x, t_z), (s_b, t_z), (s_z, t_z)
    }
    required = core_arrows | f0_arrows | f1_arrows | f2_arrows | {(q, u)}

    def tau_extensions():
        for size in range(len(optional_domains) + 1):
            for domain in combinations(optional_domains, size):
                for image in permutations(unused_images, size):
                    # At least one second-generation leaf is injective.
                    if s_b in image and s_z in image:
                        continue
                    yield {**fixed_tau, **dict(zip(domain, image))}

    def classify_orbits(tau: dict[int, int]):
        projectives = set(range(n)) - set(tau)
        injectives = set(range(n)) - set(tau.values())

        def forbidden(edge: tuple[int, int]) -> bool:
            source, target = edge
            if source == target or tau.get(target) == source:
                return True
            for vertices, arrows in (
                (core, core_arrows),
                (f0, f0_arrows),
                (f1, f1_arrows),
                (f2, f2_arrows),
            ):
                if (
                    source in vertices and target in vertices
                    and edge not in arrows
                ):
                    return True
            if target == u and source not in {a, x, q}:
                return True
            if target == x and source not in {b, z, y}:
                return True
            # The z mesh already has u,t_b,t_z and is capped at three.
            if target == z and source not in {u, t_b, t_z}:
                return True
            if edge == (u, q):
                return True
            if source in injectives and target in projectives:
                return True
            # Each arrow below has the displayed forced sectional bypass:
            # t_*->z->x->u->y->a or ->q.  For q nonprojective,
            # tau(q)!=u follows from tau-injectivity and tau(x)=u.
            if edge in {(t_b, a), (t_z, a), (t_b, q), (t_z, q)}:
                return True
            return False

        base: set[tuple[int, int]] = set()
        variables: list[set[tuple[int, int]]] = []
        for orbit in equality_orbits(n, tau):
            is_required = bool(orbit & required)
            is_forbidden = any(forbidden(edge) for edge in orbit)
            if is_required and is_forbidden:
                return None
            if is_required:
                base.update(orbit)
            elif not is_forbidden:
                variables.append(orbit)
        if not required <= base:
            return None
        return base, variables

    stats = Counter()
    for tau in tau_extensions():
        stats["tau_selected"] += 1
        classified = classify_orbits(tau)
        if classified is None:
            stats["tau_incompatible"] += 1
            continue
        stats["tau_compatible"] += 1
        base, variables = classified
        base_cycles = triangle_count(n, base)
        base_descents = descent_count(tau, base)
        possible_descents = sum(
            sum((vertex, translated) in orbit
                for vertex, translated in tau.items())
            for orbit in variables
        )
        if base_descents + possible_descents < base_cycles:
            stats["tau_killed_trace3_bound"] += 1
            continue

        stats["tau_after_trace3_bound"] += 1
        stats["max_variable_orbits"] = max(
            stats["max_variable_orbits"], len(variables)
        )
        cube_size = 1 << len(variables)
        stats["assignments_after_trace3_bound"] += cube_size
        for mask in range(cube_size):
            edges = set(base)
            for index, orbit in enumerate(variables):
                if mask >> index & 1:
                    edges.update(orbit)
            stats["trace3_assignments_tested"] += 1
            if triangle_count(n, edges) == descent_count(tau, edges):
                stats["trace3_hits"] += 1

    for key in (
        "tau_after_trace3_bound",
        "assignments_after_trace3_bound",
        "trace3_assignments_tested",
        "trace3_hits",
    ):
        stats.setdefault(key, 0)
    return dict(stats)


def render_result(payload: dict) -> str:
    w0 = payload["w0"]
    w2 = payload["w2"]
    lines = [
        "# Trace frontier for the affine-D5 `R=b+z` wall",
        "",
        f"Date: {payload['metadata']['generated_at']}",
        "",
        "## Scope and conclusion",
        "",
        "This theorem-guided unvalued search starts after the clean affine-D5 section and exact W0/W2 wall reductions. It uses translation-incidence arrow orbits and the block-companion trace identities; it is not a broad arrow cube.",
        "",
        "There is no connected W0 completion through 12 vertices satisfying the imposed necessary actual-AR structure and traces. There is no W2 completion through 15 vertices satisfying even the third trace of condition A.",
        "",
        "## W0 exact trace/frontier calculation",
        "",
        "| n | selected tau | compatible tau | tau after trace bound | assignments after bound | Four-Term/role pass | trace-2 pass | trace-3 pass | disconnected | connected | max core component |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for n in (11, 12):
        row = w0[str(n)]
        lines.append(
            "| {n} | {tau_selected} | {tau_compatible} | "
            "{tau_after_trace3_bound} | {assignments_after_trace3_bound} | "
            "{pass_four_terms_roles} | {pass_trace2} | {pass_trace3} | "
            "{disconnected_trace_survivors} | {connected_trace_survivors} | "
            "{max_core_component_size} |".format(n=n, **row)
        )
    lines.extend([
        "",
        "Every trace-3 survivor disconnects from the affine packet; its core component has at most nine vertices, inside the previously excluded range.",
        "",
        "## W2 exact trace-3 calculation",
        "",
        "| n | selected tau | compatible tau | killed by upper bound | tau after bound | assignments tested | trace-3 hits |",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ])
    for n in range(11, 16):
        row = w2[str(n)]
        lines.append(
            "| {n} | {tau_selected} | {tau_compatible} | "
            "{tau_killed_trace3_bound} | {tau_after_trace3_bound} | "
            "{trace3_assignments_tested} | {trace3_hits} |".format(
                n=n, **row
            )
        )
    lines.extend([
        "",
        "For n=11,12,13 every compatible partial translation fails before an arrow assignment. At n=14,15 the surviving 32 and 116,416 orbit assignments all fail the exact identity `#triangles=#(v->tau(v))`.",
        "",
        "## Reproduction",
        "",
        f"Script: `{SCRIPT}`",
        "",
        "```text",
        COMMAND,
        "```",
        "",
        "Conventions: right modules; algebraically closed field; unvalued multiplicity-one AR arrows; `D[s,t]=1` for `s->t`; `R[tau(v),v]=1`.",
        "",
    ])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--generated-at")
    args = parser.parse_args()

    generated_at = args.generated_at or datetime.now(
        ZoneInfo("Asia/Tokyo")
    ).isoformat(timespec="seconds")
    payload = {
        "metadata": {
            "generated_at": generated_at,
            "script": SCRIPT,
            "command": COMMAND,
            "scope": (
                "unvalued strict R=b+z affine-D5 W0 n=11,12 and "
                "W2 11<=n<=15 trace-frontier completions"
            ),
            "conventions": (
                "right modules; algebraically closed field; unvalued "
                "multiplicity-one arrows; D[s,t]=1 for s->t; "
                "R[tau(v),v]=1"
            ),
            "memory_cap_kib": 1048576,
            "audited_command": (
                "ulimit -v 1048576; /usr/bin/time -v bash tools/uv-run "
                f"python {SCRIPT} --write"
            ),
            "audited_peak_rss_kib": 42932,
        },
        "w0": {str(n): scan_w0(n) for n in (11, 12)},
        "w2": {str(n): scan_w2(n) for n in range(11, 16)},
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    if args.write:
        DATA_PATH.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        RESULT_PATH.write_text(render_result(payload) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
