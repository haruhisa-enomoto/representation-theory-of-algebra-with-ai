"""Verify the rational graded quantum line, flag and Cartan blocks for dimension 472."""

import argparse
from collections import Counter
from importlib.metadata import version
from itertools import product
import json
from pathlib import Path

import qpa


def calculate():
    field = qpa.Field.rational()
    arrows = [(str(j), str(1 - j), f"{t}{j}") for j in range(2) for t in ("x", "y")]
    arrows.append(("0", "p", "m"))
    paths = qpa.PathAlgebra(field, qpa.Quiver(["0", "1", "p"], arrows))
    x = [paths.generator(f"x{j}") for j in range(2)]
    y = [paths.generator(f"y{j}") for j in range(2)]
    m = paths.generator("m")
    relations = [y[1] * m - x[1] * m]
    for j in range(2):
        relations.extend([
            x[j] * x[1 - j],
            y[j] * y[1 - j],
            y[j] * x[1 - j] - (x[j] * y[1 - j]).scale_left(field.element(2)),
        ])
    algebra = paths.quotient(relations)
    basis = algebra.canonical_basis_object()
    vectors = list(basis.basis_vectors)
    canonical = [z.representative.terms[0][0] for z in vectors]
    names = [".".join(t.name for t in path.walk_or_vertex()) for path in canonical]
    ends = [(path.source, path.target) for path in canonical]
    assert len(vectors) == 11 and len(set(names)) == 11
    products = {}
    for i, j in product(range(len(vectors)), repeat=2):
        coeffs = basis.coefficients(vectors[i] * vectors[j])
        products[i, j] = tuple(s for s, c in enumerate(coeffs) if not c.is_zero)

    def endpoint(pair):
        u, v = pair
        return ends[u][0] + ends[v][0], ends[u][1] + ends[v][1]

    def sector(vertex):
        if vertex.endswith("p"):
            return "h"
        if vertex.startswith("p"):
            return "i"
        return "a"

    def support(s, t):
        return set(product(products[s[0], t[0]], products[s[1], t[1]]))

    all_pairs = product(range(len(vectors)), repeat=2)
    old = [pair for pair in all_pairs if "pp" not in endpoint(pair)]
    flag = {
        pair for pair in old
        if tuple(map(sector, endpoint(pair))) != ("a", "h") or names[pair[1]] != "m"
    }
    assert all(support(x, y) <= flag for x, y in product(flag, repeat=2))
    complement = set(old) - flag
    assert len(complement) == 8
    assert all(support(x, y) <= complement for x, y in product(complement, flag))
    vertices = sorted({v for pair in old for v in endpoint(pair)})
    multiplicities = [[int(u == v) for v in vertices] for u in vertices]
    # A complement with first factor a vertex generates one right h-projective.
    generators = [t for t in complement if names[t[0]] in ("0", "1")]
    assert len(generators) == 2
    generated = set()
    for gen in generators:
        u, v = endpoint(gen)
        images = set.union(*(support(gen, t) for t in flag))
        right_projective = [t for t in flag if endpoint(t)[0] == v]
        assert len(images) == len(right_projective) and not (images & generated)
        generated |= images
        multiplicities[vertices.index(u)][vertices.index(v)] += 1
    assert generated == complement

    def cartan(entries):
        counts = Counter(map(endpoint, entries))
        return [[counts[u, v] for v in vertices] for u in vertices]

    def times(a, b):
        return [[sum(x * y for x, y in zip(row, col, strict=True))
                 for col in zip(*b, strict=True)] for row in a]

    C = cartan(flag)
    F = cartan(old)
    assert times(multiplicities, C) == F
    G = times(C, list(zip(*multiplicities, strict=True)))
    I = times(multiplicities, G)
    corners = dict(C=C, F=F, G=G, I=I)
    sizes = {k: sum(map(sum, value)) for k, value in corners.items()}
    assert sizes == dict(C=104, F=112, G=120, I=136)
    return {"field": "Q", "qpa_rust": version("qpa-rust"), "seed_basis": names,
            "vertices": vertices, "right_projective_multiplicities": multiplicities,
            "corner_cartan_blocks": corners, "corner_dimensions": sizes,
            "algebra_dimension": sum(sizes.values())}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = calculate()
    if args.check:
        saved = json.loads(args.output.read_text())
        saved.pop("qpa_rust")
        result.pop("qpa_rust")
        assert saved == result, "Graded line certificate differs"
    else:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print("Four corner dimensions", result["corner_dimensions"], "and total", result["algebra_dimension"])
