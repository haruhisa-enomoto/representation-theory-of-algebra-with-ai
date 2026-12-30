"""Independent verifier for the exact small-support (k <= 3) certificate.

This deliberately does not import ``small_support_ladder_certificate.py``.
It independently enumerates the rooted R1--R8 universes on 1, 2, and 3
vertices with bit masks, evaluates the positive factor ladders, and checks
the certified statements S1, S2, S3 and all aggregate counts against the
permanent JSON certificate.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from itertools import permutations, product
from pathlib import Path


def build_arcs(n):
    return tuple((a, b) for a in range(n) for b in range(n) if a != b)


def verify_size(n):
    arcs = build_arcs(n)
    arc_index = {arc: i for i, arc in enumerate(arcs)}

    def edge(mask, a, b):
        return a != b and bool(mask & (1 << arc_index[a, b]))

    def in_mask(mask, b):
        return sum(1 << a for a in range(n) if a != b and edge(mask, a, b))

    def out_mask(mask, a):
        return sum(1 << b for b in range(n) if a != b and edge(mask, a, b))

    def members(mask):
        return tuple(v for v in range(n) if mask & (1 << v))

    def transitive_triangle(mask):
        return any(
            edge(mask, a, b) and edge(mask, b, c) and edge(mask, a, c)
            for a in range(n) for b in range(n) for c in range(n)
            if len({a, b, c}) == 3
        )

    def rooted(mask, projectives):
        reached = projectives
        while True:
            enlarged = reached
            for target in range(n):
                if not reached & (1 << target) and in_mask(mask, target) & reached:
                    enlarged |= 1 << target
            if enlarged == reached:
                return reached == (1 << n) - 1
            reached = enlarged

    def tau_assignments(mask, projectives):
        nonprojectives = tuple(v for v in range(n)
                               if not projectives & (1 << v))
        choices = []
        for source in nonprojectives:
            internal = tuple(
                image for image in range(n)
                if out_mask(mask, image) == in_mask(mask, source)
                and not edge(mask, image, source)
            )
            choices.append((-1,) + internal)
        for values in product(*choices):
            internal_values = tuple(v for v in values if v >= 0)
            if len(set(internal_values)) != len(internal_values):
                continue
            tau = [-2] * n
            for source, value in zip(nonprojectives, values):
                tau[source] = value
            yield tuple(tau)

    def two_cycle_ok(mask, projectives, tau):
        image = {value for value in tau if value >= 0}
        for a in range(n):
            for b in range(a + 1, n):
                if not (edge(mask, a, b) and edge(mask, b, a)):
                    continue
                if tau[a] != a and tau[b] != b:
                    return False
                for vertex in (a, b):
                    if projectives & (1 << vertex) and vertex in image:
                        return False
        return True

    def ladder(mask, projectives, tau, start):
        older = None
        current = tuple(int(v == start) for v in range(n))
        history = [current]
        seen = set()
        while any(current) and not any(
            current[v] and projectives & (1 << v) for v in range(n)
        ):
            state = (older, current)
            if state in seen:
                return True, False, history
            seen.add(state)
            following = [0] * n
            for target, coefficient in enumerate(current):
                if coefficient:
                    for source in members(in_mask(mask, target)):
                        following[source] += coefficient
            if older is not None:
                for source, coefficient in enumerate(older):
                    image = tau[source]
                    if coefficient and image >= 0 and in_mask(mask, source):
                        following[image] -= coefficient
                following = [max(0, c) for c in following]
            older, current = current, tuple(following)
            history.append(current)
        return not any(current), True, history

    def hook_list(mask, projectives, tau):
        result = []
        for b in range(n):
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

    def canonical(mask, projectives, tau):
        forms = []
        for relabel in permutations(range(n)):
            edges = tuple(sorted(
                (relabel[a], relabel[b]) for a, b in arcs if edge(mask, a, b)
            ))
            ps = tuple(sorted(relabel[v] for v in members(projectives)))
            internal_tau = tuple(sorted(
                (relabel[source], relabel[value])
                for source, value in enumerate(tau)
                if value >= 0
            ))
            forms.append((edges, ps, internal_tau))
        return min(forms)

    totals = Counter()
    hook_histogram = Counter()
    all_classes = set()
    killed_classes = set()
    wall_triples = 0
    for mask in range(1 << len(arcs)):
        if transitive_triangle(mask):
            continue
        for projectives in range(1, 1 << n):
            if not rooted(mask, projectives):
                continue
            for tau in tau_assignments(mask, projectives):
                if not two_cycle_ok(mask, projectives, tau):
                    continue
                dying = []
                terminating = True
                for start in range(n):
                    dead, term, history = ladder(mask, projectives, tau, start)
                    if not term:
                        terminating = False
                        break
                    if dead:
                        dying.append((start, history))
                if not terminating:
                    totals["nonterminating"] += 1
                    continue
                totals["checked"] += 1
                all_classes.add(canonical(mask, projectives, tau))
                hooks = hook_list(mask, projectives, tau)
                hook_histogram[len(hooks)] += 1
                killed = bool(dying)
                if killed:
                    totals["killed"] += 1
                    killed_classes.add(canonical(mask, projectives, tau))
                # S1
                assert not (n <= 2 and killed), (mask, projectives, tau)
                # S2
                if n == 3:
                    assert killed == bool(hooks), (mask, projectives, tau)
                    for (a, u, b) in hooks:
                        assert projectives & (1 << a), (mask, projectives, tau)
                    if killed:
                        assert len(hooks) == 1, (mask, projectives, tau)
                        a, u, b = hooks[0]
                        assert [w for w, _ in dying] == [b]
                        history = dying[0][1]
                        expected = [
                            tuple(int(v == b) for v in range(n)),
                            tuple(int(v == u) for v in range(n)),
                            (0,) * n,
                        ]
                        assert history == expected, (mask, projectives, tau)
                    # S3
                    for P, u, b in permutations(range(n)):
                        if not projectives & (1 << P):
                            continue
                        if projectives & ((1 << u) | (1 << b)):
                            continue
                        if tau[b] != P:
                            continue
                        if not (edge(mask, P, u) and edge(mask, u, b)):
                            continue
                        wall_triples += 1
                        assert not edge(mask, b, u), (mask, projectives, tau)
                        assert not edge(mask, P, b), (mask, projectives, tau)
    return {
        "terminating_patterns_checked": totals["checked"],
        "periodic_nonterminating_excluded": totals["nonterminating"],
        "killed": totals["killed"],
        "hook_count_histogram": {
            str(key): value for key, value in sorted(hook_histogram.items())
        },
        "isomorphism_classes": len(all_classes),
        "killed_isomorphism_classes": len(killed_classes),
    }, wall_triples


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--certificate",
        default="data/op-invariance/small_support_ladder_exact_v1.json",
    )
    args = parser.parse_args()
    certificate = json.loads(Path(args.certificate).read_text())
    assert certificate["violations"] == 0
    for n in (1, 2, 3):
        recomputed, wall_triples = verify_size(n)
        recorded = dict(certificate["per_size"][str(n)])
        if n == 3:
            assert recorded.pop("marked_wall_triples") == wall_triples
        assert recorded == recomputed, (n, recorded, recomputed)
    print(
        "verified small-support ladder certificate: "
        "sizes 1, 2, 3 re-enumerated independently; "
        "S1, S2, S3 hold with zero violations"
    )


if __name__ == "__main__":
    main()
