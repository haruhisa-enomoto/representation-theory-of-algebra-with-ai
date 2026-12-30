"""Re-verification for the law-3 refutation of the n=4,5 deviant-core census
(companion to experiments/wide-sperner/n4n5_deviant_core_census.py; the
certificate lives in data/wide-sperner/n4n5_deviant_core_census_v1.json,
flagged.law3_violations).

LAW 3 (proposed n>=4 analogue of a verified n=3 law): for every T1-stuck
deviant core S, phi(S) or phi^{-1}(S) contains no simple member, where phi
is the 2-SMC map first |-> second of /pair/2_smc.

Part A re-checks the first violation witness — case idx 1060 of
sb_zoo_sweep_v1 (key v4|0>0,0>1,1>2,3>1|allow=0.1,1.2) with the sincere
brick B = !c*!b*!a*b*!d — independently of the semibrick list, using the
applet hom calculator: (i) B is a brick, (ii) B is sincere, so S = {B} is a
rank-1 core with delta = 1 - 4/2 = -1 (deviant), (iii) every simple has a
nonzero Hom to or from B, so S is T1-stuck, and (iv) BOTH phi(S) and
phi^{-1}(S) contain a simple => law 3 fails.

Part B is the convention control: the identical pipeline on all 231 checked
v=3 cases of the corpus must reproduce the verified n=3 law exactly
(370 T1-stuck deviant cores, all rank 1 = the full bricks, 0 violations).

Run: cd <local-path> && \
     uv run python experiments/wide-sperner/n4n5_law3_refutation_check.py
"""

from __future__ import annotations

import json
import urllib.request
from collections import defaultdict
from pathlib import Path

from subcat.paths import REPO_ROOT

BASE = "http://127.0.0.1:8080/api"
CID = "wsp-n4census-check"
LABELS = "abcdefghij"

FAILURES = []


def check(label, ok):
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}")
    if not ok:
        FAILURES.append(label)


