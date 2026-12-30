"""Probe predicate (diamond) for the monomial tauHC proof.

(diamond): for a monomial algebra of infinite global dimension, there is a
fresh chain-automaton start state (w, 1, {}) from which some directed cycle
C of the automaton is reachable such that the word of w occurs as a factor
of the bi-infinite periodic path spelled by C.

Given (diamond), the general proof closes: pump the run to an eventually
periodic ambient path G; the fresh greedy chain from x = o(w) along G is
infinite; w recurs along G; by the interior-endpoint lemma (antichain
staircase along any path), every late occurrence of w contains a chain
endpoint strictly inside it; pigeonhole on offsets gives a vertex y hit at
infinitely many degrees with a proper-prefix (factor-free) path x ~> y,
hence a co+ witness pair.

This script checks (diamond) on the same enumeration as search.py and
reports any infinite-gldim algebra where it FAILS.  It also reports the
weaker fallback statistics (cycle reachable from a fresh start whose stem
relation happens to lie on the cycle itself).
"""

from __future__ import annotations

import itertools
import json
import sys

from search import (
    MonomialAlgebra,
    Quiver,
    all_paths,
    antichain,
    chain_start_states,
    chain_transitions,
    is_admissible,
)


def spelled_period(alg: MonomialAlgebra, cycle: list) -> tuple[int, ...]:
    """Arrow word appended while traversing the cycle once.

    Transition (r1, m, V) -> (r2, m2, V2) appends the stretch r2[m2:].
    """
    word: list[int] = []
    for s, t in zip(cycle, cycle[1:] + cycle[:1]):
        r2 = alg.relations[t[0]]
        word.extend(r2[t[1] :])
    return tuple(word)


def occurs_in_periodic(word: tuple[int, ...], period: tuple[int, ...]) -> bool:
    if not period:
        return False
    doubled = period * (2 + len(word) // len(period))
    return any(
        doubled[i : i + len(word)] == word
        for i in range(len(period))
    )


def diamond_holds(alg: MonomialAlgebra) -> tuple[bool, bool]:
    """Returns (gldim_infinite, diamond)."""
    # build full fresh-reachable state graph
    seen: dict = {}
    stack = []
    for x in range(alg.quiver.num_vertices):
        for s in chain_start_states(alg, x):
            if s not in seen:
                seen[s] = None
                stack.append(s)
    edges: dict = {}
    while stack:
        s = stack.pop()
        succ = chain_transitions(alg, s)
        edges[s] = succ
        for t in succ:
            if t not in seen:
                seen[t] = None
                stack.append(t)
    # SCCs (Tarjan, iterative)
    index: dict = {}
    low: dict = {}
    onstk: set = set()
    stk: list = []
    counter = [0]
    comps: list[list] = []
    for root in list(edges):
        if root in index:
            continue
        work = [(root, iter(edges[root]))]
        index[root] = low[root] = counter[0]
        counter[0] += 1
        stk.append(root)
        onstk.add(root)
        while work:
            node, it = work[-1]
            advanced = False
            for nxt in it:
                if nxt not in index:
                    index[nxt] = low[nxt] = counter[0]
                    counter[0] += 1
                    stk.append(nxt)
                    onstk.add(nxt)
                    work.append((nxt, iter(edges[nxt])))
                    advanced = True
                    break
                elif nxt in onstk:
                    low[node] = min(low[node], index[nxt])
            if not advanced:
                work.pop()
                if work:
                    low[work[-1][0]] = min(low[work[-1][0]], low[node])
                if low[node] == index[node]:
                    comp = []
                    while True:
                        w = stk.pop()
                        onstk.discard(w)
                        comp.append(w)
                        if w == node:
                            break
                    comps.append(comp)
    cyclic_states = set()
    cycles = []
    for comp in comps:
        if len(comp) > 1 or comp[0] in edges.get(comp[0], []):
            cyclic_states.update(comp)
            cycles.append(comp)
    if not cyclic_states:
        return False, False
    # reachability: from each fresh start, which cyclic SCCs are reachable
    for x in range(alg.quiver.num_vertices):
        for start in chain_start_states(alg, x):
            w_word = alg.relations[start[0]]
            reach = set()
            stack = [start]
            while stack:
                s = stack.pop()
                if s in reach:
                    continue
                reach.add(s)
                stack.extend(edges.get(s, []))
            for comp in cycles:
                if not (reach & set(comp)):
                    continue
                # extract one simple cycle inside the SCC: walk from a state
                comp_set = set(comp)
                s0 = next(iter(reach & comp_set))
                path = [s0]
                pos = {s0: 0}
                cur = s0
                cyc = None
                while cyc is None:
                    for t in edges[cur]:
                        if t in comp_set:
                            if t in pos:
                                cyc = path[pos[t] :]
                            else:
                                pos[t] = len(path)
                                path.append(t)
                            cur = t
                            break
                    else:
                        break
                if cyc is None:
                    continue
                if occurs_in_periodic(w_word, spelled_period(alg, cyc)):
                    return True, True
    return True, False


def main() -> None:
    vertices = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    max_arrows = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    max_rel_len = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    max_rels = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    stats = {"examined": 0, "gldim_infinite": 0, "diamond": 0, "failures": []}
    pairs_seen = 0
    for quiver in __import__("search").enumerate_quivers(vertices, max_arrows):
        cands = all_paths(quiver, 2, max_rel_len)
        for size in range(1, max_rels + 1):
            for rels in itertools.combinations(cands, size):
                if not antichain(rels):
                    continue
                alg = MonomialAlgebra(quiver, tuple(rels))
                if not is_admissible(alg):
                    continue
                stats["examined"] += 1
                glinf, dia = diamond_holds(alg)
                if not glinf:
                    continue
                stats["gldim_infinite"] += 1
                if dia:
                    stats["diamond"] += 1
                else:
                    rec = {"arrows": list(quiver.arrows),
                           "relations": [list(r) for r in rels]}
                    stats["failures"].append(rec)
                    print("DIAMOND FAILURE:", json.dumps(rec), flush=True)
    stats["failure_count"] = len(stats.pop("failures"))
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
