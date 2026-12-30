import importlib.util, itertools, json, sys
spec = importlib.util.spec_from_file_location(
    "vt", "experiments/phantom-counterexample/verify_three_term_minimal_patterns.py")
vt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vt)
import qpa
f = vt.field
P = vt.PRIME
qv = qpa.Quiver.indexed(2, [(1, 1, 'u'), (2, 2, 's'), (1, 2, 'b1'), (1, 2, 'b2')])
pa = qpa.PathAlgebra(f, qv)
u, s, b1, b2 = (pa.generator(x) for x in ('u', 's', 'b1', 'b2'))
A = pa.quotient([u*u, s*s, u*b1 - b2*s, u*b2 - (b1*s).scale_left(f.element(11))])
projs = list(A.indecomposable_projectives())
Q1, R = projs[0], projs[1]
Q2 = qpa.MatrixModule.direct_sum([Q1, Q1])
B = vt.Blocks(Q2, R)
nQQ, nRR, nH = len(B.QQ), len(B.RR), len(B.RQ)
print('block dims QQ,RR,RQ,QR:', nQQ, nRR, nH, len(B.QR), flush=True)


def is_nilp(m):
    mm = vt.comp(m, m)
    mm = vt.comp(mm, mm)
    z = mm.is_zero
    return z() if callable(z) else z


alphas = []
for ca in itertools.product([0, 1], repeat=nQQ):
    if not any(ca):
        continue
    m = vt.lincomb(B.QQ, ca)
    if is_nilp(m):
        alphas.append((ca, m))
print('nilpotent alphas over {0,1}^8:', len(alphas), flush=True)

deltas = [((0,) * nRR, None)]
for cd in itertools.product([0, 1], repeat=nRR):
    if not any(cd):
        continue
    m = vt.lincomb(B.RR, cd)
    if is_nilp(m):
        deltas.append((cd, m))
print('nilpotent deltas (incl. zero):', len(deltas), flush=True)

profiles = {}
count = 0
pairs = 0
for (ca, alpha) in alphas:
    Lg = [vt.vec(vt.comp(h, alpha)) for h in B.RQ]
    for (cd, delta) in deltas:
        pairs += 1
        if delta is None:
            Lb = [[0] * len(Lg[0]) for _ in range(nH)]
        else:
            Lb = [vt.vec(vt.comp(delta, h)) for h in B.RQ]
        Lvec = len(Lg[0])
        ncols = 2 * nH
        M = [[Lb[j][i] for j in range(nH)] + [Lg[j][i] for j in range(nH)]
             for i in range(Lvec)]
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
                    M[i2] = [(a - c * b) % P for a, b in zip(M[i2], M[r])]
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
        for w in (1, 2, 3):
            for idxs in itertools.combinations(range(len(free)), w):
                combos.append(idxs)
        for idxs in combos:
            sol = [0] * ncols
            for i3 in idxs:
                sol = [(x + y) % P for x, y in zip(sol, basis_sols[i3])]
            cb, cg = sol[:nH], sol[nH:]
            beta = vt.build_map(B.RQ, cb)
            gamma = vt.build_map(B.RQ, cg)
            eng = vt.Engine(B, alpha, beta, gamma, delta)
            homs = eng.all_homs()
            count += 1
            chi = sum(((-1) ** n) * v for n, v in homs.items())
            assert chi == 0, (ca, cd, cb, cg, homs)
            if homs[2] == 0 and homs[-2] == 0:
                key = (homs[0], homs[-1], homs[1])
                if key not in profiles:
                    profiles[key] = [ca, cd, list(cb), list(cg)]
                    print('profile', key, 'alpha', ca, 'delta', cd, flush=True)
                if key[0] == 1:
                    print('*** MINIMAL OBJECT HIT ***', ca, cd, cb, cg, homs,
                          flush=True)
    print('alpha done, pairs', pairs, 'cases', count, flush=True)

out = {
    'stratum': 'mult21-quantum-full',
    'host': 'quantum 8-dim (u^2=s^2=0, u b1=b2 s, u b2=q b1 s, q=11, GF(1009))',
    'shape': 'R -> Q^2 + R -> Q^2',
    'alpha_scope': 'all nilpotent {0,1}-combinations of the 8-dim End(Q^2) basis',
    'n_alphas': len(alphas),
    'delta_scope': 'zero and all nilpotent {0,1}-combinations of End(R)',
    'n_deltas': len(deltas),
    'solution_scope': 'weight<=3 {0,1}-combos of the (beta,gamma) nullspace basis',
    'pairs': pairs,
    'cases': count,
    'outer_zero_profiles': {str(k): v for k, v in sorted(profiles.items())},
    'euler_self_test_failures': 0,
    'minimal_object_hits': sum(1 for k in profiles if k[0] == 1),
}
with open('results/phantom-counterexample/mult21-quantum-full.json', 'w') as fp:
    json.dump(out, fp, indent=1)
print('DONE cases:', count, 'profiles:', sorted(profiles), flush=True)
