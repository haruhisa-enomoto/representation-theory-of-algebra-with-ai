"""Three-term class-zero complexes R -> Q+R -> Q: homotopy self-Hom patterns.

X: R --psi=(gamma;delta)--> Q+R --phi=(alpha,beta)--> Q,  alpha gamma + beta delta = 0
(function-composition notation; engine uses qpa's left-to-right compose).

Target pattern (minimal object, P47): End = 1, one of hom^{+-1} = 1 the other 0,
hom^{+-2} = 0.  Self-test: alternating sum of homs must be 0 (class zero).
"""
import itertools
import qpa

PRIME = 1009
field = qpa.Field.prime(PRIME)


ID = object()  # sentinel: no fixed map on this side


def parse(x):
    return int(str(x).split(" ")[0]) % PRIME


def _dims(mod):
    dv = mod.dimension_vector
    dv = dv() if callable(dv) else dv
    return [int(x) for x in dv]


def vec(h):
    """Flatten a ModuleHomomorphism into a tuple of matrix entries,
    skipping blocks where source or target vertex dimension is zero
    (qpa renders those as spurious [[0]])."""
    src = h.source
    src = src() if callable(src) else src
    tgt = h.range
    tgt = tgt() if callable(tgt) else tgt
    ds, dt = _dims(src), _dims(tgt)
    vm = h.vertex_matrices
    vm = vm() if callable(vm) else vm
    out = []
    for v, M in enumerate(vm):
        if ds[v] == 0 or dt[v] == 0:
            continue
        entries = [parse(x) for row in M for x in row]
        assert len(entries) == ds[v] * dt[v], (v, len(entries), ds[v], dt[v])
        out.extend(entries)
    return tuple(out)


def comp(f, g):
    """f then g (i.e. g o f in function notation)."""
    return f.compose(g)


def lincomb(basis, coeffs):
    acc = None
    for h, c in zip(basis, coeffs):
        if c % PRIME == 0:
            continue
        t = h.scale(field.element(c))
        acc = t if acc is None else acc.add(t)
    if acc is None:
        return basis[0].zero() if basis else None
    return acc


def rank(rows):
    """Row rank over GF(PRIME)."""
    rows = [list(r) for r in rows if any(x % PRIME for x in r)]
    r = 0
    ncols = len(rows[0]) if rows else 0
    col = 0
    while rows and col < ncols:
        piv = next((i for i in range(r, len(rows)) if rows[i][col] % PRIME), None)
        if piv is None:
            col += 1
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][col], PRIME - 2, PRIME)
        rows[r] = [(x * inv) % PRIME for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][col] % PRIME:
                c = rows[i][col]
                rows[i] = [(a - c * b) % PRIME for a, b in zip(rows[i], rows[r])]
        r += 1
        col += 1
    return r


class Blocks:
    """Hom-space bases between two fixed indecomposable projectives."""

    def __init__(self, Q, R):
        self.Q, self.R = Q, R
        self.QQ = Q.hom_basis_to(Q)
        self.RR = R.hom_basis_to(R)
        self.RQ = R.hom_basis_to(Q)   # maps R -> Q
        self.QR = Q.hom_basis_to(R)
        self.zero_len = {}

    def space(self, name):
        return {"QQ": self.QQ, "RR": self.RR, "RQ": self.RQ, "QR": self.QR}[name]


def veclen(basis, fallback_pair):
    if basis:
        return len(vec(basis[0]))
    return None


def build_map(basis, coeffs):
    if not basis:
        return None
    return lincomb(basis, coeffs)


def compose_or_none(f, g):
    if f is None or g is None:
        return None
    return comp(f, g)


def vz(h, length):
    if h is None:
        return (0,) * length
    v = vec(h)
    assert len(v) == length, (len(v), length)
    return v


def add_vecs(vs):
    n = len(vs[0])
    return tuple(sum(x[i] for x in vs) % PRIME for i in range(n))


def neg(v):
    return tuple((-x) % PRIME for x in v)


