"""Independent verifier for the exact four-support F/T certificate.

This deliberately does not import the discovery/checker implementation in
``cyclic_hook_law_constrained_check.py``.  It independently enumerates the
R1--R8 four-vertex universe with bit masks, evaluates the positive factor
ladders, recognizes hooks, double hooks, F, and T, and compares all aggregate
and canonical-class data with the permanent JSON certificate.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from itertools import permutations, product
from pathlib import Path


N = 4
VERTICES = tuple(range(N))
ARCS = tuple((a, b) for a in VERTICES for b in VERTICES if a != b)
ARC_INDEX = {arc: index for index, arc in enumerate(ARCS)}
PERMUTATIONS = tuple(permutations(VERTICES))


def edge(mask: int, a: int, b: int) -> bool:
    if a == b:
        return False
    return bool(mask & (1 << ARC_INDEX[a, b]))


def in_mask(mask: int, b: int) -> int:
    return sum(1 << a for a in VERTICES if a != b and edge(mask, a, b))


def out_mask(mask: int, a: int) -> int:
    return sum(1 << b for b in VERTICES if a != b and edge(mask, a, b))


def members(mask: int) -> tuple[int, ...]:
    return tuple(v for v in VERTICES if mask & (1 << v))


def transitive_triangle(mask: int) -> bool:
    return any(
        edge(mask, a, b) and edge(mask, b, c) and edge(mask, a, c)
        for a in VERTICES
        for b in VERTICES
        for c in VERTICES
        if len({a, b, c}) == 3
    )


def projectively_rooted(mask: int, projectives: int) -> bool:
    reached = projectives
    while True:
        enlarged = reached
        for target in VERTICES:
            if not reached & (1 << target) and in_mask(mask, target) & reached:
                enlarged |= 1 << target
        if enlarged == reached:
            return reached == (1 << N) - 1
        reached = enlarged


def admissible_tau_assignments(mask: int, projectives: int):
    incoming = tuple(in_mask(mask, v) for v in VERTICES)
    outgoing = tuple(out_mask(mask, v) for v in VERTICES)
    nonprojectives = tuple(v for v in VERTICES if not projectives & (1 << v))
    choices = []
    for source in nonprojectives:
        internal = tuple(
            image
            for image in VERTICES
            if outgoing[image] == incoming[source]
            and not edge(mask, image, source)
        )
        choices.append((-1,) + internal)
    for values in product(*choices):
        internal_values = tuple(value for value in values if value >= 0)
        if len(set(internal_values)) != len(internal_values):
            continue
        tau = [-2] * N  # -2 projective, -1 translate outside, >=0 internal.
        for source, value in zip(nonprojectives, values):
            tau[source] = value
        yield tuple(tau)


def passes_two_cycle_constraints(mask: int, projectives: int, tau) -> bool:
    image = {value for value in tau if value >= 0}
    for a in VERTICES:
        for b in range(a + 1, N):
            if not (edge(mask, a, b) and edge(mask, b, a)):
                continue
            if tau[a] != a and tau[b] != b:
                return False
            for vertex in (a, b):
                if projectives & (1 << vertex) and vertex in image:
                    return False
    return True


def theta(mask: int, vector: tuple[int, ...]) -> list[int]:
    result = [0] * N
    for target, coefficient in enumerate(vector):
        if not coefficient:
            continue
        for source in members(in_mask(mask, target)):
            result[source] += coefficient
    return result


def ladder(mask: int, projectives: int, tau, start: int) -> tuple[bool, bool]:
    older = None
    current = tuple(int(v == start) for v in VERTICES)
    seen = set()
    while any(current) and not any(
        current[v] and projectives & (1 << v) for v in VERTICES
    ):
        state = (older, current)
        if state in seen:
            return True, False
        seen.add(state)
        following = theta(mask, current)
        if older is not None:
            for source, coefficient in enumerate(older):
                image = tau[source]
                if coefficient and image >= 0 and in_mask(mask, source):
                    following[image] -= coefficient
            following = [max(0, coefficient) for coefficient in following]
        older, current = current, tuple(following)
    return not any(current), True


def hook_list(mask: int, projectives: int, tau):
    result = []
    for b in VERTICES:
        a = tau[b]
        if a < 0 or a == b:
            continue
        predecessors = members(in_mask(mask, b))
        if len(predecessors) != 1:
            continue
        u = predecessors[0]
        if u == a or projectives & (1 << u):
            continue
        if in_mask(mask, u) == 1 << a:
            result.append((a, u, b))
    return tuple(result)


def f_labels(mask: int, projectives: int, tau):
    result = []
    for P, a, c, z in PERMUTATIONS:
        if projectives != 1 << P:
            continue
        required = ((P, a), (a, c), (c, a), (c, z), (z, c))
        if not all(edge(mask, *arc) for arc in required) or edge(mask, P, z):
            continue
        if tau[z] != a or tau[c] != c or tau[a] not in (-1, z):
            continue
        if in_mask(mask, z) != 1 << c:
            continue
        if in_mask(mask, c) != (1 << a) | (1 << z):
            continue
        result.append((P, a, c, z))
    return tuple(result)


def t_labels(mask: int, projectives: int, tau):
    result = []
    for P, A1, A2, x in PERMUTATIONS:
        if projectives != 1 << P or not edge(mask, A1, P):
            continue
        if tau[A1] != P or tau[A2] != A1 or tau[x] != -1:
            continue
        if in_mask(mask, A1) != 1 << A2:
            continue
        if in_mask(mask, A2) != (1 << P) | (1 << x):
            continue
        if in_mask(mask, x) != 1 << A1:
            continue
        result.append((P, A1, A2, x))
    return tuple(result)


def double_labels(hooks, projectives: int):
    result = []
    for P, u1, u2 in hooks:
        if not projectives & (1 << P):
            continue
        for a, b, u3 in hooks:
            if (a, b) == (u1, u2) and len({P, u1, u2, u3}) == N:
                result.append((P, u1, u2, u3))
    return tuple(result)


def marked_contact_outcomes(mask: int, projectives: int, tau) -> Counter:
    """Classify all preliminary exits from an induced three-vertex wall hook."""
    totals = Counter()
    for P, u, b, z in PERMUTATIONS:
        triple = (1 << P) | (1 << u) | (1 << b)
        if projectives & (1 << P) == 0:
            continue
        if projectives & ((1 << u) | (1 << b) | (1 << z)):
            continue
        if tau[b] != P or not edge(mask, P, u) or not edge(mask, u, b):
            continue
        if in_mask(mask, u) & triple != 1 << P:
            continue
        if in_mask(mask, b) & triple != 1 << u:
            continue
        sources = tuple(v for v in (u, b) if edge(mask, v, z))
        for source in sources:
            totals["marked_preliminary_exits"] += 1
            blockers = tuple(v for v in (u, b) if edge(mask, z, v))
            if not blockers:
                totals["survives"] += 1
            elif len(sources) != 1 or len(blockers) != 1:
                totals["unexpected_multiple"] += 1
            elif source == u and blockers == (u,):
                totals["fixed_return"] += 1
                if tau[u] == u or tau[z] == z:
                    totals["fixed_return_has_fixed_member"] += 1
                else:
                    totals["unexpected_nonfixed_return"] += 1
            elif source == b and blockers == (u,):
                if tau[z] == u:
                    totals["diagonal_return"] += 1
                elif tau[u] == b:
                    is_t = (
                        tau[z] == -1
                        and in_mask(mask, u) == (1 << P) | (1 << z)
                        and in_mask(mask, b) == 1 << u
                        and in_mask(mask, z) == 1 << b
                    )
                    totals["triangle_T" if is_t else "unexpected_nonstandard_T"] += 1
                else:
                    totals["unexpected_sectional_cycle"] += 1
            elif source == b and blockers == (b,):
                totals["unexpected_return_at_b"] += 1
            elif source == u and blockers == (b,):
                totals["unexpected_bypass"] += 1
            else:
                totals["unexpected_unclassified"] += 1
    return totals


def canonical(mask: int, projectives: int, tau):
    forms = []
    for relabel in PERMUTATIONS:
        edges = tuple(sorted(
            (relabel[a], relabel[b]) for a, b in ARCS if edge(mask, a, b)
        ))
        ps = tuple(sorted(relabel[v] for v in members(projectives)))
        internal_tau = tuple(sorted(
            (relabel[source], relabel[value])
            for source, value in enumerate(tau)
            if value >= 0
        ))
        forms.append((edges, ps, internal_tau))
    return min(forms)


def encode(pattern):
    edges, projectives, tau = pattern
    return {
        "edges": [list(arc) for arc in edges],
        "projectives": list(projectives),
        "internal_tau": [list(pair) for pair in tau],
    }


def recompute():
    totals = Counter()
    hook_histogram = Counter()
    classes = {
        key: set()
        for key in ("all", "killed", "hookless", "F", "T", "double")
    }
    hookless_patterns = set()
    contact = Counter()
    for mask in range(1 << len(ARCS)):
        if transitive_triangle(mask):
            continue
        for projectives in range(1, 1 << N):
            if not projectively_rooted(mask, projectives):
                continue
            for tau in admissible_tau_assignments(mask, projectives):
                if not passes_two_cycle_constraints(mask, projectives, tau):
                    continue
                killed = False
                terminating = True
                for start in VERTICES:
                    dead, term = ladder(mask, projectives, tau, start)
                    if not term:
                        terminating = False
                        break
                    killed |= dead
                if not terminating:
                    totals["nonterminating"] += 1
                    continue
                totals["checked"] += 1
                pattern = canonical(mask, projectives, tau)
                classes["all"].add(pattern)
                hooks = hook_list(mask, projectives, tau)
                fs = f_labels(mask, projectives, tau)
                ts = t_labels(mask, projectives, tau)
                doubles = double_labels(hooks, projectives)
                hook_histogram[len(hooks)] += 1
                if killed:
                    totals["killed"] += 1
                    classes["killed"].add(pattern)
                if killed and hooks:
                    totals["hooked_killed"] += 1
                if killed and not hooks:
                    totals["hookless"] += 1
                    classes["hookless"].add(pattern)
                    hookless_patterns.add(pattern)
                if fs:
                    totals["F"] += 1
                    classes["F"].add(pattern)
                if ts:
                    totals["T"] += 1
                    classes["T"].add(pattern)
                if doubles:
                    totals["double"] += 1
                    classes["double"].add(pattern)
                classified = bool(hooks or fs or ts)
                valid = killed == classified
                valid &= len(hooks) <= 2
                valid &= len(hooks) < 2 or (len(hooks) == 2 and len(doubles) == 1)
                valid &= not (fs and ts)
                valid &= not ((fs or ts) and hooks)
                valid &= not killed or bool(hooks) or len(fs) + len(ts) == 1
                valid &= len(fs) <= 1 and len(ts) <= 1 and len(doubles) <= 1
                if not valid:
                    totals["violations"] += 1
                contact.update(marked_contact_outcomes(mask, projectives, tau))
    return totals, hook_histogram, classes, hookless_patterns, contact


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--certificate",
        default="data/op-invariance/four_support_ft_exact_v1.json",
    )
    args = parser.parse_args()
    certificate = json.loads(Path(args.certificate).read_text())
    totals, hook_histogram, classes, hookless_patterns, contact = recompute()
    labelled = certificate["labelled"]
    expected_labelled = {
        "terminating_patterns_checked": totals["checked"],
        "periodic_nonterminating_excluded": totals["nonterminating"],
        "killed": totals["killed"],
        "hooked_killed": totals["hooked_killed"],
        "hookless_killed": totals["hookless"],
        "fixed_bounce_F": totals["F"],
        "triangle_T": totals["T"],
        "double_hook": totals["double"],
        "hook_count_histogram": {
            str(key): value for key, value in sorted(hook_histogram.items())
        },
        "classification_violations": totals["violations"],
        "F_T_overlaps": 0,
        "nonunique_labels": 0,
    }
    assert labelled == expected_labelled, (labelled, expected_labelled)
    iso = certificate["isomorphism_classes"]
    expected_iso = {
        "all": len(classes["all"]),
        "killed": len(classes["killed"]),
        "hookless_killed": len(classes["hookless"]),
        "fixed_bounce_F": len(classes["F"]),
        "triangle_T": len(classes["T"]),
        "double_hook": len(classes["double"]),
        "violations": totals["violations"],
    }
    assert iso == expected_iso, (iso, expected_iso)
    recorded_patterns = certificate["hookless_canonical_patterns"]
    recomputed_patterns = [encode(pattern) for pattern in sorted(hookless_patterns)]
    assert recorded_patterns == recomputed_patterns
    assert totals["violations"] == 0
    expected_contact = {
        "marked_preliminary_exits": 528,
        "survives": 384,
        "fixed_return": 48,
        "fixed_return_has_fixed_member": 48,
        "diagonal_return": 72,
        "triangle_T": 24,
    }
    assert dict(contact) == expected_contact, (dict(contact), expected_contact)
    assert certificate["marked_contact_blockers"] == expected_contact
    print(
        "verified four-support F/T certificate: "
        f"{totals['checked']} terminating rooted patterns, "
        f"{len(classes['all'])} isomorphism classes, zero violations; "
        "verified marked contact blocker table"
    )


if __name__ == "__main__":
    main()
