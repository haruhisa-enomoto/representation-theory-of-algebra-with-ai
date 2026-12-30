"""Campaign: exact small-support (k <= 3) factor-ladder certificate.

Companion to ``cyclic_hook_law_constrained_check.py`` (k = 4).  Enumerate ALL
decorated rooted patterns on 1, 2, and 3 labelled vertices satisfying the same
R1--R8 local Auslander--Reiten constraints:

  R1  loop-free, multiplicity-one arrows;
  R2  internal tau defined only off the projective marking, injective values;
  R3  internal mesh incidence N^-(w) = N^+(tau w), no arrow tau w -> w (R7);
  R4  no transitive triangle (vacuous for k <= 2);
  R5  every two-cycle has a tau-fixed member;
  R6  a projective member of a two-cycle is not in the image of tau;
  R8  every factor ladder terminates (exact repeated-state detection).

Certified statements (parts (1) and (2) of the paper's four-support lemma,
plus the wall-triple input of the three-killed counting lemma):

  S1  k <= 2: no pattern is killed (a dying ladder meets a projective first).
  S2  k = 3: a pattern is killed exactly when it has a hook; every hook has a
      projective first vertex; a killed pattern has exactly one hook (P,u,b),
      its unique dying start is b, and the ladder is (b, u, 0).
  S3  k = 3 wall-triple audit: every marked triple P -> u -> b with P
      projective, u and b nonprojective, and tau b = P automatically has
      induced predecessor sets {P} at u and {u} at b (no arrow b -> u or
      P -> b survives R1--R8).
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import datetime
from itertools import permutations, product
from pathlib import Path


def in_set(E, w, k):
    return frozenset(u for u in range(k) if (u, w) in E)


def out_set(E, v, k):
    return frozenset(u for u in range(k) if (v, u) in E)


def rooted(E, Pi, k):
    reach = set(Pi)
    grew = True
    while grew:
        grew = False
        for w in range(k):
            if w not in reach and any((u, w) in E and u in reach
                                      for u in range(k)):
                reach.add(w)
                grew = True
    return len(reach) == k


def ladder_terms(E, Pi, t, w, k):
    """Run w's factor ladder.

    Return (dead, terminated, terms), where terms lists the coefficient
    vectors up to and including the stopping term (projective hit, zero, or
    the state before a detected repetition).
    """
    in_nb = {v: [u for u in range(k) if (u, v) in E] for v in range(k)}
    y2, y1 = None, {i: (1 if i == w else 0) for i in range(k)}
    terms = [dict(y1)]
    cov = w in Pi
    seen = set()
    while any(y1.values()) and not cov:
        state = (
            None if y2 is None else tuple(y2[i] for i in range(k)),
            tuple(y1[i] for i in range(k)),
        )
        if state in seen:
            return (True, False, terms)
        seen.add(state)
        nxt = {i: 0 for i in range(k)}
        for v, cc in y1.items():
            for u in in_nb[v]:
                nxt[u] += cc
        if y2 is not None:
            for v, cc in y2.items():
                tv = t.get(v)
                if tv is not None and in_nb[v]:
                    nxt[tv] -= cc
            nxt = {i: max(cc, 0) for i, cc in nxt.items()}
        y2, y1 = y1, nxt
        terms.append(dict(y1))
        cov = any(i in Pi and cc > 0 for i, cc in y1.items())
    return (not cov, True, terms)


def hooks(E, Pi, t, k):
    found = []
    for w in range(k):
        x = t.get(w)
        if x is None or x == w:
            continue
        inw = in_set(E, w, k)
        if len(inw) != 1:
            continue
        u = next(iter(inw))
        if u == x or u in Pi:
            continue
        if in_set(E, u, k) == {x}:
            found.append((x, u, w))
    return found


def canonical_pattern(E, Pi, t, k):
    keys = []
    for rel in permutations(range(k)):
        keys.append((
            tuple(sorted((rel[a], rel[b]) for (a, b) in E)),
            tuple(sorted(rel[v] for v in Pi)),
            tuple(sorted((rel[w], rel[v]) for w, v in t.items())),
        ))
    return min(keys)


def enumerate_patterns(k):
    """Yield (E, Pi, t) over the rooted R1-R8 universe on k vertices,
    plus a counter of periodic non-terminating exclusions."""
    pairs = [(a, b) for a in range(k) for b in range(k) if a != b]
    nonterm = 0
    for bits in range(1 << len(pairs)):
        E = frozenset(p for i, p in enumerate(pairs) if bits >> i & 1)
        # R4
        if any((b, c) in E and (a, c) in E for (a, b) in E for c in range(k)):
            continue
        for pi_bits in range(1, 1 << k):
            Pi = frozenset(v for v in range(k) if pi_bits >> v & 1)
            if not rooted(E, Pi, k):
                continue
            nonp = [v for v in range(k) if v not in Pi]
            in_sets = {w: in_set(E, w, k) for w in range(k)}
            out_sets = {v: out_set(E, v, k) for v in range(k)}
            cands = {w: [None] + [v for v in range(k)
                                  if out_sets[v] == in_sets[w]
                                  and (v, w) not in E]
                     for w in nonp}
            for asg in product(*(cands[w] for w in nonp)):
                t = {w: v for w, v in zip(nonp, asg) if v is not None}
                vals = list(t.values())
                if len(set(vals)) != len(vals):
                    continue  # R2
                ok = True
                for a in range(k):
                    for b in range(a + 1, k):
                        if (a, b) in E and (b, a) in E:
                            if t.get(a) != a and t.get(b) != b:
                                ok = False  # R5
                img = set(t.values())
                for a in range(k):
                    for b in range(a + 1, k):
                        if (a, b) in E and (b, a) in E:
                            for v in (a, b):
                                if v in Pi and v in img:
                                    ok = False  # R6
                if not ok:
                    continue
                # R8
                all_term = True
                for w in range(k):
                    _, term, _ = ladder_terms(E, Pi, t, w, k)
                    if not term:
                        all_term = False
                        break
                if not all_term:
                    nonterm += 1
                    continue
                yield E, Pi, t
    # communicate the exclusion count through the generator attribute
    enumerate_patterns.nonterm = nonterm


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-certificate", action="store_true")
    parser.add_argument("--artifact-root", default=".")
    args = parser.parse_args()

    stats = {}
    violations = []
    for k in (1, 2, 3):
        checked = killed_count = 0
        hook_hist = Counter()
        all_types = set()
        killed_types = set()
        wall_triples = 0
        for E, Pi, t in enumerate_patterns(k):
            checked += 1
            all_types.add(canonical_pattern(E, Pi, t, k))
            hk = hooks(E, Pi, t, k)
            hook_hist[len(hk)] += 1
            dying = []
            for w in range(k):
                dead, term, terms = ladder_terms(E, Pi, t, w, k)
                assert term
                if dead:
                    dying.append((w, terms))
            killed = bool(dying)
            if killed:
                killed_count += 1
                killed_types.add(canonical_pattern(E, Pi, t, k))
            # S1
            if k <= 2 and killed:
                violations.append((k, "killed_small", sorted(E), sorted(Pi), t))
            # S2
            if k == 3:
                if killed != bool(hk):
                    violations.append((k, "kill_vs_hook", sorted(E), sorted(Pi), t))
                for (a, u, b) in hk:
                    if a not in Pi:
                        violations.append(
                            (k, "nonprojective_hook_root", sorted(E), sorted(Pi), t))
                if killed:
                    if len(hk) != 1:
                        violations.append(
                            (k, "nonunique_hook", sorted(E), sorted(Pi), t))
                    else:
                        (a, u, b) = hk[0]
                        starts = sorted(w for w, _ in dying)
                        if starts != [b]:
                            violations.append(
                                (k, "dying_start_not_b", sorted(E), sorted(Pi), t))
                        else:
                            terms = dict(dying)[b]
                            expected = [
                                {i: (1 if i == b else 0) for i in range(k)},
                                {i: (1 if i == u else 0) for i in range(k)},
                                {i: 0 for i in range(k)},
                            ]
                            if terms != expected:
                                violations.append(
                                    (k, "ladder_not_buo", sorted(E), sorted(Pi), t))
            # S3
            if k == 3:
                for P, u, b in permutations(range(k)):
                    if P not in Pi or u in Pi or b in Pi:
                        continue
                    if t.get(b) != P:
                        continue
                    if (P, u) not in E or (u, b) not in E:
                        continue
                    wall_triples += 1
                    if (b, u) in E or (P, b) in E:
                        violations.append(
                            (k, "wall_triple_extra_arrow", sorted(E), sorted(Pi), t))
        stats[k] = {
            "terminating_patterns_checked": checked,
            "periodic_nonterminating_excluded": enumerate_patterns.nonterm,
            "killed": killed_count,
            "hook_count_histogram": {
                str(key): value for key, value in sorted(hook_hist.items())
            },
            "isomorphism_classes": len(all_types),
            "killed_isomorphism_classes": len(killed_types),
        }
        if k == 3:
            stats[k]["marked_wall_triples"] = wall_triples

    for violation in violations[:20]:
        print("VIOLATION", violation)
    print(f"violations: {len(violations)}")
    for k in (1, 2, 3):
        print(f"k={k}: {stats[k]}")

    if args.write_certificate:
        command = (
            "bash tools/uv-run python "
            "experiments/op-invariance/small_support_ladder_certificate.py "
            "--write-certificate"
        )
        payload = {
            "date": datetime.now().astimezone().isoformat(),
            "command": command,
            "conventions": (
                "one to three distinct labelled vertices; loop-free "
                "valuation-one arrows; right-module AR translation; undefined "
                "internal tau means the translate lies outside the set"
            ),
            "filters": "R1-R8 only",
            "scope": "all rooted decorated patterns on 1, 2, and 3 vertices",
            "certified_statements": {
                "S1": "no killed pattern on at most two vertices",
                "S2": (
                    "on three vertices, killed = has hook; every hook has a "
                    "projective first vertex; killed patterns have a unique "
                    "hook (P,u,b), unique dying start b, ladder (b,u,0)"
                ),
                "S3": (
                    "every marked wall triple P->u->b with tau b = P has "
                    "induced predecessor sets {P} at u and {u} at b"
                ),
            },
            "violations": len(violations),
            "per_size": {str(k): stats[k] for k in (1, 2, 3)},
        }
        artifact_root = Path(args.artifact_root)
        data_path = artifact_root / "data/op-invariance/small_support_ladder_exact_v1.json"
        result_path = artifact_root / "results/op-invariance/small_support_ladder_exact_v1.md"
        data_path.parent.mkdir(parents=True, exist_ok=True)
        result_path.parent.mkdir(parents=True, exist_ok=True)
        data_path.write_text(json.dumps(payload, indent=2) + "\n")
        rows = "\n".join(
            f"| {k} | {stats[k]['terminating_patterns_checked']} | "
            f"{stats[k]['isomorphism_classes']} | {stats[k]['killed']} | "
            f"{stats[k]['killed_isomorphism_classes']} |"
            for k in (1, 2, 3)
        )
        result_path.write_text(
            "# Exact small-support (k <= 3) ladder certificate\n\n"
            f"Date: {payload['date']}\n\n"
            f"Command: `{command}`\n\n"
            f"Conventions: {payload['conventions']}.\n\n"
            "The program exhausts the R1--R8 over-approximation of all rooted "
            "induced patterns on at most three vertices and certifies parts "
            "(1) and (2) of the paper's small-support classification and the "
            "wall-triple predecessor-set property.\n\n"
            "| vertices | terminating rooted | isomorphism classes | killed | "
            "killed classes |\n"
            "|---:|---:|---:|---:|---:|\n"
            f"{rows}\n\n"
            f"Marked wall triples audited at k = 3: "
            f"`{stats[3]['marked_wall_triples']}`.\n\n"
            f"Violations of S1, S2, S3: `{len(violations)}`.\n"
        )
        print(f"wrote {data_path}")
        print(f"wrote {result_path}")


if __name__ == "__main__":
    main()