class Engine:
    def __init__(self, B, alpha, beta, gamma, delta):
        self.B = B
        self.a, self.b, self.g, self.d = alpha, beta, gamma, delta
        # target-space vector lengths, via any basis element or the fixed maps
        self.len_ = {}
        probes = {
            "QQ": (B.QQ, alpha), "RR": (B.RR, delta),
            "RQ": (B.RQ, beta), "QR": (B.QR, None),
        }
        for k, (bas, fixed) in probes.items():
            if bas:
                self.len_[k] = len(vec(bas[0]))
            elif fixed is not None:
                self.len_[k] = len(vec(fixed))
            else:
                self.len_[k] = 0

    def dim(self, name):
        return len(self.B.space(name))

    def hom_quotient(self, unknowns, conditions, homotopy):
        """Generic: unknowns = list of space-names; conditions = list of
        (target-space, [(unknown-index, left_fixed_or_None, right_fixed_or_None,
        sign)]) meaning sum over terms of sign * (left then unknown then right)
        restricted... here term = compose chain [pre, u, post] where pre/post are
        fixed maps or None; homotopy = (params list, images: list over unknowns of
        list of terms (param-index, pre, post, sign))."""
        # coordinates: concatenation of unknown coefficient vectors
        dims = [self.dim(u) for u in unknowns]
        total = sum(dims)
        if total == 0:
            return 0
        # build condition matrix: rows = equations (one per target coordinate)
        rows = []
        for tgt, terms in conditions:
            L = self.len_[tgt]
            if L == 0:
                continue
            cols = []
            for ui, u in enumerate(unknowns):
                bas = self.B.space(u)
                for h in bas:
                    v = (0,) * L
                    parts = []
                    for (idx, pre, post, sign) in terms:
                        if idx != ui:
                            continue
                        if pre is None or post is None:
                            continue  # composition with zero map
                        m = h
                        if pre is not ID:
                            m = comp(pre, m)
                        if post is not ID:
                            m = comp(m, post)
                        w = vz(m, L)
                        if sign < 0:
                            w = neg(w)
                        parts.append(w)
                    if parts:
                        v = add_vecs(parts)
                    cols.append(v)
            # transpose: each target coordinate gives an equation row
            for i in range(L):
                rows.append([c[i] for c in cols])
        Zdim = total - rank(rows) if rows else total
        # homotopy image: columns in unknown-coordinate space? we need image
        # dimension inside Z; compute as rank of vectorized images in the
        # concatenated *value* space of unknowns:
        # represent each unknown-map tuple by concatenated value vectors.
        params, images = homotopy
        pdims = [self.dim(p) for p in params]
        img_rows = []
        val_len = sum(self.len_[u] for u in unknowns)
        for pi, p in enumerate(params):
            for h in self.B.space(p):
                pieces = []
                for ui, u in enumerate(unknowns):
                    L = self.len_[u]
                    acc = None
                    for (idx, pre, post, sign) in images[ui]:
                        if idx != pi:
                            continue
                        if pre is None or post is None:
                            continue  # composition with zero map
                        m = h
                        if pre is not ID:
                            m = comp(pre, m)
                        if post is not ID:
                            m = comp(m, post)
                        w = vz(m, L)
                        if sign < 0:
                            w = neg(w)
                        acc = w if acc is None else add_vecs([acc, w])
                    pieces.append(acc if acc is not None else (0,) * L)
                img_rows.append([x for piece in pieces for x in piece])
        Bdim = rank(img_rows) if img_rows else 0
        # Z measured in coefficient space == value space dimension of solutions;
        # coefficient vectors inject into value space (bases are independent), so
        # dim Z (coeff) == dim Z (value).  B lives inside Z's value image.
        return Zdim - Bdim

    def all_homs(self):
        a, b, g, d = self.a, self.b, self.g, self.d
        out = {}
        # degree +2: unknown F in RQ; no conditions; homotopy params
        # tQ in RQ, tR in RR, sQ in QQ, sR in RQ
        out[2] = self.hom_quotient(
            ["RQ"], [],
            (["RQ", "RR", "QQ", "RQ"],
             [[(0, ID, a, 1), (1, ID, b, 1), (2, g, ID, 1), (3, d, ID, 1)]]),
        )
        # degree -2: unknown c in QR; conditions: alpha;c = 0 (QR), beta;c = 0 (RR),
        # c;gamma = 0 (QQ), c;delta = 0 (QR->?)  c: Q->R then delta: R->R -> QR
        out[-2] = self.hom_quotient(
            ["QR"],
            [("QR", [(0, a, ID, 1)]),
             ("RR", [(0, b, ID, 1)]),
             ("QQ", [(0, ID, g, 1)]),
             ("QR", [(0, ID, d, 1)])],
            ([], [[]]),
        )
        # degree +1: unknowns v QQ, w RQ, x RQ, y RR
        # condition in RQ: gamma;v + delta;w + x;alpha + y;beta = 0
        out[1] = self.hom_quotient(
            ["QQ", "RQ", "RQ", "RR"],
            [("RQ", [(0, g, ID, 1), (1, d, ID, 1),
                     (2, ID, a, 1), (3, ID, b, 1)])],
            (["QQ", "QQ", "RQ", "QR", "RR", "RR"],
             # params: s0 QQ, Sa QQ, Sb RQ, Sc QR, Se RR, sm2 RR
             [
                 # v = alpha;s0 - Sa;alpha - Sc;beta
                 [(0, a, ID, 1), (1, ID, a, -1), (3, ID, b, -1)],
                 # w = beta;s0 - Sb;alpha - Se;beta
                 [(0, b, ID, 1), (2, ID, a, -1), (4, ID, b, -1)],
                 # x = gamma;Sa + delta;Sb - sm2;gamma
                 [(1, g, ID, 1), (2, d, ID, 1), (5, ID, g, -1)],
                 # y = gamma;Sc + delta;Se - sm2;delta
                 [(3, g, ID, 1), (4, d, ID, 1), (5, ID, d, -1)],
             ]),
        )
        # degree -1: unknowns gg QQ, h QR, j QR, l RR
        out[-1] = self.hom_quotient(
            ["QQ", "QR", "QR", "RR"],
            [("QQ", [(0, a, ID, 1), (2, ID, g, 1)]),      # alpha;gg + j;gamma
             ("RQ", [(0, b, ID, 1), (3, ID, g, 1)]),      # beta;gg + l;gamma
             ("QR", [(1, a, ID, 1), (2, ID, d, 1)]),      # alpha;h + j;delta
             ("RR", [(1, b, ID, 1), (3, ID, d, 1)]),      # beta;h + l;delta
             ("RR", [(2, g, ID, 1), (3, d, ID, 1)]),      # gamma;j + delta;l
             ("QQ", [(0, ID, a, 1), (1, ID, b, 1)])],     # gg;alpha + h;beta
            (["QR"],
             [[(0, ID, g, -1)],      # gg = -z;gamma
              [(0, ID, d, -1)],      # h  = -z;delta
              [(0, a, ID, 1)],       # j  = alpha;z
              [(0, b, ID, 1)]]),     # l  = beta;z
        )
        # degree 0: unknowns f0 QQ, a2 QQ, b2 RQ, c2 QR, e2 RR, fm2 RR
        out[0] = self.hom_quotient(
            ["QQ", "QQ", "RQ", "QR", "RR", "RR"],
            [("QQ", [(1, ID, a, 1), (3, ID, b, 1), (0, a, ID, -1)]),
             ("RQ", [(2, ID, a, 1), (4, ID, b, 1), (0, b, ID, -1)]),
             ("RQ", [(1, g, ID, 1), (2, d, ID, 1), (5, ID, g, -1)]),
             ("RR", [(3, g, ID, 1), (4, d, ID, 1), (5, ID, d, -1)])],
            (["QQ", "QR", "QR", "RR"],
             # params: p QQ, qt QR, m QR, n RR
             [
                 [(0, ID, a, 1), (1, ID, b, 1)],          # f0 = p;alpha + qt;beta
                 [(0, a, ID, 1), (2, ID, g, 1)],          # a2 = alpha;p + m;gamma
                 [(0, b, ID, 1), (3, ID, g, 1)],          # b2 = beta;p + n;gamma
                 [(1, a, ID, 1), (2, ID, d, 1)],          # c2 = alpha;qt + m;delta
                 [(1, b, ID, 1), (3, ID, d, 1)],          # e2 = beta;qt + n;delta
                 [(2, g, ID, 1), (3, d, ID, 1)],          # fm2 = gamma;m + delta;n
             ]),
        )
        return out


