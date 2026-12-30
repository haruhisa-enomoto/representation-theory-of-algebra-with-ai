"""The linearized overlap test and a flat family on the 2,503-dimensional point."""
from collections import Counter, defaultdict
from functools import cache
from itertools import product
import json


def ordered_presentation():
    runs = [
        ("30", 2), ("31", 2), ("21", 2), ("02", 1), ("10", 2), ("21", 2),
        ("02", 1), ("13", 2), ("31", 1), ("01", 2), ("03", 2), ("30", 2),
        ("20", 4), ("23", 4), ("31", 1), ("03", 2), ("32", 1), ("12", 2),
        ("13", 2), ("03", 1), ("13", 1),
    ]
    arrows = [tuple(map(int, arrow)) for arrow, count in runs for _ in range(count)]
    replace = {7: (38, 0), 8: (38, 1), 15: (37, 2), 16: (37, 3)}
    words = {(i, ()): i for i in range(4)}
    for code, (source, target) in enumerate(arrows):
        for (i, path), j in tuple(words.items()):
            if j == source:
                words[i, path + replace.get(code, (code,))] = target
    by = defaultdict(list)
    for (i, path), j in words.items():
        if path:
            by[i, j].append(path)
    paths = {path for group in by.values() for path in group}
    letters = sorted(p[0] for p in paths if len(p) == 1)
    relations = sorted({p + (c,) for p in paths for c in letters
                        if arrows[p[-1]][1] == arrows[c][0] and p + (c,) not in paths
                        and p[1:] + (c,) in paths})
    overlaps = [(p, r, j) for p in relations for r in relations
                for j in range(1, min(len(p), len(r))) if p[-j:] == r[:j]]
    return arrows, by, paths, letters, relations, overlaps


Q, by, paths, letters, rel, overlaps = ordered_presentation()
rset = set(rel)
lengths = sorted(set(map(len, rel)))


@cache
def first_relation(word):
    for start in range(len(word) - 1):
        for size in lengths:
            part = word[start:start+size]
            if len(part) == size and part in rset:
                return start, part
    raise ValueError(("non-normal path has no relation", word))


