"""QPA presentations and graded profiles for the four-vertex square-zero family.

The complex encodings use the radical Hom bases of ``TensorWindow``. All
homological calculations are delegated to QPA through that maintained model.
"""

import qpa

from lib.presilting_window_qpa import TensorWindow


def square_zero_algebra(middle_arrows: int, *, hereditary: bool = False):
    if middle_arrows < 0:
        raise ValueError("middle_arrows must be nonnegative")
    field = qpa.Field.prime(2)
    arrows = [("v0", "v1", "f"), ("v2", "v3", "h"), ("v0", "v3", "g")]
    arrows += [("v1", "v2", f"t{i}") for i in range(middle_arrows)]
    parent = qpa.PathAlgebra(field, qpa.Quiver([f"v{i}" for i in range(4)], arrows))
    relations = []
    for i in range(0 if hereditary else middle_arrows):
        relations += [parent.generator("f") * parent.generator(f"t{i}"),
                      parent.generator(f"t{i}") * parent.generator("h")]
    return parent.quotient(relations)


def thin_complex_specs():
    pool = [{"name": f"P{i}", "shape": [[i]], "masks": []} for i in range(4)]
    for name, shape, mask in [
        ("f", [[1], [0]], [1]), ("g", [[3], [0]], [1]), ("h", [[3], [2]], [1]),
        ("fg", [[1, 3], [0]], [1, 1]), ("gh", [[3], [0, 2]], [1, 1]),
        ("fgh", [[1, 3], [0, 2]], [1, 0, 1, 1]),
    ]:
        pool.append({"name": name, "shape": shape, "masks": [mask]})
    return pool


def kronecker_complex_specs(bound: int):
    """Two families over the two-arrow middle corner, for 1 <= m <= bound."""
    if bound < 0:
        raise ValueError("bound must be nonnegative")
    pool = []
    for m in range(1, bound + 1):
        for direction in ("up", "down"):
            source, target = (m, m + 1) if direction == "up" else (m + 1, m)
            masks = []
            for i in range(source):
                for j in range(target):
                    masks.append(int(i == j) | (2 * int(j == i + 1 if direction == "up" else i == j + 1)))
            pool.append({"name": f"K{m}-{direction}", "shape": [[2] * source, [1] * target],
                         "masks": [masks]})
    return pool


def graded_profiles(middle_arrows: int, specs, *, hereditary: bool = False):
    """Compute every ordered-pair Hom profile in degrees (-1,0,1), over GF(2)."""
    algebra = square_zero_algebra(middle_arrows, hereditary=hereditary)
    window = TensorWindow(algebra, 3, field=qpa.Field.prime(2))
    placed = []
    named = {}
    if hereditary:
        for source, target, arrow in [(1, 0, "f"), (3, 0, "g"), (3, 2, "h")]:
            arrow_index = next(i for i, a in enumerate(window.arrows) if a[2] == arrow)
            image = window.pdata[target][1][arrow_index][0]
            basis = window.rad[(source, target)]
            for mask in range(1, 1 << len(basis)):
                row = [0] * len(image)
                for i, data in enumerate(basis):
                    if mask >> i & 1:
                        row = [a ^ b for a, b in zip(row, data[source][0])]
                if row == image:
                    named[(source, target)] = mask
                    break
            else:
                raise AssertionError(f"direct arrow map not found: {arrow}")
    for entry in specs:
        shape = entry["shape"]
        if len(shape) not in (1, 2):
            raise ValueError("only stalks and two-term complexes are supported")
        masks = entry["masks"][0] if len(shape) == 2 else []
        if hereditary and len(shape) == 2:
            masks = [named.get((i, j), mask) if mask else 0
                     for (i, j), mask in zip(((i, j) for i in shape[0] for j in shape[1]), masks)]
        diffs = ([window.differential_matrices(shape[0], shape[1], masks)]
                 if len(shape) == 2 else [])
        placed.append([window.tensor_module(shape, diffs, pos) for pos in range(3)])
    profiles = [[[placed[i][0].ext1(placed[j][1-degree]).dimension for degree in (-1, 0, 1)]
                 for j in range(len(specs))] for i in range(len(specs))]
    return {"r": middle_arrows, "hereditary": hereditary, "dimension": int(algebra.dimension()),
            "simple_pd": window.simple_pd, "pool": specs, "profiles": profiles}


def linear_chain_map_profiles(middle_arrows: int, specs):
    """Coefficient-degree-zero chain maps X→Y[p], for p=-1,0,1.

    The hereditary degree cover encodes the scalar blocks of the chain-map
    equations. This is not the full homotopy-category Hom profile. Its
    coefficient-degree-zero part has no homotopies, since such a homotopy
    would require a coefficient of negative path degree.
    """
    if middle_arrows < 0:
        raise ValueError("middle_arrows must be nonnegative")
    field = qpa.Field.prime(2)
    vertices = [f"v{i}d{d}" for d in range(4) for i in range(4)]
    types = [(1, 0, "f", 0), (3, 0, "g", 0), (3, 2, "h", 0)]
    types += [(2, 1, f"t{i}", i) for i in range(middle_arrows)]
    arrows = [(f"v{i}d{d}", f"v{j}d{d+1}", f"{name}d{d}")
              for d in range(3) for i, j, name, bit in types]
    algebra = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows)).quotient([])

    def placed_module(spec, offset):
        shape = spec["shape"]
        if len(shape) not in (1, 2):
            raise ValueError("only stalks and two-term complexes are supported")
        dims = [shape[d-offset].count(i) if 0 <= d-offset < len(shape) else 0
                for d in range(4) for i in range(4)]
        matrices = []
        for d in range(3):
            for i, j, name, bit in types:
                mat = [[0]*dims[4*(d+1)+j] for _ in range(dims[4*d+i])]
                if d == offset and len(shape) == 2:
                    rows = [u for u, x in enumerate(shape[0]) if x == i]
                    cols = [v for v, x in enumerate(shape[1]) if x == j]
                    for u, row in enumerate(rows):
                        for v, col in enumerate(cols):
                            mat[u][v] = (spec["masks"][0][row*len(shape[1])+col] >> bit) & 1
                if mat and mat[0]:
                    matrices.append((f"{name}d{d}", mat))
        return algebra.module_from_integer_matrices(dims, matrices)

    placed = [[placed_module(spec, offset) for offset in range(3)] for spec in specs]
    return [[[len(placed[i][1].hom_basis_to(placed[j][1-degree])) for degree in (-1, 0, 1)]
             for j in range(len(specs))] for i in range(len(specs))]