def is_radical(m, same):
    """m map between indecomposables; radical iff (not iso) when same type."""
    if m is None:
        return True
    if not same:
        return True
    iso = m.is_isomorphism
    iso = iso() if callable(iso) else iso
    return not iso


def close_algebra(A, name, coeff_set, projs=None):
    projs = projs if projs is not None else list(A.indecomposable_projectives())
    hits = []
    checked = 0
    chi_fail = 0
    for qi, Q in enumerate(projs):
        for ri, R in enumerate(projs):
            B = Blocks(Q, R)
            same_QQ = True
            same_RR = True
            same_RQ = qi == ri
            dQQ, dRR, dRQ = len(B.QQ), len(B.RR), len(B.RQ)
            grids = [
                list(itertools.product(coeff_set, repeat=dQQ)),   # alpha
                list(itertools.product(coeff_set, repeat=dRQ)),   # beta
                list(itertools.product(coeff_set, repeat=dRQ)),   # gamma
                list(itertools.product(coeff_set, repeat=dRR)),   # delta
            ]
            for ca in grids[0]:
                alpha = build_map(B.QQ, ca)
                if not is_radical(alpha, same_QQ):
                    continue
                for cd in grids[3]:
                    delta = build_map(B.RR, cd)
                    if not is_radical(delta, same_RR):
                        continue
                    for cb in grids[1]:
                        beta = build_map(B.RQ, cb) if dRQ else None
                        if beta is not None and not is_radical(beta, same_RQ):
                            continue
                        for cg in grids[2]:
                            gamma = build_map(B.RQ, cg) if dRQ else None
                            if gamma is not None and not is_radical(gamma, same_RQ):
                                continue
                            # phi psi = 0: gamma;alpha + delta;beta = 0
                            terms = []
                            if gamma is not None and alpha is not None:
                                terms.append(comp(gamma, alpha))
                            if delta is not None and beta is not None:
                                terms.append(comp(delta, beta))
                            if terms:
                                s = terms[0]
                                for t in terms[1:]:
                                    s = s.add(t)
                                zz = s.is_zero
                                if not (zz() if callable(zz) else zz):
                                    continue
                            # skip totally zero differentials (X decomposes)
                            allz = True
                            for m in (alpha, beta, gamma, delta):
                                if m is None:
                                    continue
                                z = m.is_zero
                                if not (z() if callable(z) else z):
                                    allz = False
                            if allz:
                                continue
                            eng = Engine(B, alpha, beta, gamma, delta)
                            homs = eng.all_homs()
                            checked += 1
                            chi = sum(((-1) ** n) * v for n, v in homs.items())
                            if chi != 0:
                                chi_fail += 1
                            pat = (homs[0], homs[-1], homs[1], homs[-2], homs[2])
                            if homs[0] == 1 and homs[-2] == 0 and homs[2] == 0 and \
                               sorted((homs[-1], homs[1])) == [0, 1]:
                                hits.append((qi, ri, ca, cb, cg, cd, pat))
    return {"name": name, "checked": checked, "chi_failures": chi_fail,
            "hits": hits}


