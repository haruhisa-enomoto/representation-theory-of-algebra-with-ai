"""Verify the rational two-orbit algebra, the cubic flag, and both basic dimensions."""

import argparse
from collections import Counter
from fractions import Fraction
from importlib.metadata import version
from itertools import product
import json
from pathlib import Path

import qpa


def source_algebra(factor):
    field = qpa.Field.rational()
    grades = (0, 1) if factor == 1 else (0, 0)
    slopes = (1, 1) if factor == 1 else (1, -1)
    vertices = ["0", "1", "p", "q"]
    sources = vertices[2:]
    arrows = [(str(i), str(1 - i), f"{letter}{i}")
              for i in range(2) for letter in ("x", "y")]
    arrows.extend((str(d), v, "m" + v) for d, v in zip(grades, sources))
    paths = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    x = [paths.generator(f"x{i}") for i in range(2)]
    y = [paths.generator(f"y{i}") for i in range(2)]
    relations = []
    for i in range(2):
        relations.extend([x[i] * x[1-i], y[i] * y[1-i],
                          y[i] * x[1-i] - (x[i] * y[1-i]).scale_left(field.element(2))])
    for d, a, v in zip(grades, slopes, sources):
        m = paths.generator("m" + v)
        relations.append(y[1-d] * m - (x[1-d] * m).scale_left(field.element(a)))
    alg = paths.quotient(relations)
    basis = alg.canonical_basis_object()
    vectors = list(basis.basis_vectors)
    reps = [v.representative.terms[0][0] for v in vectors]
    words = [tuple(a.name for a in path.walk_or_vertex()) for path in reps]
    ends = [(path.source, path.target) for path in reps]
    assert len(vectors) == 14

    def coordinates(z):
        coeffs = basis.coefficients(z)
        return {i: Fraction(int(c.numerator), int(c.denominator))
                for i, c in enumerate(coeffs) if not c.is_zero}

    tab = {(i, j): coordinates(u*v) for i, u in enumerate(vectors) for j, v in enumerate(vectors)}
    change = {"p": "q", "q": "p", "mp": "mq", "mq": "mp"}
    for i in range(2):
        j = 1-i if factor == 1 else i
        change[str(i)] = str(j)
        for letter in ("x", "y"):
            change[f"{letter}{i}"] = f"{letter}{j}"
    involution = []
    for word in words:
        renamed = [change[t] for t in word]
        if len(renamed) == 1 and renamed[0] in vertices:
            j = words.index(tuple(renamed))
            involution.append((j, Fraction(1)))
            continue
        image = paths.generator(renamed[0])
        for t in renamed[1:]:
            image = image * paths.generator(t)
        sign = (-1)**sum(t.startswith("y") for t in word) if factor == 2 else 1
        coeffs = coordinates(alg.element(image.scale_left(field.element(sign))))
        assert len(coeffs) == 1
        involution.append(next(iter(coeffs.items())))
    for i, (j, c) in enumerate(involution):
        assert involution[j] == (i, 1/c)
        assert ends[j] == tuple(change[t] for t in ends[i])
    for (i, j), terms in tab.items():
        u, a = involution[i]
        v, b = involution[j]
        assert {involution[h][0]: c*involution[h][1] for h, c in terms.items()} == {
            h: a*b*c for h, c in tab[u, v].items()}
    return words, ends, tab, involution


