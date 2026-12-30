"""Certify a global dimension bound for the socle quotient of the nodal cubic over every field.

QPA constructs rational Hom bases and short complexes of projectives over the
endomorphism algebra. The integer check tests the resulting displayed matrices
without using a field-specific homological calculation.
"""

import argparse
import collections
from fractions import Fraction
from importlib.metadata import version
import json
from math import gcd, lcm
from pathlib import Path

import qpa
from sympy import Matrix, ZZ, eye, zeros
from sympy.matrices.normalforms import smith_normal_form

# Entries are (row, column, coefficient), with zero-based indices.
# All four modules are right modules, with the arrow order x, y, z.
EXTRA_ACTIONS = {
    2: (
        [(0, 1, -1)],
        [],
        [],
    ),
    3: (
        [(1, 2, -1)],
        [(1, 0, 1)],
        [],
    ),
    4: (
        [(1, 3, -1)],
        [(0, 3, 1)],
        [(0, 2, -1)],
    ),
    9: (
        [(1, 3, -1), (4, 6, 1), (5, 2, -1)],
        [(0, 3, 1), (4, 7, 1), (5, 8, 1)],
        [(0, 2, -1), (5, 6, -1)],
    ),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def socle_quotient(field):
    quiver = qpa.Quiver(["v"], [("v", "v", arrow) for arrow in "xyz"])
    path = qpa.PathAlgebra(field, quiver)
    x, y, z = (path.generator(arrow) for arrow in "xyz")
    quadratic = [y * x, x * z, z * y, z * z, x * x + y * z, y * y + z * x]
    full = path.quotient(quadratic)
    require(
        full.dimension() == "8", "The quadratic symmetric algebra has wrong dimension"
    )
    socle = full.generator("x") * full.generator("y") * full.generator("z")
    require(not socle.is_zero, "The marked socle element vanished")
    for arrow in "xyz":
        generator = full.generator(arrow)
        require(
            (socle * generator).is_zero and (generator * socle).is_zero,
            "The marked element is not in the socle",
        )
    quotient = path.quotient([*quadratic, x * y * z])
    require(quotient.dimension() == "7", "Wrong dimension for the socle quotient")
    return quotient


def generator(quotient):
    (projective,) = quotient.indecomposable_projectives()
    (injective,) = quotient.indecomposable_injectives()
    (simple,) = quotient.simple_modules()
    radical_inclusion = projective.radical_inclusion()
    radical_squared = radical_inclusion.source.radical_inclusion().compose(
        radical_inclusion
    )
    modules = {
        "P": projective,
        "I": injective,
        "S": simple,
        "rad P": radical_inclusion.source,
        "P/rad² P": radical_squared.cokernel(),
        "rad I": injective.radical(),
    }
    for dimension, triple in EXTRA_ACTIONS.items():
        actions = []
        for arrow, entries in zip("xyz", triple, strict=True):
            matrix = [[0] * dimension for _ in range(dimension)]
            for row, column, entry in entries:
                matrix[row][column] = entry
            actions.append((arrow, matrix))
        modules[f"U{dimension}"] = quotient.module_from_integer_matrices(
            [dimension], actions
        )
    return modules


def frac(x):
    return Fraction(int(x.numerator), int(x.denominator))


def flathom(f):
    return [frac(x) for row in f.vertex_matrices[0] for x in row]


def integral_matrix(mat):
    """An integral representative of a rational matrix up to nonzero scalar."""
    entries = [[frac(x) for x in row] for row in mat]
    den = lcm(*(n.denominator for row in entries for n in row))
    ints = [[int(x * den) for x in row] for row in entries]
    g = gcd(*(n for row in ints for n in row))
    if g:
        ints = [[x // g for x in row] for row in ints]
    return [[i, j, v] for i, row in enumerate(ints) for j, v in enumerate(row) if v]


def integer_actions(m):
    return [
        [
            [i, j, int(frac(x))]
            for i, row in enumerate(mat)
            for j, x in enumerate(row)
            if frac(x)
        ]
        for mat in m.arrow_matrices
    ]


class Span:
    def __init__(self):
        self.rows = {}

    def extend(self, row):
        row = list(row)
        for n, v in sorted(self.rows.items()):
            if row[n]:
                c = row[n]
                row = [x - c * y for x, y in zip(row, v, strict=True)]
        j = next((i for i, x in enumerate(row) if x), None)
        if j is None:
            return False
        c = row[j]
        self.rows[j] = [x / c for x in row]
        return True


class Builder:
    def __init__(self):
        self.b = socle_quotient(qpa.Field.rational())
        named = generator(self.b)
        self.names = list(named)
        self.ms = list(named.values())
        self.rad = {}
        self.homs = {}
        for i, a in enumerate(self.ms):
            for j, b in enumerate(self.ms):
                if i == j:
                    end = a.endomorphism_algebra()
                    r = [
                        a.endomorphism_from_matrix(X)
                        for X in end.radical_basis_matrices
                    ]
                    h = [a.identity(), *r]
                else:
                    r = a.hom_basis_to(b)
                    h = r
                self.rad[i, j] = r
                self.homs[i, j] = h

    def minimal_approximation(self, target, rad_index=None):
        subindices = range(len(self.ms))
        if rad_index is None:
            maps = [a.hom_basis_to(target) for a in self.ms]
        else:
            maps = [self.rad[i, rad_index] for i in subindices]
        picked = []
        for i in subindices:
            if not maps[i]:
                continue
            # The products themselves come from QPA. Row operations on their
            # coefficient matrices select a complement to maps factoring through a radical morphism.
            span = Span()
            for j in subindices:
                for h in self.rad[i, j]:
                    for f in maps[j]:
                        z = h.compose(f)
                        if not z.is_zero:
                            span.extend(flathom(z))
            for f in maps[i]:
                if span.extend(flathom(f)):
                    picked.append((i, f))
        if not picked:
            return [], None
        labels = [i for i, f in picked]
        source = qpa.MatrixModule.direct_sum([self.ms[i] for i in labels])
        stacked = [row for i, f in picked for row in f.vertex_matrices[0]]
        return labels, source.homomorphism_to(target, [stacked])

    def complex(self, i):
        initial = self.ms[i]
        target = initial
        embedding = None
        out = []
        for d in range(1, 5):
            terms, f = self.minimal_approximation(target, i if d == 1 else None)
            if f is None:
                require(target.is_zero, "No maps into a nonzero relative kernel")
                break
            differential = f if embedding is None else f.compose(embedding)
            kernel = f.kernel_inclusion()
            out.append(
                {
                    "terms": terms,
                    "matrix": integral_matrix(differential.vertex_matrices[0]),
                }
            )
            if kernel.source.is_zero:
                break
            embedding = kernel
            target = kernel.source
        require(len(out) <= 3, "The proposed simple resolution exceeds length three")
        return out

    def base(self):
        for m in self.ms:
            require(
                all(
                    frac(x).denominator == 1
                    for a in m.arrow_matrices
                    for row in a
                    for x in row
                ),
                "The module action matrices are not integral",
            )
        return {
            "modules": [
                {"name": n, "dimension": m.dimension, "actions": integer_actions(m)}
                for n, m in zip(self.names, self.ms)
            ],
            "hom_bases": [
                [
                    [integral_matrix(f.vertex_matrices[0]) for f in self.homs[i, j]]
                    for j in range(len(self.ms))
                ]
                for i in range(len(self.ms))
            ],
        }


def sparse_matrix(rows, cols, entries):
    m = zeros(rows, cols)
    for i, j, t in entries:
        require(m[i, j] == 0, "Repeated entry")
        m[i, j] = t
    return m


def flat(m):
    return [int(x) for x in m]


def smith_factors(rows):
    """Remove unit pivots by integer row and column operations, then apply Smith form."""
    active = [{j: int(x) for j, x in enumerate(row) if x} for row in rows]
    active = [row for row in active if row]
    units = 0
    rest = []
    while active:
        best = None
        for i, row in enumerate(active):
            for j, x in row.items():
                if abs(x) == 1 and (best is None or len(row) < best[0]):
                    best = (len(row), i, j)
                    break
        if best is None:
            cols = sorted({j for row in active for j in row})
            small = Matrix([[r.get(j, 0) for j in cols] for r in active])
            diag = smith_normal_form(small, domain=ZZ).diagonal()
            rest = [abs(int(x)) for x in diag if x]
            break
        _, a, j = best
        p = active.pop(a)
        u = p[j]
        for row in active:
            if j not in row:
                continue
            c = row[j] * u
            for k, v in p.items():
                z = row.get(k, 0) - c * v
                if z:
                    row[k] = z
                else:
                    row.pop(k, None)
        units += 1
        active = [row for row in active if row]
    return [1] * units + rest


class Verification:
    def __init__(self, data):
        self.data = data
        self.dims = [x["dimension"] for x in data["modules"]]
        self.names = [x["name"] for x in data["modules"]]
        self.A = [
            [sparse_matrix(d, d, e) for e in mod["actions"]]
            for mod, d in zip(data["modules"], self.dims)
        ]
        self.H = [
            [
                [sparse_matrix(di, dj, e) for e in data["hom_bases"][i][j]]
                for j, dj in enumerate(self.dims)
            ]
            for i, di in enumerate(self.dims)
        ]
        self.rank_counts = collections.Counter()
        self.nonunit = collections.Counter()

    def rank(self, rows, kind):
        diag = smith_factors(rows)
        self.rank_counts[kind] += 1
        for z in diag:
            if z != 1:
                self.nonunit[z] += 1
        return len(diag)

    def modules_and_homs(self):
        for actions in self.A:
            x, y, z = actions
            for rel in [
                y * x,
                x * z,
                z * y,
                z * z,
                x * x + y * z,
                y * y + z * x,
                x * y * z,
            ]:
                require(rel.is_zero_matrix, "A listed module violates a relation")
        for i, a in enumerate(self.A):
            for j, b in enumerate(self.A):
                di, dj = self.dims[i], self.dims[j]
                h = self.H[i][j]
                for f in h:
                    require(
                        all(x * f == f * y for x, y in zip(a, b)), "Invalid Hom vector"
                    )
                require(
                    self.rank([flat(f) for f in h], "hom-basis") == len(h),
                    "Dependent Hom vectors",
                )
                # The following is the integer coefficient matrix of the three
                # displayed commutation equations, transposed for row reduction.
                coeffs = []
                for u in range(di):
                    for v in range(dj):
                        e = zeros(di, dj)
                        e[u, v] = 1
                        coeffs.append(
                            sum((flat(x * e - e * y) for x, y in zip(a, b)), [])
                        )
                require(
                    self.rank(coeffs, "hom-equations") + len(h) == di * dj,
                    "Incomplete Hom basis",
                )
            h = self.H[i][i]
            require(
                h[0] == eye(self.dims[i]),
                "Diagonal Hom list does not start with the identity",
            )
            # Test simultaneous nilpotence over Q. Vanishing of every product
            # of this bounded length is an identity of integral matrices.
            rows = eye(self.dims[i])
            for depth in range(self.dims[i]):
                if rows.rows == 0:
                    break
                images = [rows * f for f in h[1:]]
                if not images:
                    rows = zeros(0, self.dims[i])
                    break
                echelon = Matrix.vstack(*images).rref()[0]
                rows = Matrix([row for row in echelon.tolist() if any(row)])
            require(rows.rows == 0, "Residue endomorphism algebra need not be a field")
        # The first two listed representations are the regular and coregular
        # B-modules because each is cyclic on the indicated side with dimension 7.
        for i, dual in [(0, False), (1, True)]:
            a = self.A[i]
            if dual:
                a = [m.T for m in a]
            x, y, z = a
            words = (
                [eye(7), x, y, z, x * y, y * z, z * x]
                if not dual
                else [eye(7), x, y, z, y * x, z * y, x * z]
            )
            for j in range(7):
                rows = [m.row(j).tolist()[0] for m in words]
                if abs(Matrix(rows).det()) == 1:
                    break
            else:
                raise ValueError(
                    "No unimodular cyclic vector for the regular or coregular module"
                )

    def complexes(self):
        bounds = []
        for i, steps in enumerate(self.data["complexes"]):
            terms = [[i]] + [entry["terms"] for entry in steps]
            dims = [sum(self.dims[j] for j in t) for t in terms]
            maps = [
                sparse_matrix(dims[n + 1], dims[n], s["matrix"])
                for n, s in enumerate(steps)
            ]
            for level, f in enumerate(maps):
                for arrow in range(3):
                    source = Matrix.diag(*(self.A[j][arrow] for j in terms[level + 1]))
                    target = Matrix.diag(*(self.A[j][arrow] for j in terms[level]))
                    require(
                        source * f == f * target,
                        "A proposed differential is not module-linear",
                    )
                if level:
                    require(
                        (f * maps[level - 1]).is_zero_matrix,
                        "Differentials do not compose to zero",
                    )
            for a, da in enumerate(self.dims):
                ranks = []
                for n, f in enumerate(maps):
                    images = []
                    offset = 0
                    for j in terms[n + 1]:
                        block = f[offset : offset + self.dims[j], :]
                        images.extend(flat(g * block) for g in self.H[a][j])
                        offset += self.dims[j]
                    ranks.append(self.rank(images, "evaluated-differential"))
                require(
                    ranks[0] + int(a == i) == len(self.H[a][i]), "Wrong simple cokernel"
                )
                ranks.append(0)
                for n, group in enumerate(terms[1:]):
                    require(
                        ranks[n] + ranks[n + 1]
                        == sum(len(self.H[a][j]) for j in group),
                        "Hom-evaluated complex is not exact",
                    )
            bounds.append(len(steps))
        return bounds


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--certificate",
        type=Path,
        help="verify existing matrix data instead of regenerating it",
    )
    parser.add_argument(
        "--write-certificate",
        type=Path,
        help="write the integral matrices that were checked",
    )
    parser.add_argument("--output", type=Path, help="write the summary as JSON")
    args = parser.parse_args()
    if args.certificate:
        data = json.loads(args.certificate.read_text())
    else:
        builder = Builder()
        data = builder.base()
        data["complexes"] = [builder.complex(i) for i in range(len(builder.ms))]
    if args.write_certificate:
        args.write_certificate.write_text(
            json.dumps(data, separators=(",", ":")) + "\n"
        )
    verifier = Verification(data)
    verifier.modules_and_homs()
    bounds = verifier.complexes()
    require(
        not verifier.nonunit,
        "Nonunit Smith invariant. The all-field assertion does not follow",
    )
    result = {
        "scope": "every field",
        "qpa_rust_version": version("qpa-rust"),
        "sympy_version": version("sympy"),
        "directions": "right modules, row vectors, differentials from source rows to target columns",
        "summand_order": verifier.names,
        "module_dimensions": verifier.dims,
        "endomorphism_algebra_dimension": sum(
            len(h) for row in verifier.H for h in row
        ),
        "simple_projective_dimension_upper_bounds": bounds,
        "smith_matrices_checked": dict(verifier.rank_counts),
        "nonunit_smith_factor_multiplicities": dict(verifier.nonunit),
    }
    output = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(output)
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
