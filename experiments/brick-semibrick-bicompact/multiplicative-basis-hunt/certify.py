"""Exact certificates that the uncovered weights recorded by the scans are not rigid.
python certify.py NPROC FILE...                   scan outputs (scan_mono, scan_ident, scan_twist)
python certify.py NPROC --bases BASEFILE FILE     output of deform.py run on BASEFILE
python certify.py loopless-depth-pencils
python certify.py loopless-lower-socle [--workers N] [--verify] [--output PATH]
python certify.py loopless-cover [--workers N] [--verify] [--all-characteristics] [--output PATH]
python certify.py loopless-reduction
python certify.py selftest
python certify.py {cocenter-one,simple-scc} [--workers N] [--verify] [--output PATH]

For a weight g put V = Hom(P^-,P^+), G = Aut(P^-) x Aut(P^+) and M(f): (a,b) |-> a f - f b, whose image
is the tangent space of the orbit of f.  The weight is rigid exactly when M(f) is onto for general f.

orbit certificate.   q(g) = dim G - dim V <= 0 (engine.orbit_form).  The scalars act trivially, so no
    orbit is dense.  Valid over every field.

pencil certificate.  Take a point f0 and coordinate vectors v_1..v_c of V with im M(f0) + <v_i> = V.
    Then (x, s) |-> x.(f0 + sum s_i v_i) from G x k^c to V has a surjective differential at (1, 0), so
    it is dominant.  The rank of M is constant on orbits and its general value is its largest value.
    Hence the general rank of M is the largest rank of M(f0) + sum s_i M(v_i) over all s.  Every maximal
    minor of this matrix has degree at most d_i = rank M(v_i) in s_i.  If the rank is below dim V at
    all points of a grid with d_i + 1 values of each s_i, every maximal minor vanishes identically,
    and g is not rigid.

For structure constants 0 and 1 (monomial algebras and identifications) the pencil is computed at an
integer point in exact integer arithmetic.  This proves that all maximal minors of M, as polynomials
with integer coefficients in the coordinates of f, vanish.  So g is not rigid over any field.
For other structure constants (twists, deformations) everything is computed modulo p = 2^31 - 1, and
the conclusion holds over fields containing the field with p elements.

Output: one JSON line per uncovered weight, to cert_<FILE> next to FILE, and a summary on stdout.
A failure (the weight is rigid after all) is printed in full and makes the exit code nonzero."""
import sys, json, os, itertools, collections, time
import argparse
import subprocess
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
import gzip
from importlib.metadata import version
import io
from itertools import combinations, product
from math import gcd
from pathlib import Path
from random import Random
from tempfile import NamedTemporaryFile
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import numpy as np
import engine

LOOPLESS_FLINT = None
ENTRY = 60          # integer base points have entries in 1..ENTRY


def pivots_int(rows, nc):
    """pivot columns over Q of an integer matrix, by fraction-free elimination with checked divisions"""
    if LOOPLESS_FLINT is not None:
        reduced, _, rank = LOOPLESS_FLINT.fmpz_mat(rows).rref()
        pivots = []
        j = 0
        for i in range(rank):
            while j < nc and not reduced[i,j]:
                j += 1
            if j == nc:
                raise ValueError('Incorrect integer echelon form')
            pivots.append(j)
            j += 1
        return pivots
    M = [list(r) for r in rows]
    piv, r, prev = [], 0, 1
    for c in range(nc):
        if r == len(M):
            break
        k = next((i for i in range(r, len(M)) if M[i][c]), None)
        if k is None:
            continue
        M[r], M[k] = M[k], M[r]
        Mr = M[r]
        p = Mr[c]
        for i in range(r + 1, len(M)):
            Mi = M[i]
            x = Mi[c]
            for t in range(c + 1, nc):
                num = p * Mi[t] - x * Mr[t]
                if prev != 1:
                    num, rem = divmod(num, prev)
                    if rem:
                        raise ArithmeticError('inexact division in fraction-free elimination')
                Mi[t] = num
            Mi[c] = 0
        prev = p
        piv.append(c)
        r += 1
    return piv


def pivots_mod(rows, nc, ell):
    """pivot columns modulo the prime ell"""
    M = [[x % ell for x in r] for r in rows]
    piv, r = [], 0
    for c in range(nc):
        if r == len(M):
            break
        k = next((i for i in range(r, len(M)) if M[i][c]), None)
        if k is None:
            continue
        M[r], M[k] = M[k], M[r]
        inv = pow(M[r][c], -1, ell)
        Mr = M[r] = [(x * inv) % ell for x in M[r]]
        for i in range(r + 1, len(M)):
            x = M[i][c]
            if x:
                M[i] = [(a - x * b) % ell for a, b in zip(M[i], Mr)]
        piv.append(c)
        r += 1
    return piv


def layout(A, g):
    """the blocks (i, j, start, size) of the coordinates of V, in the column order of engine.Algebra.emat"""
    plus = [i for i in range(A.r) if g[i] > 0]
    minus = [j for j in range(A.r) if g[j] < 0]
    blocks, nt = [], 0
    for i in plus:
        for j in minus:
            sz = A.dim[i, j] * g[i] * (-g[j])
            blocks.append((i, j, nt, sz))
            nt += sz
    return blocks, nt


def matrix_at(A, g, f):
    """the engine's matrix of (a,b) |-> a f - f b at the point f; entries are residues modulo PR"""
    saved = A.cache
    A.cache = {g: f}
    try:
        M, nt = A.emat(g, g)
    finally:
        A.cache = saved
    return M, nt


def point_of(A, g, vec):
    """the point of V with coordinate vector vec"""
    f = {}
    for (i, j, st, sz) in layout(A, g)[0]:
        if sz:
            f[i, j] = np.array(vec[st:st + sz], dtype=np.int64).reshape(A.dim[i, j], g[i], -g[j])
    return f


