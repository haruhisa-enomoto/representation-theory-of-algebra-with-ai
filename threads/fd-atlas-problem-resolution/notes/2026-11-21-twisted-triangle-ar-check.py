"""Exact checks for the twisted triangle. Run with Python 3 and SymPy."""
from itertools import product
import sympy as sp

ends = {"a": (0, 0), "b": (0, 1), "c": (1, 0), "d": (1, 1)}
theta = sp.Rational(2)


def hcat(mats, rows):
    return sp.Matrix.hstack(*mats) if mats else sp.zeros(rows, 0)


def ker(mat):
    return hcat(mat.nullspace(), mat.cols)


def rank(mat):
    return len(mat.rref()[1]) if mat.rows and mat.cols else 0


def complement(mat):
    ext = mat.row_join(sp.eye(mat.rows))
    cols = ext.rref()[1]
    return ext[:, list(cols[mat.cols:])]


def jordan(n, value):
    mat = sp.eye(n)*value
    for j in range(n-1):
        mat[j, j+1] = 1
    return mat


def regular(n, pointed):
    # pointed=T_n. The point-free U_n adds z to T_(n+1).
    width = n if pointed else n+1
    dim = (2*width, 2*width + int(not pointed))
    arrows = {a: sp.zeros(dim[j], dim[i]) for a,(i,j) in ends.items()}
    for a, mat in arrows.items():
        mat[width:2*width, :width] = jordan(width, theta) if a=="a" else sp.eye(width)
    if not pointed:
        for a in ("c", "d"):
            arrows[a][0, -1] = 1
    return dim, arrows


def leaf_orbit(level, leaf):
    # Coxeter reflection at the central sink and then at the four leaves.
    leaves = [sp.zeros(0, int(i==leaf)) for i in range(4)]
    for _ in range(level):
        widths = [m.cols for m in leaves]
        center = ker(sp.Matrix.hstack(*leaves))
        new = []
        start = 0
        for width in widths:
            new.append(ker(center[start:start+width, :]))
            start += width
        leaves = new
    return leaves


def triangle(leaves, mode):
    # Modes B: a single marked leaf. O: a single unmarked leaf. C: marked pair.
    p, q, u, v = leaves
    s = p.rows
    inv = p.row_join(q).inv()
    u, v = inv*u, inv*v
    mid = [s-u.cols, s-v.cols]
    extra = int(mode!="B")
    top = [p.cols, q.cols+extra]
    dims = [top[i]+mid[i]+2*extra for i in range(2)]
    arrows = {a: sp.zeros(dims[j],dims[i]) for a,(i,j) in ends.items()}
    quot = []
    for sub in (u,v):
        change = sub.row_join(complement(sub)).inv()
        quot.append(change[sub.cols:,:])
    shifted = sp.diag(*([theta]*p.cols + [1]*q.cols))*u
    intersection = ker(shifted.row_join(-v))[:u.cols,:]
    assert intersection.cols == (2 if mode=="C" else 1)
    phi = sp.zeros(1,s)
    if extra:
        # In C both summands must have nonzero coefficient. In the double
        # the relation matrix is block diagonal up to its coordinate order.
        old_vectors = u*intersection
        values = sp.ones(1, intersection.cols)
        phi = (values.row_join(sp.zeros(1,s-old_vectors.cols))
               *old_vectors.row_join(complement(old_vectors)).inv())
    for a,(i,j) in ends.items():
        sl = slice(0,p.cols) if i==0 else slice(p.cols,s)
        nold = p.cols if i==0 else q.cols
        mat = arrows[a]
        mat[top[j]:top[j]+mid[j], :nold] = quot[j][:,sl]
        if extra:
            if j==0:
                mat[-1,:nold] = phi[:,sl]
            if i==1:
                mat[top[j]+mid[j], q.cols] = 1
            mat[-1,top[i]+mid[i]] = theta if a=="a" else 1
    return tuple(dims), arrows


def proj(i):
    # The projective at vertex 2 is U_0. At vertex 1 paths a²=cb vanish.
    if i==1:
        return regular(0, False)
    mats = {"a": sp.Matrix([[0,0],[1,0]]), "b": sp.eye(2),
            "c": sp.zeros(2), "d": sp.Matrix([[0,0],[1,0]])}
    return (2,2), mats


def check_relations(M):
    _, f = M
    a,b,c,d = [f[t] for t in "abcd"]
    for z in (a*a,c*b,b*a-d*b,a*c-theta*c*d,b*c-d*d):
        assert z.is_zero_matrix
    for x,y,z in product(ends, repeat=3):
        if ends[x][1]==ends[y][0] and ends[y][1]==ends[z][0]:
            assert (f[z]*f[y]*f[x]).is_zero_matrix


