import importlib.util, itertools, json, sys
spec = importlib.util.spec_from_file_location(
    "vt", "experiments/phantom-counterexample/verify_three_term_minimal_patterns.py")
vt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vt)
import qpa
f = vt.field
P = vt.PRIME

# Split form of skew-gentle host: Q: 1->2->3->4, Sp={1,4}, I={ab}
# vertices: 1:1+, 2:1-, 3:2, 4:3, 5:4+, 6:4-
qv = qpa.Quiver.indexed(5, [(1, 3, 'app'), (1, 4, 'apm'), (2, 3, 'amp'), (2, 4, 'amm'),
                            (3, 5, 'bp'), (4, 5, 'bm'),
                            (5, 1, 'cp'), (5, 2, 'cm')])
pa = qpa.PathAlgebra(f, qv)
app, apm, amp, amm, bp, bm, cp, cm = (pa.generator(x) for x in
    ('app', 'apm', 'amp', 'amm', 'bp', 'bm', 'cp', 'cm'))
A = pa.quotient([app * bp + apm * bm, amp * bp + amm * bm,
                 bp * cp, bp * cm, bm * cp, bm * cm,
                 cp * app + cm * amp, cp * apm + cm * amm])
projs = list(A.indecomposable_projectives())
NAME = {0: 'P1+', 1: 'P1-', 2: 'P2+', 3: 'P2-', 4: 'P3'}
print('proj dims:', [p.dimension() if callable(getattr(p,'dimension',None)) else '?' for p in projs], flush=True)

def build(sel):
    mods = [projs[i] for i in sel]
    return mods[0] if len(mods) == 1 else qpa.MatrixModule.direct_sum(mods)

def is_nilp(m):
    mm = vt.comp(m, m)
    mm = vt.comp(mm, mm)
    z = mm.is_zero
    return z() if callable(z) else z

SHAPES = [
    ([0, 1], [0, 1]),
    ([2, 3], [2, 3]),
    ([0, 1, 2, 3], [4, 4]),
    ([0, 1, 4], [2, 3, 4]),
]
MAXW = 2
CAP = 50000
COEFS = (1, P - 1, 2)
results = {}
hits = []
for sel_a, sel_b in SHAPES:
    key = '+'.join(NAME[i] for i in sel_a) + ' | ' + '+'.join(NAME[i] for i in sel_b)
    Am, Bm = build(sel_a), build(sel_b)
    B = vt.Blocks(Am, Bm)
    nQQ, nRR, nH = len(B.QQ), len(B.RR), len(B.RQ)
    if nH == 0:
        results[key] = 'no B->A homs'
        continue
    alphas = [((0,) * nQQ, None)]
    if nQQ <= 12:
        for ca in itertools.product([0, 1], repeat=nQQ):
            if not any(ca) or sum(ca) > MAXW:
                continue
            m = vt.lincomb(B.QQ, ca)
            if is_nilp(m):
                alphas.append((ca, m))
    deltas = [((0,) * nRR, None)]
    if nRR <= 12:
        for cd in itertools.product([0, 1], repeat=nRR):
            if not any(cd) or sum(cd) > MAXW:
                continue
            m = vt.lincomb(B.RR, cd)
            if is_nilp(m):
                deltas.append((cd, m))
    print(key, 'grid sizes: alphas', len(alphas), 'deltas', len(deltas),
          flush=True)
    cases = 0
    capped = False
    profs = {}
    for (ca, alpha) in alphas:
        if capped:
            break
        if alpha is None:
            Lg = [[0] * len(vt.vec(B.RQ[0])) for _ in range(nH)]
        else:
            Lg = [vt.vec(vt.comp(h, alpha)) for h in B.RQ]
        for (cd, delta) in deltas:
            if delta is None:
                Lb = [[0] * len(Lg[0]) for _ in range(nH)]
            else:
                Lb = [vt.vec(vt.comp(delta, h)) for h in B.RQ]
            ncols = 2 * nH
            M = [[Lb[j][i] for j in range(nH)] + [Lg[j][i] for j in range(nH)]
                 for i in range(len(Lg[0]))]
            pivots = []
            r = 0
            for col in range(ncols):
                piv = next((i for i in range(r, len(M)) if M[i][col] % P), None)
                if piv is None:
                    continue
                M[r], M[piv] = M[piv], M[r]
                inv = pow(M[r][col], P - 2, P)
                M[r] = [(x * inv) % P for x in M[r]]
                for i2 in range(len(M)):
                    if i2 != r and M[i2][col] % P:
                        c = M[i2][col]
                        M[i2] = [(x - c * y) % P for x, y in zip(M[i2], M[r])]
                pivots.append(col)
                r += 1
            free = [c for c in range(ncols) if c not in pivots]
            basis_sols = []
            for fc in free:
                sol = [0] * ncols
                sol[fc] = 1
                for ri, pc in enumerate(pivots):
                    sol[pc] = (-M[ri][fc]) % P
                basis_sols.append(sol)
            combos = []
            for w in (1, 2):
                for idxs in itertools.combinations(range(len(free)), w):
                    for cs in itertools.product(COEFS, repeat=w):
                        combos.append((idxs, cs))
            for idxs, cs in combos:
                sol = [0] * ncols
                for i3, c3 in zip(idxs, cs):
                    sol = [(x + c3 * y) % P for x, y in zip(sol, basis_sols[i3])]
                cb, cg = sol[:nH], sol[nH:]
                if not any(cg):
                    continue
                beta = vt.build_map(B.RQ, cb)
                gamma = vt.build_map(B.RQ, cg)
                eng = vt.Engine(B, alpha, beta, gamma, delta)
                homs = eng.all_homs()
                cases += 1
                if cases > CAP:
                    capped = True
                    break
                chi = sum(((-1) ** n) * v for n, v in homs.items())
                assert chi == 0, (key, ca, cd, homs)
                if homs[2] == 0 and homs[-2] == 0:
                    k2 = (homs[0], homs[-1], homs[1])
                    if k2 not in profs:
                        profs[k2] = [list(ca), list(cd), list(cb), list(cg)]
                    if k2[0] == 1 and k2 != (1, 0, 0):
                        hits.append((key, list(ca), list(cd), list(cb), list(cg), dict(homs)))
                        print('*** HIT ***', key, ca, cd, cb, cg, homs, flush=True)
    results[key] = {'cases': cases, 'capped': capped,
                    'profiles': {str(k): v for k, v in sorted(profs.items())}}
    print(key, 'cases', cases, 'profiles', sorted(profs), flush=True)

out = {'stratum': 'punctured-triangle-split',
       'host': 'split punctured triangle: a:1->2,b:2->3,c:3->1, I={ab,bc,ca}, Sp={1,2}; sum relations; GF(1009)',
       'shape_family': 'B -> A+B -> A (class zero automatic)',
       'solution_scope': 'alpha,delta nilpotent {0,1}-grids; (beta,gamma) nullspace weight<=2 coefs {1,-1,2}',
       'results': results, 'hits': hits}
with open('results/phantom-counterexample/punctured-triangle-search.json', 'w') as fp:
    json.dump(out, fp, indent=1)
print('DONE. hits:', len(hits), flush=True)
