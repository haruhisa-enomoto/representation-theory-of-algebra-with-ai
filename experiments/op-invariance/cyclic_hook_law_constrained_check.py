"""Campaign: PROOF-CHECK of the cyclic hook law at k = 4.

Enumerate ALL decorated 4-vertex patterns (arrows E, projective marks Pi,
injective marks Ij, internal tau map t) satisfying the PROVED realizability
constraints for AR quivers of rep-finite algebras (alg. closed base):

  R1  loop-free, multiplicity-free.
  R2  tau internal-injectivity; t(w) defined only for w not in Pi;
      image avoids Ij  [tau: V-P -> V-I].
  R3  internal mesh restriction: t(w) = v  =>  in(w) = out(v) as subsets
      of the pattern  [N^-(w) = N^+(tau w) restricted].
  R4  no transitive triangle  [CBHR, proved/literature].
  R5  every 2-cycle has a tau-fixed member  [Lemma D, row 33].
  R6  a 2-cycle containing a Pi-vertex forces that vertex in Ij, and
      dually  [Lemma X, proved].
  R7  no arrow t(w) -> w and no arrow w -> x with t(x) = ... precisely:
      no arrow from t(w) to w  [tau w -> w impossible: loop via mesh].
  R8  the factor ladders terminate  [artinian tau-category, I3;7.3] —
      patterns with non-terminating ladders are unrealizable.
  R9  a projective cannot feed a nontrivial partner orbit of a tau-fixed
      vertex when that orbit has period at least three [Lemma X']; the
      period-two case is deliberately NOT filtered.
  R10 a descent triangle admits no nonprojective extra middle whose tau is
      external to the pattern [tube-exclusion length argument].
  R11 a projective cannot feed the period-two partner orbit of a tau-fixed
      vertex [four adjacent almost-split sequences plus length defects].

For every constrained ROOTED pattern (every vertex reachable from Pi inside
the pattern), optionally restricted to those whose digraph has a directed
cycle:
check   killed (some ladder dies)  <=>  contains a marked hook.
Any violation refutes the law; zero violations prove it over the
constrained space, which contains all AR-realizable patterns.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import datetime
from itertools import combinations, permutations, product
from pathlib import Path

K = 4


def in_set(E, w):
    return frozenset(u for u in range(K) if (u, w) in E)


def out_set(E, v):
    return frozenset(u for u in range(K) if (v, u) in E)


def has_cycle(E):
    col = [0] * K

    def dfs(v):
        col[v] = 1
        for u in range(K):
            if (v, u) in E:
                if col[u] == 1 or (col[u] == 0 and dfs(u)):
                    return True
        col[v] = 2
        return False

    return any(col[v] == 0 and dfs(v) for v in range(K))


def rooted(E, Pi):
    reach = set(Pi)
    grew = True
    while grew:
        grew = False
        for w in range(K):
            if w not in reach and any((u, w) in E and u in reach
                                      for u in range(K)):
                reach.add(w)
                grew = True
    return len(reach) == K


def ladder_dead(E, Pi, t, w):
    """Run w's factor ladder; return (dead, terminated)."""
    in_nb = {v: [u for u in range(K) if (u, v) in E] for v in range(K)}
    y2, y1 = None, {i: (1 if i == w else 0) for i in range(K)}
    cov = w in Pi
    seen = set()
    while any(y1.values()) and not cov:
        state = (
            None if y2 is None else tuple(y2[i] for i in range(K)),
            tuple(y1[i] for i in range(K)),
        )
        if state in seen:
            return (True, False)  # certified periodic non-termination
        seen.add(state)
        nxt = {i: 0 for i in range(K)}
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
        cov = any(i in Pi and cc > 0 for i, cc in y1.items())
    return (not cov, True)


