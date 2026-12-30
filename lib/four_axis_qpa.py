"""Four-axis generators and right add(M)-approximations of their modules."""

from itertools import combinations_with_replacement
import qpa


def four_axis(field=None):
    q = qpa.Quiver(["z"], [("z", "z", f"x{i + 1}") for i in range(4)])
    pa = qpa.PathAlgebra(qpa.Field.prime(2) if field is None else field, q)
    x = [pa.generator(f"x{i + 1}") for i in range(4)]
    rel = [x[i] * x[j] - x[j] * x[i] for i in range(4) for j in range(i + 1, 4)]
    for i in range(4):
        a, b, c = x[i], x[(i + 1) % 4], x[(i + 2) % 4]
        rel.append(a * b - c * c * c)
    rel.extend([x[0] * x[2], x[1] * x[3]])
    rel.extend(
        x[i] * x[j] * x[k] * x[last]
        for i, j, k, last in combinations_with_replacement(range(4), 4)
    )
    return pa.quotient(rel)


def truncation(module, power):
    inclusion = module.radical_inclusion()
    for _ in range(1, power):
        inclusion = inclusion.source.radical_inclusion().compose(inclusion)
    return inclusion.cokernel()


def rotate(mask):
    return ((mask << 2) | (mask >> 2)) & 15


def cyclic_module(algebra, tangent, square, lifts=None):
    # The tangent basis is indexed by the displayed dual forms. Each nonzero
    # square coordinate here is a coordinate tangent basis vector.
    lifts = lifts or {}
    size = 1 + len(tangent) + len(square)
    actions = []
    for i in range(4):
        mask = 1 << i
        mat = [[0] * size for _ in range(size)]
        for j, v in enumerate(tangent):
            mat[0][1 + j] = int(bool(v & mask))
        if mask in square:
            mat[1 + tangent.index(mask)][1 + len(tangent) + square.index(mask)] = 1
        if mask in lifts:
            mat[0][1 + len(tangent) + square.index(lifts[mask])] = 1
        actions.append((f"x{i + 1}", mat))
    return algebra.module_from_integer_matrices([size], actions)


def mixed_square(algebra, halfturn=False):
    projections = [0, 1, 2, 3] if not halfturn else [2, 3, 0, 1]
    actions = []
    for old, i in enumerate(projections):
        mat = [[0] * 5 for _ in range(5)]
        if old < 3:
            mat[0][1 + old] = 1
        else:
            mat[0][4] = 1
        if old in (0, 2):
            mat[1 + old][4] = 1
        actions.append((f"x{i + 1}", mat))
    return algebra.module_from_integer_matrices([5], actions)


def get_modules(mixed=False):
    algebra = four_axis()
    (regular,) = algebra.indecomposable_projectives()
    modules = [truncation(regular, 2), truncation(regular, 3), regular]
    names = ["T2", "T3", "T4"]
    specs = [
        ("L", [3], [], {}),
        ("A", [1], [1], {}),
        ("B", [1, 2, 12], [2], {}),
        ("C", [1, 2, 4, 8], [1, 2], {}),
        ("D", [1, 2], [1, 2], {4: 2}),
    ]
    for name, tangent, square, lifts in specs:
        names.extend([name, "g" + name])
        modules.extend(
            [
                cyclic_module(algebra, tangent, square, lifts),
                cyclic_module(
                    algebra,
                    [rotate(x) for x in tangent],
                    [rotate(x) for x in square],
                    {rotate(x): rotate(y) for x, y in lifts.items()},
                ),
            ]
        )
    if mixed:
        modules[-2:] = [mixed_square(algebra), mixed_square(algebra, True)]
        names[-2:] = ["D_mixed", "gD_mixed"]
    return names, modules


def bit_vector(mapping):
    matrix = mapping.underlying_linear_matrix()
    return sum(
        int(not a.is_zero) * 2**p
        for p, a in enumerate(v for row in matrix for v in row)
    )


class BinarySpan:
    def __init__(self):
        self.basis = {}

    def reduce(self, v):
        for p in sorted(self.basis, reverse=True):
            if v >> p & 1:
                v ^= self.basis[p]
        return v

    def add(self, v):
        v = self.reduce(v)
        if v:
            self.basis[v.bit_length() - 1] = v

    def __len__(self):
        return len(self.basis)


def split_multiplicity(source, target):
    """Rank of the composition pairing into the residue field of End(source)."""
    into = source.hom_basis_to(target)
    back = target.hom_basis_to(source)
    span = BinarySpan()
    first = None
    for i, f in enumerate(into):
        row = 0
        for j, g in enumerate(back):
            if f.compose(g).is_injective:
                row |= 1 << j
                if first is None:
                    first = [i, j]
        span.add(row)
    return {
        "multiplicity": len(span),
        "Hom_dimensions": [len(into), len(back)],
        "first_split_basis_pair": first,
    }


