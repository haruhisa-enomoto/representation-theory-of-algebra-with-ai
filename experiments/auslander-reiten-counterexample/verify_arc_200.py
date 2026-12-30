"""Check the four orbit labels and the regular Kronecker summands over Q."""
import argparse
import json
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path

import qpa


def calculate(parent):
    k = qpa.Field.rational()
    vertices = ["0", "1", "p", "q"]
    arrows = [("1", "0", "x"), ("1", "0", "y"), ("0", "0", "a"), ("1", "1", "b"),
              ("0", "p", "m"), ("0", "q", "n")]
    path = qpa.PathAlgebra(k, qpa.Quiver(vertices, arrows))
    x, y, a, b, m, n = [path.generator(name) for name in "xyabmn"]
    relations = [a*a, b*b, b*x-(x*a).scale_left(k.element(2)), b*y-y*a,
                 a*m, a*n, y*m-x*m, y*n+x*n]
    alg = path.quotient(relations)
    canonical = alg.canonical_basis_object()
    vectors = canonical.basis_vectors
    paths = [v.representative.terms[0][0] for v in vectors]
    words = [tuple(z.name for z in p.walk_or_vertex()) for p in paths]
    corners = Counter((p.source, p.target) for p in paths)
    assert len(vectors) == 14 and [sum(corners[v, w] for v in vertices) for w in ("p", "q")] == [3, 3]

    def coordinates(v):
        return tuple(Fraction(int(c.numerator), int(c.denominator))
                     for c in canonical.coefficients(v))

    rename = {"p":"q", "q":"p", "m":"n", "n":"m"}
    automorphism = []
    for word in words:
        names = [rename.get(z, z) for z in word]
        if len(names) == 1 and names[0] in vertices:
            j = words.index(tuple(names))
            automorphism.append((j, 1))
            continue
        p = path.generator(names[0])
        for z in names[1:]:
            p = p * path.generator(z)
        row = coordinates(alg.element(p.scale_left(k.element((-1)**word.count("y")))))
        entries = [(j, v) for j, v in enumerate(row) if v]
        assert len(entries) == 1
        automorphism.append(entries[0])
    for i, (j, s) in enumerate(automorphism):
        assert automorphism[j] == (i, 1/s)
        for v, (w, t) in enumerate(automorphism):
            target = coordinates(vectors[j] * vectors[w])
            projected = coordinates(vectors[i] * vectors[v])
            assert all(projected[h]*ss == target[jj]*s*t
                       for h, (jj, ss) in enumerate(automorphism))

    # K_H = H plus one copy of the source projective. In K tensor_H Hom_H(K,H)
    # this leaves one copy of K e_0 in addition to the K-summands induced from H.
    assert parent["K_cartan"] == [[2, 0], [4, 2]]
    assert parent["H_cartan"] == [[2, 0], [2, 2]]
    assert parent["right_restriction"] == [[1, 0], [1, 1]]
    assert parent["pruned_tip_I_F_G_C"] == [14, 2, 6, 2]
    projectives = [sum(row[j] for row in parent["K_cartan"]) for j in (0, 1)]
    assert projectives == [6, 2]
    regular = sum(projectives)
    extra = sum(map(sum, parent["ordinary_old_I_cartan"])) - regular
    assert extra == projectives[0]
    cycle_projectives = [regular, extra, projectives[1]]
    arm_section = 2 * sum(cycle_projectives)
    assert arm_section == 32 and 2*arm_section == parent["one_arm_two_layers"]
    labels = list(product(range(2), repeat=2))
    vertices_main = list(product(range(2), vertices, range(2)))
    vertices_tips = list(product(labels, range(3)))
    orbits = set()
    for i, v, z in vertices_main:
        orbit = [(i ^ t, rename.get(v, v) if t else v, z ^ u) for t, u in labels]
        assert len(set(orbit)) == 4
        orbits.add(tuple(sorted(orbit)))
    for label, j in vertices_tips:
        orbit = [((label[0] ^ t, label[1] ^ u), j) for t, u in labels]
        assert len(set(orbit)) == 4
        orbits.add(tuple(sorted(orbit)))
    main = 8 * len(vectors) * 4
    before = main + 4*(parent["one_tip"] + parent["one_arm_two_layers"])
    assert len(orbits) == 7 and before == 800
    return {"field":"Q", "double_point_Kronecker_dimension":len(vectors),
            "K_projective_dimensions":projectives, "local_section_cycle_summands":cycle_projectives,
            "arm_section_dimension":arm_section, "main_dimension":main,
            "arm_dimension":2*arm_section, "tip_dimension":parent["one_tip"],
            "primitive_idempotents":len(vertices_main)+len(vertices_tips),
            "before_basic":before, "basic_simples":len(orbits), "basic_dimension":before//4}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parent", type=Path, default=Path("data/auslander-reiten-counterexample/arc-264.json"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    record = calculate(json.loads(args.parent.read_text()))
    if args.check:
        assert record == json.loads(args.output.read_text())
    else:
        args.output.write_text(json.dumps(record, indent=2)+"\n")
    print("Basic dimension", record["basic_dimension"], "with", record["basic_simples"], "simples")
