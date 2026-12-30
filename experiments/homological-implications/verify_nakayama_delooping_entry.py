"""Bounded diagnostic: cyclic Nakayama degree-one derived certificates.

QPA constructs modules and computes every syzygy. Host code traverses that
finite graph and checks the uniserial simple-quotient criterion.
"""
import itertools
import json
import qpa


def investigate(c):
    n = len(c)
    p = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(
        [str(i) for i in range(n)],
        [(str(i), str((i+1)%n), f'a{i}') for i in range(n)]))
    relations = []
    for i, length in enumerate(c):
        word = p.generator(f'a{i}')
        for j in range(1, length):
            word = word * p.generator(f'a{(i+j)%n}')
        relations.append(word)
    algebra = p.quotient(relations)
    modules = {}
    for i in range(n):
        for length in range(1, c[i]+1):
            positions = [[j for j in range(length) if (i+j)%n == v] for v in range(n)]
            actions = []
            for v in range(n):
                w = (v+1)%n
                if not positions[v] or not positions[w]:
                    continue
                matrix = [[int(y == x+1) for y in positions[w]] for x in positions[v]]
                actions.append((f'a{v}', matrix))
            modules[i, length] = algebra.module_from_integer_matrices(
                list(map(len, positions)), actions)
    def coordinate(m):
        if m.is_zero:
            return None
        top = m.top().dimension_vector
        assert sum(top) == 1
        return top.index(1), m.dimension
    omega = {key: coordinate(m.first_syzygy()) for key, m in modules.items()}
    omega[None] = None
    projectives = {key for key, value in omega.items() if value is None}
    z = [set(omega)]
    for degree in range(1, 2*len(modules)+3):
        z.append(projectives | {omega[x] for x in z[-1]})
    cyclic = set()
    for start in modules:
        walk = []
        vertex = start
        while vertex not in projectives and vertex not in walk:
            walk.append(vertex)
            vertex = omega[vertex]
        if vertex in walk:
            cyclic.update(walk[walk.index(vertex):])
    ds, ps = [], []
    for i in range(n):
        vertex = (i,1)
        degree = 0
        while vertex not in z[degree+1]:
            vertex = omega[vertex]
            degree += 1
        ds.append(degree)
        vertex = (i,1)
        degree = 0
        while vertex not in projectives | cyclic:
            vertex = omega[vertex]
            degree += 1
        ps.append(degree)
    if max(ds) != max(ps):
        return {'periodic_entry_failure': True, 'kupisch': c, 'dell': ds, 'entry': ps}
    def derived_one(q, i):
        if (i, 1) in z[q]:
            return True
        for length in range(1, c[i]+1):
            key = (i, length)
            radical = coordinate(modules[key].radical())
            if radical in z[q+1] and (key in z[q] or omega[key] in z[q+1]):
                return True
        return False
    levels = [[derived_one(q, i) for i in range(n)] for q in [1, 2, 3]]
    for q in [1, 2, 3]:
        for i in range(n):
            ordinary_one = (i,1) in z[q] or omega[i,1] in z[q+1]
            if derived_one(q,i) and not ordinary_one:
                return {'counterexample_to_module_lemma': True, 'kupisch': c, 'q': q, 'simple': i}
    if all(levels[0]) and not all(levels[1]):
        return {'kupisch': c, 'derived_at_most_one': levels,
                'opposite_finite_pd': [m.dual().projective_dimension(2*n) for m in modules.values()]}
    return None


if __name__ == '__main__':
    checked = 0
    hits = []
    for n in [5, 6, 7]:
        for c in itertools.product(range(2, 9), repeat=n):
            if any(c[(i+1)%n] < c[i]-1 for i in range(n)):
                continue
            if c != min(c[i:] + c[:i] for i in range(n)):
                continue
            result = investigate(c)
            checked += 1
            if result:
                hits.append(result)
                print('HIT', json.dumps(result), flush=True)
            if checked % 200 == 0:
                print('checked', checked, flush=True)
    print(json.dumps({'checked': checked, 'hits': hits}), flush=True)
