import itertools, json, sys
from collections import defaultdict

# enumerate gentle algebras on 3 vertices, no loops, in/out <= 2 per vertex
VERTS = [0, 1, 2]
EDGE_SLOTS = [(i, j) for i in VERTS for j in VERTS if i != j]

def quivers():
    for mults in itertools.product(range(3), repeat=len(EDGE_SLOTS)):
        arrows = []
        for (src, tgt), m in zip(EDGE_SLOTS, mults):
            for c in range(m):
                arrows.append((src, tgt))
        if not (3 <= len(arrows) <= 6):
            continue
        outd = defaultdict(int); ind = defaultdict(int)
        for s, t in arrows:
            outd[s] += 1; ind[t] += 1
        if any(outd[v] > 2 or ind[v] > 2 for v in VERTS):
            continue
        yield arrows

def matchings(ins, outs):
    # all matchings between ins and outs (as sets of pairs), possibly partial
    if not ins or not outs:
        yield frozenset(); return
    a = ins[0]
    # a unmatched
    for m in matchings(ins[1:], outs):
        yield m
    # a matched to some b
    for k, b in enumerate(outs):
        for m in matchings(ins[1:], outs[:k] + outs[k+1:]):
            yield m | {(a, b)}

def gentle_splits(arrows):
    # per vertex: relation set R_v and allowed set A_v, both matchings,
    # R_v union A_v = all composable pairs (in-arrow, out-arrow) at v
    per_vertex_options = []
    for v in VERTS:
        ins = [i for i, (s, t) in enumerate(arrows) if t == v]
        outs = [i for i, (s, t) in enumerate(arrows) if s == v]
        allpairs = set(itertools.product(ins, outs))
        opts = []
        for R in matchings(ins, outs):
            A = allpairs - set(R)
            # A must be a matching too
            au = [a for a, b in A]; av = [b for a, b in A]
            if len(au) == len(set(au)) and len(av) == len(set(av)):
                opts.append((frozenset(R), frozenset(A)))
        per_vertex_options.append(opts)
    for combo in itertools.product(*per_vertex_options):
        R = frozenset().union(*[c[0] for c in combo])
        A = frozenset().union(*[c[1] for c in combo])
        yield R, A

def finite_dim(arrows, A):
    # A-successor graph on arrows must be acyclic
    succ = defaultdict(list)
    for a, b in A:
        succ[a].append(b)
    n = len(arrows)
    color = [0]*n
    def dfs(u):
        color[u] = 1
        for w in succ[u]:
            if color[w] == 1: return False
            if color[w] == 0 and not dfs(w): return False
        color[u] = 2
        return True
    return all(color[u] != 0 or dfs(u) for u in range(n))

def band_search(arrows, R, maxlen):
    # letters: (arrow_idx, +1) direct, (arrow_idx, -1) inverse
    # transitions:
    #  (u,+)->(v,+) if (u,v) in R
    #  (u,+)->(v,-) if tgt u == tgt v, u != v
    #  (u,-)->(v,+) if src u == src v, u != v
    #  (u,-)->(v,-) if (v,u) in R
    n = len(arrows)
    letters = [(i, d) for i in range(n) for d in (1, -1)]
    def trans(x, y):
        (u, du), (v, dv) = x, y
        if du == 1 and dv == 1: return (u, v) in R
        if du == 1 and dv == -1: return arrows[u][1] == arrows[v][1] and u != v
        if du == -1 and dv == 1: return arrows[u][0] == arrows[v][0] and u != v
        return (v, u) in R
    # junction vertex between letters x then y:
    def jvert(x, y):
        (u, du), (v, dv) = x, y
        return arrows[u][1] if du == 1 else arrows[u][0]
    hits = []
    # DFS for cyclic words up to maxlen, canonical: start with lexicographically
    # smallest letter to reduce rotations
    for L in range(2, maxlen + 1):
        if L % 2: continue
        for start in letters:
            path = [start]
            def rec(path):
                if len(path) == L:
                    if not trans(path[-1], path[0]): return
                    # rotation canonicality
                    idx = [letters.index(x) for x in path]
                    rots = [tuple(idx[k:] + idx[:k]) for k in range(L)]
                    if tuple(idx) != min(rots): return
                    # primitivity
                    for p in range(1, L):
                        if L % p == 0 and all(idx[k] == idx[(k+p) % L] for k in range(L)):
                            return
                    # degree closure
                    if sum(d for _, d in path) != 0: return
                    # vertex parity balance
                    bal = defaultdict(int)
                    for k in range(L):
                        v = jvert(path[k], path[(k+1) % L])
                        bal[v] += 1 if k % 2 == 0 else -1
                    if all(x == 0 for x in bal.values()):
                        hits.append(list(path))
                    return
                for y in letters:
                    if trans(path[-1], y):
                        # avoid immediate same-arrow backtrack u u^-1
                        if y[0] == path[-1][0] and y[1] != path[-1][1]:
                            continue
                        rec(path + [y])
            rec(path)
    return hits

count_alg = 0
count_finite = 0
found = []
seen_quivers = 0
for arrows in quivers():
    seen_quivers += 1
    for R, A in gentle_splits(arrows):
        count_alg += 1
        if not finite_dim(arrows, A):
            continue
        count_finite += 1
        hits = band_search(arrows, R, 10)
        if hits:
            found.append({'arrows': arrows, 'relations': sorted(R),
                          'words': [[(arrows[i], d) for i, d in w] for w in hits[:3]],
                          'n_words': len(hits)})
            print('HIT', arrows, sorted(R), hits[0], flush=True)

print('quivers:', seen_quivers, 'gentle splits:', count_alg,
      'finite-dim:', count_finite, 'algebras with class-zero bands:', len(found))
json.dump({'stratum': 'three-vertex gentle class-zero band search',
           'scope': 'no loops, in/out<=2, 3..6 arrows, words up to length 10',
           'quivers': seen_quivers, 'gentle_splits': count_alg,
           'finite_dim': count_finite, 'hits': found},
          open('results/phantom-counterexample/band-hunt-3vertex.json', 'w'),
          indent=1)