def star(k):
    arrows = [(1, 1, "u")] + [(i, 1, f"b{i}") for i in range(2, k + 2)]
    quiver = qpa.Quiver.indexed(k + 1, arrows)
    path = qpa.PathAlgebra(field, quiver)
    u = path.generator("u")
    rels = [u * u] + [path.generator(f"b{i}") * u for i in range(2, k + 2)]
    return path.quotient(rels)


def theta_host():
    quiver = qpa.Quiver.indexed(2, [(1, 1, "u"), (2, 1, "b"), (2, 1, "bp")])
    path = qpa.PathAlgebra(field, quiver)
    u = path.generator("u")
    return path.quotient([u * u, path.generator("b") * u,
                          path.generator("bp") * u])


def main() -> int:
    import json
    import platform
    from importlib.metadata import version

    coeffs = [0, 1, 2]
    strata = {}
    for name, A in [("star_k1", star(1)), ("star_k2", star(2)),
                    ("theta_host", theta_host())]:
        res = close_algebra(A, name, coeffs)
        strata[name] = {
            "scope": "all ordered pairs (Q, R) of indecomposable projectives,"
                     " all differential blocks with coefficients in {0, 1, 2},"
                     " radical differentials, phi psi = 0, not all blocks zero",
            "cases_closed": res["checked"],
            "euler_self_test_failures": res["chi_failures"],
            "minimal_pattern_hits": len(res["hits"]),
            "hits": [list(map(str, h)) for h in res["hits"]],
        }
    payload = {
        "schema_version": 1,
        "engine": {
            "name": "homotopy self-Hom engine for three-term class-zero"
                    " complexes R -> Q+R -> Q",
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "conventions": {
            "module_side": "right",
            "path_products": "left to right",
            "field": f"GF({PRIME})",
            "pattern": "End = 1, one of hom^{+-1} = 1 and the other 0,"
                       " hom^{+-2} = 0 (P47 minimal object)",
            "self_test": "alternating sum of homotopy Homs must vanish"
                         " (class zero) in every case",
        },
        "strata": strata,
        "verified": all(
            s["euler_self_test_failures"] == 0 for s in strata.values()
        ),
        "minimal_object_found": any(
            s["minimal_pattern_hits"] > 0 for s in strata.values()
        ),
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
