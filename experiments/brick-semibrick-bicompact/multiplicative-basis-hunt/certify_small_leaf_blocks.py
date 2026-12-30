"""Certify the upper algebras for the doubled line with leaf blocks of dimensions 1 and 2."""

import qpa_bridge
from certify_residual_endpoint_tables import classify_table, emit, verify_rational_table
from certify_uniserial_projective_rows import arrows


a, b, c, d = ((i,) for i in range(4))
x, z, u, v, p, q = a+b, d+c, b+a, c+d, a+c, d+b


def zero(path):
    return [(1, path)]


def build(relations):
    algebra, info = qpa_bridge.build(arrows, relations)
    assert info["dim"] is not None
    verify_rational_table(algebra, relations)
    return algebra


def classify(label, relations, expected):
    algebra = build(relations)
    result = classify_table(algebra, 2031120100)
    assert result["result"] == expected
    return {"label": label, "dimension": algebra.total_dim(), **result}


def endpoint_quotient(algebra, sources, targets):
    # Retain precisely the factors of the paths from a top label to a socle label.
    paths = {word for i in targets for j in sources for word in algebra.basis[i, j]
             if word[0] != "e"}
    factors = {word[start:end] for word in paths for start in range(len(word))
               for end in range(start+1, len(word)+1)}
    rejected = sorted(word for block in algebra.basis.values() for word in block
                      if word[0] != "e" and word not in factors
                      and word[1:] in factors and word[:-1] in factors)
    assert all((arrow,) in factors for arrow in range(4))
    return [zero(word) for word in rejected]


def run():
    common = [zero(path) for path in (x+p, p+z, p+q+p, q+x*2, z*2+q, z+q+x,
                                      q+p+q, x*3, z*3, u*3, v*3)]
    diagonal = common + [[(1, q+x), (-1, z+q)]]
    records = [classify("proportional nonzero products", diagonal, "finite")]

    pure = common + [zero(q+x), zero(x*2), zero(u*2)]
    upper = build(pure)
    vertices = {0, 1, 2}
    for vertex in sorted(vertices):
        other = vertices - {vertex}
        for sources, targets in [({vertex}, other), (other, {vertex})]:
            relations = pure + endpoint_quotient(upper, sources, targets)
            if targets == {0}:
                residual = relations
            else:
                records.append(classify([sorted(sources), sorted(targets)], relations, "finite"))

    residual_algebra = build(residual)
    assert set(residual_algebra.basis[0, 1]) == {a, x+a, a+v, p+q+a}
    assert set(residual_algebra.basis[0, 2]) == {d, d+u, d+v, d+u+v, d+v+u, d+v*2, d+v+u+v}
    for path in (u+b, u+v+b, v*2+b, v*2+c):
        assert path not in residual_algebra.basis[arrows[path[-1]][1], arrows[path[0]][0]]
    for r, s in [(1, 0), (0, 1), (1, 1)]:
        line = [(coeff, path) for coeff, path in ((r, x+a), (s, p+q+a)) if coeff]
        records.append(classify(["line", r, s], residual+[line], "finite"))

    maximal = (x+a, p+q+a, z+q+a)
    factors = {word[start:end] for word in maximal for start in range(len(word))
               for end in range(start+1, len(word)+1)}
    dead = {word+(i,) for word in factors for i in range(4)
            if arrows[word[-1]][1] == arrows[i][0] and word+(i,) not in factors}
    relations = [zero(word) for word in sorted(dead) if word[1:] in factors]
    lower = build(relations)
    assert {word for block in lower.basis.values() for word in block if word[0] != "e"} == factors
    records.append(classify("three maximal paths", relations, "missing"))
    emit("doubled-line-small-leaf-blocks", records)


if __name__ == "__main__":
    run()
