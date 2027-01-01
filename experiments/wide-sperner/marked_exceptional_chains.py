"""Symmetric chain certificates for the marked parts of E6, E7, E8.

Only root systems, noncrossing partitions and finite graphs enter here.
A node is encoded by the mask of positive roots in its moved space.
See results/wide-sperner/marked_exceptional_chains.md for conventions.
"""

import argparse
import json
import random
from pathlib import Path
import sympy as sp

OUTPUT = Path("data/wide-sperner/marked_exceptional_chains.json")
SIZES = {
    6: [1, 36, 204, 351, 204, 36, 1],
    7: [1, 63, 546, 1470, 1470, 546, 63, 1],
    8: [1, 120, 1540, 6120, 9518, 6120, 1540, 120, 1],
}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def root_data(n):
    """Simple roots are the coordinate vectors. c=s_0 s_1 ... s_(n-1)."""
    A = 2 * sp.eye(n)
    for x, y in [(i, i + 1) for i in range(n - 2)] + [(2, n - 1)]:
        A[x, y] = A[y, x] = -1
    basis = sp.eye(n)
    c = sp.eye(n)
    for i in range(n):
        c = c * (basis - basis[:, i] * A[i, :])

    def positive(v):
        require(
            all(z >= 0 for z in v) or all(z <= 0 for z in v), "root with mixed signs"
        )
        return tuple(int(x) for x in (v if sum(v) > 0 else -v))

    roots = [positive(basis[:, i]) for i in range(n)]
    for root in roots:
        v = sp.Matrix(root)
        for i, pairing in enumerate(A * v):
            new = positive(v - pairing * basis[:, i])
            if new not in roots:
                roots.append(new)
    M = sp.Matrix(roots)

    require(len(roots) == SIZES[n][1], "wrong root count")
    # masks for tc, with t ranging over the positive roots
    H = M * A * (c - basis).inv() * M.T
    masks = [sum(1 << j for j, v in enumerate(col) if v == 0) for col in H.T.tolist()]
    rotation = [roots.index(positive(c * sp.Matrix(r))) for r in roots]
    require(
        sorted(rotation) == list(range(len(roots))), "rotation is not a permutation"
    )
    orbits = []
    visited = set()
    for i in range(len(roots)):
        if i in visited:
            continue
        orbit = []
        j = i
        while j not in visited:
            visited.add(j)
            orbit.append(j)
            j = rotation[j]
        require(j == i, "bad orbit")
        orbits.append(orbit)
    return roots, masks, orbits


def noncrossing(n, masks):
    """All intersections giving lower covers, in decreasing rank order."""
    full = (1 << len(masks)) - 1
    levels = [[full]]
    upper = {full: []}
    for rank in range(n, 0, -1):
        new = {}
        for w in levels[-1]:
            children = [w & masks[i] for i in indices(w)]
            require(
                len(children) == len(set(children)) and w not in children,
                "bad children",
            )
            for x in children:
                upper.setdefault(x, []).append(w)
                new[x] = None
        levels.append(list(new))
    levels.reverse()
    require(
        list(map(len, levels)) == SIZES[n] and levels[0] == [0],
        "unexpected level sizes",
    )
    require(len(upper) == sum(SIZES[n]), "repeated node")
    require(set(levels[n - 1]) == set(masks), "wrong coatom masks")
    return levels, upper


def marked(levels, i, coatom):
    return [
        [x for x in layer if (x & ~coatom) and not (x & (1 << i))] for layer in levels
    ]


def chains(levels, upper):
    """Choose middle edges in odd rank, then route from the outside in."""
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import maximum_flow, maximum_bipartite_matching

    rng = random.Random(0)
    n = len(levels) - 1

    unused = set(x for row in levels for x in row)
    answer = []
    if n % 2:
        a, b = levels[n // 2 : n // 2 + 2]
        q = {y: i for i, y in enumerate(b)}
        pairs = [(j, q[y]) for j, x in enumerate(a) for y in upper[x] if y in q]
        g = csr_matrix(([1] * len(pairs), tuple(zip(*pairs))), shape=(len(a), len(b)))
        matching = maximum_bipartite_matching(g, perm_type="column")
        require(len(a) == len(b) and min(matching) >= 0, "no perfect middle matching")
        upper = upper.copy()
        for j, x in enumerate(a):
            upper[x] = [b[matching[j]]]
    for lo in range(1, (n + 1) // 2):
        part = [[x for x in row if x in unused] for row in levels[lo : n + 1 - lo]]
        for row in part:
            rng.shuffle(row)
        elems = [x for row in part for x in row]
        p = {x: k + 1 for k, x in enumerate(elems)}
        # source 0, vertex x split at p[x] and p[x]+size, sink 2*size
        size = len(elems) + 1
        sink = 2 * size
        origins = [0] * len(part[0])
        targets = [p[x] for x in part[0]]
        for x in elems:
            idx = p[x]
            origins.append(idx)
            targets.append(idx + size)
            for y in upper[x]:
                if (idy := p.get(y)) is not None:
                    origins.append(idx + size)
                    targets.append(idy)
        for x in part[-1]:
            origins.append(p[x] + size)
            targets.append(sink)
        g = csr_matrix(
            ([1] * len(origins), (origins, targets)), shape=(sink + 1, sink + 1)
        )
        res = maximum_flow(g, 0, sink)
        require(
            res.flow_value == len(part[0]) == len(part[-1]), f"routing failed at {lo}"
        )
        f = res.flow.tocoo()
        edges = {
            i - size: j
            for i, j, z in zip(f.row, f.col, f.data)
            if z == 1 and size < i < sink
        }
        for x in part[0]:
            idx = p[x]
            chain = []

            while idx != sink:
                y = elems[idx - 1]
                chain.append(y)
                unused.remove(y)
                idx = edges[idx]
            answer.append(chain)
    answer.extend([[x] for x in levels[n // 2] if x in unused])
    return answer


def verify(levels, certificate):
    """Read only the chain masks. Do not use the solver or its cover graph."""
    n = len(levels) - 1
    ranks = {x: i for i, row in enumerate(levels) for x in row}
    seen = set()
    for chain in certificate:
        require(len(chain) > 0, "empty chain")
        prev = None
        for x in chain:
            require(x in ranks and x not in seen, f"missing or repeated mask {x}")
            seen.add(x)
            if prev is not None:
                require((prev & x) == prev and ranks[x] == ranks[prev] + 1, "bad cover")
            prev = x
        require(ranks[chain[0]] + ranks[chain[-1]] == n, "off-center chain")
    require(seen == ranks.keys(), "incomplete partition")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--verify", action="store_true", help="check saved certificates only"
    )
    args = parser.parse_args()
    saved = json.loads(OUTPUT.read_text()) if args.verify else {}
    expected = set()
    total = 0
    for n in SIZES:
        roots, masks, orbits = root_data(n)
        levels, upper = noncrossing(n, masks)
        for orbit in orbits:
            i = orbit[0]
            key = f"E{n}/{i}"
            expected.add(key)
            sub = marked(levels, i, masks[i])
            if not args.verify:
                saved[key] = [[f"{x:x}" for x in path] for path in chains(sub, upper)]
            certificate = [[int(x, 16) for x in path] for path in saved[key]]
            verify(sub, certificate)
            size = sum(map(len, sub))
            total += size
            print(key, roots[i], len(orbit), size, len(certificate), flush=True)
    require(expected == saved.keys(), "incorrect case inventory")

    if not args.verify:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(json.dumps(saved, separators=(",", ":")) + "\n")
    print(f"Verified {len(expected)} cases with {total} node occurrences")


if __name__ == "__main__":
    main()