def homdim(M,N):
    ds, f = M
    es, g = N
    cols = [ds[i]*es[i] for i in range(2)]
    eq = []
    for a,(i,j) in ends.items():
        h = sp.zeros(ds[i]*es[j],sum(cols))
        sl = slice(sum(cols[:i]),sum(cols[:i+1]))
        tl = slice(sum(cols[:j]),sum(cols[:j+1]))
        if ds[i] and es[j] and cols[i]:
            h[:,sl] += sp.kronecker_product(sp.eye(ds[i]),g[a])
        if ds[i] and es[j] and cols[j]:
            h[:,tl] -= sp.kronecker_product(f[a].T,sp.eye(es[j]))
        eq.append(h)
    return sum(cols)-rank(sp.Matrix.vstack(*eq))


def tau_dim(M):
    ds, f = M
    rad = [hcat([f[a] for a in ends if ends[a][1]==i], ds[i]) for i in range(2)]
    tops = [complement(hcat(v.columnspace(), v.rows)) for v in rad]
    t = [v.cols for v in tops]
    # Covers using path bases at each vertex. Induced syzygy arrows follow
    # by taking kernels at vertices and multiplying by each cover arrow.
    generators = [(i,tops[i][:,j]) for i in range(2) for j in range(t[i])]
    path = {(0,0):["","a"],(0,1):["b","ba"],
            (1,0):["c","cd"],(1,1):["","d","dd"]}
    # U_0 uses the basis [d,dd,z] at vertex 2, [c,cd] at vertex 1.
    path[1,1]=["d","dd",""]
    evals = [[],[]]
    for i,v in generators:
        for j in (0,1):
            for w in path[i,j]:
                value=v
                for a in reversed(w):
                    value=f[a]*value
                evals[j].append(value)
    kernels = [ker(hcat(evals[i],ds[i])) for i in (0,1)]
    syztop = []
    for j in (0,1):
        incoming = []
        for a,(i,target) in ends.items():
            if j==target:
                cov = sp.diag(*[proj(k)[1][a] for k,_ in generators])
                incoming.append(cov*kernels[i])
        syztop.append(kernels[j].cols-rank(hcat(incoming,kernels[j].rows)))
    # Dual transpose formula, evaluated at a vertex: dimensions of I_j are
    # Hom_A(P_i,I_j)=dim e_j A e_i. End correction is Hom_A(M,P_i).
    return tuple(sum((syztop[j]-t[j])*proj(i)[0][j] for j in (0,1))
                 +homdim(M,proj(i)) for i in (0,1))


def plus(*vs):
    return tuple(map(sum,zip(*vs)))


if __name__=="__main__":
    checked = 0
    for n in range(1,5):
        T, U = regular(n, True), regular(n, False)
        for M, expected in ((T,regular(n-1,False)),(U,T)):
            check_relations(M)
            assert tau_dim(M)==expected[0],(n,tau_dim(M),expected[0])
            checked += 1
    rows = {}
    for s in range(1,7):
        ids = (0,1) if s%2 else (2,3)
        old = [leaf_orbit(s,i) for i in ids]
        pair = [sp.diag(old[0][j],old[1][j]) for j in range(4)]
        rows[s]=([triangle(x,"B") for x in old], [triangle(x,"O") for x in old],
                 triangle(pair,"C"))
    for s in range(1,5):
        B,O,C=rows[s]
        tests = [(C,rows[s+1][2])]
        for i in (0,1):
            tests += [(B[i],O[1-i]),(O[i],rows[s+2][0][1-i])]
        for M, expected in tests:
            check_relations(M)
            assert tau_dim(M)==expected[0],(s,tau_dim(M),expected[0])
            checked += 1

    # The boundary successors Tr D(B_2,i) and Tr D(C_1) are checked by
    # dualizing to the opposite triangle, whose normalized scalar is 1/theta.
    scalar = theta
    def dual_triangle(M):
        ds, f=M
        return ds, {"a":f["a"].T,"b":scalar**2*f["c"].T,
                    "c":f["b"].T,"d":scalar*f["d"].T}
    B2=rows[2][0]
    for M, expected in ((B2[0],(4,4)),(B2[1],(1,3)),(rows[1][2],(3,4))):
        dual=dual_triangle(M)
        theta = 1/scalar
        check_relations(dual)
        assert tau_dim(dual)==expected
        theta=scalar
        checked += 1
    print(f"OK: {checked} module relations and independently computed DTr dimension vectors")
