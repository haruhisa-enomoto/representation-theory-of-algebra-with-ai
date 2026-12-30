"""Systematic and constrained-random search over genuine translation quivers.

This instrument is independent of the forward-knitting generator corrected in
2026-07-13-0153-codex-synthetic-translation-quiver-axiom-correction.md.
For a fixed injective partial translation tau, the identities

    mult(y -> x) = mult(tau(x) -> y)

partition all ordered vertex pairs into equality orbits.  Assigning one
multiplicity to each orbit therefore preserves the translation axiom by
construction, including after every edge choice.  For acyclic quivers we may
topologically relabel the vertices, so exhaustive assignments to the orbits
whose edges all point from smaller to larger vertices cover every isomorphism
type (with labeled/topological duplication).

Default fixed scope:
  * all connected acyclic multiplicity-free translation-incidence TQs on
    n <= 6, with Brenner's extra nonempty-mesh convention counted separately;
  * all connected acyclic translation-incidence multiquivers of multiplicity
    at most 2 on n <= 5;
  * constrained random binary and multiplicity-2 samples on larger n;
  * A0--A5 and Brenner H1/H2 filters, plus real-AR controls;
  * independent re-audit of the 68 malformed asymmetric witnesses.

Run from repository root:

  bash tools/uv-run python \
    experiments/op-invariance/genuine_tq_orbit_class_hunt.py
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import combinations, permutations, product
import json
from math import comb
import random
from pathlib import Path

from subcat.op_packet import (
    TranslationQuiver as PacketTranslationQuiver,
    chain_sigma_orbits,
    e1_matrix,
    e1_terms,
    sigma_arrow_orbits,
)


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_JSON = ROOT / "data" / "op-invariance" / "genuine_tq_orbit_class_hunt.json"
DEFAULT_MD = ROOT / "results" / "op-invariance" / "genuine_tq_orbit_class_hunt.md"
DEFAULT_E1_JSON = (
    ROOT / "data" / "op-invariance" / "acyclic_tq_ordered_e1_audit.json"
)
DEFAULT_E1_MD = (
    ROOT / "results" / "op-invariance" / "acyclic_tq_ordered_e1_audit.md"
)
DEFAULT_GREEN_JSON = (
    ROOT / "data" / "op-invariance" / "acyclic_tq_linear_ladder_audit.json"
)
DEFAULT_GREEN_MD = (
    ROOT / "results" / "op-invariance" / "acyclic_tq_linear_ladder_audit.md"
)
DEFAULT_SINGLE_MIDDLE_JSON = (
    ROOT / "data" / "op-invariance" / "acyclic_tq_single_middle_op_audit.json"
)
DEFAULT_SINGLE_MIDDLE_MD = (
    ROOT / "results" / "op-invariance" / "acyclic_tq_single_middle_op_audit.md"
)


# ---------------------------------------------------------------- validation


def counter_edges(edges):
    return Counter(tuple(edge) for edge in edges)


def reverse_tq(tq):
    tau = {int(x): int(y) for x, y in tq["tau"].items()}
    if len(set(tau.values())) != len(tau):
        raise ValueError("cannot reverse a noninjective translation")
    return {
        "n": tq["n"],
        "arrows": [(target, source) for source, target in tq["arrows"]],
        "tau": {target: source for source, target in tau.items()},
    }


def validate_tq(tq):
    n = tq["n"]
    arrows = counter_edges(tq["arrows"])
    tau = {int(x): int(y) for x, y in tq["tau"].items()}
    range_ok = all(0 <= x < n and 0 <= y < n for x, y in tau.items()) and all(
        0 <= source < n and 0 <= target < n for source, target in arrows
    )
    tau_injective = len(set(tau.values())) == len(tau)
    defects = [
        {
            "x": x,
            "tau_x": tau_x,
            "y": y,
            "multiplicity_y_to_x": arrows[(y, x)],
            "multiplicity_tau_x_to_y": arrows[(tau_x, y)],
        }
        for x, tau_x in sorted(tau.items())
        for y in range(n)
        if arrows[(y, x)] != arrows[(tau_x, y)]
    ]
    image = set(tau.values())
    nonempty_meshes = all(
        any(arrows[(y, x)] for y in range(n))
        for x in tau
    )
    return {
        "range_ok": range_ok,
        "tau_injective": tau_injective,
        "translation_axiom": not defects,
        "translation_defects": defects,
        # Brenner imposes this in addition to incidence equality, while noting
        # that it is not generally part of the definition of translation
        # quiver (LNM 1177, extracted text lines 164--176).
        "nonempty_translation_meshes": nonempty_meshes,
        "projectives": [x for x in range(n) if x not in tau],
        "injectives": [x for x in range(n) if x not in image],
        "wall_sizes_match": n - len(tau) == n - len(image),
        "loop_free": all(source != target for source, target in arrows),
        "multiplicity_free": all(value == 1 for value in arrows.values()),
    }


def adjacency(tq):
    n = tq["n"]
    incoming = [[] for _ in range(n)]
    outgoing = [[] for _ in range(n)]
    for (source, target), multiplicity in counter_edges(tq["arrows"]).items():
        incoming[target].extend([source] * multiplicity)
        outgoing[source].extend([target] * multiplicity)
    return incoming, outgoing


def topological_order(tq):
    incoming, outgoing = adjacency(tq)
    indegree = [len(set(row)) for row in incoming]
    ready = deque(x for x in range(tq["n"]) if indegree[x] == 0)
    order = []
    while ready:
        x = ready.popleft()
        order.append(x)
        for y in set(outgoing[x]):
            indegree[y] -= 1
            if indegree[y] == 0:
                ready.append(y)
    return order if len(order) == tq["n"] else None


def weakly_connected(tq):
    n = tq["n"]
    if n <= 1:
        return True
    graph = [set() for _ in range(n)]
    for source, target in counter_edges(tq["arrows"]):
        graph[source].add(target)
        graph[target].add(source)
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in graph[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == n


# -------------------------------------------------------------- ladder engine


def ladder_good(tq, deleted_mask, cap=200, incoming=None):
    n = tq["n"]
    tau = {int(x): int(y) for x, y in tq["tau"].items()}
    if incoming is None:
        incoming, _ = adjacency(tq)
    deleted = [x for x in range(n) if deleted_mask >> x & 1]
    if not deleted:
        return True, True
    deleted_set = set(deleted)
    index = {x: i for i, x in enumerate(deleted)}
    rows = []
    translations = []
    for x in deleted:
        row = Counter(y for y in incoming[x] if y in deleted_set)
        rows.append([(index[y], multiplicity) for y, multiplicity in row.items()])
        tau_x = tau.get(x)
        translations.append(
            index[tau_x] if tau_x in deleted_set and row else None
        )
    deleted_projectives = [index[x] for x in deleted if x not in tau]

    def theta(vector):
        answer = [0] * len(deleted)
        for i, coefficient in enumerate(vector):
            if coefficient:
                for j, multiplicity in rows[i]:
                    answer[j] += coefficient * multiplicity
        return answer

    def translate(vector):
        answer = [0] * len(deleted)
        for i, coefficient in enumerate(vector):
            if coefficient and translations[i] is not None:
                answer[translations[i]] += coefficient
        return answer

    for start in range(len(deleted)):
        if start in deleted_projectives:
            continue
        older = [0] * len(deleted)
        older[start] = 1
        current = theta(older)
        if any(current[p] for p in deleted_projectives):
            continue
        step = 0
        while any(current):
            step += 1
            if step > cap:
                return False, False
            following = [
                max(0, a - b)
                for a, b in zip(theta(current), translate(older))
            ]
            older, current = current, following
            if any(current[p] for p in deleted_projectives):
                break
        else:
            return False, True
    return True, True


def ladder_profile(tq):
    n = tq["n"]
    profile = [0] * (n + 1)
    nonterminating = 0
    for deleted in range(1 << n):
        good, terminates = ladder_good(tq, deleted)
        if not terminates:
            nonterminating += 1
        elif good:
            profile[n - deleted.bit_count()] += 1
    return profile, nonterminating


# ------------------------------------------------------------- axiom filters


def no_transitive_triangle(tq):
    arrows = set(counter_edges(tq["arrows"]))
    return not any(
        (u, w) in arrows
        for u, v in arrows
        for a, w in arrows
        if a == v and len({u, v, w}) == 3
    )


def basic_tiers(tq):
    validation = validate_tq(tq)
    reverse = reverse_tq(tq)
    reverse_validation = validate_tq(reverse)
    full = (1 << tq["n"]) - 1
    forward_coverage = ladder_good(tq, full) == (True, True)
    backward_coverage = ladder_good(reverse, full) == (True, True)
    arrows = set(counter_edges(tq["arrows"]))
    two_cycles = [
        (u, v) for u, v in arrows if u < v and (v, u) in arrows
    ]
    tau = {int(x): int(y) for x, y in tq["tau"].items()}
    image = set(tau.values())
    projective = lambda x: x not in tau
    injective = lambda x: x not in image
    return {
        "TQ": (
            validation["range_ok"]
            and validation["tau_injective"]
            and validation["translation_axiom"]
            and reverse_validation["translation_axiom"]
        ),
        "A0": validation["loop_free"] and validation["multiplicity_free"],
        "A1": forward_coverage,
        "A1d": backward_coverage,
        "A2": no_transitive_triangle(tq),
        "A3": all(tau.get(u) == u or tau.get(v) == v for u, v in two_cycles),
        "A4": all(
            not (projective(u) and projective(v))
            and not (injective(u) and injective(v))
            for u, v in two_cycles
        ),
    }


def fundamental_hammocks(tq):
    """Exact forward/backward Brenner functions in the acyclic case."""
    order = topological_order(tq)
    if order is None:
        return None
    n = tq["n"]
    tau = {int(x): int(y) for x, y in tq["tau"].items()}
    inverse_tau = {y: x for x, y in tau.items()}
    incoming, outgoing = adjacency(tq)
    projectives = [x for x in range(n) if x not in tau]
    injectives = [x for x in range(n) if x not in inverse_tau]

    forward = {}
    for p in projectives:
        values = [0] * n
        for x in order:
            values[x] = (
                sum(values[y] for y in incoming[x])
                - (values[tau[x]] if x in tau else 0)
                + int(x == p)
            )
        forward[p] = values

    backward = {}
    for q in injectives:
        values = [0] * n
        for x in reversed(order):
            values[x] = (
                sum(values[y] for y in outgoing[x])
                - (values[inverse_tau[x]] if x in inverse_tau else 0)
                + int(x == q)
            )
        backward[q] = values
    return projectives, injectives, forward, backward


def brenner_hammock_tiers(tq):
    data = fundamental_hammocks(tq)
    if data is None:
        return {"H1": False, "H2": False, "hammock_bijection": {}}
    projectives, injectives, forward, backward = data
    matches = {
        p: [q for q in injectives if forward[p] == backward[q]]
        for p in projectives
    }
    h1 = (
        all(all(value >= 0 for value in forward[p]) for p in projectives)
        and all(all(value >= 0 for value in backward[q]) for q in injectives)
        and all(len(matches[p]) == 1 for p in projectives)
        and len({matches[p][0] for p in projectives}) == len(projectives)
        and len(projectives) == len(injectives)
    )
    h2 = all(
        any(forward[p][x] > 0 for p in projectives)
        for x in range(tq["n"])
    )
    return {
        "H1": h1,
        "H2": h2,
        "hammock_bijection": {
            str(p): matches[p][0] for p in projectives if len(matches[p]) == 1
        },
    }


def additive_tier(tq):
    """A5 via a finite rational linear program in projective defects.

    A successful floating LP solution is rationalized and checked exactly;
    only exact witnesses are accepted.  Infeasibility is the HiGHS verdict,
    so negative A5 classifications remain computational rather than a
    symbolic Farkas certificate.
    """
    data = fundamental_hammocks(tq)
    if data is None:
        return {"A5": False, "reason": "oriented cycle"}
    projectives, injectives, forward, _ = data
    if not projectives:
        return {"A5": False, "reason": "no projective wall"}
    _, outgoing = adjacency(tq)
    rows = [
        [forward[p][x] for p in projectives]
        for x in range(tq["n"])
    ]
    rows += [
        [
            forward[p][q] - sum(forward[p][y] for y in outgoing[q])
            for p in projectives
        ]
        for q in injectives
    ]
    from scipy.optimize import linprog

    solution = linprog(
        [0.0] * len(projectives),
        A_ub=[[-value for value in row] for row in rows],
        b_ub=[-1.0] * len(rows),
        bounds=[(1.0, None)] * len(projectives),
        method="highs",
    )
    if not solution.success:
        return {"A5": False, "reason": "linear program infeasible"}
    coefficients = [
        Fraction(float(value)).limit_denominator(1_000_000)
        for value in solution.x
    ]
    exact_values = [
        sum(Fraction(value) * coefficient for value, coefficient in zip(row, coefficients))
        for row in rows
    ]
    if not all(coefficient > 0 for coefficient in coefficients) or not all(
        value > 0 for value in exact_values
    ):
        raise AssertionError("A5 floating witness did not rationalize exactly")
    scale = 1
    for coefficient in coefficients:
        scale = scale * coefficient.denominator // _gcd(scale, coefficient.denominator)
    integer_coefficients = [int(coefficient * scale) for coefficient in coefficients]
    height = [
        sum(integer_coefficients[j] * forward[p][x] for j, p in enumerate(projectives))
        for x in range(tq["n"])
    ]
    return {
        "A5": True,
        "projective_order": projectives,
        "projective_defects": integer_coefficients,
        "positive_additive_vector": height,
    }


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def full_tiers(tq):
    tiers = basic_tiers(tq)
    if all(tiers[key] for key in ("TQ", "A0", "A1", "A1d", "A2", "A3", "A4")):
        tiers.update(additive_tier(tq))
        tiers.update(brenner_hammock_tiers(tq))
    else:
        tiers.update({"A5": False, "H1": False, "H2": False})
    return tiers


# ------------------------------------------------------ equality-orbit engine


def partial_injections(n):
    vertices = range(n)
    for size in range(n + 1):
        for domain in combinations(vertices, size):
            for image in combinations(vertices, size):
                for ordered_image in permutations(image):
                    yield dict(zip(domain, ordered_image))


def equality_orbits(n, tau):
    parent = list(range(n * n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[b] = a

    for x, tau_x in tau.items():
        for y in range(n):
            union(y * n + x, tau_x * n + y)
    components = {}
    for source in range(n):
        for target in range(n):
            components.setdefault(find(source * n + target), []).append(
                (source, target)
            )
    return list(components.values())


def forward_orbits(n, tau):
    return [
        orbit
        for orbit in equality_orbits(n, tau)
        if all(source < target for source, target in orbit)
    ]


def tq_from_assignment(n, tau, orbits, values):
    return {
        "n": n,
        "tau": dict(tau),
        "arrows": [
            edge
            for multiplicity, orbit in zip(values, orbits)
            for _ in range(multiplicity)
            for edge in orbit
        ],
    }


def first_failed_tier(tiers):
    for key in ("TQ", "A0", "A1", "A1d", "A2", "A3", "A4", "A5", "H1", "H2"):
        if not tiers.get(key, False):
            return key
    return "passes_H1_H2"


def serialize_tq(tq):
    return {
        "n": tq["n"],
        "arrows": [list(edge) for edge in tq["arrows"]],
        "tau": {str(x): y for x, y in sorted(tq["tau"].items())},
    }


# ----------------------------------------------------- diagonal q5 self exits


def packet_translation_quiver(tq):
    """Convert a multiplicity-free marked quiver to ``op_packet`` form."""
    edges = counter_edges(tq["arrows"])
    if any(multiplicity != 1 for multiplicity in edges.values()):
        raise ValueError("op_packet uses the valuation-one convention")
    tau = {int(x): int(y) for x, y in tq["tau"].items()}
    incoming = {vertex: set() for vertex in range(tq["n"])}
    for source, target in edges:
        incoming[target].add(source)
    return PacketTranslationQuiver(
        n=tq["n"],
        incoming=incoming,
        projective=set(range(tq["n"])) - set(tau),
        injective=set(range(tq["n"])) - set(tau.values()),
        tau=tau,
    )


def _empty_q5_side_row():
    return {
        "actual": 0,
        "rail_intrinsic": 0,
        "actual_defined": True,
        "main_occurrences": 0,
        "strict_wall_hooks": 0,
        "eligible_wall_hooks": 0,
        "raw_same_orbit_candidate_groups": 0,
        "ambient_suppressed": 0,
        "rejection_classes": Counter(),
        "rejection_reasons": Counter(),
        "mesh_rejection_reasons": Counter(),
    }


def _q5_side_rows(side_tq, original, side, orbit_ids, long_orbits):
    """Count actual and rail-only diagonal q5 exits on one side.

    ``rail_intrinsic`` applies all exclusions visible inside the hook sigma
    orbit (folds, wall status, same-orbit back-incidences and uniqueness) but
    deliberately ignores incoming blocker arrows from foreign sigma-orbits.
    ``actual`` then applies those ambient blockers too, exactly as the fed-set
    subtraction in :func:`subcat.op_packet.e1_terms` does.
    """
    rows = {orbit: _empty_q5_side_row() for orbit in long_orbits}

    def convert(edge):
        return edge if side == "Q" else (edge[1], edge[0])

    for endpoint, translated in side_tq.tau.items():
        for middle in side_tq.incoming[endpoint]:
            main = (translated, middle)
            main_original = convert(main)
            orbit = orbit_ids[main_original]
            if orbit not in long_orbits:
                continue
            row = rows[orbit]
            row["main_occurrences"] += 1
            if translated not in side_tq.projective:
                continue
            row["strict_wall_hooks"] += 1

            mesh_reasons = []
            if middle in side_tq.projective:
                mesh_reasons.append("middle_projective")
            if middle == translated:
                mesh_reasons.append("tau_fixed_middle")
            if endpoint in side_tq.incoming[middle]:
                blocker = convert((endpoint, middle))
                blocker_kind = (
                    "same_orbit_mesh_backarrow"
                    if orbit_ids[blocker] == orbit
                    else "foreign_mesh_backarrow"
                )
                mesh_reasons.append(blocker_kind)
            if mesh_reasons:
                row["mesh_rejection_reasons"].update(mesh_reasons)
                continue
            row["eligible_wall_hooks"] += 1

            groups = defaultdict(list)
            for source in (middle, endpoint):
                for satellite in side_tq.outgoing[source]:
                    edge = (source, satellite)
                    if orbit_ids[convert(edge)] == orbit:
                        groups[satellite].append(edge)

            for satellite, edges in groups.items():
                row["raw_same_orbit_candidate_groups"] += 1
                blockers = []
                if satellite in side_tq.incoming[middle]:
                    blockers.append((satellite, middle))
                if satellite in side_tq.incoming[endpoint]:
                    blockers.append((satellite, endpoint))
                same_orbit_blockers = [
                    edge for edge in blockers
                    if orbit_ids[convert(edge)] == orbit
                ]
                foreign_blockers = [
                    edge for edge in blockers
                    if orbit_ids[convert(edge)] != orbit
                ]

                intrinsic_reasons = []
                if satellite in side_tq.projective:
                    intrinsic_reasons.append("satellite_projective_wall")
                if satellite == endpoint:
                    intrinsic_reasons.append("satellite_is_mesh_endpoint")
                if same_orbit_blockers:
                    intrinsic_reasons.append("same_orbit_incoming_blocker")
                if len(edges) != 1:
                    intrinsic_reasons.append("nonunique_same_orbit_exit")
                ambient_reasons = (
                    ["foreign_orbit_incoming_blocker"] if foreign_blockers else []
                )

                rail_ok = not intrinsic_reasons
                actual_ok = rail_ok and not ambient_reasons
                row["rail_intrinsic"] += rail_ok
                row["actual"] += actual_ok
                row["ambient_suppressed"] += rail_ok and bool(ambient_reasons)
                row["rejection_reasons"].update(
                    intrinsic_reasons + ambient_reasons
                )
                if actual_ok:
                    rejection_class = "accepted"
                elif intrinsic_reasons and ambient_reasons:
                    rejection_class = "mixed"
                elif intrinsic_reasons:
                    rejection_class = "rail_intrinsic_only"
                else:
                    rejection_class = "ambient_only"
                row["rejection_classes"][rejection_class] += 1

                # This is exactly the situation in which op_packet raises:
                # the fed satellite survives all set exclusions but is fed by
                # both u and b rather than by a unique arrow.
                if (
                    satellite not in side_tq.projective
                    and satellite != endpoint
                    and not blockers
                    and len(edges) != 1
                ):
                    row["actual_defined"] = False

    crosscheck = True
    try:
        terms = e1_terms(side_tq, original=original, side=side)
    except AssertionError:
        crosscheck = False
    else:
        exact = Counter(
            term.hook_orbit
            for term in terms
            if term.kind == "q5"
            and term.hook_orbit == term.satellite_orbit
            and term.hook_orbit in long_orbits
        )
        for orbit, row in rows.items():
            if row["actual_defined"] and row["actual"] != exact[orbit]:
                raise AssertionError(
                    (side, orbit, row["actual"], exact[orbit])
                )
    return rows, crosscheck


def q5_self_exit_rows(tq):
    """Return every L>=5 chain-orbit diagonal q5 comparison."""
    original = packet_translation_quiver(tq)
    orbit_ids, _ = sigma_arrow_orbits(original)
    long_orbits = {
        orbit_ids[word[1], word[0]]: {
            "length": len(word) - 1,
            "word": list(word),
        }
        for word in chain_sigma_orbits(original)
        if len(word) - 1 >= 5
    }
    if not long_orbits:
        return [], {"Q": True, "S": True}
    q_rows, q_crosscheck = _q5_side_rows(
        original, original, "Q", orbit_ids, long_orbits
    )
    dual = original.dual()
    s_rows, s_crosscheck = _q5_side_rows(
        dual, original, "S", orbit_ids, long_orbits
    )
    rows = []
    for orbit in sorted(long_orbits):
        q_row = q_rows[orbit]
        s_row = s_rows[orbit]
        for side_row in (q_row, s_row):
            side_row["rejection_classes"] = dict(side_row["rejection_classes"])
            side_row["rejection_reasons"] = dict(side_row["rejection_reasons"])
            side_row["mesh_rejection_reasons"] = dict(
                side_row["mesh_rejection_reasons"]
            )
        actual_defined = q_row["actual_defined"] and s_row["actual_defined"]
        rows.append({
            "orbit": orbit,
            **long_orbits[orbit],
            "Q": q_row,
            "S": s_row,
            "actual_defined": actual_defined,
            "actual_mismatch": (
                actual_defined and q_row["actual"] != s_row["actual"]
            ),
            "rail_intrinsic_mismatch": (
                q_row["rail_intrinsic"] != s_row["rail_intrinsic"]
            ),
            "intrinsic_balanced_but_ambient_breaks": (
                actual_defined
                and q_row["rail_intrinsic"] == s_row["rail_intrinsic"]
                and q_row["actual"] != s_row["actual"]
            ),
        })
    return rows, {"Q": q_crosscheck, "S": s_crosscheck}


def new_q5_audit(scope):
    return {
        "scope": scope,
        "tiers": {},
        "smallest_actual_mismatch_by_tier": {},
        "smallest_rail_intrinsic_mismatch_by_tier": {},
        "_witness_keys": {},
    }


def _q5_witness_key(tq, row, case):
    return (
        tq["n"],
        len(counter_edges(tq["arrows"])),
        len(tq["tau"]),
        tuple(sorted(counter_edges(tq["arrows"]))),
        tuple(sorted((int(x), int(y)) for x, y in tq["tau"].items())),
        row["orbit"],
        case or "",
    )


def record_q5_audit(audit, tq, tier_flags, case=None):
    rows, crosscheck = q5_self_exit_rows(tq)
    for tier, enabled in tier_flags.items():
        if not enabled:
            continue
        stats = audit["tiers"].setdefault(tier, Counter())
        stats["structures_scanned"] += 1
        stats["structures_with_long_orbits"] += bool(rows)
        stats["chain_orbits_L_ge_5"] += len(rows)
        stats["structures_crosschecked_by_op_packet"] += (
            crosscheck["Q"] and crosscheck["S"]
        )
        for row in rows:
            q_row, s_row = row["Q"], row["S"]
            stats["actual_defined_orbits"] += row["actual_defined"]
            stats["actual_undefined_orbits"] += not row["actual_defined"]
            stats["actual_mismatches"] += row["actual_mismatch"]
            stats["rail_intrinsic_mismatches"] += row[
                "rail_intrinsic_mismatch"
            ]
            stats["intrinsic_balanced_but_ambient_breaks"] += row[
                "intrinsic_balanced_but_ambient_breaks"
            ]
            for side, side_row in (("Q", q_row), ("S", s_row)):
                stats[f"{side}_actual_total"] += side_row["actual"]
                stats[f"{side}_rail_intrinsic_total"] += side_row[
                    "rail_intrinsic"
                ]
                stats[f"{side}_ambient_suppressed"] += side_row[
                    "ambient_suppressed"
                ]
                stats[f"{side}_raw_candidate_groups"] += side_row[
                    "raw_same_orbit_candidate_groups"
                ]
                for reason, count in side_row["rejection_reasons"].items():
                    stats[f"{side}_reject_{reason}"] += count
                for rejection_class, count in side_row[
                    "rejection_classes"
                ].items():
                    stats[f"{side}_candidate_{rejection_class}"] += count
                for reason, count in side_row[
                    "mesh_rejection_reasons"
                ].items():
                    stats[f"{side}_mesh_reject_{reason}"] += count

            for kind, mismatch in (
                ("actual", row["actual_mismatch"]),
                ("rail_intrinsic", row["rail_intrinsic_mismatch"]),
            ):
                if not mismatch:
                    continue
                key = _q5_witness_key(tq, row, case)
                key_name = f"{kind}:{tier}"
                old_key = audit["_witness_keys"].get(key_name)
                if old_key is not None and old_key <= key:
                    continue
                audit["_witness_keys"][key_name] = key
                witness_name = f"smallest_{kind}_mismatch_by_tier"
                audit[witness_name][tier] = {
                    "case": case,
                    "tq": serialize_tq(tq),
                    "row": row,
                }


def finalize_q5_audit(audit):
    audit.pop("_witness_keys", None)
    audit["tiers"] = {
        tier: dict(stats) for tier, stats in sorted(audit["tiers"].items())
    }
    return audit


def inspect_candidate(tq, tier_counts=None, q5_audit=None, case=None):
    validation = validate_tq(tq)
    if not (
        validation["range_ok"]
        and validation["tau_injective"]
        and validation["translation_axiom"]
    ):
        raise AssertionError("equality-orbit generator emitted an invalid TQ")
    reverse = reverse_tq(tq)
    reverse_validation = validate_tq(reverse)
    if not reverse_validation["translation_axiom"]:
        raise AssertionError("reversal did not preserve the translation axiom")
    forward_profile, forward_nonterm = ladder_profile(tq)
    reverse_profile, reverse_nonterm = ladder_profile(reverse)
    tier_flags = {
        "translation_incidence": True,
        "brenner_nonempty": validation["nonempty_translation_meshes"],
        "A0_A4": False,
        "A5": False,
        "H1_H2": False,
    }
    if tier_counts is not None or q5_audit is not None:
        basic = basic_tiers(tq)
        if all(basic[key] for key in ("TQ", "A0", "A1", "A1d", "A2", "A3", "A4")):
            tier_flags["A0_A4"] = True
            if tier_counts is not None:
                tier_counts["A0_A4"] += 1
            additive = additive_tier(tq)
            if additive["A5"]:
                tier_flags["A5"] = True
                if tier_counts is not None:
                    tier_counts["A5"] += 1
                hammocks = brenner_hammock_tiers(tq)
                if tier_counts is not None and hammocks["H1"]:
                    tier_counts["H1"] += 1
                if hammocks["H1"] and hammocks["H2"]:
                    tier_flags["H1_H2"] = True
                    if tier_counts is not None:
                        tier_counts["H1_H2"] += 1
    if q5_audit is not None and validation["multiplicity_free"]:
        record_q5_audit(q5_audit, tq, tier_flags, case=case)
    mismatch = forward_profile != reverse_profile
    witness = None
    if mismatch:
        tiers = full_tiers(tq)
        witness = {
            "tq": serialize_tq(tq),
            "profile": forward_profile,
            "reverse_profile": reverse_profile,
            "forward_nonterminating_subsets": forward_nonterm,
            "reverse_nonterminating_subsets": reverse_nonterm,
            "tiers": tiers,
            "first_failed_tier": first_failed_tier(tiers),
        }
    return mismatch, bool(forward_nonterm or reverse_nonterm), witness


# ---------------------------------------------------------- ordered E1 audit


ORDERED_E1_SECTORS = tuple(
    [
        f"chain_L{length}_{relation}"
        for length in ("0_1", "2", "3", "4")
        for relation in ("diagonal", "foreign_chain", "foreign_cyclic")
    ]
    + [
        "chain_Lge5_diagonal",
        "chain_Lge5_foreign_chain",
        "chain_Lge5_foreign_cyclic",
        "cyclic_hook_diagonal",
        "cyclic_hook_foreign_chain",
        "cyclic_hook_foreign_cyclic",
    ]
)


def _ordered_e1_orbit_metadata(packet_tq):
    orbit_ids, orbit_count = sigma_arrow_orbits(packet_tq)
    metadata = {}
    for word in chain_sigma_orbits(packet_tq):
        orbit = orbit_ids[word[1], word[0]]
        metadata[orbit] = {
            "kind": "chain",
            "length": len(word) - 1,
            "word": list(word),
        }
    for orbit in range(orbit_count):
        metadata.setdefault(orbit, {"kind": "cyclic"})
    return metadata, orbit_count


def _ordered_e1_sector(hook, satellite, metadata):
    hook_meta = metadata[hook]
    satellite_kind = metadata[satellite]["kind"]
    relation = "diagonal" if hook == satellite else f"foreign_{satellite_kind}"
    if hook_meta["kind"] == "cyclic":
        return f"cyclic_hook_{relation}"
    length = hook_meta["length"]
    if length <= 1:
        length_sector = "chain_L0_1"
    elif length in (2, 3, 4):
        length_sector = f"chain_L{length}"
    else:
        length_sector = "chain_Lge5"
    return f"{length_sector}_{relation}"


def _ordered_e1_comparison(tq):
    packet = packet_translation_quiver(tq)
    metadata, orbit_count = _ordered_e1_orbit_metadata(packet)
    q_terms = e1_terms(packet)
    s_terms = e1_terms(packet.dual(), original=packet, side="S")
    q_matrix = e1_matrix(q_terms)
    s_matrix = e1_matrix(s_terms)
    difference = {
        pair: q_matrix[pair] - s_matrix[pair]
        for pair in set(q_matrix) | set(s_matrix)
        if q_matrix[pair] != s_matrix[pair]
    }
    possible_by_sector = Counter()
    nonzero_by_sector = Counter()
    mismatch_by_sector = Counter()
    for hook in range(orbit_count):
        for satellite in range(orbit_count):
            sector = _ordered_e1_sector(hook, satellite, metadata)
            possible_by_sector[sector] += 1
            if q_matrix[hook, satellite] or s_matrix[hook, satellite]:
                nonzero_by_sector[sector] += 1
            if (hook, satellite) in difference:
                mismatch_by_sector[sector] += 1
    return {
        "orbit_count": orbit_count,
        "metadata": metadata,
        "q_terms": q_terms,
        "s_terms": s_terms,
        "q_matrix": q_matrix,
        "s_matrix": s_matrix,
        "difference": difference,
        "possible_by_sector": possible_by_sector,
        "nonzero_by_sector": nonzero_by_sector,
        "mismatch_by_sector": mismatch_by_sector,
    }


def _ordered_e1_tier_flags(tq):
    validation = validate_tq(tq)
    cbhr = no_transitive_triangle(tq)
    full = (1 << tq["n"]) - 1
    a0_a4 = (
        cbhr
        and ladder_good(tq, full) == (True, True)
        and ladder_good(reverse_tq(tq), full) == (True, True)
    )
    a5 = False
    h1_h2 = False
    if a0_a4:
        a5 = additive_tier(tq)["A5"]
        if a5:
            hammocks = brenner_hammock_tiers(tq)
            h1_h2 = hammocks["H1"] and hammocks["H2"]
    return {
        "translation_incidence": True,
        "brenner_nonempty": validation["nonempty_translation_meshes"],
        "CBHR_no_transitive_triangle": cbhr,
        "A0_A4": a0_a4,
        "A5_positive_additive": a5,
        "H1_H2": h1_h2,
    }


def exhaustive_ordered_e1_audit(max_n):
    tier_stats = defaultdict(Counter)
    tier_sectors = defaultdict(lambda: defaultdict(Counter))
    per_n = []
    first_mismatch = {}
    first_undefined = {}

    def witness_key(tq):
        return (
            tq["n"],
            len(counter_edges(tq["arrows"])),
            len(tq["tau"]),
            tuple(sorted(counter_edges(tq["arrows"]))),
            tuple(sorted(tq["tau"].items())),
        )

    for n in range(2, max_n + 1):
        counts = Counter()
        for tau in partial_injections(n):
            orbits = forward_orbits(n, tau)
            for values in product((0, 1), repeat=len(orbits)):
                tq = tq_from_assignment(n, tau, orbits, values)
                if len(set(tq["arrows"])) < n - 1 or not weakly_connected(tq):
                    continue
                counts["connected_presentations"] += 1
                flags = _ordered_e1_tier_flags(tq)
                for tier, enabled in flags.items():
                    if enabled:
                        tier_stats[tier]["structures"] += 1
                        counts[f"tier_{tier}"] += 1
                try:
                    comparison = _ordered_e1_comparison(tq)
                except AssertionError as error:
                    counts["undefined"] += 1
                    for tier, enabled in flags.items():
                        if not enabled:
                            continue
                        tier_stats[tier]["undefined"] += 1
                        old = first_undefined.get(tier)
                        if old is None or witness_key(tq) < old[0]:
                            first_undefined[tier] = (
                                witness_key(tq),
                                {
                                    "tq": serialize_tq(tq),
                                    "error": repr(error),
                                },
                            )
                    continue

                mismatch = bool(comparison["difference"])
                counts["defined"] += 1
                counts["mismatching_structures"] += mismatch
                for tier, enabled in flags.items():
                    if not enabled:
                        continue
                    stats = tier_stats[tier]
                    stats["defined"] += 1
                    stats["equal_matrices"] += not mismatch
                    stats["mismatching_structures"] += mismatch
                    stats["sigma_orbits"] += comparison["orbit_count"]
                    stats["ordered_pairs"] += comparison["orbit_count"] ** 2
                    stats["nonzero_Q_entries"] += sum(
                        value != 0 for value in comparison["q_matrix"].values()
                    )
                    stats["nonzero_S_entries"] += sum(
                        value != 0 for value in comparison["s_matrix"].values()
                    )
                    stats["mismatching_entries"] += len(comparison["difference"])
                    for side, terms in (
                        ("Q", comparison["q_terms"]),
                        ("S", comparison["s_terms"]),
                    ):
                        for term in terms:
                            stats[f"{side}_{term.kind}_terms"] += 1
                    sector_rows = tier_sectors[tier]
                    for sector, amount in comparison[
                        "possible_by_sector"
                    ].items():
                        sector_rows[sector]["ordered_pairs"] += amount
                    for sector, amount in comparison[
                        "nonzero_by_sector"
                    ].items():
                        sector_rows[sector]["nonzero_pairs"] += amount
                    for sector, amount in comparison[
                        "mismatch_by_sector"
                    ].items():
                        sector_rows[sector]["mismatches"] += amount
                    if mismatch:
                        old = first_mismatch.get(tier)
                        if old is None or witness_key(tq) < old[0]:
                            first_mismatch[tier] = (
                                witness_key(tq),
                                {
                                    "tq": serialize_tq(tq),
                                    "difference": [
                                        {
                                            "hook_orbit": hook,
                                            "satellite_orbit": satellite,
                                            "sector": _ordered_e1_sector(
                                                hook,
                                                satellite,
                                                comparison["metadata"],
                                            ),
                                            "Q": comparison["q_matrix"][
                                                hook, satellite
                                            ],
                                            "S": comparison["s_matrix"][
                                                hook, satellite
                                            ],
                                        }
                                        for (hook, satellite), _ in sorted(
                                            comparison["difference"].items()
                                        )
                                    ],
                                },
                            )
        per_n.append({"n": n, **counts})
        print(
            f"[ordered E1 exhaustive] n={n} "
            f"connected={counts['connected_presentations']} "
            f"undefined={counts['undefined']} "
            f"mismatching={counts['mismatching_structures']}",
            flush=True,
        )

    return {
        "per_n": per_n,
        "tiers": {
            tier: dict(stats) for tier, stats in sorted(tier_stats.items())
        },
        "sectors": {
            tier: {
                sector: dict(sectors.get(sector, Counter()))
                for sector in ORDERED_E1_SECTORS
            }
            for tier, sectors in sorted(tier_sectors.items())
        },
        "first_mismatch_by_tier": {
            tier: row for tier, (_, row) in sorted(first_mismatch.items())
        },
        "first_undefined_by_tier": {
            tier: row for tier, (_, row) in sorted(first_undefined.items())
        },
    }


def write_ordered_e1_results(payload, json_path, md_path):
    json_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(payload, indent=2) + "\n")
    lines = [
        "# Ordered E1 on exhaustive acyclic translation-incidence quivers",
        "",
        "- Date: 2026-07-13",
        "- Script: `experiments/op-invariance/genuine_tq_orbit_class_hunt.py`",
        "- Data: `data/op-invariance/acyclic_tq_ordered_e1_audit.json`",
        "- Command: `bash tools/uv-run python experiments/op-invariance/genuine_tq_orbit_class_hunt.py --ordered-e1-audit-only`",
        "- Convention: valuation one; `E=-M2-M3+M5+M6`; S arrows are transposed back into the original ordered sigma-orbit coordinates.",
        "",
        "The equality-orbit generator exhausts connected acyclic binary translation-incidence presentations through the stated vertex bound. Counts retain labeled topological-order duplication. `A5_positive_additive` is the exact rational-witness-positive subfamily of `A0_A4`; negative LP verdicts are not symbolic certificates.",
        "",
        "## Matrix audit by structural tier",
        "",
        "| tier | structures | defined | equal | mismatching structures | undefined | ordered entries | mismatching entries |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for tier, stats in payload["audit"]["tiers"].items():
        lines.append(
            f"| `{tier}` | {stats.get('structures',0)} "
            f"| {stats.get('defined',0)} | {stats.get('equal_matrices',0)} "
            f"| {stats.get('mismatching_structures',0)} "
            f"| {stats.get('undefined',0)} | {stats.get('ordered_pairs',0)} "
            f"| {stats.get('mismatching_entries',0)} |"
        )
    lines += [
        "",
        "## Hook/satellite sectors",
        "",
        "| tier | sector | ordered pairs | nonzero on at least one side | mismatches |",
        "|---|---|---:|---:|---:|",
    ]
    for tier, sectors in payload["audit"]["sectors"].items():
        for sector, stats in sectors.items():
            lines.append(
                f"| `{tier}` | `{sector}` | {stats.get('ordered_pairs',0)} "
                f"| {stats.get('nonzero_pairs',0)} "
                f"| {stats.get('mismatches',0)} |"
            )
    lines += [
        "",
        "## Per-vertex exhaustive scope",
        "",
        "| n | connected | CBHR | A0-A4 | A5 positive | H1-H2 | undefined | mismatching |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in payload["audit"]["per_n"]:
        lines.append(
            f"| {row['n']} | {row.get('connected_presentations',0)} "
            f"| {row.get('tier_CBHR_no_transitive_triangle',0)} "
            f"| {row.get('tier_A0_A4',0)} "
            f"| {row.get('tier_A5_positive_additive',0)} "
            f"| {row.get('tier_H1_H2',0)} "
            f"| {row.get('undefined',0)} "
            f"| {row.get('mismatching_structures',0)} |"
        )
    lines += [
        "",
        f"**Verdict:** {payload['verdict']}",
        "",
        "This is an adversarial computation, not proof of the AR ordered-E1 theorem. The complete smallest undefined/mismatch certificates, if any, are stored in the paired JSON.",
    ]
    md_path.write_text("\n".join(lines) + "\n")


# ---------------------------------------------------- acyclic linear ladders


def linear_wall_values(tq, deleted_mask, order=None, incoming=None):
    """Triangular right-wall solution for an acyclic factor mesh.

    The factor translation term at ``x`` is retained exactly when an internal
    predecessor survives, as in Iyama's factor-tau rule.  A nonprojective
    internal source therefore receives value zero and is automatically bad.
    """
    order = topological_order(tq) if order is None else order
    if order is None:
        raise ValueError("linear wall recursion requires an acyclic quiver")
    if incoming is None:
        incoming, _ = adjacency(tq)
    tau = {int(x): int(y) for x, y in tq["tau"].items()}
    values = [0] * tq["n"]
    for x in order:
        if not (deleted_mask >> x & 1):
            continue
        internal_predecessors = [
            y for y in incoming[x] if deleted_mask >> y & 1
        ]
        predecessor_sum = sum(values[y] for y in internal_predecessors)
        if x not in tau:
            values[x] = 1 + predecessor_sum
        elif not internal_predecessors:
            values[x] = 0
        else:
            tau_value = values[tau[x]] if deleted_mask >> tau[x] & 1 else 0
            values[x] = predecessor_sum - tau_value
    return values


def linear_wall_good(tq, deleted_mask, order=None, incoming=None):
    values = linear_wall_values(
        tq, deleted_mask, order=order, incoming=incoming
    )
    return all(
        values[x] > 0
        for x in range(tq["n"])
        if deleted_mask >> x & 1
    ), values


def sectional_path_good(tq, deleted_mask, outgoing=None):
    """Naive sectional-path reachability, retained as a refuted shortcut."""
    n = tq["n"]
    deleted = {x for x in range(n) if deleted_mask >> x & 1}
    tau = {int(x): int(y) for x, y in tq["tau"].items()}
    if outgoing is None:
        _, outgoing = adjacency(tq)
    reached = {x for x in deleted if x not in tau}
    queue = deque()
    seen_states = set()
    for source in sorted(reached):
        for target in outgoing[source]:
            if target in deleted:
                reached.add(target)
                state = (source, target)
                seen_states.add(state)
                queue.append(state)
    while queue:
        previous, current = queue.popleft()
        for following in outgoing[current]:
            if following not in deleted or tau.get(following) == previous:
                continue
            reached.add(following)
            state = (current, following)
            if state not in seen_states:
                seen_states.add(state)
                queue.append(state)
    return reached == deleted


def exhaustive_linear_ladder_audit(
    max_n, max_multiplicity, audit_sectional=False
):
    per_n = []
    first_linear_mismatch = None
    first_sectional_mismatch = None

    def key(tq, mask, side):
        return (
            tq["n"],
            len(counter_edges(tq["arrows"])),
            len(tq["tau"]),
            mask.bit_count(),
            tuple(sorted(counter_edges(tq["arrows"]))),
            tuple(sorted(tq["tau"].items())),
            side,
            mask,
        )

    for n in range(2, max_n + 1):
        counts = Counter()
        for tau in partial_injections(n):
            orbits = forward_orbits(n, tau)
            for assignment in product(
                range(max_multiplicity + 1), repeat=len(orbits)
            ):
                tq = tq_from_assignment(n, tau, orbits, assignment)
                if len(set(tq["arrows"])) < n - 1 or not weakly_connected(tq):
                    continue
                counts["connected_presentations"] += 1
                for side, side_tq in (("Q", tq), ("S", reverse_tq(tq))):
                    order = topological_order(side_tq)
                    incoming, outgoing = adjacency(side_tq)
                    for mask in range(1 << n):
                        counts["subset_side_checks"] += 1
                        ladder, terminates = ladder_good(
                            side_tq, mask, incoming=incoming
                        )
                        if not terminates:
                            counts["nonterminating"] += 1
                        linear, values = linear_wall_good(
                            side_tq,
                            mask,
                            order=order,
                            incoming=incoming,
                        )
                        if ladder != linear:
                            counts["linear_mismatches"] += 1
                            row_key = key(tq, mask, side)
                            if (
                                first_linear_mismatch is None
                                or row_key < first_linear_mismatch[0]
                            ):
                                first_linear_mismatch = (
                                    row_key,
                                    {
                                        "side": side,
                                        "tq": serialize_tq(tq),
                                        "deleted_mask": mask,
                                        "deleted_vertices": [
                                            x for x in range(n) if mask >> x & 1
                                        ],
                                        "ladder_good": ladder,
                                        "linear_good": linear,
                                        "linear_values_on_side": values,
                                    },
                                )
                        if audit_sectional:
                            sectional = sectional_path_good(
                                side_tq, mask, outgoing=outgoing
                            )
                            if ladder != sectional:
                                counts["sectional_mismatches"] += 1
                                row_key = key(tq, mask, side)
                                if (
                                    first_sectional_mismatch is None
                                    or row_key < first_sectional_mismatch[0]
                                ):
                                    first_sectional_mismatch = (
                                        row_key,
                                        {
                                            "side": side,
                                            "tq": serialize_tq(tq),
                                            "deleted_mask": mask,
                                            "deleted_vertices": [
                                                x
                                                for x in range(n)
                                                if mask >> x & 1
                                            ],
                                            "ladder_good": ladder,
                                            "sectional_path_good": sectional,
                                            "linear_values_on_side": values,
                                        },
                                    )
        per_n.append({"n": n, **counts})
        print(
            f"[linear ladder mult<={max_multiplicity}] n={n} "
            f"connected={counts['connected_presentations']} "
            f"checks={counts['subset_side_checks']} "
            f"linear_mismatches={counts['linear_mismatches']} "
            f"sectional_mismatches={counts['sectional_mismatches']}",
            flush=True,
        )
    return {
        "max_multiplicity": max_multiplicity,
        "audit_sectional_path_shortcut": audit_sectional,
        "per_n": per_n,
        "first_linear_mismatch": (
            None if first_linear_mismatch is None else first_linear_mismatch[1]
        ),
        "first_sectional_mismatch": (
            None
            if first_sectional_mismatch is None
            else first_sectional_mismatch[1]
        ),
    }


def _polynomial_convolution(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def linear_ladder_real_controls(document):
    rows = []
    tqs = {}
    for name in ("A3_fork", "A3_line", "A3_rad2", "D4_star"):
        tq = tq_from_mesh_record(document["mesh_data"][name])
        tqs[name] = tq
        counts = Counter()
        for side_tq in (tq, reverse_tq(tq)):
            for mask in range(1 << tq["n"]):
                counts["subset_side_checks"] += 1
                counts["mismatches"] += (
                    ladder_good(side_tq, mask)[0]
                    != linear_wall_good(side_tq, mask)[0]
                )
        profile, _ = ladder_profile(tq)
        reverse_profile, _ = ladder_profile(reverse_tq(tq))
        rows.append({
            "case": name,
            "n": tq["n"],
            **counts,
            "profile": profile,
            "reverse_profile": reverse_profile,
            "profile_symmetric": profile == reverse_profile,
        })

    base = tqs["A3_fork"]
    isolated = {"n": 1, "tau": {}, "arrows": []}
    shift = base["n"]
    union = {
        "n": shift + 1,
        "tau": dict(base["tau"]),
        "arrows": list(base["arrows"]),
    }
    base_profile, _ = ladder_profile(base)
    isolated_profile, _ = ladder_profile(isolated)
    union_profile, _ = ladder_profile(union)
    direct_sum = {
        "components": ["A3_fork", "isolated_projective_injective_A1"],
        "component_profiles": [base_profile, isolated_profile],
        "convolution": _polynomial_convolution(
            base_profile, isolated_profile
        ),
        "union_profile": union_profile,
        "multiplicative": union_profile
        == _polynomial_convolution(base_profile, isolated_profile),
    }
    return rows, direct_sum


def write_linear_ladder_results(payload, json_path, md_path):
    json_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(payload, indent=2) + "\n")
    lines = [
        "# Acyclic translation quivers: linear wall recursion versus ladders",
        "",
        "- Date: 2026-07-13",
        "- Script: `experiments/op-invariance/genuine_tq_orbit_class_hunt.py`",
        "- Data: `data/op-invariance/acyclic_tq_linear_ladder_audit.json`",
        "- Command: `bash tools/uv-run python experiments/op-invariance/genuine_tq_orbit_class_hunt.py --acyclic-green-audit-only`",
        "- Convention: deleted-set size is corank; profiles are graded by kept size; the factor translation term is retained exactly when the internal middle is nonzero.",
        "",
        "For an acyclic factor, process vertices in topological order. An old deleted projective receives `1 + predecessor sum`; an internal nonprojective source receives `0`; every other deleted nonprojective receives `predecessor sum - value(tau x)`. The audit compares strict positivity of this one linear vector with the full positive-part ladder oracle on every subset, on both sides.",
        "",
        "## Exhaustive scopes",
        "",
        "| multiplicity | n | connected presentations | subset-side checks | nonterminating | linear mismatches | sectional-shortcut mismatches |",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for scope in payload["scopes"]:
        for row in scope["per_n"]:
            lines.append(
                f"| <= {scope['max_multiplicity']} | {row['n']} "
                f"| {row.get('connected_presentations',0)} "
                f"| {row.get('subset_side_checks',0)} "
                f"| {row.get('nonterminating',0)} "
                f"| {row.get('linear_mismatches',0)} "
                f"| {row.get('sectional_mismatches',0)} |"
            )
    lines += [
        "",
        "## A3/D4 and direct-sum controls",
        "",
        "| case | n | subset-side checks | linear mismatches | profile symmetric |",
        "|---|---:|---:|---:|---|",
    ]
    for row in payload["real_controls"]:
        lines.append(
            f"| `{row['case']}` | {row['n']} "
            f"| {row['subset_side_checks']} | {row['mismatches']} "
            f"| {row['profile_symmetric']} |"
        )
    lines += [
        "",
        f"The direct-sum control is multiplicative: `{payload['direct_sum_control']['multiplicative']}`.",
        "",
        f"**Verdict:** {payload['verdict']}",
        "",
        "The sectional-path shortcut is refuted by the smallest stored six-vertex diamond: two nonsectional paths minus one mesh relation leave one surviving wall class. The exact certificate is in the paired JSON.",
    ]
    md_path.write_text("\n".join(lines) + "\n")


def single_middle_deleted_polynomial(tq):
    """The rooted-star formula when every nonprojective mesh is singleton."""
    n = tq["n"]
    tau = {int(x): int(y) for x, y in tq["tau"].items()}
    incoming, _ = adjacency(tq)
    if not all(len(incoming[x]) == 1 for x in tau):
        return None
    projectives = [x for x in range(n) if x not in tau]
    projective_set = set(projectives)
    degrees = Counter()
    for x in tau:
        predecessor = incoming[x][0]
        if predecessor in projective_set:
            degrees[predecessor] += 1
    polynomial = [1]
    for projective in projectives:
        degree = degrees[projective]
        # 1+t(1+t)^degree: omit the root, or take it and any leaves.
        factor = [1] + [comb(degree, j) for j in range(degree + 1)]
        polynomial = _polynomial_convolution(polynomial, factor)
    polynomial += [0] * (n + 1 - len(polynomial))
    degree_multiset = sorted(degrees[p] for p in projectives)
    forced_kept = n - len(projectives) - sum(degree_multiset)
    return {
        "deleted_polynomial": polynomial,
        "kept_profile": list(reversed(polynomial)),
        "root_degree_multiset": degree_multiset,
        "forced_kept_vertices": forced_kept,
    }


def exhaustive_single_middle_op_audit(max_n):
    per_n = []
    first_failure = None
    first_branching = None
    for n in range(2, max_n + 1):
        counts = Counter()
        for tau in partial_injections(n):
            orbits = forward_orbits(n, tau)
            for values in product((0, 1), repeat=len(orbits)):
                tq = tq_from_assignment(n, tau, orbits, values)
                if len(set(tq["arrows"])) < n - 1 or not weakly_connected(tq):
                    continue
                counts["connected_presentations"] += 1
                validation = validate_tq(tq)
                if not validation["nonempty_translation_meshes"]:
                    continue
                counts["nonempty_mesh_presentations"] += 1
                q_formula = single_middle_deleted_polynomial(tq)
                if q_formula is None:
                    counts["branching_mesh_presentations"] += 1
                    if first_branching is None:
                        q_profile, q_nonterm = ladder_profile(tq)
                        s_profile, s_nonterm = ladder_profile(reverse_tq(tq))
                        incoming, _ = adjacency(tq)
                        first_branching = {
                            "tq": serialize_tq(tq),
                            "nonprojective_predecessors": {
                                str(x): incoming[x] for x in sorted(tau)
                            },
                            "profile": q_profile,
                            "reverse_profile": s_profile,
                            "nonterminating_subsets": [q_nonterm, s_nonterm],
                        }
                    continue
                counts["single_middle_presentations"] += 1
                dual = reverse_tq(tq)
                s_formula = single_middle_deleted_polynomial(dual)
                if s_formula is None:
                    raise AssertionError("singleton meshes did not dualize")
                q_profile, q_nonterm = ladder_profile(tq)
                s_profile, s_nonterm = ladder_profile(dual)
                counts["subset_side_checks"] += 2 * (1 << n)
                degree_match = (
                    q_formula["root_degree_multiset"]
                    == s_formula["root_degree_multiset"]
                )
                formula_match = (
                    q_formula["deleted_polynomial"]
                    == s_formula["deleted_polynomial"]
                    and q_profile == q_formula["kept_profile"]
                    and s_profile == s_formula["kept_profile"]
                )
                profile_match = q_profile == s_profile
                counts["degree_multiset_mismatches"] += not degree_match
                counts["formula_mismatches"] += not formula_match
                counts["profile_mismatches"] += not profile_match
                counts["nonterminating_subsets"] += q_nonterm + s_nonterm
                if (
                    first_failure is None
                    and not (degree_match and formula_match and profile_match)
                ):
                    first_failure = {
                        "tq": serialize_tq(tq),
                        "Q_formula": q_formula,
                        "S_formula": s_formula,
                        "profile": q_profile,
                        "reverse_profile": s_profile,
                    }
        per_n.append({"n": n, **counts})
        print(
            f"[single-middle] n={n} "
            f"single={counts['single_middle_presentations']} "
            f"formula_mismatches={counts['formula_mismatches']} "
            f"profile_mismatches={counts['profile_mismatches']}",
            flush=True,
        )
    return {
        "per_n": per_n,
        "first_failure": first_failure,
        "first_branching_boundary": first_branching,
    }


def single_middle_real_controls(document):
    rows = []
    for name in ("A3_fork", "A3_line", "A3_rad2", "D4_star", "lollipop_dual"):
        tq = tq_from_mesh_record(document["mesh_data"][name])
        incoming, _ = adjacency(tq)
        q_formula = single_middle_deleted_polynomial(tq)
        dual = reverse_tq(tq)
        s_formula = single_middle_deleted_polynomial(dual)
        q_profile, q_nonterm = ladder_profile(tq)
        s_profile, s_nonterm = ladder_profile(dual)
        acyclic = topological_order(tq) is not None
        nonempty = validate_tq(tq)["nonempty_translation_meshes"]
        single_middle = q_formula is not None
        applies = acyclic and nonempty and single_middle
        formula_match = (
            applies
            and s_formula is not None
            and q_formula["root_degree_multiset"]
            == s_formula["root_degree_multiset"]
            and q_profile == q_formula["kept_profile"]
            and s_profile == s_formula["kept_profile"]
        )
        rows.append({
            "case": name,
            "n": tq["n"],
            "acyclic": acyclic,
            "nonempty_meshes": nonempty,
            "single_middle": single_middle,
            "theorem_applies": applies,
            "branching_or_empty_meshes": {
                str(x): incoming[x]
                for x in sorted(tq["tau"])
                if len(incoming[x]) != 1
            },
            "Q_formula": q_formula,
            "S_formula": s_formula,
            "formula_match_when_applicable": formula_match,
            "profile": q_profile,
            "reverse_profile": s_profile,
            "profile_symmetric": q_profile == s_profile,
            "nonterminating_subsets": [q_nonterm, s_nonterm],
        })
    return rows


def write_single_middle_results(payload, json_path, md_path):
    json_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(payload, indent=2) + "\n")
    lines = [
        "# Acyclic single-middle translation-quiver OP audit",
        "",
        "- Date: 2026-07-13",
        "- Script: `experiments/op-invariance/genuine_tq_orbit_class_hunt.py`",
        "- Data: `data/op-invariance/acyclic_tq_single_middle_op_audit.json`",
        "- Command: `bash tools/uv-run python experiments/op-invariance/genuine_tq_orbit_class_hunt.py --single-middle-op-audit-only`",
        "- Convention: unvalued connected acyclic translation quivers; every nonprojective mesh is nonempty and has one predecessor; profiles grade by kept size.",
        "",
        "For each old projective `p`, `d_p` counts nonprojectives whose unique predecessor is `p`. The predicted deleted-set polynomial is `prod_p (1+t(1+t)^d_p)`, equivalently the kept profile is `q^f prod_p ((1+q)^d_p+q^(d_p+1))` with `f` forced-kept vertices.",
        "",
        "| n | connected TQs | nonempty meshes | single-middle | branching boundary | subset-side checks | degree misses | formula misses | profile misses |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in payload["audit"]["per_n"]:
        lines.append(
            f"| {row['n']} | {row.get('connected_presentations',0)} "
            f"| {row.get('nonempty_mesh_presentations',0)} "
            f"| {row.get('single_middle_presentations',0)} "
            f"| {row.get('branching_mesh_presentations',0)} "
            f"| {row.get('subset_side_checks',0)} "
            f"| {row.get('degree_multiset_mismatches',0)} "
            f"| {row.get('formula_mismatches',0)} "
            f"| {row.get('profile_mismatches',0)} |"
        )
    boundary = payload["audit"]["first_branching_boundary"]
    lines += [
        "",
        f"**Verdict:** {payload['verdict']}",
        "",
        "## Hostile AR controls",
        "",
        "| control | acyclic | single-middle | theorem applies | formula match | profile symmetric |",
        "|---|:---:|:---:|:---:|:---:|:---:|",
    ]
    for row in payload["real_controls"]:
        lines.append(
            f"| `{row['case']}` | {row['acyclic']} | {row['single_middle']} "
            f"| {row['theorem_applies']} "
            f"| {row['formula_match_when_applicable']} "
            f"| {row['profile_symmetric']} |"
        )
    lines += [
        "",
        "`A3_rad2` is the applicable positive control, with root degrees `[0,1,1]`. The hereditary A3 fork and line have a two-predecessor mesh; D4 has three-predecessor meshes; the lollipop is cyclic and also has branching meshes. These exclusions are hypotheses, not failed conclusions.",
        "",
        "The first object outside the theorem has a branching two-predecessor mesh on four vertices; its full certificate is stored in the JSON. Its profile is still reversal-symmetric, so it is a boundary of the star formula, not an OP counterexample.",
        f"The stored boundary profiles are `{boundary['profile']}` and `{boundary['reverse_profile']}`.",
    ]
    md_path.write_text("\n".join(lines) + "\n")


def exhaustive_scope(
    max_n, max_multiplicity, tier_counts_enabled, q5_audit=None
):
    per_n = []
    first_witness = None
    for n in range(2, max_n + 1):
        counts = Counter()
        tier_counts = Counter()
        for tau in partial_injections(n):
            orbits = forward_orbits(n, tau)
            for values in product(range(max_multiplicity + 1), repeat=len(orbits)):
                tq = tq_from_assignment(n, tau, orbits, values)
                if len(set(tq["arrows"])) < n - 1 or not weakly_connected(tq):
                    continue
                counts["connected_presentations"] += 1
                validation = validate_tq(tq)
                if validation["nonempty_translation_meshes"]:
                    counts["nonempty_mesh_presentations"] += 1
                if (
                    validation["nonempty_translation_meshes"]
                    and validation["loop_free"]
                    and validation["multiplicity_free"]
                ):
                    counts["brenner_unvalued_presentations"] += 1
                if not validation["multiplicity_free"]:
                    counts["presentations_with_multiple_arrows"] += 1
                mismatch, nonterm, witness = inspect_candidate(
                    tq,
                    tier_counts if tier_counts_enabled else None,
                    q5_audit=q5_audit,
                )
                counts["asymmetric"] += mismatch
                counts["nonterminating"] += nonterm
                if first_witness is None and witness is not None:
                    first_witness = witness
        per_n.append({"n": n, **counts, **tier_counts})
        print(
            f"[exhaustive mult<={max_multiplicity}] n={n} "
            f"connected={counts['connected_presentations']} "
            f"asymmetric={counts['asymmetric']}",
            flush=True,
        )
    return per_n, first_witness


def random_scope(
    trials, n_min, n_max, max_multiplicity, seed, q5_audit=None
):
    rng = random.Random(seed)
    counts = Counter()
    tier_counts = Counter()
    first_witness = None
    for trial in range(trials):
        n = rng.randint(n_min, n_max)
        wall = rng.randint(1, min(4, n - 1))
        size = n - wall
        domain = rng.sample(range(n), size)
        image = rng.sample(range(n), size)
        rng.shuffle(image)
        tau = dict(zip(domain, image))
        orbits = forward_orbits(n, tau)
        if len(orbits) < n - 1:
            continue
        density = rng.choice((0.25, 0.35, 0.45, 0.55, 0.7, 1.0))
        values = []
        for _ in orbits:
            if rng.random() >= density:
                values.append(0)
            elif max_multiplicity == 1:
                values.append(1)
            else:
                values.append(rng.choice((1, 1, 2)))
        tq = tq_from_assignment(n, tau, orbits, values)
        if len(set(tq["arrows"])) < n - 1 or not weakly_connected(tq):
            continue
        counts["connected_presentations"] += 1
        validation = validate_tq(tq)
        if validation["nonempty_translation_meshes"]:
            counts["nonempty_mesh_presentations"] += 1
        if (
            validation["nonempty_translation_meshes"]
            and validation["loop_free"]
            and validation["multiplicity_free"]
        ):
            counts["brenner_unvalued_presentations"] += 1
        if not validation["multiplicity_free"]:
            counts["presentations_with_multiple_arrows"] += 1
        mismatch, nonterm, witness = inspect_candidate(
            tq, tier_counts, q5_audit=q5_audit, case=f"trial_{trial}"
        )
        counts["asymmetric"] += mismatch
        counts["nonterminating"] += nonterm
        if first_witness is None and witness is not None:
            witness["trial"] = trial
            first_witness = witness
    return {"trials": trials, **counts, **tier_counts}, first_witness


# ------------------------------------------------------------- source audits


def malformed_witness_audit():
    paths = [
        ROOT / "data" / "op-invariance" / f"ladder_profile_translation_quivers_ax_seed{seed}.json"
        for seed in (101, 202, 303, 404)
    ]
    total = 0
    valid = 0
    advertised = None
    for path in paths:
        document = json.loads(path.read_text())
        for item in document["mismatches"]:
            total += 1
            tq = {
                "n": item["tq"]["n"],
                "arrows": [tuple(edge) for edge in item["tq"]["arrows"]],
                "tau": {int(x): y for x, y in item["tq"]["tau"].items()},
            }
            check = validate_tq(tq)
            valid += check["translation_axiom"] and check["tau_injective"]
            if item["trial"] == 3644 and tq["n"] == 10:
                advertised = {
                    "translation_axiom": check["translation_axiom"],
                    "first_defects": check["translation_defects"][:8],
                }
    return {
        "asymmetric_witnesses": total,
        "valid_translation_quivers": valid,
        "advertised_seed101_trial3644": advertised,
    }


def tq_from_mesh_record(mesh):
    tau = {int(x): int(y) for x, y in mesh["tau"].items()}
    arrows = []
    canonical_keys = "proj" in mesh
    for x in range(mesh["n"]):
        if canonical_keys:
            sources = (
                mesh["radp"][str(x)]
                if mesh["proj"][str(x)]
                else mesh["mid"][str(x)]
            )
        else:
            projective = mesh["projective"][str(x)]
            source_map = (
                mesh["radical_projective"] if projective else mesh["middle"]
            )
            sources = source_map.get(str(x), [])
        arrows.extend((source, x) for source in sources)
    return {"n": mesh["n"], "arrows": arrows, "tau": tau}


def real_controls(document):
    names = (
        "A3_fork",
        "A3_line",
        "A3_rad2",
        "D4_star",
        "comm_square",
        "A4_line",
        "A4_mixed",
        "A5_zigzag",
    )
    rows = []
    for name in names:
        mesh = document["mesh_data"][name]
        tq = tq_from_mesh_record(mesh)
        check = validate_tq(tq)
        reverse_check = validate_tq(reverse_tq(tq))
        hammocks = brenner_hammock_tiers(tq)
        additive = additive_tier(tq)
        profile, nonterm = ladder_profile(tq)
        reverse_profile, reverse_nonterm = ladder_profile(reverse_tq(tq))
        rows.append(
            {
                "case": name,
                "n": mesh["n"],
                "translation_axiom": check["translation_axiom"],
                "nonempty_translation_meshes": check["nonempty_translation_meshes"],
                "reverse_translation_axiom": reverse_check["translation_axiom"],
                "reverse_nonempty_translation_meshes": reverse_check["nonempty_translation_meshes"],
                "A5": additive["A5"],
                "H1": hammocks["H1"],
                "H2": hammocks["H2"],
                "profile_symmetric": profile == reverse_profile,
                "nonterminating_subsets": nonterm + reverse_nonterm,
            }
        )
    return rows


def fixed_ar_q5_audit(document):
    audit = new_q5_audit(
        "all 16 GF(2)-QPA AR meshes in ladder_law_full_verification_v1.json"
    )
    for name, mesh in document["mesh_data"].items():
        tq = tq_from_mesh_record(mesh)
        validation = validate_tq(tq)
        if not (
            validation["translation_axiom"]
            and validation["tau_injective"]
            and validation["loop_free"]
            and validation["multiplicity_free"]
        ):
            raise AssertionError((name, validation))
        record_q5_audit(audit, tq, {"fixed_AR_corpus": True}, case=name)
    return finalize_q5_audit(audit)


def certified_hostile_q5_audit():
    audit = new_q5_audit(
        "two certified genuine gentle AR meshes used by the packet campaign"
    )
    sources = {
        "general_m4_00018_packet_fold": (
            ROOT
            / "data"
            / "op-invariance"
            / "corank4_packet_parity_counterexample.json"
        ),
        "general_m4_00197_periodic_feeder": (
            ROOT
            / "data"
            / "op-invariance"
            / "x3_spiral_feeder_counterexample.json"
        ),
    }
    case_rows = []
    for name, path in sources.items():
        document = json.loads(path.read_text())
        tq = tq_from_mesh_record(document["mesh_zero_based"])
        validation = validate_tq(tq)
        if not (
            validation["translation_axiom"]
            and validation["tau_injective"]
            and validation["loop_free"]
            and validation["multiplicity_free"]
        ):
            raise AssertionError((name, validation))
        rows, _ = q5_self_exit_rows(tq)
        case_rows.append({
            "case": name,
            "chain_orbits_L_ge_5": len(rows),
            "actual_mismatches": sum(row["actual_mismatch"] for row in rows),
            "rail_intrinsic_mismatches": sum(
                row["rail_intrinsic_mismatch"] for row in rows
            ),
            "Q_actual_total": sum(row["Q"]["actual"] for row in rows),
            "S_actual_total": sum(row["S"]["actual"] for row in rows),
            "Q_rail_intrinsic_total": sum(
                row["Q"]["rail_intrinsic"] for row in rows
            ),
            "S_rail_intrinsic_total": sum(
                row["S"]["rail_intrinsic"] for row in rows
            ),
            "Q_ambient_suppressed": sum(
                row["Q"]["ambient_suppressed"] for row in rows
            ),
            "S_ambient_suppressed": sum(
                row["S"]["ambient_suppressed"] for row in rows
            ),
        })
        record_q5_audit(
            audit, tq, {"certified_hostile_AR": True}, case=name
        )
    finalized = finalize_q5_audit(audit)
    finalized["case_rows"] = case_rows
    return finalized


def certified_cyclic_q5_counterexample_audit():
    """The six-vertex finite-TQ obstruction found outside acyclic scope."""
    tq = {
        "n": 6,
        "tau": {0: 2, 1: 3, 2: 4, 3: 5},
        "arrows": [
            (1, 0),
            (2, 1),
            (3, 2),
            (4, 3),
            (5, 4),
            (1, 3),
            (5, 1),
            (3, 5),
        ],
    }
    validation = validate_tq(tq)
    if not (
        validation["translation_axiom"]
        and validation["tau_injective"]
        and validation["nonempty_translation_meshes"]
        and validation["loop_free"]
        and validation["multiplicity_free"]
        and topological_order(tq) is None
    ):
        raise AssertionError(validation)
    audit = new_q5_audit(
        "certified six-vertex cyclic finite-translation-quiver counterexample"
    )
    record_q5_audit(
        audit,
        tq,
        {"certified_cyclic_TQ_counterexample": True},
        case="q5_self_exit_tq_counterexample",
    )
    finalized = finalize_q5_audit(audit)
    stats = finalized["tiers"]["certified_cyclic_TQ_counterexample"]
    if not (
        stats["chain_orbits_L_ge_5"] == 1
        and stats["actual_mismatches"] == 1
        and stats["rail_intrinsic_mismatches"] == 0
        and stats["Q_actual_total"] == 0
        and stats["S_actual_total"] == 1
        and stats["Q_rail_intrinsic_total"] == 1
        and stats["S_rail_intrinsic_total"] == 1
        and stats["Q_ambient_suppressed"] == 1
        and stats["S_ambient_suppressed"] == 0
    ):
        raise AssertionError(stats)
    return finalized


# ------------------------------------------------------------------- outputs


def write_results(payload, json_path, md_path):
    json_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(payload, indent=2) + "\n")
    lines = [
        "# Genuine translation-quiver orbit-class hunt",
        "",
        "- Date: 2026-07-13",
        "- Script: `experiments/op-invariance/genuine_tq_orbit_class_hunt.py`",
        "- Data: `data/op-invariance/genuine_tq_orbit_class_hunt.json`",
        "- Command: `bash tools/uv-run python experiments/op-invariance/genuine_tq_orbit_class_hunt.py`",
        "",
        "The generator assigns multiplicities to equality-orbits of ordered pairs under `mult(y->x)=mult(tau(x)->y)`. Thus every generated object and its reversal satisfy the translation-incidence axiom by construction. Brenner's convention additionally requires every nonprojective mesh to be nonempty; that strengthened subfamily is counted separately. Exhaustive counts are labeled topological presentations, not isomorphism classes.",
        "",
        "## Exhaustive multiplicity-free scope",
        "",
        "| n | connected incidence TQs | Brenner nonempty TQs | A0-A4 | A5 | H1-H2 | asymmetric |",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in payload["exhaustive_multiplicity_free"]:
        lines.append(
            f"| {row['n']} | {row.get('connected_presentations',0)} "
            f"| {row.get('brenner_unvalued_presentations',0)} "
            f"| {row.get('A0_A4',0)} | {row.get('A5',0)} "
            f"| {row.get('H1_H2',0)} | {row.get('asymmetric',0)} |"
        )
    lines += [
        "",
        "## Exhaustive multiplicity-at-most-two scope",
        "",
        "| n | connected incidence multiquivers | nonempty meshes | unvalued Brenner TQs | with a multiple arrow | asymmetric |",
        "|---:|---:|---:|---:|---:|---:|",
    ]
    for row in payload["exhaustive_multiplicity_two"]:
        lines.append(
            f"| {row['n']} | {row.get('connected_presentations',0)} "
            f"| {row.get('nonempty_mesh_presentations',0)} "
            f"| {row.get('brenner_unvalued_presentations',0)} "
            f"| {row.get('presentations_with_multiple_arrows',0)} "
            f"| {row.get('asymmetric',0)} |"
        )
    lines += [
        "",
        "## Constrained random scope",
        "",
        "| scope | trials | connected incidence structures | nonempty meshes | unvalued Brenner TQs | A0-A4 | A5 | H1-H2 | asymmetric |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for key, label in (("random_binary", "multiplicity-free"), ("random_multiplicity_two", "multiplicity <= 2")):
        row = payload[key]
        lines.append(
            f"| {label} | {row['trials']} | {row.get('connected_presentations',0)} "
            f"| {row.get('nonempty_mesh_presentations',0)} "
            f"| {row.get('brenner_unvalued_presentations',0)} "
            f"| {row.get('A0_A4',0)} | {row.get('A5',0)} "
            f"| {row.get('H1_H2',0)} | {row.get('asymmetric',0)} |"
        )
    lines += [
        "",
        "## Diagonal q5 self-exit parity rails",
        "",
        "`actual` is the full `op_packet` fed-set count. `rail` ignores only incoming blockers belonging to foreign sigma-orbits; all wall, fold, same-orbit, and uniqueness exclusions remain. Thus the last two columns isolate genuinely ambient suppression from rail-intrinsic rejection.",
        "",
        "| scope | tier | structures | L>=5 chain orbits | undefined | actual mismatches | rail mismatches | Q/S actual totals | Q/S ambient suppressed |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    q5_audit = payload["q5_self_exit_audit"]
    for scope_key, scope_label in (
        ("exhaustive_multiplicity_free", "exhaustive"),
        ("random_multiplicity_free", "random"),
        ("fixed_AR_corpus", "fixed AR"),
        ("certified_hostile_AR", "hostile AR"),
        ("certified_cyclic_TQ_counterexample", "cyclic TQ CE"),
    ):
        for tier, stats in q5_audit[scope_key]["tiers"].items():
            lines.append(
                f"| {scope_label} | `{tier}` | {stats.get('structures_scanned',0)} "
                f"| {stats.get('chain_orbits_L_ge_5',0)} "
                f"| {stats.get('actual_undefined_orbits',0)} "
                f"| {stats.get('actual_mismatches',0)} "
                f"| {stats.get('rail_intrinsic_mismatches',0)} "
                f"| {stats.get('Q_actual_total',0)}/{stats.get('S_actual_total',0)} "
                f"| {stats.get('Q_ambient_suppressed',0)}/{stats.get('S_ambient_suppressed',0)} |"
            )
    lines += [
        "",
        "The two certified hostile AR controls are retained separately:",
        "",
        "| case | L>=5 chain orbits | Q/S actual totals | Q/S rail totals | Q/S ambient suppressed | mismatches |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for row in q5_audit["certified_hostile_AR"]["case_rows"]:
        lines.append(
            f"| `{row['case']}` | {row['chain_orbits_L_ge_5']} "
            f"| {row['Q_actual_total']}/{row['S_actual_total']} "
            f"| {row['Q_rail_intrinsic_total']}/{row['S_rail_intrinsic_total']} "
            f"| {row['Q_ambient_suppressed']}/{row['S_ambient_suppressed']} "
            f"| {row['actual_mismatches']} |"
        )
    actual_witnesses = [
        (scope_key, tier, witness)
        for scope_key in (
            "exhaustive_multiplicity_free",
            "random_multiplicity_free",
            "fixed_AR_corpus",
            "certified_hostile_AR",
            "certified_cyclic_TQ_counterexample",
        )
        for tier, witness in q5_audit[scope_key][
            "smallest_actual_mismatch_by_tier"
        ].items()
    ]
    if actual_witnesses:
        scope_key, tier, witness = min(
            actual_witnesses,
            key=lambda item: (
                item[2]["tq"]["n"],
                len(item[2]["tq"]["arrows"]),
                item[2]["row"]["orbit"],
            ),
        )
        lines += [
            "",
            "The actual self-exit theorem fails in the recorded scope. The smallest stored witness is "
            f"scope `{scope_key}`, tier `{tier}`, case `{witness.get('case')}`, "
            f"`n={witness['tq']['n']}`, orbit `{witness['row']['orbit']}`, "
            f"with `Q/S={witness['row']['Q']['actual']}/{witness['row']['S']['actual']}`. "
            "The complete certificate is in the paired JSON.",
        ]
    else:
        lines += [
            "",
            "No actual diagonal q5 self-exit mismatch occurred in any recorded scope.",
        ]
    lines += [
        "",
        f"The independent malformed-witness audit found `{payload['malformed_audit']['valid_translation_quivers']}` valid TQs among the `{payload['malformed_audit']['asymmetric_witnesses']}` old asymmetric records. All real controls satisfy TQ, reversed TQ, A5, H1, and H2.",
        "",
        f"**Verdict:** {payload['verdict']}",
        "",
        "No theorem is inferred beyond these exact exhaustive/random scopes.",
    ]
    md_path.write_text("\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ordered-e1-audit-only", action="store_true")
    parser.add_argument("--e1-max-n", type=int, default=6)
    parser.add_argument("--e1-out-json", type=Path, default=DEFAULT_E1_JSON)
    parser.add_argument("--e1-out-md", type=Path, default=DEFAULT_E1_MD)
    parser.add_argument("--acyclic-green-audit-only", action="store_true")
    parser.add_argument("--green-max-simple-n", type=int, default=6)
    parser.add_argument("--green-max-mult-n", type=int, default=5)
    parser.add_argument("--green-out-json", type=Path, default=DEFAULT_GREEN_JSON)
    parser.add_argument("--green-out-md", type=Path, default=DEFAULT_GREEN_MD)
    parser.add_argument("--single-middle-op-audit-only", action="store_true")
    parser.add_argument("--single-middle-max-n", type=int, default=6)
    parser.add_argument(
        "--single-middle-out-json",
        type=Path,
        default=DEFAULT_SINGLE_MIDDLE_JSON,
    )
    parser.add_argument(
        "--single-middle-out-md",
        type=Path,
        default=DEFAULT_SINGLE_MIDDLE_MD,
    )
    parser.add_argument("--max-simple-n", type=int, default=6)
    parser.add_argument("--max-mult-n", type=int, default=5)
    parser.add_argument("--random-binary-trials", type=int, default=200_000)
    parser.add_argument("--random-mult-trials", type=int, default=150_000)
    parser.add_argument("--seed", type=int, default=20_260_713)
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    args = parser.parse_args()

    if args.ordered_e1_audit_only:
        audit = exhaustive_ordered_e1_audit(args.e1_max_n)
        raw = audit["tiers"]["translation_incidence"]
        cbhr = audit["tiers"]["CBHR_no_transitive_triangle"]
        payload = {
            "date": "2026-07-13",
            "conventions": (
                "finite connected acyclic multiplicity-free marked quiver; "
                "injective partial tau; exact translation incidence; ordered "
                "sigma-arrow-orbit coordinates; E=-M2-M3+M5+M6; S arrows "
                "transposed back into the original orbit space"
            ),
            "completeness_argument": (
                "Every finite acyclic TQ has a topological labeling. For fixed "
                "tau, the translation equations partition ordered pairs into "
                "equality orbits; every binary adjacency satisfying them is a "
                "0/1 assignment on the forward equality orbits. The sweep "
                "enumerates all partial injections and all such assignments, "
                "with labeled/topological duplication."
            ),
            "audit": audit,
            "verdict": (
                "Every defined ordered E1 matrix agrees with its reversal in "
                f"all {raw.get('structures',0)} exhaustive acyclic "
                "translation-incidence presentations. Undefined fed-set cases "
                f"number {raw.get('undefined',0)} in the raw tier and "
                f"{cbhr.get('undefined',0)} after CBHR; no CBHR, A0-A4, "
                "positive-additive, or H1-H2 mismatch occurs."
            ),
        }
        write_ordered_e1_results(
            payload, args.e1_out_json, args.e1_out_md
        )
        print(json.dumps({
            "verdict": payload["verdict"],
            "first_mismatch_by_tier": audit["first_mismatch_by_tier"],
            "first_undefined_by_tier": audit["first_undefined_by_tier"],
        }, indent=2))
        return

    if args.single_middle_op_audit_only:
        audit = exhaustive_single_middle_op_audit(args.single_middle_max_n)
        control_document = json.loads(
            (
                ROOT
                / "data"
                / "op-invariance"
                / "ladder_law_full_verification_v1.json"
            ).read_text()
        )
        controls = single_middle_real_controls(control_document)
        totals = Counter()
        for row in audit["per_n"]:
            totals.update({key: value for key, value in row.items() if key != "n"})
        payload = {
            "date": "2026-07-13",
            "conventions": (
                "finite connected acyclic unvalued translation quiver; exact "
                "translation incidence; every nonprojective mesh is nonempty "
                "with one predecessor; old walls; profile graded by kept size"
            ),
            "completeness_argument": (
                "Every finite acyclic TQ has a topological labeling. For each "
                "partial injection tau, binary adjacency matrices satisfying "
                "translation incidence are exactly the assignments on forward "
                "equality orbits. The sweep enumerates all of them through the "
                "stated vertex bound, with labeled/topological duplication."
            ),
            "formula": (
                "deleted polynomial prod_p (1+t(1+t)^d_p), where d_p counts "
                "nonprojective vertices whose unique predecessor is p"
            ),
            "audit": audit,
            "real_controls": controls,
            "totals": dict(totals),
            "verdict": (
                f"All {totals['single_middle_presentations']} connected "
                "single-middle presentations satisfy the Q/S root-degree, "
                "explicit-formula, and ladder-profile identities; "
                f"subset-side checks={totals['subset_side_checks']}."
            ),
        }
        if audit["first_failure"] is not None:
            raise AssertionError("single-middle formula/profile failure found")
        if not all(row["profile_symmetric"] for row in controls):
            raise AssertionError("hostile AR control profile mismatch")
        if not next(
            row for row in controls if row["case"] == "A3_rad2"
        )["formula_match_when_applicable"]:
            raise AssertionError("A3_rad2 single-middle formula control failed")
        write_single_middle_results(
            payload,
            args.single_middle_out_json,
            args.single_middle_out_md,
        )
        print(json.dumps({
            "verdict": payload["verdict"],
            "first_failure": audit["first_failure"],
            "first_branching_boundary": audit["first_branching_boundary"],
        }, indent=2))
        return

    if args.acyclic_green_audit_only:
        control_document = json.loads(
            (
                ROOT
                / "data"
                / "op-invariance"
                / "ladder_law_full_verification_v1.json"
            ).read_text()
        )
        simple = exhaustive_linear_ladder_audit(
            args.green_max_simple_n, 1, audit_sectional=True
        )
        multiple = exhaustive_linear_ladder_audit(
            args.green_max_mult_n, 2, audit_sectional=False
        )
        controls, direct_sum = linear_ladder_real_controls(control_document)
        checks = sum(
            row.get("subset_side_checks", 0)
            for scope in (simple, multiple)
            for row in scope["per_n"]
        )
        mismatches = sum(
            row.get("linear_mismatches", 0)
            for scope in (simple, multiple)
            for row in scope["per_n"]
        )
        payload = {
            "date": "2026-07-13",
            "conventions": (
                "finite connected acyclic marked multiquiver; injective "
                "partial tau; exact multiplicity identity; factor tau term "
                "retained iff the internal predecessor middle is nonzero; "
                "old projectives/injectives are the ladder walls"
            ),
            "scopes": [simple, multiple],
            "real_controls": controls,
            "direct_sum_control": direct_sum,
            "verdict": (
                f"The linear wall criterion agrees with the full ladder on "
                f"all {checks} exhaustive subset-side checks; mismatches={mismatches}."
            ),
        }
        if mismatches:
            raise AssertionError("linear wall criterion mismatch found")
        if not direct_sum["multiplicative"]:
            raise AssertionError("direct-sum profile convolution failed")
        if not all(
            row["mismatches"] == 0 and row["profile_symmetric"]
            for row in controls
        ):
            raise AssertionError("A3/D4 linear control failed")
        write_linear_ladder_results(
            payload, args.green_out_json, args.green_out_md
        )
        print(json.dumps({
            "verdict": payload["verdict"],
            "first_linear_mismatches": [
                scope["first_linear_mismatch"] for scope in (simple, multiple)
            ],
            "first_sectional_mismatch": simple["first_sectional_mismatch"],
            "direct_sum_multiplicative": direct_sum["multiplicative"],
        }, indent=2))
        return

    control_document = json.loads(
        (
            ROOT
            / "data"
            / "op-invariance"
            / "ladder_law_full_verification_v1.json"
        ).read_text()
    )
    malformed = malformed_witness_audit()
    controls = real_controls(control_document)
    q5_exhaustive = new_q5_audit(
        "all connected acyclic multiplicity-free equality-orbit presentations"
    )
    q5_random = new_q5_audit(
        "connected acyclic multiplicity-free constrained-random presentations"
    )
    simple, witness_simple = exhaustive_scope(
        args.max_simple_n, 1, True, q5_audit=q5_exhaustive
    )
    multiple, witness_multiple = exhaustive_scope(args.max_mult_n, 2, False)
    random_binary, witness_random_binary = random_scope(
        args.random_binary_trials,
        7,
        11,
        1,
        args.seed,
        q5_audit=q5_random,
    )
    random_multiple, witness_random_multiple = random_scope(
        args.random_mult_trials, 6, 10, 2, args.seed + 1
    )
    first_witness = next(
        (
            witness
            for witness in (
                witness_simple,
                witness_multiple,
                witness_random_binary,
                witness_random_multiple,
            )
            if witness is not None
        ),
        None,
    )
    payload = {
        "date": "2026-07-13",
        "conventions": (
            "finite unvalued marked multiquiver; tau is an injective partial "
            "map from nonprojectives to noninjectives; exact multiplicity "
            "identity mult(y->x)=mult(tau(x)->y); Brenner's stronger convention "
            "also requires every nonprojective predecessor mesh to be nonempty; "
            "profiles grade by kept size"
        ),
        "completeness_argument": (
            "Every finite acyclic TQ admits a topological relabeling. For fixed "
            "tau the translation equations partition ordered pairs into equality "
            "orbits, and every valid adjacency matrix is a constant assignment "
            "on those orbits. The exhaustive loops enumerate every partial "
            "injection tau and every 0..max_mult orbit assignment. Counts retain "
            "label/topological-order duplication."
        ),
        "malformed_audit": malformed,
        "real_controls": controls,
        "exhaustive_multiplicity_free": simple,
        "exhaustive_multiplicity_two": multiple,
        "random_binary": random_binary,
        "random_multiplicity_two": random_multiple,
        "q5_self_exit_audit": {
            "conventions": (
                "valuation one; every chain sigma-orbit O of arrow length "
                "L>=5; actual counts are M5_Q(O,O) and M5_S(O,O) under "
                "op_packet fed-set conventions; rail_intrinsic applies the "
                "same exclusions except incoming blockers carried by foreign "
                "sigma-orbits, whose suppressions are reported separately"
            ),
            "exhaustive_multiplicity_free": finalize_q5_audit(q5_exhaustive),
            "random_multiplicity_free": finalize_q5_audit(q5_random),
            "fixed_AR_corpus": fixed_ar_q5_audit(control_document),
            "certified_hostile_AR": certified_hostile_q5_audit(),
            "certified_cyclic_TQ_counterexample": (
                certified_cyclic_q5_counterexample_audit()
            ),
        },
        "first_asymmetric_witness": first_witness,
        "verdict": (
            "No ladder-profile asymmetry found among the genuine connected "
            "acyclic translation quivers in the recorded scopes."
            if first_witness is None
            else "A genuine asymmetric translation quiver was found."
        ),
    }
    if malformed["valid_translation_quivers"] != 0:
        raise AssertionError("correction audit unexpectedly found a valid old witness")
    if not all(
        row["translation_axiom"]
        and row["nonempty_translation_meshes"]
        and row["reverse_translation_axiom"]
        and row["reverse_nonempty_translation_meshes"]
        and row["A5"]
        and row["H1"]
        and row["H2"]
        for row in controls
    ):
        raise AssertionError("real control failed a translation/hammock check")
    write_results(payload, args.out_json, args.out_md)
    print(json.dumps({
        "verdict": payload["verdict"],
        "first_asymmetric_witness": first_witness,
        "malformed_valid": malformed["valid_translation_quivers"],
    }, indent=2))


if __name__ == "__main__":
    main()