def lift(M):
    """centered integer lift; exact because the entries are sums of a few entries of the point, up to sign"""
    return np.where(M > engine.PR // 2, M - engine.PR, M).tolist()


def integral(A):
    return all(int(M.max(initial=0)) <= 1 for M in A.M.values())


def pencil(A, g, rng, ell):
    """pencil certificate at a random base point, over Z (ell = 0) or modulo the prime ell"""
    nt = layout(A, g)[1]
    if ell == 0:
        piv = pivots_int
        get = lambda vec: lift(matrix_at(A, g, point_of(A, g, vec))[0])
        f0 = [int(x) for x in rng.integers(1, ENTRY + 1, size=nt)]
    else:
        piv = lambda rows, nc: pivots_mod(rows, nc, ell)
        get = lambda vec: matrix_at(A, g, point_of(A, g, vec))[0].tolist()
        f0 = [int(x) for x in rng.integers(0, ell, size=nt)]
    M0 = get(f0)
    P = piv(M0, nt)
    N = [n for n in range(nt) if n not in P]
    if not N:
        return dict(ok=False, reason='the map is onto at the base point', point=f0)
    Ms, degs = [], []
    for n in N:
        Mn = get([1 if t == n else 0 for t in range(nt)])
        Ms.append(Mn)
        degs.append(len(piv(Mn, nt)))
    # guard: the matrix is linear in the point, and coordinate n of V is the unit point n
    s = [int(x) for x in rng.integers(1, 5, size=len(N))]
    direct = get([f0[t] + sum(sv for sv, n in zip(s, N) if n == t) for t in range(nt)])
    comb = [[M0[a][b] + sum(sv * Mn[a][b] for sv, Mn in zip(s, Ms)) for b in range(nt)] for a in range(len(M0))]
    if ell:
        direct = [[x % ell for x in row] for row in direct]
        comb = [[x % ell for x in row] for row in comb]
    if direct != comb:
        raise ArithmeticError('the matrix is not linear in the point')
    grid = 0
    for s in itertools.product(*[range(d + 1) for d in degs]):
        grid += 1
        if not any(s):
            continue
        X = [[M0[a][b] + sum(sv * Mn[a][b] for sv, Mn in zip(s, Ms)) for b in range(nt)] for a in range(len(M0))]
        if len(piv(X, nt)) == nt:
            return dict(ok=False, reason='the map is onto at a point of the pencil', point=f0, s=list(s))
    return dict(ok=True, nt=nt, c=len(N), degs=degs, grid=grid)


def certify(A, g, seed):
    q = engine.orbit_form(A.cartan(), g)
    if q <= 0:
        return dict(ok=True, method='orbit', q=q)
    rng = np.random.default_rng(seed)
    exact = integral(A)
    res = pencil(A, g, rng, 0 if exact else engine.PR)
    method = 'pencil' if exact else 'pencil mod p'
    if not res['ok']:
        return dict(method=method, q=q, **res)
    return dict(ok=True, method=method, q=q, nt=res['nt'], c=res['c'], degs=res['degs'], grid=res['grid'])


BASES = None


def algebra_of(r):
    if 'base' in r:                    # a deformation; relations as in deform.py
        import qpa_bridge
        b = BASES[r['base']]
        arrows = [tuple(a) for a in b['arrows']]
        rels = qpa_bridge.monomial_relations(arrows, [tuple(p) for p in b['paths']])
        relations = [[(1, rr)] + [(-c, tuple(q)) for (r0, q, c) in r['terms'] if tuple(r0) == rr] for rr in rels]
        return qpa_bridge.build(arrows, relations)[0]
    arrows = [tuple(a) for a in r['arrows']]
    paths = [tuple(p) for p in r['paths']]
    if 'lam' in r:
        import twist
        _, cong = twist.cong_of_row(r)
        return twist.twisted_algebra(arrows, paths, cong, {tuple(p): c for p, c in r['lam']})
    if 'merged' in r:
        classes = {tuple(p): tuple(c[0]) for c in r['merged'] for p in c[1:]}
        return engine.monomial_algebra(arrows, paths, classes=classes)
    return engine.monomial_algebra(arrows, paths)


def work(args):
    n, r = args
    A = algebra_of(r)
    if A.cartan() != r['cartan']:
        return n, dict(ok=False, reason='the rebuilt algebra has another Cartan matrix')
    g = tuple(r['witness'])
    try:
        res = certify(A, g, 5000000 + n)
    except Exception as ex:
        res = dict(ok=False, reason=repr(ex))
    res['witness'] = list(g)
    res['dim'] = r['dim']
    return n, res


def selftest():
    """coordinates of V: the rows of the identity endomorphisms of P^+ add up to the point itself;
    and both certificates agree with the engine on small algebras."""
    Kr = engine.monomial_algebra([(0, 1), (0, 1)], [], r=2)
    assert engine.orbit_form(Kr.cartan(), (-1, 1)) == 0 and engine.orbit_form(Kr.cartan(), (1, -1)) == 2
    assert engine.tits(Kr, (1, -1)) == 0 and Kr.rigid((1, -1))
    rng = np.random.default_rng(1)
    # the deepest example and the dimension-11 one
    ex = [([(1, 1), (2, 2), (2, 2), (0, 2), (1, 2)], [(0, 4), (1, 1), (2, 1), (3, 2), (2, 1, 1), (3, 2, 1), (3, 2, 1, 1)], (-5, -1, 2)),
          ([(1, 1), (2, 2), (0, 1), (2, 1)], [(0, 0), (1, 3), (2, 0), (2, 0, 0)], (-3, 2, -1))]
    for arrows, paths, g in ex:
        A = engine.monomial_algebra(arrows, paths)
        blocks, nt = layout(A, g)
        vec = [int(x) for x in rng.integers(1, ENTRY + 1, size=nt)]
        M, nt2 = matrix_at(A, g, point_of(A, g, vec))
        assert nt2 == nt
        M = lift(M)
        # rows of a: for i2, i in plus (in order) with dim[i2,i] > 0, shape (dim[i2,i], g[i2], g[i]); identity = basis index 0
        plus = [i for i in range(A.r) if g[i] > 0]
        tot = [0] * nt
        row = 0
        for i2 in plus:
            for i in plus:
                da = A.dim[i2, i]
                if not da:
                    continue
                if i2 == i:
                    for p in range(g[i]):
                        idx = row + (0 * g[i2] + p) * g[i] + p
                        tot = [x + y for x, y in zip(tot, M[idx])]
                row += da * g[i2] * g[i]
        assert tot == vec, 'coordinates of V do not match the columns of the matrix'
        res = certify(A, g, 7)
        assert res['ok'] and res['method'] == 'pencil', res
        print('pencil certificate', g, {k: res[k] for k in ('q', 'nt', 'c', 'degs', 'grid')})
        # a rigid weight must be rejected
        gr = (-1, 0, 1) if g[0] < 0 else (1, 0, -1)
        for cand in engine.box_weights(3, 2):
            if any(x > 0 for x in cand) and any(x < 0 for x in cand) and A.rigid(cand) and engine.orbit_form(A.cartan(), cand) >= 1 and layout(A, cand)[1]:
                bad = pencil(A, cand, np.random.default_rng(3), 0)
                assert not bad['ok'], bad
        print('rigid weights are rejected')
    print('selftest passed')


# Characteristic-independent certificates for the three-vertex monomial cocenter census.
PENCIL_SEED = 72261127
DEFAULT_OUTPUT = Path('data/brick-semibrick-bicompact/rank-three-monomial-cocenter-one.jsonl.gz')


def algebra_from_words(words, socle_pair=None):
    import qpa_bridge
    edges = sorted(w for w in words if len(w) == 2)
    arrows = [(int(s), int(t)) for s, t in edges]
    indices = {edge: i for i, edge in enumerate(edges)}
    paths = [tuple(indices[w[i:i+2]] for i in range(len(w)-1)) for w in words if len(w) > 2]
    relations = [[(1, p)] for p in qpa_bridge.monomial_relations(arrows, paths)]
    if socle_pair:
        left, right = socle_pair
        def path(word):
            return tuple(indices[word[i:i+2]] for i in range(len(word)-1))
        relations.append([(1,path(left)),(-1,path(right))])
    algebra, info = qpa_bridge.build(arrows, relations)
    if info['dim'] != len(words) - int(bool(socle_pair)) or not integral(algebra):
        raise ValueError('QPA quotient dimension differs from the path-language count')
    return algebra


def determinant3(a, b, c):
    return (a[0] * (b[1]*c[2] - b[2]*c[1]) - a[1] * (b[0]*c[2] - b[2]*c[0])
            + a[2] * (b[0]*c[1] - b[1]*c[0]))


def check_cover(rays, cones):
    if len(set(cones)) != len(cones) or not cones:
        raise ValueError('Empty cone list or repeated cone')
    facets = defaultdict(list)
    for cone in cones:
        if tuple(sorted(set(cone))) != cone or len(cone) != 3:
            raise ValueError('Malformed cone')
        vectors = [rays[i] for i in cone]
        if not engine.sign_coherent(vectors) or abs(determinant3(*vectors)) != 1:
            raise ValueError('Non-unimodular or sign-incoherent cone')
        for i, j in combinations(cone, 2):
            k, = set(cone) - {i, j}
            facets[i, j].append(determinant3(rays[i], rays[j], rays[k]))
    if any(sorted(sides) != [-1, 1] for sides in facets.values()):
        raise ValueError('A facet lacks neighbors on its two opposite sides')


def tangent_matrix(algebra, g, h, points):
    rays = [g] if g == h else [g, h]
    if len(rays) != len(points):
        raise ValueError('Wrong number of differentials')
    algebra.cache = {ray: point_of(algebra, ray, vals) for ray, vals in zip(rays, points)}
    matrix, width = algebra.emat(g, h)
    if not width:
        return None, 0
    lifted = matrix.copy()
    lifted[lifted > engine.PR // 2] -= engine.PR
    return lifted, width


def independent_rows(matrix, prime):
    if LOOPLESS_FLINT is not None and prime != 2:
        transposed = matrix.T
        reduced, rank = LOOPLESS_FLINT.nmod_mat(*transposed.shape,(transposed % prime).ravel().tolist(),prime).rref()
        if rank < transposed.shape[0]:
            return []
        rows = []
        j = 0
        for i in range(rank):
            while j < transposed.shape[1] and not reduced[i,j]:
                j += 1
            rows.append(j)
            j += 1
        return rows
    if prime != 2:
        return pivots_mod(matrix.T.tolist(), len(matrix), prime)
    pivots = {}
    rows = []
    for i, row in enumerate(matrix):
        value = int.from_bytes(np.packbits(row % 2, bitorder='little').tobytes(), 'little')
        while value:
            bit = value & -value
            if bit not in pivots:
                pivots[bit] = value
                rows.append(i)
                break
            value ^= pivots[bit]
        if len(rows) == matrix.shape[1]:
            break
    return rows


def minor_value(matrix, rows):
    if LOOPLESS_FLINT is not None:
        square = matrix[rows]
        if len(square) < 96:
            return abs(int(LOOPLESS_FLINT.fmpz_mat(square.tolist()).det()))
        # A perfect matching puts nonzero entries on the diagonal. Strong components
        # of the permuted pattern then give block triangular factors of the determinant.
        from scipy.sparse import csr_matrix
        from scipy.sparse.csgraph import connected_components, maximum_bipartite_matching
        graph = csr_matrix(square)
        matching = maximum_bipartite_matching(graph, perm_type='column')
        if np.any(matching < 0):
            return 0
        _, labels = connected_components(graph[:,matching], directed=True, connection='strong')
        order = np.argsort(labels, kind='stable')
        blocks = np.split(order, np.flatnonzero(np.diff(labels[order])) + 1)
        value = 1
        for indices in blocks:
            if len(indices) == 1:
                value *= abs(int(square[indices[0], matching[indices[0]]]))
            else:
                block = square[np.ix_(indices, matching[indices])]
                value *= abs(int(LOOPLESS_FLINT.fmpz_mat(block.tolist()).det()))
        return value
    from sympy import ZZ
    from sympy.polys.matrices import DomainMatrix
    return abs(int(DomainMatrix.from_list(matrix[rows].tolist(), ZZ).det()))


def integral_minors(algebra, g, h, seed, *, allow_extension=False):
    rng = Random(seed)
    rays = [g] if g == h else [g, h]
    sizes = [layout(algebra, ray)[1] for ray in rays]
    divisor = 0
    minors = []
    for trial in range(40 if allow_extension else 1000):
        if trial % 5 == 4:
            points = [[rng.randint(-1, 1) for _ in range(size)] for size in sizes]
        else:
            density = (0.5, 0.7, 0.85)[trial % 3]
            points = [[int(rng.random() < density) for _ in range(size)] for size in sizes]
        matrix, width = tangent_matrix(algebra, g, h, points)
        if width == 0:
            return []
        prime = next((q for q in range(2, min(divisor, 64) + 1) if divisor % q == 0), 2)
        rows = independent_rows(matrix, prime)
        if len(rows) != width:
            continue
        det = minor_value(matrix, rows)
        new_divisor = gcd(divisor, det)
        if divisor == 0 or new_divisor < divisor:
            minors.append([points, rows, det])
            divisor = new_divisor
        if divisor == 1:
            return minors
    if allow_extension:
        return supplement_integral_minors(algebra,g,h,seed)
    raise ValueError(f'Integral certificate search failed at {g}, {h}')


def pairs_for(cones):
    return sorted({pair for cone in cones for pair in product(cone, repeat=2)})


def classify(job):
    ident, words = job
    algebra = algebra_from_words(words)
    record = {'id': ident, 'words': words, 'qpa_version': version('qpa-rust')}
    result = engine.classify(algebra)
    if result['status'] == 'E-infinite':
        weight = result['witness']
        proof = certify(algebra, tuple(weight), PENCIL_SEED)
        if not proof['ok'] or proof['method'] not in ('orbit', 'pencil'):
            raise ValueError('Missing-weight certificate failed')
        return record | {'classification': 'E-infinite', 'weight': weight, 'proof': proof}
    if result['status'] != 'finite':
        raise ValueError(f'Unresolved case {ident}: {result}')
    fan = engine.close_fan(algebra, max_ch=450, K=12, norm_cap=30)
    if not fan['closed']:
        raise ValueError('Incomplete fan search')
    rays = sorted(fan['rays'])
    cones = sorted(tuple(sorted(rays.index(g) for g in cone)) for cone in fan['chamber_list'])
    check_cover(rays, cones)
    proofs = []
    for index, (i, j) in enumerate(pairs_for(cones)):
        seed = 20261127120000 + ident * 10000 + index
        proofs.append(integral_minors(algebra, rays[i], rays[j], seed))
    return record | {'classification': 'brick-finite', 'rays': rays, 'cones': cones, 'minors': proofs}


def verify(job):
    (ident, words), record = job
    if record['id'] != ident or tuple(record['words']) != words:
        raise ValueError('Certificate does not match the enumerated language')
    algebra = algebra_from_words(words)
    if record['classification'] == 'E-infinite':
        proof = certify(algebra, tuple(record['weight']), PENCIL_SEED)
        if not proof['ok'] or proof['method'] not in ('orbit', 'pencil') or proof != record['proof']:
            raise ValueError('Invalid missing-weight proof')
        return record
    if record['classification'] != 'brick-finite':
        raise ValueError('Unknown classification')
    return verify_finite_fan(algebra, record)


def verify_finite_fan(algebra, record):
    rays = [tuple(ray) for ray in record['rays']]
    cones = [tuple(cone) for cone in record['cones']]
    check_cover(rays, cones)
    for (i, j), proofs in zip(pairs_for(cones), record['minors'], strict=True):
        g, h = rays[i], rays[j]
        width = sum(algebra.dim[a, b]*h[a]*(-g[b]) for a in range(3) for b in range(3) if h[a] > 0 > g[b])
        if width == 0 and not proofs:
            continue
        divisor = 0
        quadratic = proofs['quadratic'] if isinstance(proofs,dict) else []
        ordinary = proofs['integer'] if isinstance(proofs,dict) else proofs
        for points, rows, claimed in ordinary:
            for ray, values in zip([g] if g == h else [g, h], points, strict=True):
                if len(values) != layout(algebra, ray)[1] or any(v not in (-1, 0, 1) for v in values):
                    raise ValueError('Invalid differential coefficients')
            matrix, actual_width = tangent_matrix(algebra, g, h, points)
            if actual_width != width or len(set(rows)) != len(rows) or len(rows) != width:
                raise ValueError('Invalid minor dimensions')
            if not all(0 <= k < len(matrix) for k in rows):
                raise ValueError('Invalid minor row index')
            value = minor_value(matrix, rows)
            if value != claimed:
                raise ValueError('Incorrect integer determinant')
            divisor = gcd(divisor, value)
        if quadratic:
            from sympy import isprime
            primes = [q for q,_ in quadratic]
            if divisor < 2 or primes != sorted(set(primes)):
                raise ValueError('Invalid list of residual primes')
            remaining = divisor
            for q in primes:
                if not 2 <= q <= 257 or not isprime(q) or remaining % q:
                    raise ValueError('A purported residual prime is invalid')
                while remaining % q == 0:
                    remaining //= q
            if remaining != 1:
                raise ValueError('The quadratic-field witnesses do not cover the residual primes')
            for q,coefficients in quadratic:
                if len(coefficients)!=2 or not quadratically_extended_points(algebra,g,h,q,coefficients):
                    raise ValueError('A quadratic-field witness is singular')
        elif divisor != 1:
            raise ValueError('The chosen maximal minors do not generate the unit ideal')
    return record


def monomial_census(stratum, argv):
    output = DEFAULT_OUTPUT
    totals = ({'brick-finite': 160, 'E-infinite': 34}, 5854, 20809)
    if stratum == 'simple-scc':
        output = DEFAULT_OUTPUT.with_name('rank-three-monomial-simple-scc.jsonl.gz')
        totals = ({'brick-finite': 54, 'E-infinite': 93}, 1602, 5715)
    parser = argparse.ArgumentParser(description=f'Certify the rank-three monomial {stratum} census.')
    parser.add_argument('--workers', type=int, default=2)
    parser.add_argument('--output', type=Path, default=output)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args(argv)
    generator = Path(__file__).with_name('enumerate_cocenter_one.py')
    generated = subprocess.check_output([sys.executable, str(generator), stratum], text=True)
    languages = [tuple(words) for words in json.loads(generated)]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        if args.verify:
            with gzip.open(args.output, 'rt', encoding='utf-8') as stream:
                jobs = zip(enumerate(languages), map(json.loads, stream), strict=True)
                rows = list(pool.map(verify, jobs))
        else:
            rows = list(pool.map(classify, enumerate(languages)))
    counts = Counter(row['classification'] for row in rows)
    cones = sum(len(row.get('cones', [])) for row in rows)
    pairs = sum(len(row.get('minors', [])) for row in rows)
    if (counts, cones, pairs) != totals:
        raise ValueError('Unexpected census totals')
    if not args.verify:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(dir=args.output.parent, delete=False) as tmp:
            temp_path = Path(tmp.name)
        try:
            with temp_path.open('wb') as raw, gzip.GzipFile(filename='', fileobj=raw, mode='wb', mtime=0,
                    compresslevel=5) as compressed, io.TextIOWrapper(compressed, encoding='utf-8') as stream:
                for row in rows:
                    stream.write(json.dumps(row, separators=(',', ':')) + '\n')
            temp_path.replace(args.output)
        finally:
            temp_path.unlink(missing_ok=True)
    print(f'{len(rows)} languages, {counts["brick-finite"]} finite fans, {cones} cones, '
          f'{pairs} ordered tangent tests, {counts["E-infinite"]} missing-weight certificates')


def verify_loopless_reduction():
    generator = Path(__file__).with_name('enumerate_cocenter_one.py')
    report = json.loads(subprocess.check_output([sys.executable, str(generator), 'loopless-reduction'], text=True))
    proofs = []
    for word, weight in report['witnesses']:
        words = sorted({word[i:j] for i in range(len(word)) for j in range(i+1, len(word)+1)})
        algebra = algebra_from_words(words)
        proof = certify(algebra, tuple(weight), PENCIL_SEED)
        if not proof['ok'] or proof['method'] != 'pencil':
            raise ValueError(f'Missing-weight check failed on the factor algebra of {word}')
        proofs.append(proof)
    print(json.dumps({'witnesses': report['witnesses'], 'proofs': proofs, 'rotation_checks': report['checks'],
                      'word_counts': report['levels'], 'envelope_sizes': sorted(map(len, report['envelopes']))}))



def setup_loopless_arithmetic():
    # Optional faster exact rational and modular ranks for the larger upper algebras.
    import flint
    global LOOPLESS_FLINT
    LOOPLESS_FLINT = flint
    engine.rank_mod = loopless_modular_rank


def loopless_modular_rank(matrix):
    if not matrix.size:
        return 0
    matrix = matrix if matrix.shape[0] <= matrix.shape[1] else matrix.T
    return LOOPLESS_FLINT.nmod_mat(*matrix.shape, matrix.ravel().tolist(), engine.PR).rank()



def rank_over_prime(matrix, prime):
    if prime == 2:
        return len(independent_rows(matrix,2))
    return LOOPLESS_FLINT.nmod_mat(*matrix.shape,(matrix % prime).ravel().tolist(),prime).rank()


def quadratically_extended_points(algebra, g, h, prime, coefficients):
    """Rank after restriction of scalars from F_p[u]/(u²-su-t)."""
    mats = []
    for points in coefficients:
        rays = [g] if g == h else [g,h]
        if len(points) != len(rays):
            raise ValueError('Wrong number of extension-field ray differentials')
        for ray, values in zip(rays,points,strict=True):
            if len(values)!=layout(algebra,ray)[1] or any(not 0<=v<prime for v in values):
                raise ValueError('Invalid extension-field coefficient')
        matrix, width = tangent_matrix(algebra,g,h,points)
        mats.append(matrix % prime)
    if prime == 2:
        s,t = 1,1
    else:
        s=0
        t=next(a for a in range(2,prime) if pow(a,(prime-1)//2,prime)==prime-1)
    base, linear = mats
    restriction = np.block([[base,linear],[t*linear,base+s*linear]]) % prime
    return rank_over_prime(restriction,prime)==2*width


def supplement_integral_minors(algebra,g,h,seed):
    """Certify the remaining primes by explicit points in quadratic finite fields."""
    from sympy import primerange
    rng=Random(seed+72261127)
    lengths=[layout(algebra,r)[1] for r in ([g] if g==h else [g,h])]
    divisor=0
    minors=[]
    for _ in range(200):
        pts=[[rng.randint(-1,1) for _ in range(n)] for n in lengths]
        matrix,width=tangent_matrix(algebra,g,h,pts)
        if not width:
            return []
        rows=independent_rows(matrix,251)
        if len(rows)!=width:
            continue
        det=minor_value(matrix,rows)
        if det and gcd(divisor,det)!=divisor:
            divisor=gcd(divisor,det)
            minors.append([pts,rows,det])
        if divisor==1:
            return minors
        if divisor>1:
            remainder=divisor
            factors=[]
            for prime in primerange(2,258):
                if remainder % prime == 0:
                    factors.append(int(prime))
                    while remainder % prime == 0:
                        remainder //= prime
            if remainder == 1 and len(minors) >= 2:
                break
    if divisor<=1 or remainder!=1:
        raise ValueError(f'Could not isolate small exceptional primes for {g}, {h}')
    extra=[]
    for prime in factors:
        for _ in range(300):
            coefficients=[[[rng.randrange(prime) for _ in range(n)] for n in lengths] for _ in range(2)]
            if quadratically_extended_points(algebra,g,h,prime,coefficients):
                extra.append([prime,coefficients])
                break
        else:
            raise ValueError(f'No quadratic-field point for {g}, {h} in characteristic {prime}')
    return {'integer':minors,'quadratic':extra}


def extended_loopless_model(maximal):
    return maximal in (['0101020101020101','020102010201','201020101020101'],
                       ['01012101012101','0121012101012101','012101210121','210121012101'])


def loopless_case(job):
    index, maximal, weight, record, all_characteristics = job
    words = tuple(sorted(set('012') | {w[i:j] for w in maximal for i in range(len(w)) for j in range(i+1,len(w)+1)}))
    algebra = algebra_from_words(words)
    if record is not None and record['maximal'] != maximal:
        raise ValueError(f'Wrong maximal paths at case {index}')
    if weight is not None:
        proof = certify(algebra, tuple(weight), PENCIL_SEED)
        if not proof['ok'] or proof['method'] not in ('orbit', 'pencil'):
            raise ValueError(f'Invalid missing weight {weight} at case {index}')
        result = {'maximal': maximal, 'weight': weight, 'proof': proof}
        if record is not None and record != result:
            raise ValueError(f'Invalid missing-weight data at case {index}')
        return result

    if record is None:
        fan = engine.close_fan(algebra, max_ch=400, K=10, norm_cap=30)
        if not fan['closed']:
            raise ValueError(f'Incomplete fan on upper algebra {index}')
        rays = sorted(fan['rays'])
        cones = sorted(tuple(sorted(rays.index(g) for g in ch)) for ch in fan['chamber_list'])
    else:
        rays = [tuple(ray) for ray in record['rays']]
        cones = [tuple(cone) for cone in record['cones']]
    check_cover(rays, cones)
    pairs = pairs_for(cones)
    algebra.cache.clear()
    algebra.ecache.clear()
    algebra.rng = np.random.default_rng(202611271730)
    for ray in rays:
        algebra.point(ray)
    if any(algebra.e(rays[i],rays[j]) != 0 for i,j in pairs):
        raise ValueError(f'Nonzero degree-one Hom over the search prime at upper algebra {index}')
    result = {'maximal': maximal, 'rays': rays, 'cones': cones}
    if all_characteristics:
        if record is None:
            result['minors'] = [integral_minors(algebra, rays[i], rays[j], 20261127170000 + 1237*n,
                                                allow_extension=extended_loopless_model(maximal))
                                for n,(i,j) in enumerate(pairs)]
        else:
            adapted = record | {'id':index,'words':words,'classification':'brick-finite'}
            verify(((index, words),adapted))
            result['minors'] = record['minors']
    return result



def self_tangent_traces(algebra, ray):
    """The alternating traces on the three projective tops, in tangent-source row order."""
    signs = ([i for i,g in enumerate(ray) if g>0], [i for i,g in enumerate(ray) if g<0])
    rows = []
    for sign, labels in zip((1,-1),signs):
        for target in labels:
            for source in labels:
                for path in algebra.basis[target,source]:
                    for b in range(abs(ray[target])):
                        for a in range(abs(ray[source])):
                            v = [0,0,0]
                            if target==source and path==('e',source) and a==b:
                                v[source] = sign
                            rows.append(v)
    return np.asarray(rows, dtype=np.int64)


def sharp_dimension_test():
    import flint
    # The alternating trace ranks certify that these actual presilting summands are indecomposable.
    maximal = ['010121012','0121012101212']
    rays = [(-3,-3,7),(-1,-2,4),(0,-2,3)]
    words = sorted({w[i:j] for w in maximal for i in range(len(w)) for j in range(i+1,len(w)+1)})
    algebra = algebra_from_words(words)
    rng = np.random.default_rng(202611271720)
    checks = []
    for ray in rays:
        width = layout(algebra, ray)[1]
        trace = self_tangent_traces(algebra, ray)
        for trial in range(12):
            values = rng.integers(-2,3,size=width).tolist()
            tangent = np.asarray(lift(matrix_at(algebra,ray,point_of(algebra,ray,values))[0]),dtype=np.int64)
            if tangent.shape[0] != trace.shape[0]:
                raise ValueError('Trace row ordering has the wrong size')
            rank = flint.fmpz_mat(tangent.tolist()).rank()
            if rank != width:
                continue
            augmented = np.concatenate((tangent,trace),axis=1)
            rank_trace = flint.fmpz_mat(augmented.tolist()).rank()
            if rank_trace != width+1:
                raise ValueError('The maximal-brick chamber contains a decomposable summand')
            checks.append((list(ray),width,rank_trace,trial))
            break
        else:
            raise ValueError('No rational presilting differential in the trace test')
    return maximal, rays, checks



def realize_dimension_vectors(rows, normals):
    import flint
    upper_models = (
        ('010121012','0121012101212'),
        ('010101','0101020101020101','02010201','201020101020101'),
    )
    choices = {}
    algebras = {}
    for row in rows:
        model = tuple(row['maximal'])
        if model not in upper_models:
            continue
        words = sorted({w[i:j] for w in model for i in range(len(w)) for j in range(i+1,len(w)+1)})
        algebra = algebra_from_words(words)
        algebras[model] = algebra
        for indices in row['cones']:
            cone = tuple(sorted(tuple(row['rays'][i]) for i in indices))
            cost = sum(layout(algebra,g)[1] for g in cone)
            for a,b in combinations(cone,2):
                v = tuple(a[(h+1)%3]*b[(h+2)%3]-a[(h+2)%3]*b[(h+1)%3] for h in range(3))
                if min(v) < 0 < max(v):
                    continue
                normal = tuple(sorted(map(abs,v)))
                choice = (cost, model, cone)
                if normal not in choices or choice < choices[normal]:
                    choices[normal] = choice
    if set(choices) != set(normals):
        raise ValueError('The two upper algebras miss a candidate dimension vector')
    rays = sorted({(model,g) for _,model,cone in choices.values() for g in cone})
    rng = np.random.default_rng(202611271740)
    summary = []
    for model,g in rays:
        algebra = algebras[model]
        width = layout(algebra,g)[1]
        trace = self_tangent_traces(algebra,g)
        for trial in range(50):
            values = rng.integers(-2,3,size=width).tolist()
            if width:
                tangent = np.asarray(lift(matrix_at(algebra,g,point_of(algebra,g,values))[0]),dtype=np.int64)
                if flint.fmpz_mat(tangent.tolist()).rank() != width:
                    continue
            else:
                tangent = np.empty((len(trace),0),dtype=np.int64)
            augmented = np.concatenate((tangent,trace),axis=1)
            if flint.fmpz_mat(augmented.tolist()).rank() != width+1:
                raise ValueError(f'Decomposable ray {g} in a proposed witness chamber')
            summary.append((model,g,width,trial))
            break
        else:
            raise ValueError(f'No presilting trace witness on {g}')
    return summary


def check_loopless_brick_dimensions(rows):
    normals = set()
    longest_compatible_path = 0
    for row in rows:
        if 'cones' not in row:
            continue
        rays = row['rays']
        local_normals = set()
        for cone in row['cones']:
            for i,j in combinations(cone,2):
                a,b = rays[i],rays[j]
                normal = [a[(h+1)%3]*b[(h+2)%3]-a[(h+2)%3]*b[(h+1)%3] for h in range(3)]
                if max(normal)<=0:
                    normal = [-x for x in normal]
                if min(normal)>=0:
                    normals.add(tuple(sorted(normal)))
                    local_normals.add(tuple(normal))
        words = {w[i:j] for w in row['maximal'] for i in range(len(w)) for j in range(i+1,len(w)+1)}
        for w in words:
            profile = tuple(w.count(c) for c in '012')
            if any(all(a<=b for a,b in zip(profile,normal)) for normal in local_normals):
                longest_compatible_path = max(longest_compatible_path,len(w)-1)
    if longest_compatible_path != 16:
        raise ValueError('Unexpected longest path compatible with a brick dimension')
    maximal, sharp_rays, checks = sharp_dimension_test()
    sharp = next(row for row in rows if row['maximal']==maximal)
    cone = sorted(tuple(tuple(g) for g in sharp_rays))
    if not any(sorted(tuple(sharp['rays'][i]) for i in indices)==cone for indices in sharp['cones']):
        raise ValueError('The length-20 chamber is absent')
    if len(normals)!=21 or max(map(sum,normals))!=20 or max(max(v) for v in normals)!=9:
        raise ValueError(f'Unexpected brick-normal bounds: {normals}')
    realized = realize_dimension_vectors(rows,normals)
    if len(realized) != 46:
        raise ValueError('Unexpected number of indecomposable ray checks')
    return sorted(normals), checks


def loopless_census(argv):
    parser = argparse.ArgumentParser(description='Verify the rank-three loopless monomial cover.')
    parser.add_argument('--workers', type=int, default=4)
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--all-characteristics', action='store_true')
    parser.add_argument('--output', type=Path)
    args=parser.parse_args(argv)
    suffix = '-integral' if args.all_characteristics else ''
    output = args.output or DEFAULT_OUTPUT.with_name(f'rank-three-loopless-monomial-cover{suffix}.jsonl.gz')
    generator=Path(__file__).with_name('loopless_cover.py')
    scope=json.loads(subprocess.check_output([sys.executable,str(generator)],text=True))
    cases=[(w,None) for w in scope['finite']]+scope['infinite']
    records=[None]*len(cases)
    if args.verify:
        with gzip.open(output,'rt',encoding='utf-8') as stream:
            records=list(map(json.loads,stream))
    jobs=[(i,w,g,record,args.all_characteristics)
          for i,((w,g),record) in enumerate(zip(cases,records,strict=True))]
    with ProcessPoolExecutor(max_workers=args.workers,initializer=setup_loopless_arithmetic) as pool:
        rows=list(pool.map(loopless_case,jobs))
    if not args.verify:
        output.parent.mkdir(parents=True,exist_ok=True)
        with NamedTemporaryFile(dir=output.parent,delete=False) as tmp:
            temp_path=Path(tmp.name)
        try:
            with temp_path.open('wb') as raw, gzip.GzipFile(filename='',fileobj=raw,mode='wb',mtime=0,
                    compresslevel=5) as compressed, io.TextIOWrapper(compressed,encoding='utf-8') as stream:
                for row in rows:
                    stream.write(json.dumps(row,separators=(',',':'))+'\n')
            temp_path.replace(output)
        finally:
            temp_path.unlink(missing_ok=True)
    normals, traces = check_loopless_brick_dimensions(rows)
    print(f'{len(normals)} unordered nonnegative wall normals; maximum brick dimension 20. '
          f'Augmented trace ranks {[r[2] for r in traces]}.')
    print(f"{len(scope['finite'])} finite upper bounds, {len(scope['infinite'])} missing-weight lower bounds, "
          f"{sum(len(r.get('cones',[])) for r in rows)} cones, "
          f"{sum(len(pairs_for([tuple(c) for c in r['cones']])) for r in rows if 'cones' in r)} ordered tests")



def verify_two_loop_framing():
    """Two missing-pencil tests and exhaustive overlap-free word extensions."""
    import qpa_bridge

    setup_loopless_arithmetic()
    proofs = []
    for word, weight, expected in (
        ('abaaba', (-7, 2), (98, 8)),
        ('abbaabba', (-9, 2), (162, 10)),
    ):
        arrows = [(0, 1), (1, 1), (1, 1)]
        path = (0,) + tuple(1 if letter == 'a' else 2 for letter in word)
        paths = {path[i:j] for i in range(len(path)) for j in range(i + 1, len(path) + 1)}
        zero_paths = qpa_bridge.monomial_relations(arrows, [p for p in paths if len(p) > 1])
        algebra, info = qpa_bridge.build(arrows, [[(1, p)] for p in zero_paths], r=2)
        if info['dim'] != len(paths) + 2:
            raise ValueError(f'Incorrect framed word algebra for {word}')
        proof = pencil(algebra, weight, np.random.default_rng(638292), 0)
        width, degree = expected
        if proof != dict(ok=True, nt=width, c=1, degs=[degree], grid=degree + 1):
            raise ValueError(f'Missing-weight test failed for {word}: {proof}')
        proofs.append(dict(word=word, weight=weight, proof=proof))

    exchange = str.maketrans('ab', 'ba')
    forbidden = {'abaaba', 'abbaabba'}
    forbidden.update(word.translate(exchange) for word in tuple(forbidden))
    words = ['']
    counts = [1]
    while words:
        extensions = []
        for prefix in words:
            for letter in 'ab':
                word = prefix + letter
                # Equal overlapping suffixes of length period+1 give c v c v c.
                overlap = any(word[-(2*period+1):-period] == word[-(period+1):]
                              for period in range(1, (len(word)-1)//2 + 1))
                if not overlap and not any(word.endswith(factor) for factor in forbidden):
                    extensions.append(word)
        words = extensions
        counts.append(len(words))
    if counts != [1,2,4,6,10,14,18,20,22,24,22,20,20,8,2,0]:
        raise ValueError(f'Unexpected counts of framed words: {counts}')
    print(json.dumps(dict(pencils=proofs, word_counts=counts)))


def quintic_parameter_models(kind='one'):
    import qpa_bridge
    from itertools import permutations
    seeds=json.loads(Path(__file__).with_name('loopless_cover_seeds.json').read_text())
    levels=[set('012')]
    for _ in range(5):
        levels.append({w+c for w in levels[-1] for c in '012' if (w[-1]=='0')!=(c=='0')})
    words=set().union(*levels[:5]) | {w for w in levels[5] if w[0]=='0' and w[-1]=='2'}
    p,q,r,s='010102','010202','020102','020202'
    assert words & levels[5] == {p,q,r,s}
    assert [sorted([p,q]),[-2,0,3]] in seeds['infinite']
    upper=[]
    for maxima in seeds['finite']:
        for labels in permutations('012'):
            table=str.maketrans('012',''.join(labels))
            for sign in (1,-1):
                upper.append({w[i:j].translate(table)[::sign] for w in maxima
                              for i in range(len(w)) for j in range(i+1,len(w)+1)})
    tests=[words-{killed} for killed in (p,q)]
    if kind in ('two','opposite'):
        short=set().union(*levels[:5])
        pure=('01010','02020')
        mixed=('01020','02010')
        options=[{u} for u in pure]+[set(mixed)]
        for first in options:
            for second in options:
                if len(first)==len(second)==2:
                    continue
                tests.append(short|{u+'1' for u in first}|{u+'2' for u in second})
        for first in mixed:
            for second in mixed:
                test=short|{first+'1',second+'2'}
                if first==second:
                    killed='0101' if first==mixed[0] else '0202'
                    test={w for w in test if killed not in w}
                tests.append(test)
        words=short|{w for w in levels[5] if w[:5] in mixed}
        q,r='010201','020101'
    if kind=='opposite':
        short=set().union(*levels[:5])
        options=[{'01010'},{'02020'},{'01020','02010'}]
        cases=0
        for other in '12':
            for first in options:
                for second in options:
                    initial={u+'1' for u in first}|{(u+other)[::-1] for u in second}
                    if other=='1' and first==second=={'01010'}:
                        assert initial=={'010101','101010'}
                        continue
                    language=short|initial
                    level=initial
                    for length in range(6,10):
                        level={w+c for w in level for c in '012' if (w[-1]=='0')!=(c=='0') and (w+c)[-6:] in initial}
                        language|=level
                        if not level:
                            break
                    if level:
                        raise ValueError('Unexpected unbounded quintic pattern')
                    if other=='2' and first==second==options[-1]:
                        assert language-short-initial=={'2010201','2020101'}
                        words=language
                        tests.append(language-{'2020101'})
                    else:
                        tests.append(language)
                        cases+=1
        assert cases==16
    for test in tests:
        for sign in (1,-1):
            for top in '012':
                paths={v for w in test for v in [w[::sign]] if v[0]==top and v[-1]!=top}
                if not any(paths<=language for language in upper):
                    raise ValueError('An endpoint-support upper is missing')
    edges=sorted(levels[1])
    arrows=[tuple(map(int,e)) for e in edges]
    def path(word):
        return tuple(edges.index(word[i:i+2]) for i in range(len(word)-1))
    defining=[[(1,h)] for h in qpa_bridge.monomial_relations(arrows,[path(w) for w in sorted(words) if len(w)>2])]
    models=[]
    for coefficient in (1,-1):
        algebra,info=qpa_bridge.build(arrows,defining+[[(1,path(q)),(-coefficient,path(r))]])
        basis=algebra.basis[int(q[-1]),0]
        expected_dim=37 if kind=='opposite' else 36
        if info['dim']!=expected_dim or path(q) not in basis or path(r) in basis:
            raise ValueError('Unexpected quintic pencil basis')
        if kind=='opposite':
            assert path('2010201') in algebra.basis[1,2] and path('2020101') not in algebra.basis[1,2]
        models.append(algebra)
    if models[0].basis!=models[1].basis:
        raise ValueError('The two parameter evaluations use different path bases')
    return models


def linear_pencil_determinant(a,b):
    """Interpolate det(C+tD), with a=C+D and b=C-D."""
    from math import factorial
    flint=LOOPLESS_FLINT
    if np.any((a+b)%2):
        raise ValueError('The pencil does not have integral coefficients')
    c=(a+b)//2
    k=(a-b)//2
    degree=min(np.count_nonzero(np.any(k!=0,axis=0)),np.count_nonzero(np.any(k!=0,axis=1)))
    values=[int(flint.fmpz_mat((c+j*k).tolist()).det()) for j in range(degree+1)]
    value=flint.fmpz_poly()
    basis=flint.fmpz_poly([1])
    for j in range(degree+1):
        coefficient,remainder=divmod(values[0],factorial(j))
        if remainder:
            raise ValueError('Nonintegral forward-difference coefficient')
        value+=coefficient*basis
        basis*=flint.fmpz_poly([-j,1])
        values=[v-u for u,v in zip(values,values[1:])]
    return list(map(int,value))


def quintic_parameter_fan(kind='one'):
    setup_loopless_arithmetic()
    plus,minus=quintic_parameter_models(kind)
    fan=engine.close_fan(plus,max_ch=130,K=10,norm_cap=30)
    if not fan['closed']:
        raise ValueError('Incomplete fan')
    rays=sorted(fan['rays'])
    cones=sorted(tuple(sorted(rays.index(g) for g in cone)) for cone in fan['chamber_list'])
    check_cover(rays,cones)
    pairs=pairs_for(cones)
    expected=(31,58,205) if kind!='one' else (30,56,198)
    if (len(rays),len(cones),len(pairs))!=expected:
        raise ValueError('Unexpected quintic pencil scope')
    proofs=[]
    for index,(i,j) in enumerate(pairs):
        g,h=rays[i],rays[j]
        rng=Random(48101+index)
        divisor=0
        minors=[]
        for trial in range(700):
            differentials=[g] if g==h else [g,h]
            points=[[rng.randrange(-1,2) for _ in range(layout(plus,ray)[1])] for ray in differentials]
            a,width=tangent_matrix(plus,g,h,points)
            b,_=tangent_matrix(minus,g,h,points)
            if not width:
                break
            prime=next((p for p in (2,3,5,7,11,13,17,19) if divisor%p==0),2)
            common=np.flatnonzero(np.all(a==b,axis=1))
            indices=independent_rows(a[common],prime)
            if len(indices)==width:
                rows=common[indices]
            elif trial<5:
                continue
            else:
                indices=independent_rows(a,prime)
                if len(indices)!=width:
                    continue
                rows=np.array(indices)
            polynomial=linear_pencil_determinant(a[rows],b[rows])
            nonzero=[v for v in polynomial if v]
            if len(nonzero)!=1:
                continue
            new_divisor=gcd(divisor,abs(nonzero[0]))
            if new_divisor!=divisor:
                minors.append([points,rows.tolist(),polynomial])
                divisor=new_divisor
            if divisor==1:
                break
        else:
            raise ValueError('No uniform integer monomial minor certificate')
        proofs.append(minors)
    print(json.dumps(dict(rays=rays,cones=cones,minors=proofs),separators=(',',':')),end='')


def binary_span(vectors):
    span={0}
    for vector in vectors:
        span|={value^vector for value in span}
    return frozenset(span)


def binary_basis(space):
    basis=[]
    span={0}
    for vector in sorted(space):
        if vector not in span:
            basis.append(vector)
            span|={value^vector for value in span}
    return basis


def binary_sixth_cases():
    spaces=[frozenset({0})]
    for space in spaces:
        for v in sorted(set(range(1,16))-space):
            larger=frozenset(space|{w^v for w in space})
            if larger not in spaces:
                spaces.append(larger)
    spaces.sort(key=lambda space:(len(space),sorted(space)))
    assert len(spaces)==67
    above=[{j for j,larger in enumerate(spaces) if space<larger and len(larger)==2*len(space)}
           for space in spaces]
    def exchange(index):
        def reverse(v):
            return sum(1<<(3-j) for j in range(4) if v&(1<<j))
        return spaces.index(frozenset(map(reverse,spaces[index])))
    labels=('01010','01020','02010','02020')
    jobs=set()
    counts=[]
    for cuts in range(4):
        killed=tuple(w for j,w in enumerate(('0101','0202')) if cuts&(1<<j))
        blocks=[[i for i,space in enumerate(spaces)
                 if all(not any(w in labels[j]+end for w in killed)
                        for v in space for j in range(4) if v&(1<<j))] for end in '12']
        allowed=set()
        for i,j in product(*blocks):
            a,b=spaces[i],spaces[j]
            if {4,8}<=a or {1,2}<=b:
                continue
            if not cuts&1 and 2 in a and 2 in b or not cuts&2 and 4 in a and 4 in b:
                continue
            if {1,8}<=a and {1,8}<=b or {3,12}<=a and {3,12}<=b:
                continue
            allowed.add((i,j))
        maxima=[(i,j) for i,j in allowed if not any((k,j) in allowed for k in above[i])
                and not any((i,k) in allowed for k in above[j])]
        counts.append((len(allowed),len(maxima)))
        for i,j in maxima:
            swapcuts=2*(cuts&1)+(cuts>>1)
            jobs.add(min((cuts,i,j),(swapcuts,exchange(j),exchange(i))))
    if counts!=[(3527,92),(80,1),(80,1),(4,1)] or len(jobs)!=51:
        raise ValueError('Unexpected binary endpoint-lattice coverage')
    return spaces,sorted(jobs)


def binary_sixth_algebra(spaces,job,*,prime=None,new_lower=False):
    import qpa_bridge
    cuts,i,j=job
    killed=tuple(w for n,w in enumerate(('0101','0202')) if cuts&(1<<n))
    levels=[set('012')]
    for _ in range(4):
        levels.append({w+c for w in levels[-1] for c in '012' if (w[-1]=='0')!=(c=='0')})
    short={w for w in set.union(*levels) if not any(p in w for p in killed)}
    blocks=('01010','01020','02010','02020')
    words=short | {u+end for u in blocks for end in '12' if all(p not in u+end for p in killed)}
    edges=sorted(levels[1])
    arrows=[tuple(map(int,e)) for e in edges]
    def path(w):
        return tuple(edges.index(w[n:n+2]) for n in range(len(w)-1))
    relations=[[(1,h)] for h in qpa_bridge.monomial_relations(arrows,[path(w) for w in sorted(words) if len(w)>2])]
    if new_lower:
        for end in '12':
            for a,b in ((0,1),(2,3)):
                relations.append([(1,path(blocks[a]+end)),(-1,path(blocks[b]+end))])
        dimension=37
    else:
        for end,space in zip('12',(spaces[i],spaces[j]),strict=True):
            rows=binary_basis(v for v in range(16) if all((u&v).bit_count()%2==0 for u in space))
            for n,vector in enumerate(rows):
                pivot=vector.bit_length()-1
                for k in range(n+1,len(rows)):
                    if rows[k]&(1<<pivot):
                        rows[k]^=vector
            for row in rows:
                relation=[(1,path(w+end)) for n,w in enumerate(blocks) if row&(1<<n) and w+end in words]
                if relation:
                    relations.append(relation)
        dimension=len(short)+len(binary_basis(spaces[i]))+len(binary_basis(spaces[j]))
    algebra,info=qpa_bridge.build(arrows,relations,characteristic=prime)
    if info['dim']!=dimension:
        raise ValueError('QPA radical-layer dimension mismatch')
    return algebra


def binary_sixth_case(args):
    index,job,spaces,record=args
    search=binary_sixth_algebra(spaces,job)
    model=binary_sixth_algebra(spaces,job,prime=2)
    if model.basis!=search.basis or any(
            np.any((np.where(m>engine.PR//2,m-engine.PR,m)%2)!=model.M[k]) for k,m in search.M.items()):
        raise ValueError('Prime-field QPA bases or binary products disagree')
    if record is None:
        fan=engine.close_fan(search,max_ch=350,K=10,norm_cap=30)
        if not fan['closed']:
            raise ValueError('Binary upper fan discovery failed')
        rays=sorted(fan['rays'])
        cones=sorted(tuple(sorted(rays.index(g) for g in chamber)) for chamber in fan['chamber_list'])
    else:
        if tuple(record['case'])!=job:
            raise ValueError('Wrong binary upper in the record')
        rays=[tuple(r) for r in record['rays']]
        cones=[tuple(c) for c in record['cones']]
    check_cover(rays,cones)
    pairs=pairs_for(cones)
    if record is not None and len(pairs)!=len(record['trials']):
        raise ValueError('Wrong binary tangent certificate count')
    trials=[]
    for n,(i,j) in enumerate(pairs):
        g,h=rays[i],rays[j]
        lengths=[layout(model,ray)[1] for ray in ([g] if g==h else [g,h])]
        attempts=range(150) if record is None else [record['trials'][n]]
        for trial in attempts:
            if not 0<=trial<150:
                raise ValueError('Bad quadratic-field evaluation index')
            rng=Random(20261127190000+10000*index+53*n+4937*trial)
            pts=[[[rng.randrange(2) for _ in range(size)] for size in lengths] for _ in range(2)]
            if not tangent_matrix(model,g,h,pts[0])[1] or quadratically_extended_points(model,g,h,2,pts):
                trials.append(trial)
                break
        else:
            raise ValueError('No surjective specialization over the quadratic extension')
    return dict(case=job,rays=rays,cones=cones,trials=trials)


def binary_sixth_census(argv):
    parser=argparse.ArgumentParser(description='Certify all binary doubled-line algebras with radical sixth power zero.')
    parser.add_argument('--workers',type=int,default=4)
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--output',type=Path,default=DEFAULT_OUTPUT.with_name('rank-three-binary-radical-six.json'))
    args=parser.parse_args(argv)
    spaces,jobs=binary_sixth_cases()
    setup_loopless_arithmetic()
    lower=binary_sixth_algebra(spaces,(0,0,0),new_lower=True)
    proof=certify(lower,(-3,2,2),PENCIL_SEED)
    if not proof['ok'] or proof['method']!='pencil' or (proof['nt'],proof['c'],proof['grid'])!=(60,1,5):
        raise ValueError('The sixth binary lower certificate failed')
    records=json.loads(args.output.read_text()) if args.verify else [None]*len(jobs)
    if len(records)!=len(jobs):
        raise ValueError('Wrong number of binary upper records')
    tasks=[(n,job,spaces,records[n]) for n,job in enumerate(jobs)]
    with ProcessPoolExecutor(max_workers=args.workers,initializer=setup_loopless_arithmetic) as pool:
        rows=list(pool.map(binary_sixth_case,tasks))
    totals=(sum(len(r['cones']) for r in rows),sum(len(r['trials']) for r in rows))
    if totals!=(3366,11883):
        raise ValueError('Unexpected binary fan scope')
    if not args.verify:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        with NamedTemporaryFile(mode='w',dir=args.output.parent,encoding='utf-8',delete=False) as stream:
            json.dump(rows,stream,separators=(',',':'))
            temp_path=Path(stream.name)
        temp_path.replace(args.output)
    print(f'51 binary upper algebras, {totals[0]} chambers, {totals[1]} tangent tests; missing lower {proof}')


def arm_graded_patterns():
    """Cover arbitrary mixed slopes by the five maximal products (slope variables are independent)."""
    from itertools import permutations
    choices=[frozenset(),frozenset('q'),frozenset('r'),frozenset('d'),frozenset('qrd')]
    types=[m|frozenset(k for k,flag in zip('ps',bits) if flag) for m in choices for bits in product((0,1),repeat=2)]
    swap=str.maketrans('pqrs','srqp')
    def swapped(space):
        return frozenset(''.join(space).translate(swap))
    def coord(space):
        return space-frozenset('d')
    def support(space):
        return coord(space)|(frozenset('qr') if 'd' in space else frozenset())
    labels=dict(p='01010',q='01020',r='02010',s='02020')
    short=set('012')
    level=short
    for _ in range(4):
        level={w+c for w in level for c in '012' if (w[-1]=='0')!=(c=='0')}
        short=short|level
    seeds=json.loads(Path(__file__).with_name('loopless_cover_seeds.json').read_text())
    uppers=[{w[i:j].translate(str.maketrans('012',''.join(permutation)))[::sign] for w in maxima
             for i in range(len(w)) for j in range(i+1,len(w)+1)}
            for maxima in seeds['finite'] for permutation in permutations('012') for sign in (1,-1)]
    cases=[]
    def compare(a,b):
        return tuple(sorted(a)),tuple(sorted(b))
    def canonical(a,b):
        return min(compare(a,b),compare(swapped(b),swapped(a)))
    for cuts in range(4):
        killed=[w for bit,w in enumerate(('0101','0202')) if cuts&(1<<bit)]
        spaces=[[space for space in types if all(c not in labels[key]+end for key in support(space) for c in killed)]
                for end in '12']
        allowed=set()
        for a,b in product(*spaces):
            if {'r','s'}<=coord(a) or {'p','q'}<=coord(b):
                continue
            if not cuts&1 and 'q' in a&b or not cuts&2 and 'r' in a&b:
                continue
            if {'p','s'}<=a&b:
                continue
            allowed.add((a,b))
        maxima=[(a,b) for a,b in allowed if not any((a,b)!=(u,v) and a<=u and b<=v for u,v in allowed)]
        for a,b in maxima:
            if any('d' in space and len(space&frozenset('qrd'))==1 for space in (a,b)):
                assert cuts==0
                cases.append(canonical(a,b))
                continue
            language={w for w in short if all(c not in w for c in killed)}
            language|={labels[t]+e for e,space in zip('12',(a,b)) for t in coord(space)}
            for sign in (1,-1):
                for top in '012':
                    words={v for w in language for v in [w[::sign]] if v[0]==top and v[-1]!=top}
                    if not any(words<=upper for upper in uppers):
                        raise ValueError('An arm-graded monomial upper escaped')
    actual={
        canonical(frozenset('pqrd'),frozenset('pds')),
        canonical(frozenset('ds'),frozenset('pds')),
        canonical(frozenset('pd'),frozenset('prs')),
        canonical(frozenset('qs'),frozenset('pds')),
        canonical(frozenset('ds'),frozenset('prs')),
    }
    if set(cases)!=actual:
        raise ValueError('Unexpected list of continuous arm-graded maximal types')


def arm_graded_models(kind):
    import qpa_bridge
    words=set('012')
    level=words
    for _ in range(4):
        level={w+c for w in level for c in '012' if (w[-1]=='0')!=(c=='0')}
        words=words|level
    edges=sorted(w for w in words if len(w)==2)
    def path(w):
        return tuple(edges.index(w[i:i+2]) for i in range(len(w)-1))
    cuts,choices=[
        ({'020201'},[(None,i) for i in (1,-1)]),
        ({'010101'},[(1,1),(-1,1),(1,-1)]),
        ({'020201','010202'},[(i,None) for i in (1,-1)]),
        ({'010101','020101'},[(None,i) for i in (1,-1)]),
        ({'010101','010202'},[(i,None) for i in (1,-1)]),
    ][kind]
    words|={u+end for u in ('01010','01020','02010','02020') for end in '12' if u+end not in cuts}
    arrows=[tuple(map(int,e)) for e in edges]
    defining=[[(1,p)] for p in qpa_bridge.monomial_relations(arrows,[path(w) for w in sorted(words) if len(w)>2])]
    models=[]
    for coefficients in choices:
        relations=list(defining)
        for e,v in zip('12',coefficients):
            if v is not None:
                relations.append([(1,path('01020'+e)),(-v,path('02010'+e))])
        alg,info=qpa_bridge.build(arrows,relations)
        if info['dim']!=len(words)-sum(v is not None for v in coefficients):
            raise ValueError('Wrong parameter-model dimension')
        for e,v in zip('12',coefficients):
            if v is not None:
                basis=alg.basis[int(e),0]
                if path('01020'+e) not in basis or path('02010'+e) in basis:
                    raise ValueError('Unexpected normal path for a mixed slope')
        models.append(alg)
    if any(a.basis!=models[0].basis for a in models):
        raise ValueError('Slope evaluation bases differ')
    return models


def two_slope_monomial(a,b,c):
    """Return the monomial determinant of a+t*b+s*c, or None."""
    def det(m):
        return int(LOOPLESS_FLINT.fmpz_mat(m.tolist()).det())
    def degree(m):
        return min(np.count_nonzero(np.any(m,axis=0)),np.count_nonzero(np.any(m,axis=1)))
    dt,ds=degree(b),degree(c)
    coeff=det(a+b+c)
    if not coeff:
        return None
    if not dt and not ds:
        return (0,0,coeff)
    n,rem=divmod(det(a+2*b+3*c),coeff)
    if rem or n<=0:
        return None
    exps=[]
    for prime in (2,3):
        exp=0
        while n%prime==0:
            n//=prime
            exp+=1
        exps.append(exp)
    i,j=exps
    if n!=1 or i>dt or j>ds:
        return None
    for t,s in product(range(dt+1) if dt else (1,),range(ds+1) if ds else (1,)):
        if det(a+t*b+s*c)!=coeff*t**i*s**j:
            return None
    return (i,j,coeff)


def arm_graded_case(job):
    kind,record=job
    models=arm_graded_models(kind)
    model=models[0]
    if record is None:
        fan=engine.close_fan(model,max_ch=180,K=10,norm_cap=35)
        if not fan['closed']:
            raise ValueError('Incomplete arm-graded upper fan')
        rays=sorted(fan['rays'])
        cones=sorted(tuple(sorted(rays.index(v) for v in con)) for con in fan['chamber_list'])
    else:
        rays=[tuple(ray) for ray in record['rays']]
        cones=[tuple(c) for c in record['cones']]
    check_cover(rays,cones)
    if len(cones)!=(74,72,68,72,72)[kind]:
        raise ValueError('Unexpected arm-graded fan size')
    pairs=pairs_for(cones)
    data=None if record is None else record['proofs']
    if data is not None and len(pairs)!=len(data):
        raise ValueError('Wrong parameter pair count')
    proofs=[]
    for idx,(i,j) in enumerate(pairs):
        g,h=rays[i],rays[j]
        lens=[layout(model,ray)[1] for ray in ([g] if g==h else [g,h])]
        rng=Random(1810117+idx)
        minors=[]
        divisor=0
        width=sum(model.dim[x,y]*h[x]*(-g[y]) for x in range(3) for y in range(3) if h[x]>0>g[y])
        if not width:
            if data is not None and data[idx]:
                raise ValueError('Spurious certificate on an empty target')
            proofs.append(minors)
            continue
        for trial in range(450 if data is None else len(data[idx])):
            pts=[[rng.choice((-1,0,1)) for _ in range(size)] for size in lens] if data is None else data[idx][trial][0]
            if len(pts)!=len(lens) or any(len(v)!=n or any(x not in (-1,0,1) for x in v) for n,v in zip(lens,pts)):
                raise ValueError('Invalid parameter specialization')
            a,w=tangent_matrix(model,g,h,pts)
            b=tangent_matrix(models[1],g,h,pts)[0]
            c=tangent_matrix(models[2],g,h,pts)[0] if kind==1 else a
            if w!=width or np.any((a-b)%2) or np.any((a-c)%2):
                raise ValueError('Invalid integer two-slope tangent pencil')
            b=(a-b)//2
            c=(a-c)//2
            if data is not None:
                ix=data[idx][trial][1]
                if len(ix)!=w or len(set(ix))!=w or any(k<0 or k>=len(a) for k in ix):
                    raise ValueError('Invalid minor rows')
                rowlists=[np.array(ix)]
            else:
                prime=next((p for p in (2,3,5,7,11,13,17,19) if divisor%p==0),2)
                groups=[np.flatnonzero(np.all((b==0)&(c==0),axis=1))]
                if trial>=3 and kind==1:
                    groups.extend(np.flatnonzero(np.all(m==0,axis=1)) for m in (b,c))
                if trial>=6:
                    groups.append(np.arange(len(a)))
                rowlists=[]
                for group in groups:
                    chosen=independent_rows(a[group],prime)
                    if len(chosen)==w:
                        rowlists.append(group[chosen])
            for rows in rowlists:
                value=two_slope_monomial((a-b-c)[rows],b[rows],c[rows])
                if data is not None and (value is None or list(value)!=data[idx][trial][2]):
                    raise ValueError('Incorrect parameter monomial determinant')
                if value is None:
                    continue
                current=gcd(divisor,abs(value[2]))
                if current!=divisor:
                    minors.append([pts,rows.tolist(),value])
                    divisor=current
                if divisor==1:
                    break
            if divisor==1:
                break
        if divisor!=1:
            raise ValueError('The Laurent monomial minor coefficients do not generate one')
        proofs.append(minors)
    return dict(rays=rays,cones=cones,proofs=proofs)


def arm_graded_census(argv):
    parser=argparse.ArgumentParser(description='Certify fifth-layer doubled-line algebras graded by arm counts.')
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--workers',type=int,default=4)
    parser.add_argument('--output',type=Path,default=DEFAULT_OUTPUT.with_name('rank-three-quintic-arm-grading.json.gz'))
    args=parser.parse_args(argv)
    arm_graded_patterns()
    records=[None]*5
    if args.verify:
        with gzip.open(args.output,'rt',encoding='utf-8') as stream:
            records=json.load(stream)
    if len(records)!=5:
        raise ValueError('Wrong number of arm-graded model records')
    with ProcessPoolExecutor(max_workers=args.workers,initializer=setup_loopless_arithmetic) as pool:
        rows=list(pool.map(arm_graded_case,enumerate(records)))
    if not args.verify:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        with NamedTemporaryFile(dir=args.output.parent,delete=False) as tmp:
            temp_path=Path(tmp.name)
        try:
            with temp_path.open('wb') as raw,gzip.GzipFile(filename='',fileobj=raw,mode='wb',mtime=0,compresslevel=5) as compressed,io.TextIOWrapper(compressed,encoding='utf-8') as stream:
                json.dump(rows,stream,separators=(',',':'))
            temp_path.replace(args.output)
        finally:
            temp_path.unlink(missing_ok=True)
    print('5 upper families,',sum(len(r['cones']) for r in rows),'chambers,',
          sum(len(r['proofs']) for r in rows),'ordered tangent tests')


def loopless_depth_pencils():
    setup_loopless_arithmetic()
    report = []
    for word, weight, dimension, width, grid in (
            ('0101020101020102', (-1,0,2), 78, 22, 3),
            ('0101210101210121', (-3,1,2), 82, 87, 7)):
        words = sorted({word[i:j] for i in range(len(word))
                        for j in range(i+1, min(i+14,len(word))+1)})
        algebra = algebra_from_words(words)
        proof = certify(algebra,weight,PENCIL_SEED)
        if len(words) != dimension or not proof['ok'] or proof['method'] != 'pencil' or (
                proof['nt'], proof['c'], proof['grid']) != (width,1,grid):
            raise ValueError('Truncated period obstruction failed')
        report.append(dict(word=word,degree=14,dimension=dimension,weight=weight,proof=proof))
    print(json.dumps(report,indent=2))


def socle_jobs(seeds):
    """Enumerate coordinate and diagonal lines in each endpoint socle space."""
    from itertools import permutations
    translations = [str.maketrans('012', ''.join(p)) for p in permutations('012')]
    def factors(w):
        return {w[i:j] for i in range(len(w)) for j in range(i+1, len(w)+1)}
    uppers = [{v.translate(t)[::d] for w in maxima for v in factors(w)}
              for maxima in seeds['finite'] for t in translations for d in (1, -1)]
    cert_jobs = []
    inclusions = 0
    for i, (maxima, _) in enumerate(seeds['infinite']):
        words = set('012').union(*(factors(w) for w in maxima))
        groups = defaultdict(list)
        for w in maxima:
            groups[w[0], w[-1]].append(w)
            if any(words - {w} <= upper for upper in uppers):
                inclusions += 1
            else:
                cert_jobs.append((i, maxima, [w]))
        for group in groups.values():
            if len(group) > 2:
                raise ValueError('Endpoint socle has dimension greater than two')
            if len(group) == 2:
                left, right = group
                count = Counter(zip(left,left[1:]))
                count.subtract(zip(right,right[1:]))
                if not any(count.values()):
                    raise ValueError('Arrow scaling cannot normalize this coefficient')
                cert_jobs.append((i, maxima, group))
    return cert_jobs, inclusions


def socle_case(job):
    (index, maxima, cut), record = job
    words = set('012').union(*(set(w[i:j] for i in range(len(w)) for j in range(i+1,len(w)+1)) for w in maxima))
    if len(cut) == 1:
        words.remove(cut[0])
    algebra = algebra_from_words(sorted(words), cut if len(cut) == 2 else None)
    label = {'lower': index, 'cut': cut}
    if record is not None:
        if any(record[k] != v for k,v in label.items()):
            raise ValueError('Socle line does not match its record')
        verify_finite_fan(algebra, record)
        return record
    fan = engine.close_fan(algebra, max_ch=400, K=10, norm_cap=30)
    if not fan['closed']:
        raise ValueError(f'Fan does not close at {label}')
    rays = sorted(fan['rays'])
    cones = sorted(tuple(sorted(rays.index(g) for g in ch)) for ch in fan['chamber_list'])
    check_cover(rays, cones)
    minors = [integral_minors(algebra,rays[i],rays[j],20261127181600+1237*n,allow_extension=True)
              for n,(i,j) in enumerate(pairs_for(cones))]
    return label | {'rays':rays,'cones':cones,'minors':minors}


def socle_lower_census(argv):
    parser = argparse.ArgumentParser(description='Prove all proper quotients of the eleven lower algebras brick-finite.')
    parser.add_argument('--workers',type=int,default=4)
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--output',type=Path,default=DEFAULT_OUTPUT.with_name('rank-three-loopless-lower-socle.jsonl.gz'))
    args=parser.parse_args(argv)
    jobs, inclusions = socle_jobs(json.loads(Path(__file__).with_name('loopless_cover_seeds.json').read_text()))
    records = [None]*len(jobs)
    if args.verify:
        with gzip.open(args.output,'rt',encoding='utf-8') as stream:
            records=list(map(json.loads,stream))
    with ProcessPoolExecutor(max_workers=args.workers,initializer=setup_loopless_arithmetic) as pool:
        rows=list(pool.map(socle_case,zip(jobs,records,strict=True)))
    if not args.verify:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        with NamedTemporaryFile(dir=args.output.parent,delete=False) as tmp:
            temp_path=Path(tmp.name)
        try:
            with temp_path.open('wb') as raw, gzip.GzipFile(filename='',fileobj=raw,mode='wb',mtime=0,compresslevel=5) as compressed, io.TextIOWrapper(compressed,encoding='utf-8') as stream:
                for row in rows:
                    stream.write(json.dumps(row,separators=(',',':'))+'\n')
            temp_path.replace(args.output)
        finally:
            temp_path.unlink(missing_ok=True)
    print(f"{inclusions} coordinate lines covered by earlier uppers; {len(rows)} new fans; "
          f"{sum(len(r['cones']) for r in rows)} cones; "
          f"{sum(len(r['minors']) for r in rows)} ordered tangent tests")


if __name__ == '__main__':
    if sys.argv[1:2] == ['quintic-opposite-lines']:
        quintic_parameter_fan('opposite')
        sys.exit(0)
    if sys.argv[1:2] == ['quintic-two-lines']:
        quintic_parameter_fan('two')
        sys.exit(0)
    if sys.argv[1:2] == ['quintic-one-block']:
        quintic_parameter_fan()
        sys.exit(0)
    if sys.argv[1:2] == ['binary-radical-six']:
        binary_sixth_census(sys.argv[2:])
        sys.exit(0)
    if sys.argv[1:2] == ['quintic-arm-grading']:
        arm_graded_census(sys.argv[2:])
        sys.exit(0)
    if sys.argv[1:2] == ['loopless-depth-pencils']:
        loopless_depth_pencils()
        sys.exit(0)
    if sys.argv[1:2] == ['loopless-lower-socle']:
        socle_lower_census(sys.argv[2:])
        sys.exit(0)
    if sys.argv[1] == 'two-loop-framing':
        verify_two_loop_framing()
        sys.exit(0)
    if sys.argv[1] == 'loop-excursions':
        setup_loopless_arithmetic()
        generator = Path(__file__).with_name('enumerate_cocenter_one.py')
        report = json.loads(subprocess.check_output([sys.executable, str(generator), 'loop-excursions'], text=True))
        proofs = []
        for word, weight in report['witnesses']:
            paths = {word[i:j] for i in range(len(word)) for j in range(i+1, len(word)+1)}
            algebra = algebra_from_words(sorted(set('012') | paths))
            proof = certify(algebra, tuple(weight), PENCIL_SEED)
            if not proof['ok'] or proof['method'] != 'pencil':
                raise ValueError(f'Missing-weight check failed for {word}')
            proofs.append(proof)
        print(json.dumps(report | {'proofs': proofs}))
        sys.exit(0)
    if sys.argv[1] == 'loopless-cover':
        loopless_census(sys.argv[2:])
        sys.exit(0)
    if sys.argv[1] == 'loopless-reduction':
        verify_loopless_reduction()
        sys.exit(0)
    if sys.argv[1] in ('cocenter-one', 'simple-scc'):
        monomial_census(sys.argv[1], sys.argv[2:])
        sys.exit(0)
    if sys.argv[1] == 'selftest':
        selftest()
        sys.exit(0)
    NP = int(sys.argv[1])
    files = sys.argv[2:]
    if files[0] == '--bases':
        BASES = [json.loads(l) for l in open(files[1])]
        files = files[2:]
    failed = 0
    for fn in files:
        t0 = time.time()
        rows = []
        with open(fn) as fh:
            for n, l in enumerate(fh):
                r = json.loads(l)
                if r.get('status') == 'E-infinite':
                    rows.append((n, r))
        out = os.path.join(os.path.dirname(fn), 'cert_' + os.path.basename(fn))
        stat = collections.Counter()
        grid = 0
        with Pool(NP) as pool, open(out, 'w') as fo:
            fo.write(json.dumps(dict(source=os.path.basename(fn), entry=ENTRY, prime=engine.PR)) + '\n')
            for n, res in pool.imap_unordered(work, rows, chunksize=32):
                res['line'] = n
                fo.write(json.dumps(res) + '\n')
                if not res['ok']:
                    failed += 1
                    stat['FAILED'] += 1
                    print('FAILED', fn, json.dumps(res), flush=True)
                    continue
                stat[res['method']] += 1
                stat['corank %d' % res['c'] if 'c' in res else 'corank -'] += 1
                grid = max(grid, res.get('grid', 0))
        print('%s: uncovered weights %d | %s | largest grid %d | %.0f s' % (
            os.path.basename(fn), len(rows), dict(sorted(stat.items())), grid, time.time() - t0), flush=True)
    sys.exit(1 if failed else 0)
