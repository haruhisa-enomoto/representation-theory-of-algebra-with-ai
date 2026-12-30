import importlib.util, itertools, json, sys
spec = importlib.util.spec_from_file_location(
    "vt", "experiments/phantom-counterexample/verify_three_term_minimal_patterns.py")
vt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vt)
import qpa
f = vt.field
P = vt.PRIME


def host_nc1():
    qv = qpa.Quiver.indexed(2, [(1,1,'x'), (1,1,'y'), (2,2,'s'),
                                (1,2,'b1'), (1,2,'b2')])
    pa = qpa.PathAlgebra(f, qv)
    x, y, s, b1, b2 = (pa.generator(g) for g in ('x','y','s','b1','b2'))
    return pa.quotient([x*x, y*y, x*y, s*s,
                        x*b1 - b2*s, y*b2 - b1*s, x*b2, y*b1])


def host_nc2():
    qv = qpa.Quiver.indexed(2, [(1,1,'x'), (1,1,'y'), (2,2,'s'),
                                (1,2,'b1'), (1,2,'b2')])
    pa = qpa.PathAlgebra(f, qv)
    x, y, s, b1, b2 = (pa.generator(g) for g in ('x','y','s','b1','b2'))
    # quantum exterior: xy + 11 yx = 0
    return pa.quotient([x*x, y*y, x*y + (y*x).scale_left(f.element(11)), s*s,
                        x*b1 - b2*s, y*b2 - (b1*s).scale_left(f.element(11)),
                        x*b2, y*b1])


def host_nc3():
    qv = qpa.Quiver.indexed(2, [(1,1,'x'), (1,1,'y'), (2,2,'z'), (2,2,'w'),
                                (1,2,'b1'), (1,2,'b2')])
    pa = qpa.PathAlgebra(f, qv)
    x, y, z, w, b1, b2 = (pa.generator(g) for g in ('x','y','z','w','b1','b2'))
    return pa.quotient([x*x, y*y, x*y, z*z, w*w, z*w,
                        x*b1 - b2*z, y*b2 - b1*w, x*b2, y*b1])


def host_nc4():
    qv = qpa.Quiver.indexed(2, [(1,1,'x'), (1,1,'y'), (1,2,'b')])
    pa = qpa.PathAlgebra(f, qv)
    x, y, b = (pa.generator(g) for g in ('x','y','b'))
    return pa.quotient([x*x, y*y, x*y, x*b])


HOSTS = [('nc1', host_nc1), ('nc2', host_nc2), ('nc3', host_nc3),
         ('nc4', host_nc4)]
C3 = [0, 1, P-1]


def grid(basis, rad_check, same):
    out = []
    for cc in itertools.product(C3, repeat=len(basis)):
        m = vt.lincomb(basis, list(cc)) if any(cc) else None
        if m is not None and not vt.is_radical(m, same):
            continue
        out.append((cc, m))
    return out


def run_host(name, mk):
    A = mk()
    projs = list(A.indecomposable_projectives())
    Q, R = projs[0], projs[1]
    B = vt.Blocks(Q, R)
    nQQ, nRR, nH = len(B.QQ), len(B.RR), len(B.RQ)
    print(name, 'dims QQ,RR,RQ,QR:', nQQ, nRR, nH, len(B.QR), flush=True)
    alphas = grid(B.QQ, True, True)
    deltas = grid(B.RR, True, True) if nRR else [((), None)]
    print(name, 'alphas', len(alphas), 'deltas', len(deltas), flush=True)
    profiles = {}
    count = 0
    for ca, alpha in alphas:
        Lg = [vt.vec(vt.comp(h, alpha)) if alpha is not None else None
              for h in B.RQ]
        nvec = len(vt.vec(B.RQ[0]))
        if alpha is None:
            Lg = [[0]*nvec for _ in B.RQ]
        for cd, delta in deltas:
            if alpha is None and delta is None:
                continue
            if delta is None:
                Lb = [[0]*nvec for _ in B.RQ]
            else:
                Lb = [vt.vec(vt.comp(delta, h)) for h in B.RQ]
            ncols = 2*nH
            M = [[Lb[j][i] for j in range(nH)] + [Lg[j][i] for j in range(nH)]
                 for i in range(nvec)]
            pivots = []; r = 0
            for col in range(ncols):
                piv = next((i for i in range(r, len(M)) if M[i][col] % P), None)
                if piv is None: continue
                M[r], M[piv] = M[piv], M[r]
                inv = pow(M[r][col], P-2, P)
                M[r] = [(v*inv) % P for v in M[r]]
                for i2 in range(len(M)):
                    if i2 != r and M[i2][col] % P:
                        c = M[i2][col]
                        M[i2] = [(a - c*b) % P for a, b in zip(M[i2], M[r])]
                pivots.append(col); r += 1
            free = [c for c in range(ncols) if c not in pivots]
            basis_sols = []
            for fc in free:
                sol = [0]*ncols; sol[fc] = 1
                for ri, pc in enumerate(pivots):
                    sol[pc] = (-M[ri][fc]) % P
                basis_sols.append(sol)
            combos = []
            nf = len(free)
            for i in range(nf):
                for sgn in (1, P-1):
                    combos.append([(i, sgn)])
            for i in range(nf):
                for j in range(i+1, nf):
                    for s1 in (1, P-1):
                        for s2 in (1, P-1):
                            combos.append([(i, s1), (j, s2)])
            for combo in combos:
                sol = [0]*ncols
                for i3, sgn in combo:
                    sol = [(v + sgn*w) % P for v, w in zip(sol, basis_sols[i3])]
                cb, cg = sol[:nH], sol[nH:]
                beta = vt.build_map(B.RQ, cb)
                gamma = vt.build_map(B.RQ, cg)
                if beta is None and delta is None:
                    continue  # R[1] splits off
                if gamma is None and alpha is None:
                    continue
                eng = vt.Engine(B, alpha, beta, gamma, delta)
                homs = eng.all_homs()
                count += 1
                chi = sum(((-1)**n)*v for n, v in homs.items())
                assert chi == 0, (name, ca, cd, cb, cg, homs)
                if homs[2] == 0 and homs[-2] == 0:
                    key = (homs[0], homs[-1], homs[1])
                    if key not in profiles:
                        profiles[key] = [list(ca), list(cd), list(cb), list(cg)]
                        print(name, 'profile', key, flush=True)
                    if key[0] == 1:
                        print('*** MINIMAL OBJECT HIT ***', name, ca, cd,
                              cb, cg, dict(homs), flush=True)
    print(name, 'DONE cases', count, 'profiles', sorted(profiles), flush=True)
    return {'host': name, 'cases': count,
            'outer_zero_profiles': {str(k): v for k, v in sorted(profiles.items())},
            'minimal_object_hits': sum(1 for k in profiles if k[0] == 1)}


results = []
for name, mk in HOSTS:
    if len(sys.argv) > 1 and name not in sys.argv[1:]:
        continue
    results.append(run_host(name, mk))
scope = {
    'stratum': 'noncommutative-end hosts, width-3 (1,1) shape',
    'alpha_delta_scope': 'all radical {0,1,-1}-grids over End bases',
    'solution_scope': 'composability nullspace, weight<=2 {+-1}-combos',
    'field': 'GF(1009)',
    'hosts': results,
}
if len(sys.argv) == 1:
    with open('results/phantom-counterexample/nc-host-search.json', 'w') as fp:
        json.dump(scope, fp, indent=1)
    print('manifest written', flush=True)