def hooks(E, Pi, t):
    found = []
    for w in range(K):
        x = t.get(w)
        if x is None:
            continue
        if x == w:
            continue
        inw = in_set(E, w)
        if len(inw) != 1:
            continue
        u = next(iter(inw))
        if u == x or u in Pi:
            continue
        if in_set(E, u) == {x}:
            found.append((x, u, w))
    return found


def has_hook(E, Pi, t):
    return bool(hooks(E, Pi, t))


def fixed_bounce_labels(E, Pi, t):
    """Return all labelings of the current paper's hookless packet F."""
    found = []
    for P, a, c, z in permutations(range(K)):
        if Pi != {P}:
            continue
        if not {
            (P, a), (a, c), (c, a), (c, z), (z, c)
        }.issubset(E):
            continue
        if (P, z) in E:
            continue
        if t.get(z) != a or t.get(c) != c:
            continue
        if t.get(a) not in (None, z):
            continue
        if in_set(E, z) != {c} or in_set(E, c) != {a, z}:
            continue
        found.append((P, a, c, z))
    return found


def triangle_packet_labels(E, Pi, t):
    """Return all labelings of the current paper's hookless packet T."""
    found = []
    for P, A1, A2, x in permutations(range(K)):
        if Pi != {P}:
            continue
        if (A1, P) not in E:
            continue
        if t.get(A1) != P or t.get(A2) != A1 or t.get(x) is not None:
            continue
        if in_set(E, A1) != {A2}:
            continue
        if in_set(E, A2) != {P, x}:
            continue
        if in_set(E, x) != {A1}:
            continue
        found.append((P, A1, A2, x))
    return found


def double_hook_labels(hk, Pi):
    """Return labelings (P,u1,u2,u3) of the consecutive double hook."""
    found = []
    for first in hk:
        P, u1, u2 = first
        if P not in Pi:
            continue
        for second in hk:
            if second == first:
                continue
            if second[0] == u1 and second[1] == u2:
                u3 = second[2]
                if len({P, u1, u2, u3}) == K:
                    found.append((P, u1, u2, u3))
    return found


