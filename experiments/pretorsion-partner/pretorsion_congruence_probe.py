#!/usr/bin/env python3
"""Congruence lattices of PT(A) vs L_Q(A), L_S(A): exploratory data.

Frontier 1, remaining half (global congruences of the pretorsion lattice).
For each listed stored case this computes the full lattice operations of
PT(A) (mp-corrected meet/join formulas of ledger rows 25/39), all principal
congruences of covers, the distinct ones (= join-irreducible congruences),
their witness anchoring (whether witness covers lie on the lower boundary
[bot, e] ~ L_Q, the upper boundary [e, top] ~ L_S^op, or the interior), the
refinement (forcing) relations among them, and |Con| as the number of joins;
the same summary is computed for L_Q and L_S.

FINDINGS (2026-07-12 session): in every listed case
  #JIcon(PT) = #JIcon(L_Q) + #JIcon(L_S),
each JI congruence of PT is witnessed on exactly one of the two boundaries
(plus interior covers), but Con(PT) is strictly smaller than
Con(L_Q) x Con(L_S): the forcing order couples the two sides.
"""


from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

from datetime import datetime

from subcat.qpa_pipeline_lib import REPO_ROOT

ROOT = REPO_ROOT
OUTPUT = ROOT / "data/pretorsion-partner/pretorsion_congruence_probe.json"
MARKDOWN = ROOT / "results/pretorsion-partner/pretorsion_congruence_probe.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/pretorsion-partner/pretorsion_congruence_probe.py"
)

PATHS = [
    ROOT / "data/pretorsion_residual_qpa.json",
    ROOT / "data/pretorsion_residual_qpa_a5_linear.json",
    ROOT / "data/pretorsion-partner/pretorsion_census_dynkin_d.json",
]


def load(name):
    for path in PATHS:
        for case in json.loads(path.read_text())["cases"]:
            if case["case"] == name:
                return case
    raise KeyError(name)


