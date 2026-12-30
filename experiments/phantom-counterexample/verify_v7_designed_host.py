import importlib.util, itertools, sys
spec = importlib.util.spec_from_file_location(
    "vt", "experiments/phantom-counterexample/verify_three_term_minimal_patterns.py")
vt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vt)
import qpa
f = vt.field
P = vt.PRIME

qv = qpa.Quiver.indexed(2, [(1,1,'u'), (2,2,'s'), (1,2,'g'), (1,2,'h')])
pa = qpa.PathAlgebra(f, qv)
u, s, g, h = (pa.generator(x) for x in ('u','s','g','h'))
A = pa.quotient([u*u, s*s*s, u*g - h*s, u*h - h*s*s])
projs = list(A.indecomposable_projectives())
Q1, R1 = projs[0], projs[1]
B1 = vt.Blocks(Q1, R1)
print('small dims QQ,RR,RQ,QR:', len(B1.QQ), len(B1.RR), len(B1.RQ), len(B1.QR), flush=True)

def rref(rows):
    M = [r[:] for r in rows]
    piv = []
    r = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c] % P), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        inv = pow(M[r][c], P-2, P)
        M[r] = [(x*inv) % P for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % P:
                cc = M[i][c]
                M[i] = [(a - cc*b) % P for a, b in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    return M[:r], piv

def in_span(vec, rows):
    if not rows:
        return all(x % P == 0 for x in vec)
    R_, piv = rref(rows)
    v = vec[:]
    for row, c in zip(R_, piv):
        if v[c] % P:
            cf = v[c]
            v = [(a - cf*b) % P for a, b in zip(v, row)]
    return all(x % P == 0 for x in v)

# find u-generator in End(Q1): nilpotent radical element (dim QQ = 2: e, u)
uQ = None
for cc in itertools.product([0,1], repeat=len(B1.QQ)):
    if not any(cc): continue
    m = vt.lincomb(B1.QQ, list(cc))
    if vt.is_radical(m, True):
        uQ = m; break
# find s-generator in End(R1): radical elt with square nonzero
sR = None
for cc in itertools.product([0,1,P-1], repeat=len(B1.RR)):
    if not any(cc): continue
    m = vt.lincomb(B1.RR, list(cc))
    if not vt.is_radical(m, True): continue
    sq = vt.comp(m, m)
    z = sq.is_zero
    if not (z() if callable(z) else z):
        sR = m; break
print('uQ, sR found:', uQ is not None, sR is not None, flush=True)

Vb = B1.RQ
vecs = [vt.vec(v) for v in Vb]
# radical span of V0: u.V0 + V0.s   (comp(v, uQ) = v then u? engine convention:
# comp(x,y) = x then y; v: R->Q then uQ: Q->Q => comp(v, uQ) = u.v as map)
uV = [vt.vec(vt.comp(v, uQ)) for v in Vb]
Vs = [vt.vec(vt.comp(sR, v)) for v in Vb]
Vss = [vt.vec(vt.comp(sR, vt.comp(sR, v))) for v in Vb]
rad_rows = uV + Vs
# t_h: u.t in span(V0 s^2), t not in radical span
Vss_rows, _ = rref([r for r in Vss if any(x % P for x in r)])
rad_rref, rad_piv = rref([r for r in rad_rows if any(x % P for x in r)])
print('rad dim', len(rad_rref), 'Vss dim', len(Vss_rows), flush=True)
# solve: coefficients c with  sum c_i uV[i]  in span(Vss)
# build matrix: [uV as columns | -Vss basis as columns] nullspace, project
n = len(vecs[0])
aug = []
for k in range(n):
    aug.append([uV[i][k] for i in range(len(Vb))] +
               [(-Vss_rows[j][k]) % P for j in range(len(Vss_rows))])
Mr, piv = rref(aug)
ncols = len(Vb) + len(Vss_rows)
free = [c for c in range(ncols) if c not in piv]
th = None
tg = None
for fc in free:
    sol = [0]*ncols
    sol[fc] = 1
    for ri, pc in enumerate(piv):
        sol[pc] = (-Mr[ri][fc]) % P
    ct = sol[:len(Vb)]
    if not any(ct): continue
    cand = vt.lincomb(Vb, ct)
    cv = vt.vec(cand)
    if in_span(cv, rad_rows): continue
    th = cand
    break
# t_g: element not in radical + span(t_h)
for i, v in enumerate(Vb):
    if in_span(vecs[i], rad_rows + [vt.vec(th)]): continue
    tg = v
    break
print('t_h, t_g found:', th is not None, tg is not None, flush=True)
# sanity: u.t_g should NOT be in span Vss; u.t_h should be
print('u.tg in Vss:', in_span(vt.vec(vt.comp(tg, uQ)), Vss), 
      'u.th in Vss:', in_span(vt.vec(vt.comp(th, uQ)), Vss), flush=True)

# big modules
Q2 = qpa.MatrixModule.direct_sum([Q1, Q1])
R2 = qpa.MatrixModule.direct_sum([R1, R1])
B = vt.Blocks(Q2, R2)
print('big dims QQ,RR,RQ,QR:', len(B.QQ), len(B.RR), len(B.RQ), len(B.QR), flush=True)

# central nilpotents: alpha = u (x) I, delta = s (x) I
def central_nilp(basis, want_sq_nonzero):
    rows = []
    n2 = len(vt.vec(basis[0]))
    for hh in basis:
        for z in basis:
            d1 = vt.vec(vt.comp(hh, z)); d2 = vt.vec(vt.comp(z, hh))
            rows.append(([ (x-y) % P for x,y in zip(d1,d2)], None))
    # solve for z coeffs: for each h, comp(h,z)-comp(z,h)=0
    m = len(basis)
    eqs = []
    for hi, hh in enumerate(basis):
        cols = []
        for z in basis:
            d1 = vt.vec(vt.comp(hh, z)); d2 = vt.vec(vt.comp(z, hh))
            cols.append([(x-y) % P for x, y in zip(d1, d2)])
        for k in range(n2):
            eqs.append([cols[zi][k] for zi in range(m)])
    Mr, piv = rref(eqs)
    freec = [c for c in range(m) if c not in piv]
    cands = []
    for fc in freec:
        sol = [0]*m; sol[fc] = 1
        for ri, pc in enumerate(piv):
            sol[pc] = (-Mr[ri][fc]) % P
        cands.append(sol)
    for w in (1, 2, 3):
        for idxs in itertools.combinations(range(len(cands)), w):
            for sgns in itertools.product([1, P-1], repeat=w):
                cc = [0]*m
                for i3, sg in zip(idxs, sgns):
                    cc = [(a + sg*b) % P for a, b in zip(cc, cands[i3])]
                mm = vt.lincomb(basis, cc)
                if mm is None: continue
                if not vt.is_radical(mm, True): continue
                sq = vt.comp(mm, mm)
                z = sq.is_zero
                zz = z() if callable(z) else z
                if want_sq_nonzero and zz: continue
                if not want_sq_nonzero:
                    # want nilpotent: 4th power zero
                    q4 = vt.comp(sq, sq)
                    z4 = q4.is_zero
                    if not (z4() if callable(z4) else z4): continue
                return mm
    return None

alpha = central_nilp(B.QQ, False)
delta = central_nilp(B.RR, True)
print('alpha, delta:', alpha is not None, delta is not None, flush=True)

# discover block layout of Hom(R2,Q2) basis: each big basis vec should be
# supported in one 2x2 block; identify by matching against small vecs
# strategy: express desired gamma via linear solve on composability +
# structural conditions instead of explicit blocks:
# gamma = [[tg, th],[th, tg]] characterized as element G of Hom(R2,Q2) with:
#   (a) comp with the two block idempotents... we avoid idempotents:
# use vec arithmetic: the big vec space decomposes per vertex; the small map
# t embedded in block (i,j) has predictable vec if layout known.
# Instead: brute characterize: solve for G in the 24-dim space satisfying
#   comp(G, alpha) = embedding of [[u.tg, u.th],[u.th, u.tg]]  -- circular.
# Simplest robust: enumerate layout hypotheses.
dQ1 = vt._dims(Q1); dR1 = vt._dims(R1)
print('dims Q1', dQ1, 'R1', dR1, flush=True)

def embed_vec(small_vec_grid):
    # small_vec_grid: 2x2 grid of small vecs (or None); build big vec under
    # hypothesis hyp: per vertex, big matrix is block [[b11,b12],[b21,b22]]
    # with rows indexed by one module, cols by other, row-major flatten,
    # and copy-1 basis before copy-2.
    # We reconstruct per-vertex small matrix shapes from vt.vec ordering:
    # vt.vec concatenates per-vertex flattened matrices for vertices where
    # both dims nonzero. Small map R1->Q1 vertex v: shape (a_v, b_v) with
    # a_v*b_v entries. We try both (rowsR, colsQ) and (rowsQ, colsR).
    out = []
    for v in range(len(dQ1)):
        aq, ar = dQ1[v], dR1[v]
        if aq == 0 or ar == 0:
            continue
        # try shape (ar, aq) row-major for small; big shape (2ar, 2aq)
        for shape in ((ar, aq),):
            rows_, cols_ = shape
            big = [[0]*(2*cols_) for _ in range(2*rows_)]
            for bi in range(2):
                for bj in range(2):
                    sv = small_vec_grid[bi][bj]
                    if sv is None: continue
                    # extract this vertex's slice from small vec
                    off = 0
                    for v2 in range(v):
                        a2, b2 = dQ1[v2], dR1[v2]
                        if a2 and b2:
                            off += a2*b2
                    blockm = sv[off:off+rows_*cols_]
                    for i in range(rows_):
                        for j in range(cols_):
                            big[bi*rows_+i][bj*cols_+j] = blockm[i*cols_+j]
            for i in range(2*rows_):
                out.extend(big[i])
    return out

tgv, thv = vt.vec(tg), vt.vec(th)
target = embed_vec([[tgv, thv],[thv, tgv]])
bigvecs = [vt.vec(x) for x in B.RQ]
print('big vec len', len(bigvecs[0]), 'target len', len(target), flush=True)
# solve lincomb of bigvecs = target
aug2 = []
for k in range(len(target)):
    aug2.append([bigvecs[i][k] for i in range(len(bigvecs))] + [target[k]])
Mr2, piv2 = rref(aug2)
ok = True
coeffs = [0]*len(bigvecs)
for ri, pc in enumerate(piv2):
    if pc == len(bigvecs):
        ok = False
        break
for k in range(len(Mr2)):
    pass
if ok:
    # extract solution: back-substitute
    sol = [0]*(len(bigvecs))
    for ri, pc in enumerate(piv2):
        if pc < len(bigvecs):
            sol[pc] = Mr2[ri][len(bigvecs)] % P
    gamma = vt.lincomb(B.RQ, sol)
    gv = vt.vec(gamma)
    match = all((a-b) % P == 0 for a, b in zip(gv, target))
    print('gamma constructed, vec matches target:', match, flush=True)
else:
    print('LAYOUT HYPOTHESIS FAILED - target not in span', flush=True)
    sys.exit(1)
if not match:
    print('vec mismatch', flush=True)
    sys.exit(1)

# solve beta from composability: comp(gamma, alpha) + comp(delta, beta) = 0
tvec = vt.vec(vt.comp(gamma, alpha))
Lb = [vt.vec(vt.comp(delta, x)) for x in B.RQ]
aug3 = []
for k in range(len(tvec)):
    aug3.append([Lb[i][k] for i in range(len(Lb))] + [(-tvec[k]) % P])
Mr3, piv3 = rref(aug3)
if any(pc == len(Lb) for pc in piv3):
    print('COMPOSABILITY UNSOLVABLE - convention issue?', flush=True)
    sys.exit(1)
csol = [0]*len(Lb)
for ri, pc in enumerate(piv3):
    if pc < len(Lb):
        csol[pc] = Mr3[ri][len(Lb)] % P
beta = vt.lincomb(B.RQ, csol)
print('beta solved', flush=True)

eng = vt.Engine(B, alpha, beta, gamma, delta)
homs = eng.all_homs()
chi = sum(((-1)**n)*v for n, v in homs.items())
print('HOMS:', dict(homs), 'chi:', chi, flush=True)
assert chi == 0
if homs[0] == 1 and homs[2] == 0 and homs[-2] == 0:
    print('*** MINIMAL OBJECT HIT ***', flush=True)