def calculate(tip):
    iw, ie, ip, ig = source_algebra(1)
    jw, je, jp, jg = source_algebra(2)
    points = {"p", "q"}

    def endpoint(z):
        i, j = z
        return tuple(zip(ie[i], je[j]))

    def support(z, w):
        return set(product(ip[z[0], w[0]], jp[z[1], w[1]]))

    def perm(z):
        return ig[z[0]][0], jg[z[1]][0]

    old = {z for z in product(range(14), repeat=2)
           if all(a not in points or b not in points for a, b in endpoint(z))}
    flag = {z for z in old if jw[z[1]] not in (("mp",), ("mq",))}
    discard = old - flag
    assert len(old) == 160 and len(flag) == 144
    assert set(map(perm, flag)) == flag and set(map(perm, discard)) == discard
    assert all(support(z, w) <= flag for z, w in product(flag, repeat=2))
    assert all(support(z, w) <= discard for z, w in product(discard, flag))
    vertices = sorted({v for z in old for v in endpoint(z)})
    swap = {"p": "q", "q": "p"}
    def on_vertex(v):
        a, b = v
        return swap.get(a, {"0":"1", "1":"0"}.get(a)), swap.get(b, b)
    assert all(on_vertex(v) != v for v in vertices)
    assert all(tuple(map(on_vertex, endpoint(z))) == endpoint(perm(z)) for z in old)
    mult = [[int(v == w) for w in vertices] for v in vertices]
    remainder = set()
    for z in discard:
        if iw[z[0]] not in (("0",), ("1",)):
            continue
        a, b = endpoint(z)
        spans = set.union(*(support(z,w) for w in flag))
        assert len(spans) == sum(endpoint(w)[0] == b for w in flag)
        assert not remainder & spans
        remainder |= spans
        mult[vertices.index(a)][vertices.index(b)] += 1
    assert remainder == discard

    def cartan(basis):
        dims = Counter(map(endpoint, basis))
        return [[dims[v,w] for w in vertices] for v in vertices]
    def multiply(left, right):
        return [[sum(a*b for a,b in zip(row,col,strict=True)) for col in zip(*right, strict=True)]
                for row in left]
    C, F = cartan(flag), cartan(old)
    assert multiply(mult,C) == F
    G = multiply(C, list(zip(*mult, strict=True)))
    I = multiply(mult,G)
    four = dict(C=C,F=F,G=G,I=I)
    dims = {key: sum(map(sum, value)) for key,value in four.items()}
    assert dims == {"C":144, "F":160, "G":176, "I":208}
    # Sum the basic corner directly, with one representative on both ends.
    reps = [v for v in vertices if v < on_vertex(v)]
    def basic(matrix):
        return sum(matrix[vertices.index(v)][vertices.index(w)]
                   for v,w in product(reps, repeat=2)) + sum(
                   matrix[vertices.index(v)][vertices.index(on_vertex(w))]
                   for v,w in product(reps, repeat=2))
    orb_dims = {k: basic(m) for k,m in four.items()}
    assert sum(orb_dims.values()) == 344
    assert tip["tip_dimension"] == 32 and tip["tip_subalgebra_dimension"] == 28
    defect = len(iw)*(tip["tip_dimension"] - tip["tip_subalgebra_dimension"])
    total = sum(dims.values())
    assert total == 688 and (total - defect)//2 == 316
    return {"field":"Q","qpa_rust":version("qpa-rust"),"source_factors":[iw,jw],
            "vertices":vertices, "free_vertex_pairs":[[v,on_vertex(v)] for v in reps],
            "right_projective_multiplicities":mult,"corner_cartan_blocks":four,
            "corner_dimensions":dims,"basic_parent_corner_dimensions":orb_dims,
            "parent_dimension":total,"basic_parent_dimension":sum(orb_dims.values()),
            "tip_discrepancy":defect,"subalgebra_before_skew":total-defect,
            "basic_simple_count":(2*len(vertices)-4)//2,
            "algebra_dimension":(total-defect)//2}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tip",type=Path,default=Path("data/auslander-reiten-counterexample/arc-428.json"))
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--check",action="store_true")
    args = parser.parse_args()
    result = json.loads(json.dumps(calculate(json.loads(args.tip.read_text()))))
    if args.check:
        earlier = json.loads(args.output.read_text())
        earlier.pop("qpa_rust")
        result.pop("qpa_rust")
        assert result == earlier
    else:
        args.output.write_text(json.dumps(result,indent=2)+"\n")
    print("Basic dimensions", result["basic_parent_dimension"], "and", result["algebra_dimension"])
