"""Calibrate the trace ideal U = tr_{D(A)}(A) on small boundary examples.

Right-module convention (QPA).  For each basic algebra:
  - domdim, projective-injective vertices
  - U  = trace of D(A) (sum of all indec injectives) in A_reg
  - AeA = trace of the projective-injectives in A_reg
  - Lambda = A/U dimension, t(D(A)) = ker(DA -> DA**), grade of t(D(A))
"""
import qpa


def gf2_rank(rows):
    """Rank over GF(p) given rows of integer coordinates (small primes)."""
    rows = [list(r) for r in rows if any(r)]
    rank, ncols, pivot_rows = 0, (len(rows[0]) if rows else 0), []
    for col in range(ncols):
        piv = None
        for r in rows:
            if r[col] % 2:
                piv = r
                break
        if piv is None:
            continue
        rows.remove(piv)
        pivot_rows.append(piv)
        for r in rows:
            if r[col] % 2:
                for i in range(ncols):
                    r[i] = (r[i] + piv[i]) % 2
        rank += 1
        rows = [r for r in rows if any(x % 2 for x in r)]
    return rank


def flatten_element(el):
    """Concatenate per-vertex coordinate lists of a module element."""
    ext = el.external_representation
    if callable(ext):
        ext = ext()
    flat = []
    for comp in ext:
        for c in comp:
            try:
                flat.append(int(c))
            except (TypeError, ValueError):
                flat.append(int(str(c).split(' mod')[0]))
    return flat


def trace_dimension(source, target):
    """Dimension of the trace of `source` in `target` (span of hom images)."""
    homs = source.hom_basis_to(target)
    bas = source.basis_elements()
    rows = []
    for f in homs:
        for el in f.images(bas):
            rows.append(flatten_element(el))
    if not rows:
        return 0
    return gf2_rank(rows)


def first_nonvanishing_ext(M, N, bound=8):
    """grade-style scan: least i <= bound with Ext^i(M,N) != 0, else None."""
    if len(M.hom_basis_to(N)) > 0:
        return 0
    X = M
    for i in range(1, bound + 1):
        e = X.ext1(N)
        ed = e.dimension() if callable(e.dimension) else e.dimension
        if int(str(ed)) > 0:
            return i
        X = X.first_syzygy()
        if (X.is_zero if isinstance(X.is_zero, bool) else X.is_zero()):
            return None
    return None


def analyse(name, quotient):
    print(f"=== {name} ===")
    print("dim A =", quotient.dimension())
    projs = quotient.indecomposable_projectives()
    injs = quotient.indecomposable_injectives()
    print("P dim vectors:", [list(P.dimension_vector) for P in projs])
    print("I dim vectors:", [list(I.dimension_vector) for I in injs])
    Areg = qpa.MatrixModule.direct_sum(projs)
    DA = qpa.MatrixModule.direct_sum(injs)
    print("domdim A (bound 12):", Areg.dominant_dimension(12))

    projinj = [i for i, P in enumerate(projs) if P.is_injective]
    print("projective-injective vertices (0-based):", projinj)

    dim_u = trace_dimension(DA, Areg)
    print("dim U  =", dim_u, " (dim A =", quotient.dimension(), ")")

    if projinj:
        PI = qpa.MatrixModule.direct_sum([projs[i] for i in projinj])
        print("dim AeA =", trace_dimension(PI, Areg))

    def dim_of(m):
        d = m.dimension
        return d() if callable(d) else d

    ev = DA.identity_to_double_star()
    t = ev.kernel()
    print("dim t(D(A)) =", dim_of(t), " dimvec:", list(t.dimension_vector))
    print("dim A - dim U =", int(str(quotient.dimension())) - dim_u)
    if dim_of(t):
        g = first_nonvanishing_ext(t, Areg)
        print("grade t(D(A)) (scan to 8):", g)
    print()


def auslander_kx2(field):
    # vertex 1 = k[x]/x^2, vertex 2 = k; a: 1->2 (top proj), b: 2->1 (socle incl)
    quiver = qpa.Quiver.indexed(2, [(1, 2, "a"), (2, 1, "b")])
    parent = qpa.PathAlgebra(field, quiver)
    a = parent.generator("a")
    b = parent.generator("b")
    return parent.quotient([b * a])


def nakayama_selfinjective(field):
    # k[x]/x^2 as a one-vertex algebra with loop x, x^2 = 0 (sanity: U = A)
    quiver = qpa.Quiver.indexed(1, [(1, 1, "x")])
    parent = qpa.PathAlgebra(field, quiver)
    x = parent.generator("x")
    return parent.quotient([x * x])


if __name__ == "__main__":
    F = qpa.Field.prime(2)
    analyse("k[x]/x^2 (self-injective sanity)", nakayama_selfinjective(F))
    analyse("Auslander algebra of k[x]/x^2", auslander_kx2(F))

def muller_range(quotient):
    """First i >= 1 with Ext^i(D(A), A) != 0 (bounded scan)."""
    projs = quotient.indecomposable_projectives()
    injs = quotient.indecomposable_injectives()
    Areg = qpa.MatrixModule.direct_sum(projs)
    DA = qpa.MatrixModule.direct_sum(injs)
    X = DA
    for i in range(1, 9):
        e = X.ext1(Areg)
        ed = e.dimension() if callable(e.dimension) else e.dimension
        if int(str(ed)) > 0:
            return i
        X = X.first_syzygy()
    return ">8"


def sgc_extension(quotient):
    """End_A(A + D(A)) as a basic quiver algebra (one tower step)."""
    projs = quotient.indecomposable_projectives()
    injs = quotient.indecomposable_injectives()
    summands = list(projs) + [I for I in injs if not I.is_projective]
    res = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(summands)
    if res.relations_may_be_incomplete:
        raise RuntimeError("incomplete relations in endo presentation")
    return res.quotient_algebra


def kronecker(field):
    quiver = qpa.Quiver.indexed(2, [(1, 2, "a"), (1, 2, "b")])
    parent = qpa.PathAlgebra(field, quiver)
    return parent.quotient([])


def a2_algebra(field):
    quiver = qpa.Quiver.indexed(2, [(1, 2, "a")])
    parent = qpa.PathAlgebra(field, quiver)
    return parent.quotient([])


def run_more():
    F = qpa.Field.prime(2)
    A2 = a2_algebra(F)
    aus_a2 = sgc_extension(A2)
    analyse("Auslander algebra of kA2 (gendo-hereditary)", aus_a2)
    print("Mueller range of Auslander(kA2):", muller_range(aus_a2))

    K = kronecker(F)
    K1 = sgc_extension(K)
    analyse("SGC extension K^[1] of Kronecker", K1)
    print("Mueller range of K^[1]:", muller_range(K1))


if __name__ == "__main__":
    run_more()