def post(path, body):
    req = urllib.request.Request(f"{BASE}{path}?client_id={CID}",
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.status, r.read().decode()


def get_raw(path):
    with urllib.request.urlopen(f"{BASE}{path}?client_id={CID}",
                                timeout=120) as r:
        return r.status, r.read().decode()


def get(path):
    return json.loads(get_raw(path)[1])


def hom(first, second):
    return json.loads(post("/calculator/2/hom",
                           {"first": first, "second": second})[1])


def dim_vector(name, arrows, nverts):
    """Walk-word dim vector (as in hermit_pattern_study.py)."""
    dv = [0] * nverts
    if "*" not in name and name not in arrows and not name.startswith("!"):
        dv[int(name) - 1] = 1
        return tuple(dv)
    tokens = name.split("*")
    verts = []
    for i, tok in enumerate(tokens):
        inv = tok.startswith("!")
        lab = tok[1:] if inv else tok
        f, t = arrows[lab]
        a, b = (t, f) if inv else (f, t)
        if i == 0:
            verts.append(a)
        else:
            if verts[-1] != a:
                raise ValueError(f"walk break in {name} at {tok}")
        verts.append(b)
    for v in verts:
        dv[int(v) - 1] += 1
    return tuple(dv)


def part_a():
    print("Part A: witness case 1060, B = !c*!b*!a*b*!d")
    body = {
        "quiver": {"vertices": ["1", "2", "3", "4"],
                   "arrows": [{"label": "a", "from": "1", "to": "1"},
                              {"label": "b", "from": "1", "to": "2"},
                              {"label": "c", "from": "2", "to": "3"},
                              {"label": "d", "from": "4", "to": "2"}]},
        "monoRelations": [["a", "a"], ["d", "c"]],
        "biRelations": [],
    }
    post("/algebra", body)
    st, _ = get_raw("/rf-algebra")
    check("algebra accepted rep-finite (201)", st == 201)
    B = "!c*!b*!a*b*!d"
    arrows = {a["label"]: (a["from"], a["to"])
              for a in body["quiver"]["arrows"]}
    check("B is a brick (dim End = 1)", hom([B], [B]) == 1)
    dv = dim_vector(B, arrows, 4)
    check(f"B sincere, dim vector {dv}", all(x > 0 for x in dv))
    homs = {s: (hom([B], [s]), hom([s], [B])) for s in "1234"}
    print(f"    (Hom(B,S_i), Hom(S_i,B)) = {homs}")
    check("S = {B} is T1-stuck: every simple has a nonzero Hom with B",
          all(h[0] + h[1] > 0 for h in homs.values()))
    smc = get("/pair/2_smc")
    fwd = [e for e in smc if e["first"] == [B]]
    bwd = [e for e in smc if e["second"] == [B]]
    check("phi(S) unique", len(fwd) == 1)
    check("phi^-1(S) unique", len(bwd) == 1)
    ph = set(fwd[0]["second"])
    iv = set(bwd[0]["first"])
    simples = set(get("/indec/simple"))
    print(f"    phi(S) = {sorted(ph)}   phi^-1(S) = {sorted(iv)}")
    check(f"phi(S) contains a simple ({sorted(ph & simples)})",
          bool(ph & simples))
    check(f"phi^-1(S) contains a simple ({sorted(iv & simples)})",
          bool(iv & simples))
    check("=> LAW 3 VIOLATED by this witness",
          bool(ph & simples) and bool(iv & simples))


def part_b():
    print("Part B: n=3 convention control (231 checked v=3 cases)")
    data = json.loads((Path(REPO_ROOT)
                       / "data/wide-sperner/sb_zoo_sweep_v1.json").read_text())
    v3 = [c for c in data["cases"]
          if c["status"] == "checked" and c["v"] == 3]
    n_stuck = viol = 0
    ranks = defaultdict(int)
    for c in v3:
        n = c["v"]
        body = {"quiver": {"vertices": [str(i + 1) for i in range(n)],
                           "arrows": [{"label": LABELS[t],
                                       "from": str(s + 1), "to": str(d + 1)}
                                      for t, (s, d) in
                                      enumerate(c["arrows"])]},
                "monoRelations": c["mono_relations"], "biRelations": []}
        post("/algebra", body)
        st, _ = get_raw("/rf-algebra")
        if st != 201:
            continue
        arrows = {a["label"]: (a["from"], a["to"])
                  for a in body["quiver"]["arrows"]}
        simple_set = frozenset(get("/indec/simple"))
        sbricks = [frozenset(s) for s in get("/module/sbrick")]
        sbset = set(sbricks)
        phi = {frozenset(e["first"]): frozenset(e["second"])
               for e in get("/pair/2_smc")}
        phi_inv = defaultdict(list)
        for f, s in phi.items():
            phi_inv[s].append(f)
        supp = {}

        def so(m):
            if m not in supp:
                dv = dim_vector(m, arrows, n)
                supp[m] = frozenset(i + 1 for i, x in enumerate(dv) if x)
            return supp[m]

        for S in sbricks:
            if not S:
                continue
            if any(m in simple_set
                   and all(int(m) not in so(B) for B in S if B != m)
                   for m in S):
                continue                        # free simple => not a core
            if 2 * len(S) >= len(frozenset().union(*(so(B) for B in S))):
                continue                        # not deviant
            if any(si not in S
                   and all(frozenset((si, B)) in sbset for B in S)
                   for si in simple_set):
                continue                        # compatible simple => not stuck
            n_stuck += 1
            ranks[len(S)] += 1
            ph = phi.get(S)
            inv = phi_inv.get(S, [])
            ok = ((ph is not None and not (ph & simple_set))
                  or any(not (t & simple_set) for t in inv))
            if not ok:
                viol += 1
    print(f"    stuck-deviant cores: {n_stuck}, by rank {dict(ranks)}, "
          f"law-3 violations: {viol}")
    check("n=3 control: 370 T1-stuck deviant cores, all rank 1",
          n_stuck == 370 and dict(ranks) == {1: 370})
    check("n=3 control: 0 law-3 violations (law verified at n=3)",
          viol == 0)


def main():
    part_a()
    part_b()
    print(f"\n{'ALL CHECKS PASSED' if not FAILURES else 'FAILURES: '}"
          f"{FAILURES if FAILURES else ''}")


if __name__ == "__main__":
    main()
