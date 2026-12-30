"""Reverify the finite-translation-quiver counterexample to general T4.

Run at repository root:
  bash tools/uv-run python experiments/op-invariance/sigma_orbit_b4_counterexample.py
"""
from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CERT = ROOT / "data/op-invariance/sigma_orbit_b4_counterexample_v1.json"


def dual(n, arrows, P, I, tau):
    return ({(b, a) for a, b in arrows}, I, P, {b: a for a, b in tau.items()})


def neighbours(n, arrows):
    inn = {x: set() for x in range(n)}
    out = {x: set() for x in range(n)}
    for a, b in arrows:
        out[a].add(b)
        inn[b].add(a)
    return inn, out


def rooted(D0, P, inn):
    D = set(D0)
    seen = D & P
    while True:
        nxt = seen | {w for w in D if inn[w] & seen}
        if nxt == seen:
            return seen == D
        seen = nxt


def hooks(D0, P, tau, inn):
    D = set(D0)
    ans = []
    for w in D - P:
        cur, ancestors, seen = w, [], {w}
        while cur not in P and len(inn[cur] & D) == 1:
            u = next(iter(inn[cur] & D))
            ancestors.append(u)
            if u in P or u in seen:
                break
            seen.add(u)
            cur = u
        if tau[w] in ancestors:
            ans.append((tau[w], ancestors[0], w))
    return ans


def double_sets(n, arrows, P, tau):
    inn, _ = neighbours(n, arrows)
    out = []
    for D in combinations(range(n), 4):
        if rooted(D, P, inn) and len(hooks(D, P, tau, inn)) == 2:
            out.append(D)
    return out


def first_sectional_bypass(n, arrows, tau):
    out = {x: set() for x in range(n)}
    for a, b in arrows:
        out[a].add(b)
    for a, z in arrows:
        stack = [(a, (a,))]
        while stack:
            v, path = stack.pop()
            for w in out[v]:
                if w in path:
                    continue
                q = path + (w,)
                if len(q) >= 3 and w == z:
                    if all(tau.get(q[i + 1]) != q[i - 1]
                           for i in range(1, len(q) - 1)):
                        return (a, z), q
                elif len(q) <= n:
                    stack.append((w, q))
    return None


def main():
    raw = json.loads(CERT.read_text())
    n = raw["n"]
    P, I = set(raw["projective"]), set(raw["injective"])
    tau = {int(a): b for a, b in raw["tau"].items()}
    arrows = {tuple(e) for e in raw["arrows"]}
    inn, out = neighbours(n, arrows)

    assert set(tau) == set(range(n)) - P
    assert set(tau.values()) == set(range(n)) - I
    assert len(set(tau.values())) == len(tau)
    assert all(a != b for a, b in arrows)
    assert all(inn[w] == out[tau[w]] for w in range(n) if w not in P)
    assert not any((a, c) in arrows for a, b in arrows for x, c in arrows
                   if x == b and len({a, b, c}) == 3)
    assert all(tau.get(a) == a or tau.get(b) == b
               for a, b in arrows if a < b and (b, a) in arrows)
    bypass = first_sectional_bypass(n, arrows, tau)
    assert bypass is None

    q = double_sets(n, arrows, P, tau)
    da, dP, _, dtau = dual(n, arrows, P, I, tau)
    s = double_sets(n, da, dP, dtau)
    assert q == []
    assert s == [tuple(raw["expected"]["S_double_set"])]
    print("conventions:", raw["conventions"])
    print("loop_free mesh no_triangle lemma_D: PASS")
    print("B4_Q =", len(q), "B4_S =", len(s), "S witness =", s[0])
    print("first sectional bypass:", bypass)


if __name__ == "__main__":
    main()