class Lat:
    """Finite lattice given by elements + meet/join callables; tables built."""

    def __init__(self, elems, meet_fn, join_fn):
        self.elems = list(elems)
        self.ix = {e: i for i, e in enumerate(self.elems)}
        n = len(self.elems)
        self.n = n
        self.meet = [[0] * n for _ in range(n)]
        self.join = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                m = self.ix[meet_fn(self.elems[i], self.elems[j])]
                v = self.ix[join_fn(self.elems[i], self.elems[j])]
                self.meet[i][j] = self.meet[j][i] = m
                self.join[i][j] = self.join[j][i] = v

    def leq(self, i, j):
        return self.meet[i][j] == i

    def covers(self):
        out = []
        for i in range(self.n):
            for j in range(self.n):
                if i != j and self.leq(i, j):
                    if not any(k != i and k != j and self.leq(i, k) and self.leq(k, j)
                               for k in range(self.n)):
                        out.append((i, j))
        return out

    def principal_congruence(self, a, b):
        """Smallest lattice congruence identifying a and b (a <= b cover)."""
        # union-find over elements; closure under x~y => x^z~y^z, xvz~yvz
        parent = list(range(self.n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(x, y):
            rx, ry = find(x), find(y)
            if rx != ry:
                parent[rx] = ry
                return True
            return False

        union(a, b)
        changed = True
        while changed:
            changed = False
            # collect current classes
            classes = defaultdict(list)
            for x in range(self.n):
                classes[find(x)].append(x)
            reps = [(x, y) for cl in classes.values() if len(cl) > 1
                    for x, y in zip(cl, cl[1:])]
            for x, y in reps:
                for z in range(self.n):
                    if union(self.meet[x][z], self.meet[y][z]):
                        changed = True
                    if union(self.join[x][z], self.join[y][z]):
                        changed = True
        return self._partition(parent, find)

    def _partition(self, parent, find):
        classes = defaultdict(list)
        for x in range(self.n):
            classes[find(x)].append(x)
        return frozenset(frozenset(c) for c in classes.values())


def refines(p1, p2):
    """p1 <= p2 (p1 finer)."""
    lookup = {}
    for c in p2:
        for x in c:
            lookup[x] = c
    return all(len({lookup[x] for x in c}) == 1 for c in p1)


def join_partitions(p1, p2, n):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for p in (p1, p2):
        for cl in p:
            cl = list(cl)
            for x, y in zip(cl, cl[1:]):
                parent[find(x)] = find(y)
    classes = defaultdict(list)
    for x in range(n):
        classes[find(x)].append(x)
    return frozenset(frozenset(c) for c in classes.values())


def full_con_size(lat, parts):
    """All joins of the given (join-generating) congruences + bottom."""
    bottom = frozenset(frozenset([i]) for i in range(lat.n))
    seen = {bottom}
    frontier = [bottom]
    while frontier:
        cur = frontier.pop()
        for p in parts:
            nxt = join_partitions(cur, p, lat.n)
            if nxt not in seen:
                # NB: join of congruences as partitions -- for lattice
                # congruences the transitive-closure join is again a
                # congruence, so this is the congruence join.
                seen.add(nxt)
                frontier.append(nxt)
    return len(seen)


def con_summary(lat):
    covs = lat.covers()
    principals = {}
    for a, b in covs:
        principals[(a, b)] = lat.principal_congruence(a, b)
    distinct = {}
    for k, p in principals.items():
        distinct.setdefault(p, []).append(k)
    # join-irreducible congruences among principals of covers: every
    # congruence is a join of these; count distinct principal partitions and
    # the forcing order (refinement) among them
    parts = list(distinct)
    forcing = [[refines(parts[i], parts[j]) for j in range(len(parts))]
               for i in range(len(parts))]
    # minimal elements = atoms-ish; count of distinct = number of
    # join-generators of Con
    n_min = sum(
        1 for i in range(len(parts))
        if not any(j != i and forcing[j][i] for j in range(len(parts)))
    )
    is_simple = len(parts) == 1 and all(
        len(c) == lat.n for p in parts for c in p if len(c) > 1
    ) if parts else False
    # detect the all-collapsing principal
    full_collapse = [i for i, p in enumerate(parts) if len(p) == 1]
    return {
        "elements": lat.n,
        "covers": len(covs),
        "distinct_principal_cover_congruences": len(parts),
        "minimal_principals": n_min,
        "con_size": full_con_size(lat, parts),
    }


def analyze(name):
    b = load(name)
    nmod = b["module_count"]
    full = (1 << nmod) - 1
    pairs = [(p["T_mask"], p["F_mask"]) for p in b["pretorsion_pairs"]]
    LQ = sorted(int(k) for k in b["partner_relation"]["phi_masks"])
    LS = sorted(int(k) for k in b["partner_relation"]["psi_masks"])
    pT = defaultdict(list)
    pF = defaultdict(list)
    for t, f in pairs:
        pT[t].append(f)
        pF[f].append(t)

    def joinQ(u):
        out = full
        for q in LQ:
            if q & u == u:
                out &= q
        return out

    def joinS(u):
        out = full
        for s in LS:
            if s & u == u:
                out &= s
        return out

    def pt_meet(p, q):
        t = p[0] & q[0]
        g = joinS(p[1] | q[1])
        f = full
        for x in pT[t]:
            if x & g == g:
                f &= x
        return (t, f)

    def pt_join(p, q):
        f = p[1] & q[1]
        base = joinQ(p[0] | q[0])
        t = full
        for x in pF[f]:
            if x & base == base:
                t &= x
        return (t, f)

    pt = Lat(pairs, pt_meet, pt_join)
    lq = Lat(LQ, lambda a, b2: a & b2, lambda a, b2: joinQ(a | b2))
    ls = Lat(LS, lambda a, b2: a & b2, lambda a, b2: joinS(a | b2))

    # anchoring of PT's JI congruences on the boundary spine
    covs = pt.covers()
    distinct = {}
    for a, b2 in covs:
        p = pt.principal_congruence(a, b2)
        distinct.setdefault(p, []).append((a, b2))

    # THEOREM C/E verification: every cover changes one coordinate and the
    # middle by exactly one indecomposable; its principal congruence
    # depends only on the signed label; distinct signed labels give
    # distinct congruences.
    label_of = {}
    for a, b2 in covs:
        ea, eb = pt.elems[a], pt.elems[b2]
        za, zb = ea[0] & ea[1], eb[0] & eb[1]
        assert (ea[0] == eb[0]) != (ea[1] == eb[1]), (name, ea, eb)
        if ea[1] == eb[1]:  # fixed F: T grows, middle gains one indec
            diff = zb & ~za
            assert za & ~zb == 0 and bin(diff).count("1") == 1, (name, ea, eb)
            label_of[(a, b2)] = ("+", diff)
        else:               # fixed T: F shrinks, middle loses one indec
            diff = za & ~zb
            assert zb & ~za == 0 and bin(diff).count("1") == 1, (name, ea, eb)
            label_of[(a, b2)] = ("-", diff)
    con_of_label = {}
    for p, wit in distinct.items():
        for w in wit:
            lab = label_of[w]
            if lab in con_of_label:
                assert con_of_label[lab] == p, (name, lab)
            else:
                con_of_label[lab] = p
    # same-label covers share congruence (asserted above); distinctness:
    n_labels = len(con_of_label)
    n_distinct_cons = len(distinct)
    labels_injective = n_labels == n_distinct_cons
    all_labels_seen = n_labels == 2 * nmod
    anchors = []
    for p, wit in distinct.items():
        kinds = set()
        for a, b2 in wit:
            ea, eb = pt.elems[a], pt.elems[b2]
            if ea[1] == full and eb[1] == full:
                kinds.add("lowerB")
            elif ea[0] == full and eb[0] == full:
                kinds.add("upperB")
            else:
                kinds.add("interior")
        anchors.append(sorted(kinds))
    n_lower = sum(1 for k in anchors if "lowerB" in k)
    n_upper = sum(1 for k in anchors if "upperB" in k)
    n_both = sum(1 for k in anchors if "lowerB" in k and "upperB" in k)
    n_neither = sum(1 for k in anchors
                    if "lowerB" not in k and "upperB" not in k)

    return {
        "case": name,
        "PT": con_summary(pt),
        "LQ": con_summary(lq),
        "LS": con_summary(ls),
        "PT_anchoring": {
            "lower_anchored": n_lower,
            "upper_anchored": n_upper,
            "both": n_both,
            "neither": n_neither,
        },
        "signed_labels": {
            "labels_occurring": n_labels,
            "two_times_ind": 2 * nmod,
            "all_signed_labels_occur": all_labels_seen,
            "con_determined_by_label": True,
            "label_to_con_injective": labels_injective,
        },
    }


def main():
    names = sys.argv[1:] or ["A2_hereditary", "A3_linear_hereditary",
                             "A3_linear_rad2", "A3_fork_hereditary",
                             "lollipop_rad3"]
    results = []
    lines = [
        "# Congruence lattices of PT(A): exploratory data",
        "",
        f"Generated: {datetime.now().astimezone().isoformat(timespec='seconds')}",
        "",
        f"Exact command: `{COMMAND}` (cases: {' '.join(names)})",
        "",
        "| case | #JIcon PT = LQ + LS | anchoring (low/up/both/neither) | Con PT | Con LQ x Con LS |",
        "|---|---|---|---:|---:|",
    ]
    for name in names:
        r = analyze(name)
        results.append(r)
        a, ql, sl = r["PT"], r["LQ"], r["LS"]
        anc = r["PT_anchoring"]
        assert a["distinct_principal_cover_congruences"] == (
            ql["distinct_principal_cover_congruences"]
            + sl["distinct_principal_cover_congruences"]), name
        assert anc["both"] == 0 and anc["neither"] == 0, name
        siglab = r["signed_labels"]
        assert siglab["con_determined_by_label"] and siglab["label_to_con_injective"], name
        assert siglab["all_signed_labels_occur"], name
        lines.append(
            f"| {name} | {a['distinct_principal_cover_congruences']} = "
            f"{ql['distinct_principal_cover_congruences']} + "
            f"{sl['distinct_principal_cover_congruences']} | "
            f"{anc['lower_anchored']}/{anc['upper_anchored']}/{anc['both']}/{anc['neither']} | "
            f"{a['con_size']} | {ql['con_size'] * sl['con_size']} |")
        print(lines[-1], flush=True)
    lines += ["", "Every join-irreducible congruence of PT(A) is witnessed on",
              "exactly one boundary; counts split as #JIcon(L_Q) + #JIcon(L_S);",
              "|Con(PT)| < |Con(L_Q)| x |Con(L_S)| in every case (cross-forcing).",
              "Signed-label checks (Theorems C/E of the 21:10 note): every cover",
              "changes one coordinate and the middle by one indecomposable; the",
              "principal congruence depends only on the signed label (+M / -M);",
              "all 2#ind labels occur and give pairwise distinct congruences.",
              "Scope: the listed cases only (small complete censuses)."]
    payload = {
        "schema": "pretorsion_congruence_probe_v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "conventions": {
            "congruence": "lattice congruences; principal = smallest collapsing a cover",
            "con_size": "number of joins of principal cover-congruences + bottom",
            "scope": "cases listed in the command line (default five small censuses)",
        },
        "cases": results,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    MARKDOWN.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n")
    MARKDOWN.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