def canonical_pattern(E, Pi, t):
    """Canonical labelled key for the decorated induced pattern."""
    keys = []
    for rel in permutations(range(K)):
        keys.append((
            tuple(sorted((rel[a], rel[b]) for (a, b) in E)),
            tuple(sorted(rel[v] for v in Pi)),
            tuple(sorted((rel[w], rel[v]) for w, v in t.items())),
        ))
    return min(keys)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--through-r10",
        action="store_true",
        help="reproduce the intermediate period-two obstruction before R11",
    )
    parser.add_argument(
        "--current-four-support",
        action="store_true",
        help=(
            "stop after R1-R8 and test the current paper's classification "
            "by hooks, double hooks, F, and T"
        ),
    )
    parser.add_argument(
        "--include-acyclic",
        action="store_true",
        help="check the complete rooted four-pattern universe, not only cyclic patterns",
    )
    parser.add_argument(
        "--write-certificate",
        action="store_true",
        help="write the paired all-pattern JSON and Markdown certificate",
    )
    parser.add_argument(
        "--write-current-certificate",
        action="store_true",
        help="write the exact R1-R8 hook/double-hook/F/T certificate",
    )
    parser.add_argument(
        "--contact-blocker-audit",
        action="store_true",
        help=(
            "within the R1-R8 universe, exhaust marked preliminary exits "
            "at projective-end hooks and classify all incoming blockers"
        ),
    )
    parser.add_argument(
        "--artifact-root",
        default=".",
        help="repository-shaped output root for generated data/results artifacts",
    )
    args = parser.parse_args()
    if args.write_current_certificate:
        args.contact_blocker_audit = True
    if args.contact_blocker_audit:
        args.current_four_support = True
        args.include_acyclic = True
    if args.current_four_support and args.through_r10:
        parser.error("--current-four-support and --through-r10 are incompatible")
    pairs = [(a, b) for a in range(K) for b in range(K) if a != b]
    checked = viol = nonterm = 0
    support_viol = support_hookless = support_f = support_t = 0
    support_overlap = support_nonunique = 0
    support_dead = support_hooked_dead = support_double = 0
    support_hook_hist = Counter()
    support_all_types = set()
    support_dead_types = set()
    support_hookless_types = set()
    support_f_types = set()
    support_t_types = set()
    support_double_types = set()
    contact = Counter()
    contact_examples = {}
    violation_types = set()
    global global_doubles
    global_doubles = []
    for bits in range(1 << len(pairs)):
        E = frozenset(p for i, p in enumerate(pairs) if bits >> i & 1)
        # R4 quick check
        bad = False
        for (a, b) in E:
            for c in range(K):
                if (b, c) in E and (a, c) in E:
                    bad = True
                    break
            if bad:
                break
        if bad or (not args.include_acyclic and not has_cycle(E)):
            continue
        for pi_bits in range(1, 1 << K):
            Pi = frozenset(v for v in range(K) if pi_bits >> v & 1)
            if not rooted(E, Pi):
                continue
            nonp = [v for v in range(K) if v not in Pi]
            in_sets = {w: in_set(E, w) for w in range(K)}
            out_sets = {v: out_set(E, v) for v in range(K)}
            # tau candidates per nonprojective (R3, R7); None = external
            cands = {w: [None] + [v for v in range(K)
                                  if out_sets[v] == in_sets[w]
                                  and (v, w) not in E]
                     for w in nonp}
            for asg in product(*(cands[w] for w in nonp)):
                t = {w: v for w, v in zip(nonp, asg) if v is not None}
                vals = list(t.values())
                if len(set(vals)) != len(vals):
                    continue  # R2 injectivity
                # R5: 2-cycles need a tau-fixed member
                ok = True
                for a in range(K):
                    for b in range(a + 1, K):
                        if (a, b) in E and (b, a) in E:
                            if t.get(a) != a and t.get(b) != b:
                                ok = False
                if not ok:
                    continue
                # R2 image avoids Ij + R6: choose Ij minimally constrained:
                # Ij must avoid image(t); R6 forces: 2-cycle with v in Pi
                # => v in Ij. Check consistency: such v must not be in
                # image(t).
                img = set(t.values())
                forcedI = set()
                for a in range(K):
                    for b in range(a + 1, K):
                        if (a, b) in E and (b, a) in E:
                            if a in Pi:
                                forcedI.add(a)
                            if b in Pi:
                                forcedI.add(b)
                if forcedI & img:
                    continue  # unrealizable: forced injective in tau-image
                # R9 (Lemma X'): a tau-fixed u with internal 2-cycle
                # partner v, tau v = v' in D distinct, and an internal
                # projective feeding v' is unrealizable when the partner
                # orbit has period r >= 3.  If tau(v') = v, the orbit has
                # period two and the recorded length proof does not apply;
                # retain that pattern as an explicit live obstruction.
                bad9 = False
                for u in range(K):
                    if t.get(u) != u:
                        continue
                    for v in range(K):
                        if v == u or (u, v) not in E or (v, u) not in E:
                            continue
                        vp = t.get(v)
                        if vp is None or vp == v:
                            continue
                        # v' = tau v in D, v' != v; projective feeding v'?
                        if (t.get(vp) != v
                                and any(s0 in Pi and (s0, vp) in E
                                        for s0 in range(K))):
                            bad9 = True
                # dual of R9 (co-partners at a tau-fixed vertex, injective
                # side): mirror with arrows reversed and tau^-;
                # tau^- v = w in D distinct, internal INJECTIVE fed by w.
                # Ij is not fixed here; the dual filter applies to the
                # reversed-side check which enumerates its own patterns, so
                # only the primal filter is needed for the Q-side law.
                if bad9 and not args.current_four_support:
                    continue
                # R10 (tube exclusion): a descent triangle P in Pi,
                # A = tau^- P (t[A] = P), B = tau^- A (t[B] = A), with the
                # descent arrow A -> P, plus an extra middle x in N^-(B)
                # with EXTERNAL tau (t[x] undefined) and x not in {P, A, B}
                # is unrealizable (length-defect chain a_k >= 1 + a_{k+2}
                # plus tube-end injective defect; m = 2,3,4 explicit).
                bad10 = False
                for Pv in Pi:
                    Avs = [w for w in range(K) if t.get(w) == Pv]
                    for Av in Avs:
                        if (Av, Pv) not in E:
                            continue  # need the descent arrow A -> P
                        for Bv in range(K):
                            if t.get(Bv) != Av or Bv == Av:
                                continue
                            for xv in range(K):
                                if xv in (Pv, Av, Bv):
                                    continue
                                if ((xv, Bv) in E and t.get(xv) is None
                                        and xv not in Pi):
                                    bad10 = True
                if bad10 and not args.current_four_support:
                    continue
                # R11 (period-two completion of R9): if u is tau-fixed,
                # v is a bidirectional partner, v' = tau(v) is distinct,
                # tau(v') = v, and an internal projective feeds v', then
                # mesh rotation gives the alternating bridge
                # v -> P -> v'.  Following P to its injective wall reduces
                # to the projective-injective, depth >= 2, or depth-one
                # cases.  The first two are excluded by wall-length
                # inequalities; exact accounting in the four depth-one
                # almost-split sequences excludes the last.
                bad11 = False
                for u in range(K):
                    if t.get(u) != u:
                        continue
                    for v in range(K):
                        if (v == u or (u, v) not in E or (v, u) not in E):
                            continue
                        vp = t.get(v)
                        if vp is None or vp == v or t.get(vp) != v:
                            continue
                        if any(Pv in Pi and (Pv, vp) in E for Pv in range(K)):
                            bad11 = True
                if (bad11 and not args.through_r10
                        and not args.current_four_support):
                    continue
                # verdicts (independent of Ij)
                dead_any = False
                all_term = True
                for w in range(K):
                    dead, term = ladder_dead(E, Pi, t, w)
                    if not term:
                        all_term = False
                        break
                    if dead:
                        dead_any = True
                if not all_term:
                    nonterm += 1
                    continue  # R8: unrealizable
                checked += 1
                hk = hooks(E, Pi, t)
                if args.current_four_support:
                    canonical = canonical_pattern(E, Pi, t)
                    support_all_types.add(canonical)
                    fs = fixed_bounce_labels(E, Pi, t)
                    ts = triangle_packet_labels(E, Pi, t)
                    doubles = double_hook_labels(hk, Pi)
                    support_hook_hist[len(hk)] += 1
                    if dead_any:
                        support_dead += 1
                        support_dead_types.add(canonical)
                    if dead_any and hk:
                        support_hooked_dead += 1
                    if doubles:
                        support_double += 1
                        support_double_types.add(canonical)
                    classified_dead = bool(hk or fs or ts)
                    bad_support = dead_any != classified_dead
                    bad_support |= len(hk) > 2
                    bad_support |= len(hk) >= 2 and not (
                        len(hk) == 2 and len(doubles) == 1
                    )
                    bad_support |= bool(fs) and bool(ts)
                    bad_support |= bool(fs or ts) and bool(hk)
                    bad_support |= dead_any and not hk and len(fs) + len(ts) != 1
                    if fs:
                        support_f += 1
                        support_f_types.add(canonical)
                    if ts:
                        support_t += 1
                        support_t_types.add(canonical)
                    if dead_any and not hk:
                        support_hookless += 1
                        support_hookless_types.add(canonical)
                    if fs and ts:
                        support_overlap += 1
                    if len(fs) > 1 or len(ts) > 1 or len(doubles) > 1:
                        support_nonunique += 1
                    if bad_support:
                        support_viol += 1
                        violation_types.add(canonical_pattern(E, Pi, t))
                        if support_viol <= 20:
                            print(
                                "SUPPORT VIOLATION "
                                f"E={sorted(E)} Pi={sorted(Pi)} t={t} "
                                f"dead={dead_any} hooks={hk} F={fs} T={ts} "
                                f"double={doubles}"
                            )
                    if args.contact_blocker_audit:
                        # The wall hook belongs to the three-vertex support
                        # before the prospective fourth vertex z is added.
                        # Hence blockers z -> u,b must not be included when
                        # recognizing the marked triple.
                        for P, u, b, z in permutations(range(K)):
                            triple = {P, u, b}
                            if P not in Pi or u in Pi or b in Pi or z in Pi:
                                continue
                            if t.get(b) != P:
                                continue
                            if (P, u) not in E or (u, b) not in E:
                                continue
                            if in_set(E, u) & triple != {P}:
                                continue
                            if in_set(E, b) & triple != {u}:
                                continue
                            exits = [
                                source
                                for source in (u, b)
                                if (source, z) in E
                            ]
                            if not exits:
                                continue
                            contact["marked_preliminary_exits"] += len(exits)
                            if len(exits) != 1:
                                contact["multiple_exit_sources"] += 1
                            for source in exits:
                                blockers = tuple(
                                    target
                                    for target in (u, b)
                                    if (z, target) in E
                                )
                                if not blockers:
                                    outcome = "survives"
                                elif len(blockers) > 1:
                                    outcome = "multiple_blockers"
                                elif source == u and blockers == (u,):
                                    outcome = "fixed_return"
                                    if t.get(u) == u or t.get(z) == z:
                                        contact["fixed_return_has_fixed_member"] += 1
                                    else:
                                        contact["fixed_return_missing_fixed_member"] += 1
                                elif source == b and blockers == (b,):
                                    outcome = "forbidden_return_b_z"
                                elif source == u and blockers == (b,):
                                    outcome = "forbidden_bypass_u_z_b"
                                elif source == b and blockers == (u,):
                                    if t.get(z) == u:
                                        outcome = "diagonal_return"
                                    elif t.get(u) == b:
                                        is_t = (
                                            t.get(z) is None
                                            and in_set(E, u) == {P, z}
                                            and in_set(E, b) == {u}
                                            and in_set(E, z) == {b}
                                        )
                                        outcome = (
                                            "triangle_T"
                                            if is_t
                                            else "nonstandard_nonsectional_triangle"
                                        )
                                    elif t.get(b) == z:
                                        outcome = "tau_b_equals_z"
                                    else:
                                        outcome = "sectional_three_cycle"
                                else:
                                    outcome = "unclassified"
                                contact[outcome] += 1
                                contact_examples.setdefault(
                                    outcome,
                                    {
                                        "E": sorted(E),
                                        "Pi": sorted(Pi),
                                        "t": dict(t),
                                        "hook": (P, u, b),
                                        "z": z,
                                        "source": source,
                                        "blockers": blockers,
                                    },
                                )
                    continue
                if dead_any != bool(hk):
                    viol += 1
                    violation_types.add(canonical_pattern(E, Pi, t))
                    if viol <= 10:
                        print(f"VIOLATION E={sorted(E)} Pi={sorted(Pi)} "
                              f"t={t} dead={dead_any}")
                # doubles check: count hooks; if >= 2, must be the
                # both-returns chain (B)
                if len(hk) >= 2:
                    # (B): hooks (P,u1,u2), (u1,u2,u3) chained
                    shapes = set()
                    for (x1, u1, w1) in hk:
                        for (x2, u2, w2) in hk:
                            if (x1, u1, w1) != (x2, u2, w2):
                                if u2 == w1 and x2 == u1:
                                    shapes.add("B")
                    if "B" not in shapes or len(hk) > 2:
                        global_doubles.append((sorted(E), sorted(Pi), t, hk))
    scope = "all" if args.include_acyclic else "cyclic"
    if args.current_four_support:
        print(
            f"R1-R8 rooted {scope} patterns checked: {checked}; "
            f"periodic non-terminating excluded (R8): {nonterm}; "
            f"classification violations: {support_viol}"
        )
        print(
            f"hookless killed: {support_hookless}; F patterns: {support_f}; "
            f"T patterns: {support_t}; F/T overlaps: {support_overlap}; "
            f"nonunique labels: {support_nonunique}"
        )
        print(
            f"killed: {support_dead}; hooked killed: {support_hooked_dead}; "
            f"double hooks: {support_double}; hook histogram: "
            f"{dict(sorted(support_hook_hist.items()))}"
        )
        print(
            "isomorphism classes: "
            f"all={len(support_all_types)}, killed={len(support_dead_types)}, "
            f"hookless={len(support_hookless_types)}, "
            f"F={len(support_f_types)}, T={len(support_t_types)}, "
            f"double={len(support_double_types)}"
        )
        print(f"violation isomorphism classes: {len(violation_types)}")
        if args.contact_blocker_audit:
            print("marked contact blocker audit:")
            for key, value in sorted(contact.items()):
                print(f"  {key}: {value}")
            print("first example of each outcome:")
            for key, value in sorted(contact_examples.items()):
                print(f"  {key}: {value}")
        if args.write_current_certificate:
            if not args.include_acyclic:
                raise ValueError(
                    "the current four-support certificate requires --include-acyclic"
                )
            command = (
                "bash tools/uv-run python "
                "experiments/op-invariance/cyclic_hook_law_constrained_check.py "
                "--contact-blocker-audit "
                "--write-current-certificate"
            )

            def encode_pattern(pattern):
                edges, projectives, tau = pattern
                return {
                    "edges": [list(edge) for edge in edges],
                    "projectives": list(projectives),
                    "internal_tau": [list(pair) for pair in tau],
                }

            payload = {
                "date": datetime.now().astimezone().isoformat(),
                "command": command,
                "conventions": (
                    "four distinct labelled vertices; loop-free valuation-one "
                    "arrows; right-module AR translation; undefined internal tau "
                    "means the translate lies outside the four-set"
                ),
                "filters": "R1-R8 only",
                "scope": "all rooted decorated four-vertex patterns",
                "labelled": {
                    "terminating_patterns_checked": checked,
                    "periodic_nonterminating_excluded": nonterm,
                    "killed": support_dead,
                    "hooked_killed": support_hooked_dead,
                    "hookless_killed": support_hookless,
                    "fixed_bounce_F": support_f,
                    "triangle_T": support_t,
                    "double_hook": support_double,
                    "hook_count_histogram": {
                        str(key): value
                        for key, value in sorted(support_hook_hist.items())
                    },
                    "classification_violations": support_viol,
                    "F_T_overlaps": support_overlap,
                    "nonunique_labels": support_nonunique,
                },
                "isomorphism_classes": {
                    "all": len(support_all_types),
                    "killed": len(support_dead_types),
                    "hookless_killed": len(support_hookless_types),
                    "fixed_bounce_F": len(support_f_types),
                    "triangle_T": len(support_t_types),
                    "double_hook": len(support_double_types),
                    "violations": len(violation_types),
                },
                "marked_contact_blockers": {
                    key: value for key, value in sorted(contact.items())
                },
                "hookless_canonical_patterns": [
                    encode_pattern(pattern)
                    for pattern in sorted(support_hookless_types)
                ],
            }
            artifact_root = Path(args.artifact_root)
            data_path = artifact_root / "data/op-invariance/four_support_ft_exact_v1.json"
            result_path = artifact_root / "results/op-invariance/four_support_ft_exact_v1.md"
            data_path.parent.mkdir(parents=True, exist_ok=True)
            result_path.parent.mkdir(parents=True, exist_ok=True)
            data_path.write_text(json.dumps(payload, indent=2) + "\n")
            result_path.write_text(
                "# Exact four-support F/T certificate\n\n"
                f"Date: {payload['date']}\n\n"
                f"Command: `{command}`\n\n"
                f"Conventions: {payload['conventions']}.\n\n"
                "The program exhausts the R1--R8 over-approximation of all "
                "rooted induced four-vertex patterns in an unvalued "
                "Auslander--Reiten quiver.  It computes the exact positive "
                "factor ladders and verifies the current paper's "
                "hook/double-hook/F/T classification.\n\n"
                "| quantity | labelled patterns | isomorphism classes |\n"
                "|---|---:|---:|\n"
                f"| terminating rooted | {checked} | {len(support_all_types)} |\n"
                f"| killed | {support_dead} | {len(support_dead_types)} |\n"
                f"| hookless killed | {support_hookless} | "
                f"{len(support_hookless_types)} |\n"
                f"| fixed-bounce F | {support_f} | {len(support_f_types)} |\n"
                f"| triangle T | {support_t} | {len(support_t_types)} |\n"
                f"| double hook | {support_double} | "
                f"{len(support_double_types)} |\n\n"
                f"Periodic nonterminating patterns excluded by R8: `{nonterm}`.\n\n"
                f"Classification violations: `{support_viol}`; F/T overlaps: "
                f"`{support_overlap}`; nonunique labels: "
                f"`{support_nonunique}`.\n\n"
                "The same enumeration marks every preliminary fourth-vertex "
                "exit at a projective-end hook.  Its blocker outcomes are: "
                f"`{dict(sorted(contact.items()))}`.\n"
            )
            print(f"wrote {data_path}")
            print(f"wrote {result_path}")
        return
    print(f"constrained rooted {scope} patterns checked: {checked}; "
          f"periodic non-terminating excluded (R8): {nonterm}; violations: {viol}")
    print(f"violation isomorphism classes: {len(violation_types)}")
    print(f"non-(B) multi-hook patterns: {len(global_doubles)}")
    for gd in global_doubles[:5]:
        print("  ", gd)
    if args.write_certificate:
        if not args.include_acyclic or args.through_r10:
            raise ValueError("the permanent certificate requires --include-acyclic and R11")
        command = (
            "bash tools/uv-run python "
            "experiments/op-invariance/cyclic_hook_law_constrained_check.py "
            "--include-acyclic --write-certificate"
        )
        payload = {
            "date": datetime.now().astimezone().isoformat(),
            "command": command,
            "conventions": (
                "four distinct vertices; loop-free valuation-one arrows; "
                "right-module AR translation; corrected nonprojective hook middle"
            ),
            "filters": "R1-R11",
            "scope": scope,
            "terminating_patterns_checked": checked,
            "periodic_nonterminating_excluded": nonterm,
            "hook_law_violations": viol,
            "violation_isomorphism_classes": len(violation_types),
            "non_b_multiple_hook_patterns": len(global_doubles),
        }
        data_path = Path("data/op-invariance/cyclic_hook_all_patterns_exact_v1.json")
        result_path = Path("results/op-invariance/cyclic_hook_all_patterns_exact_v1.md")
        data_path.write_text(json.dumps(payload, indent=2) + "\n")
        result_path.write_text(
            "# Exact four-vertex marked-hook certificate\n\n"
            f"Date: {payload['date']}\n\n"
            f"Command: `{command}`\n\n"
            f"Conventions: {payload['conventions']}.\n\n"
            "| filters | scope | terminating checked | periodic excluded | "
            "violations | non-B multiple hooks |\n"
            "|---|---|---:|---:|---:|---:|\n"
            f"| R1-R11 | all rooted four-patterns | {checked} | {nonterm} | "
            f"{viol} | {len(global_doubles)} |\n\n"
            "Periodic exclusion is certified by exact repeated ladder states, "
            "not by an iteration cutoff.\n"
        )
        print(f"wrote {data_path}")
        print(f"wrote {result_path}")


if __name__ == "__main__":
    main()