def tangent():
    outputs = {r: by[Q[r[0]][0], Q[r[-1]][1]] for r in rel}
    pairs = [(r, z) for r in rel for z in outputs[r]]
    index = {term: j for j, term in enumerate(pairs)}
    zero = len(pairs)
    parent = list(range(zero + 1))

    def find(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def identify(i, j):
        a, b = find(i), find(j)
        parent[max(a, b)] = min(a, b)

    for p, r, overlap in overlaps:
        pre, post = p[:-overlap], r[overlap:]
        left = {z + post: index[p, z] for z in outputs[p] if z + post in paths}
        right = {pre + z: index[r, z] for z in outputs[r] if pre + z in paths}
        for term in left.keys() | right.keys():
            identify(left.get(term, zero), right.get(term, zero))

    result = []
    for i in (0, 1):
        entries = set()
        for p, q in product(by[i, i], repeat=2):
            word = p + q
            assert word not in paths
            j, r = first_relation(word)
            for z in outputs[r]:
                out = word[:j] + z + word[j+len(r):]
                comp = find(index[r, z])
                if comp != find(zero) and out in paths:
                    entries.add((comp, p, q, out))
        result.append({"coefficients": len({e[0] for e in entries}),
                       "entries": len(entries), "outputs": len({e[-1] for e in entries})})
    assert result == [{"coefficients": 0, "entries": 0, "outputs": 0},
                      {"coefficients": 24, "entries": 48, "outputs": 12}]
    components = Counter(find(v) for v in range(zero) if find(v) != find(zero))
    return {"variables": zero, "live_group_sizes": dict(Counter(components.values())),
            "leaf_tangent": result}


RULES = {
    (21,17): (25,), (25,19): (22,), (21,18): (26,), (26,19): (23,),
    (37,2,12): (11,27), (37,2,13): (11,28),
    (27,2): (9,), (27,3): (10,),
    (17,0): (6,21), (17,1): (11,21), (18,0): (6,24), (18,1): (11,24),
}


@cache
def normal(word):
    if word in paths:
        return word, 0
    start, r = first_relation(word)
    if r not in RULES:
        return None
    reduced = normal(word[:start] + RULES[r] + word[start+len(r):])
    if reduced is None:
        return None
    return reduced[0], reduced[1] + 1


def branch(word):
    if word is None:
        return None
    reduced = normal(word)
    return None if reduced is None else (reduced[0], reduced[1] + 1)


def family():
    homogeneous = {a: (2 if a in (25,26,27,28) else
                       3 if a in (22,23,9,10) else 1) for a in letters}
    filtration = {a: (2 if a in (17,18) else 1) for a in letters}
    def weight(word, weights):
        return sum(weights[a] for a in word)
    for r, z in RULES.items():
        assert r in rset and z in paths
        assert (Q[r[0]][0], Q[r[-1]][1]) == (Q[z[0]][0],Q[z[-1]][1])
        assert weight(r, homogeneous) == weight(z, homogeneous)
        assert weight(r, filtration) > weight(z, filtration)
    active_diamonds = 0
    for p, r, j in overlaps:
        if p in RULES or r in RULES:
            active_diamonds += 1
        assert branch(RULES[p] + r[j:] if p in RULES else None) == branch(
            p[:-j] + RULES[r] if r in RULES else None
        )
    table = []
    for i in (0,1):
        nonzero = [(p,q,*normal(p+q)) for p,q in product(by[i,i],repeat=2)
                   if normal(p+q) is not None]
        prefix, suffix, outputs = ({r[j] for r in nonzero} for j in range(3))
        assert len(nonzero) == len(outputs) == 4 and len(prefix) == len(suffix) == 2
        assert prefix.isdisjoint(suffix) and (prefix|suffix).isdisjoint(outputs)
        assert {r[-1] for r in nonzero} == {2-i}
        table.append(sorted(nonzero))

    # Every leaf-to-leaf path avoiding 3 is a listed normal form of a path via 3.
    lifted = {}
    for r, z in RULES.items():
        if any(Q[a][1]==3 for a in r):
            lifted[z] = r
    for first in (6,11):
        for second in (22,23,9,10):
            source = next(r for r, z in RULES.items() if z == (second,))
            assert any(Q[a][1]==3 for a in source)
            if (first,second) in paths:
                lifted[first,second] = (first,) + source
    avoiding = [p for i,j in product((0,1),repeat=2) for p in by[i,j]
                if all(Q[a][1] != 3 for a in p)]
    assert len(avoiding)==10
    for p in avoiding:
        lift = lifted[p]
        assert any(Q[a][1]==3 for a in lift) and normal(lift)[0]==p

    # At nonzero parameter a product of paths is always zero or a scalar times
    # a single normal word. Longest primitive path lengths compute J^m/J^{m+1}.
    longest = {p: len(p) for p in paths}
    for p in sorted(paths,key=lambda w:weight(w,homogeneous)):
        for c in letters:
            if Q[p[-1]][1] != Q[c][0]:
                continue
            out = normal(p+(c,))
            if out:
                longest[out[0]] = max(longest[out[0]],longest[p]+1)
    layers = [[[sum(longest[p]==d for p in by[i,j]) for j in range(4)] for i in range(4)]
              for d in (1,2)]
    assert layers[0]==[[0,0,2,5],[0,0,2,5],[2,2,0,2],[4,4,1,0]]
    assert layers[1]==[[8,4,4,2],[6,4,2,0],[0,4,6,18],[0,0,12,32]]
    return {"rules": [[list(r),list(z)] for r,z in RULES.items()],
            "active_diamonds":active_diamonds,"leaf_products":table,
            "leaf_paths_avoiding_3":len(avoiding),"radical_layers_1_2":layers,
            "maximum_radical_degree":max(longest.values())}


def integral_row_rank(rows):
    """Eliminate over Z with unit pivots, so the rank holds in every field."""
    pivots = {}
    for row in rows:
        while row:
            key = min(row)
            if key not in pivots:
                assert abs(row[key]) == 1
                pivots[key] = {k: v * row[key] for k, v in row.items()}
                break
            previous = pivots[key]
            multiple = row[key]
            row = {k: value for k in row.keys() | previous.keys()
                   if (value := row.get(k, 0) - multiple * previous.get(k, 0))}
    return len(pivots)


def corner_action_ranks():
    # These integer weights rescale every nonzero fiber to the fiber at one.
    weights = {a: 0 for a in letters}
    for a in (21, 24, 27, 28):
        weights[a] = -1
    for a in (25, 26, 9, 10):
        weights[a] = -2
    for a in (22, 23):
        weights[a] = -3
    for r, z in RULES.items():
        assert sum(weights[a] for a in r) - sum(weights[a] for a in z) == 1
    ranks = []
    for leaf, other in product((0, 1), (2, 3)):
        incoming, outgoing = by[other, leaf], by[leaf, other]
        multiples = {result[0] for x in incoming for c in by[leaf, leaf]
                     if (result := normal(x + c)) is not None}
        evaluations = {x: {(y, result[0]): 1 for y in outgoing
                           if (result := normal(y + x)) is not None} for x in incoming}
        ranks.append([len(incoming) - len(multiples), integral_row_rank(evaluations.values()),
                      integral_row_rank(evaluations[x] for x in sorted(multiples))])
    assert ranks == [[22, 12, 2], [16, 16, 4], [8, 4, 0], [28, 22, 6]]
    return ranks


if __name__=="__main__":
    info={"dimension":len(paths)+4,"minimal_relations":dict(Counter(map(len,rel))),
          "critical_overlaps":len(overlaps),"corner_action_ranks":corner_action_ranks(),**tangent(),**family()}
    print(json.dumps(info,sort_keys=True))