def make_cover_function(names, mods, *, require_surjection=True):
    """Build minimal covers of Hom(M,target) or its projective radical over GF(2).

    Each listed summand must be indecomposable with residue field GF(2), and
    the list must be basic. Without a generator the approximation need only
    be surjective after applying Hom(M,-); its kernel still gives the syzygy.
    """
    rad = [[m.hom_basis_to(n) for n in mods] for m in mods]
    for i in range(len(mods)):
        unit = next(u for u in rad[i][i] if u.is_injective)
        rad[i][i] = [u.add(unit) if u.is_injective else u for u in rad[i][i]]

    def cover(target, radical_index=None):
        maps = [m.hom_basis_to(target) for m in mods]
        if radical_index is not None:
            maps[radical_index] = rad[radical_index][radical_index]
        selected = []
        for i, possible in enumerate(maps):
            # Compute the top of Hom(M,target) at its i-th projective label.
            span = BinarySpan()
            for j, from_j in enumerate(maps):
                for u in rad[i][j]:
                    for f in from_j:
                        span.add(bit_vector(u.compose(f)))
            for index, f in enumerate(possible):
                code = bit_vector(f)
                if span.reduce(code):
                    span.add(code)
                    selected.append((i, index, f))
        if selected:
            domain = qpa.MatrixModule.direct_sum([mods[i] for i, _, _ in selected])
            summands = [
                p.compose(f)
                for p, (_, _, f) in zip(
                    domain.direct_sum_projections(), selected, strict=True
                )
            ]
            approximation = summands[0]
            for piece in summands[1:]:
                approximation = approximation.add(piece)
        else:
            domain = target.right_acting_algebra.zero_module()
            approximation = domain.zero_map_to(target)
        if radical_index is None and require_surjection:
            assert approximation.is_surjective
        kernel = approximation.kernel()
        # This separate dimension identity certifies Hom(M,-)-exactness.
        image_ranks = [
            m.hom_dimension_to(domain) - m.hom_dimension_to(kernel) for m in mods
        ]
        expected_ranks = [
            m.hom_dimension_to(target) - int(i == radical_index)
            for i, m in enumerate(mods)
        ]
        assert image_ranks == expected_ranks
        profile = {
            "cover_summands": [names[i] for i, _, _ in selected],
            "map_basis_indices": [j for _, j, _ in selected],
            "target_layers": []
            if target.is_zero
            else [m[0] for m in target.radical_series()],
            "kernel_layers": []
            if kernel.is_zero
            else [m[0] for m in kernel.radical_series()],
            "postcomposition_ranks": image_ranks,
        }
        return kernel, profile

    return cover


def conjugate(module):
    matrices = module.arrow_matrices
    return module.right_acting_algebra.module_from_matrices(
        [module.dimension], [(f"x{i + 1}", matrices[(i + 2) % 4]) for i in range(4)]
    )


def prepare_pullbacks():
    names, modules = get_modules()
    simple = modules[2].top()
    cover = make_cover_function(names, modules)
    K, _ = cover(simple)
    assert K.dimension == 9
    names.append("K")
    modules.append(K)
    cover = make_cover_function(names, modules)
    Y_simple, _ = cover(modules[7], radical_index=7)
    retraction = next(
        f
        for f in Y_simple.hom_basis_to(simple)
        if any(s.compose(f).is_injective for s in simple.hom_basis_to(Y_simple))
    )
    Y = retraction.kernel()
    assert Y.dimension == 8 and Y.top().dimension == 3
    gY = conjugate(Y)
    mirror, _ = cover(modules[8], radical_index=8)
    assert mirror.isomorphic_to(qpa.MatrixModule.direct_sum([simple, gY]))
    X, _ = cover(Y)
    assert X.dimension == 11
    return names, modules, simple, Y, gY, X


def exceptional_pullback_pair(modules, simple, residual, mirror):
    """The two new cyclic summands of the paired [0:1:1] kernel over GF(2)."""
    maps = residual.hom_basis_to(simple)
    functional = maps[0].add(maps[1])
    reflected = mirror.homomorphism_to(simple, functional.vertex_matrices)
    domain = qpa.MatrixModule.direct_sum([residual, mirror])
    left, right = domain.direct_sum_projections()
    kernel = left.compose(functional).add(right.compose(reflected)).kernel()
    parts = kernel.decompose()
    old = [part for part in parts if part.dimension == 9]
    pair = [part for part in parts if part.dimension == 3]
    assert len(parts) == 3 and len(old) == 1 and len(pair) == 2
    assert old[0].isomorphic_to(modules[-1])
    assert conjugate(pair[0]).isomorphic_to(pair[1])
    return pair
