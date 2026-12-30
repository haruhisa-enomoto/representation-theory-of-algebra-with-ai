"""Check ranks one through four by maximal runs and cycles of the switch graph."""

from itertools import product, combinations_with_replacement, permutations
import argparse
import json
from pathlib import Path


def shapes(n):
    """Arrow endpoints and automorphisms, with degree pairs fixed in sorted order."""
    V = range(n)
    for deg in combinations_with_replacement(
        ((2, 0), (1, 1), (0, 2), (1, 2), (2, 1), (2, 2)), n
    ):
        starts = [i for i in V for _ in range(deg[i][0])]
        ends = [i for i in V for _ in range(deg[i][1])]
        if len(starts) != len(ends):
            continue
        acts = [p for p in permutations(V) if all(deg[i] == deg[p[i]] for i in V)]
        for perm in set(permutations(ends)):
            ed = tuple(zip(starts, perm))
            if ed != tuple(sorted(ed)):
                continue
            if any(tuple(sorted((p[a], p[b]) for a, b in ed)) < ed for p in acts):
                continue
            aut = []
            for p in acts:
                choices = [
                    [i for i, e in enumerate(ed) if e == (p[a], p[b])] for a, b in ed
                ]
                aut.extend(a for a in product(*choices) if len(set(a)) == len(ed))
            yield ed, aut


def hascycle(ed, runs):
    """Switch at a common endpoint, alternating direct and inverse runs."""
    adj = {}
    for w in runs:
        adj[w] = [
            v
            for v in runs
            if v != w and ed[v[-1]][1] == ed[w[-1]][1] and v[-1] != w[-1]
        ]
        adj[w, None] = [
            v for v in runs if v != w and ed[v[0]][0] == ed[w[0]][0] and v[0] != w[0]
        ]
    closed = set()
    active = set()

    def visit(w, b):
        key = w, b
        if key in closed:
            return False
        if key in active:
            return True
        active.add(key)
        if any(visit(v, not b) for v in adj[(w, None) if b else w]):
            return True
        active.remove(key)
        closed.add(key)
        return False

    return any(visit(w, False) for w in runs)


def search(n, ed, aut):
    """Enumerate permitted run lists and test deletion of every maximal one."""
    V = range(n)
    E = range(len(ed))
    ends = [[i for i in E if ed[i][1] == x] for x in V]
    starts = [[i for i in E if ed[i][0] == x] for x in V]
    choices = [
        list(product(a, b))
        for a, b in zip(ends, starts)
        if a and b and len(a) + len(b) < 4
    ]
    for pairs in product(*choices):
        succ = dict(pairs)
        lengths = []
        words = {}
        for i in E:
            w = (i,)
            words[i] = [w]
            while w[-1] in succ and succ[w[-1]] not in w:
                w = w + (succ[w[-1]],)
                words[i].append(w)
            lengths.append(range(2 if i in succ else 1, len(w) + 1))
        for ell in product(*lengths):
            if any(ell[i] > ell[j] + 1 for i, j in pairs):
                continue
            R = {w for i in E for w in words[i][: ell[i]]}
            ms = {words[i][ell[i] - 1] for i in E} - {w[1:] for w in R}
            if sorted(ms) != min(
                sorted(tuple(p[i] for i in w) for w in ms) for p in aut
            ):
                continue
            if not hascycle(ed, R):
                continue
            if any(hascycle(ed, R - {w}) for w in ms):
                continue
            yield ms


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("counts", type=Path)
    rows = json.loads(parser.parse_args().counts.read_text())
    for n in range(1, 5):
        count = sum(1 for ed, aut in shapes(n) for _ in search(n, ed, aut))
        row = rows[n - 1]
        assert row["n"] == n
        assert count == row["rep_min_tau_fin"] + row["rep_min_tau_inf"]
        print(n, count)
