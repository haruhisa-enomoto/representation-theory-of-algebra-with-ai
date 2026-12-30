"""Four layers of the relative three-Calabi–Yau completion and its divisor at infinity."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa
import sympy as sp

source = Path("data/auslander-reiten-counterexample/six-vertex-odd-cycle-windows.json")
spec = json.loads(source.read_text())["charts"]["full"]


def merge(dst, src, c=1):
    for m, a in src.items():
        dst[m] = dst.get(m, 0) + c * a
        if not dst[m]:
            del dst[m]


def mul(a, b):
    out = {}
    for m, c in a.items():
        for n, d in b.items():
            merge(out, {m + n: c * d})
    return out


def sub(p, x, q):
    out = {}
    for mon, c in p.items():
        r = {(): c}
        for y in mon:
            r = mul(r, q if y == x else {(y,): 1})
        merge(out, r)
    return out


def nulls(cols):
    keys = sorted({k for col in cols for k in col})
    if not keys:
        return [
            ([F(1) if i == j else F(0) for i in range(len(cols))])
            for j in range(len(cols))
        ]
    m = sp.Matrix([[c.get(k, 0) for c in cols] for k in keys])
    return [[F(int(v.p), int(v.q)) for v in a] for a in m.nullspace()]


def original():
    arrows = {
        x[:-2]: (s[0], t[0])
        for s, t, x in spec["arrows"]
        if s[-1] == "0" and not x.startswith("link")
    }
    rel = []
    allarr = {x: (s[0], t[0]) for s, t, x in spec["arrows"]}
    for eq in spec["relations"][33:]:
        p = {}
        for coeff, words in eq:
            mon = tuple(w[:-2] for w in words if not w.startswith("link"))
            merge(p, {mon: F(coeff)})
        words = eq[0][1]
        rel.append((allarr[words[0]][0], allarr[words[-1]][1], p))
    return arrows, rel


def reduce_presentation():
    arr, rel = original()
    free = []
    stps = []
    while True:
        act = False
        for s in "PB":
            for t in "PB":
                rs = [i for i, (r, u, p) in enumerate(rel) if (r, u) == (s, t)]
                xs = [x for x, ii in arr.items() if ii == (s, t)]
                if rs:
                    cols = [
                        {m: c for m, c in rel[i][2].items() if len(m) == 2} for i in rs
                    ]
                    for combination in nulls(cols):
                        eq = {}
                        for i, c in zip(rs, combination):
                            if c:
                                merge(eq, rel[i][2], c)
                        i0 = rs[next(j for j, a in enumerate(combination) if a)]
                        del rel[i0]
                        assert all(len(m) <= 1 for m in eq)
                        if not eq:
                            stps.append(("duplicate", s, t))
                            act = True
                            break
                        x = next(m[0] for m in eq if m)
                        c = eq.pop((x,))
                        q = {m: -a / c for m, a in eq.items()}
                        rel = [(r, u, sub(p, x, q)) for r, u, p in rel]
                        del arr[x]
                        stps.append(("linear relation", x))
                        act = True
                        break
                    if act:
                        break
                if xs:
                    cols = []
                    for x in xs:
                        col = {}
                        for i, (_, _, eq) in enumerate(rel):
                            for m, a in eq.items():
                                if len(m) != 2:
                                    continue
                                if m[0] == x:
                                    merge(col, {(i, 0, m[1]): a})
                                if m[1] == x:
                                    merge(col, {(i, 1, m[0]): a})
                        cols.append(col)
                    kernel = nulls(cols)
                    if kernel:
                        v = kernel[0]
                        x = next(x for x, a in zip(xs, v) if a)
                        v0 = v[xs.index(x)]
                        for y, a in zip(xs, v):
                            if y != x and a:
                                q = {(y,): 1, (x,): a / v0}
                                rel = [(r, u, sub(p, y, q)) for r, u, p in rel]
                        assert all(
                            x not in m for _, _, p in rel for m in p if len(m) == 2
                        )
                        i0 = next(
                            (i for i, (_, _, p) in enumerate(rel) if (x,) in p), None
                        )
                        if i0 is None:
                            free.append((s, t, x))
                            stps.append(("free", x))
                            del arr[x]
                            act = True
                            break
                        _, _, eq = rel.pop(i0)
                        c = eq.pop((x,))
                        q = {m: -a / c for m, a in eq.items()}
                        rel = [(r, u, sub(p, x, q)) for r, u, p in rel]
                        del arr[x]
                        stps.append(("linear variable", x))
                        act = True
                        break
            if act:
                break
        if not act:
            break
    return arr, rel, free, stps


def matrix_entries(matrix):
    return [[int(value) for value in row] for row in matrix.tolist()]


def window(letters, relations, compact):
    arrows = dict(letters)
    potential = {}
    for index, (source_vertex, target, relation) in enumerate(relations):
        dual = f"R{index}"
        arrows[dual] = (target, source_vertex)
        for word, coefficient in relation.items():
            if len(word) == 2 or compact:
                padded = word + (f"Z{target}",) * (2 - len(word)) + (dual,)
                merge(potential, {padded: coefficient})
    derivatives = {}
    for arrow in arrows:
        relation = {}
        for word, coefficient in potential.items():
            for pos, letter in enumerate(word):
                if letter == arrow:
                    merge(relation, {word[pos + 1 :] + word[:pos]: coefficient})
        derivatives[arrow] = relation
    if compact:
        for name, (start, end) in arrows.items():
            derivatives["comm-" + name] = {
                (f"Z{start}", name): 1,
                (name, f"Z{end}"): -1,
            }
        arrows.update({f"Z{x}": (x, x) for x in "PB"})

    field = qpa.Field.rational()
    vertices = [f"{s}{i}" for i in range(4) for s in "PB"]
    lifted = [
        (f"{start}{i}", f"{end}{i + 1}", f"{name}_{i}")
        for i in range(3)
        for name, (start, end) in arrows.items()
    ]
    paths = qpa.PathAlgebra(field, qpa.Quiver(vertices, lifted))
    ideal_generators = []
    for relation in derivatives.values():
        for i in range(2):
            value = paths.zero()
            for (a, b), coefficient in relation.items():
                word = paths.generator(f"{a}_{i}") * paths.generator(f"{b}_{i + 1}")
                scalar = field.element(coefficient.numerator) / field.element(
                    coefficient.denominator
                )
                value += word.scale_left(scalar)
            ideal_generators.append(value)
    algebra = paths.quotient(ideal_generators)
    counts = Counter(
        (str(v.leading_monomial.source), str(v.leading_monomial.target))
        for v in algebra.canonical_basis()
    )
    corner = [
        sp.Matrix([[counts[s + "0", t + str(i)] for s in "PB"] for t in "PB"])
        for i in range(4)
    ]
    # Euler in relative weights two and three. The final identity matrix in
    # weight three counts the vertex commutator cells.
    a = corner[1] - (sp.eye(2) if compact else sp.zeros(2))
    euler_two = a**2 - a.T
    euler_three = a**3 - a * a.T - a.T * a + sp.eye(2)
    if compact:
        euler_three += sp.eye(2) + a + euler_two
        euler_two += sp.eye(2) + a
    return {
        "quotient_dimension": int(algebra.dimension()),
        "letter_matrix": matrix_entries(a),
        "h_zero_weight_two": matrix_entries(corner[2]),
        "h_zero_weight_three": matrix_entries(corner[3]),
        "difference_weight_two": matrix_entries(corner[2] - euler_two),
        "difference_weight_three": matrix_entries(corner[3] - euler_three),
    }


def main():
    letters, relations, free, steps = reduce_presentation()
    assert not free and (len(letters), len(relations)) == (27, 26)
    result = {
        "field": "Q",
        "input": str(source),
        "input_sha256": sha256(source.read_bytes()).hexdigest(),
        "backend": "qpa-rust",
        "backend_version": version("qpa-rust"),
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "labels": ["P", "B"],
        "rows": "targets",
        "affine_reductions": steps,
        "affine_letters": list(letters),
        "affine_relation_count": len(relations),
        "compact": window(letters, relations, True),
        "at_infinity": window(letters, relations, False),
    }
    output = Path("data/gorenstein-symmetry-counterexample/cy_primary_window.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(output, result["compact"], result["at_infinity"])


if __name__ == "__main__":
    main()
