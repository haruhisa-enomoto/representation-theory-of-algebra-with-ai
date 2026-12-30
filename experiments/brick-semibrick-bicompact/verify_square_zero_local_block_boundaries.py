"""Verify fixed finite instances of the square-zero local-block boundary theorem.

This checks displayed presentations, brick matrices, Hom/Ext data, and
quotient filtrations. The arbitrary-field and unrestricted-size theorems
have separate proofs; this is not a counterexample search.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from importlib.metadata import version
from pathlib import Path

import qpa


def cases():
    result = []
    for p, q in ((1, 1), (2, 1), (1, 2), (2, 2)):
        identity = [[int(i == j) for j in range(p*q)] for i in range(p*q)]
        result.append((f"free-{p}-{q}", p, q, [], identity))
    result += [
        ("kill-all-1-1", 1, 1, [[1]], []),
        ("kill-all-2-2", 2, 2,
         [[int(i == j) for j in range(4)] for i in range(4)], []),
        ("one-monomial-2-2", 2, 2, [[1, 0, 0, 0]],
         [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]),
        ("diagonal-sum-2-2", 2, 2, [[1, 0, 0, 1]],
         [[1, 0, 0, -1], [0, 1, 0, 0], [0, 0, 1, 0]]),
        ("identify-paths-2-1", 2, 1, [[1, -1]], [[1, 1]]),
        ("one-diagonal-path-space-2-2", 2, 2,
         [[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, -1]], [[1, 0, 0, 1]]),
    ]
    return result


def run_case(spec, field):
    name, p, q, cubic_relations, coefficient_basis = spec
    h = len(coefficient_basis)
    assert h + len(cubic_relations) == p*q
    assert all(sum(x*y for x, y in zip(r, b)) == 0
               for r in cubic_relations for b in coefficient_basis)
    arrows = [("u", "u", f"x{i}") for i in range(p)]
    arrows += [("u", "v", "t")]
    arrows += [("v", "v", f"y{j}") for j in range(q)]
    quiver = qpa.Quiver(["u", "v"], arrows)
    path = qpa.PathAlgebra(field, quiver)
    relations = [path.generator(f"x{i}") * path.generator(f"x{j}")
                 for i in range(p) for j in range(p)]
    relations += [path.generator(f"y{i}") * path.generator(f"y{j}")
                  for i in range(q) for j in range(q)]
    cubic_paths = [path.generator(f"x{i}") * path.generator("t")
                   * path.generator(f"y{j}") for i in range(p) for j in range(q)]
    for row in cubic_relations:
        relation = path.zero()
        for c, monomial in zip(row, cubic_paths):
            if c:
                relation = relation + monomial.scale_left(field.element(c))
        relations.append(relation)
    algebra = path.quotient(relations)
    assert int(algebra.dimension()) == 2*p + 2*q + 3 + h
    brick = algebra.module_from_integer_matrices([1, 1], [("t", [[1]])])
    assert brick.hom_dimension_to(brick) == 1
    assert brick.ext1_dimension(brick) == p+q
    samples, modules = [], []
    for index in range(-1, h):
        z = [0] * h
        if index >= 0:
            z[index] = 1
        actions = []
        for i in range(p):
            x = [[0] * (h+q) for _ in range(h+q)]
            for a, row in enumerate(coefficient_basis):
                for j in range(q):
                    x[a][h+j] = row[i*q+j]
            actions.append((f"x{i}", x))
        for j in range(q):
            y = [[0] * (q+1) for _ in range(q+1)]
            y[j][q] = 1
            actions.append((f"y{j}", y))
        t = [[0] * (q+1) for _ in range(h+q)]
        for i, value in enumerate(z):
            t[i][q] = value
        for j in range(q):
            t[h+j][j] = 1
        actions.append(("t", t))
        n = algebra.module_from_integer_matrices([h+q, q+1], actions)
        assert n.hom_dimension_to(n) == 1
        assert n.ext1_dimension(n) == h
        assert brick.hom_dimension_to(n) == 0
        assert brick.ext1_dimension(n) == 0
        s1, s2 = algebra.simple_modules()
        inclusion = s2.homomorphism_to(n, [
            [[0] * (h+q)], [[0] * q + [1]],
        ])
        assert inclusion.kernel().is_zero
        quotient = inclusion.cokernel()
        quotient_actions = [(label, matrix) for label, matrix in actions
                            if label.startswith("x")]
        quotient_t = [[0] * q for _ in range(h+q)]
        for j in range(q):
            quotient_t[h+j][j] = 1
        quotient_actions.append(("t", quotient_t))
        normalized = algebra.module_from_integer_matrices([h+q, q], quotient_actions)
        assert quotient.isomorphic_to(normalized)
        bsum = qpa.MatrixModule.direct_sum([brick] * q)
        embedding = bsum.homomorphism_to(normalized, [
            [[0] * h + [int(i == j) for j in range(q)] for i in range(q)],
            [[int(i == j) for j in range(q)] for i in range(q)],
        ])
        assert embedding.kernel().is_zero
        coker = embedding.cokernel()
        if h:
            assert coker.isomorphic_to(qpa.MatrixModule.direct_sum([s1] * h))
        else:
            assert coker.is_zero
        modules.append(n)
        samples.append({"z": z, "dimension_vector": n.dimension_vector,
                        "end": 1, "self_ext1": h, "Hom_B_N": 0,
                        "Hom_N_B": n.hom_dimension_to(brick),
                        "Ext1_B_N": 0, "quotient_filtration_checked": True})
    hom = [[x.hom_dimension_to(y) for y in modules] for x in modules]
    assert hom == [[int(i == j) for j in range(len(modules))]
                   for i in range(len(modules))]
    return {"case": name, "p": p, "q": q, "h": h,
            "cubic_relation_rows": cubic_relations,
            "coefficient_space_basis": coefficient_basis,
            "algebra_dimension": int(algebra.dimension()),
            "B_end": 1, "B_self_ext1": p+q,
            "samples": samples, "semibrick_hom_matrix": hom}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    answer = {"backend": "qpa-rust", "version": version("qpa-rust"),
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "module_side": "right", "path_order": "traversal", "fields": {}}
    for name, field in (("Q", qpa.Field.rational()),
                        ("F2", qpa.Field.prime(2)), ("F3", qpa.Field.prime(3))):
        answer["fields"][name] = [run_case(spec, field) for spec in cases()]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(answer, indent=2) + "\n")
    print(f"Verified ten presentations over each of Q, F2, F3; wrote {args.output}")
