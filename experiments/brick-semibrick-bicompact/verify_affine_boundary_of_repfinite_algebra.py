"""Verify a representation-finite algebra with an affine canonical boundary.

Run with uv run python experiments/brick-semibrick-bicompact/
verify_affine_boundary_of_repfinite_algebra.py --write
The string classification supplies completeness; QPA performs module operations.
"""
from __future__ import annotations

import argparse
from collections import Counter
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa

ROOT = Path(__file__).resolve().parents[2]
EDGES = [(1, 2), (1, 3), (2, 0), (3, 0), (5, 6),
         (6, 3), (6, 4), (7, 8), (8, 2), (8, 9)]
ZERO_TRIPLES = [(1, 2, 0), (1, 3, 0), (5, 6, 4), (7, 8, 9)]
U_SUPPORTS = [(3, 4, 6), (0, 2, 3, 6, 7, 8), (0, 2, 3, 5, 6, 8),
              (2, 8, 9), (1, 2, 3)]
D_SUPPORTS = [(0, 2, 3, 5, 6, 7, 8), (1, 2, 3, 4, 6),
              (1, 2, 3, 8, 9), (2, 8), (3, 6)]
CROSS = [[0, 1, 0, 0, 1], [1, 0, 0, 0, 1], [1, 0, 0, 1, 0],
         [0, 0, 1, 1, 0], [0, 1, 1, 0, 0]]


def arrow(s: int, t: int) -> str:
    return f'a{s}_{t}'


def underlying(morphism):
    """Remove QPA's padding at zero-dimensional vertex components."""
    matrix = [[0] * morphism.range.dimension for _ in range(morphism.source.dimension)]
    row = column = 0
    for s, t, block in zip(morphism.source.dimension_vector,
                           morphism.range.dimension_vector, morphism.vertex_matrices):
        for i in range(s):
            for j in range(t):
                matrix[row+i][column+j] = block[i][j]
        row += s
        column += t
    return matrix


def strings() -> list[tuple[int, ...]]:
    """Generate reduced admissible walks; any repeated vertex is an error.

    The only undirected cycle has forbidden turns, so this search terminates.
    This is word generation, not an independent module-category engine.
    """
    neighbors = {v: [] for v in range(10)}
    for s, t in EDGES:
        neighbors[s].append(t)
        neighbors[t].append(s)
    forbidden = set(ZERO_TRIPLES) | {x[::-1] for x in ZERO_TRIPLES}
    found: set[tuple[int, ...]] = set()

    def visit(word: tuple[int, ...]) -> None:
        found.add(min(word, word[::-1]))
        for v in neighbors[word[-1]]:
            if len(word) > 1 and v == word[-2]:
                continue
            if len(word) > 1 and (*word[-2:], v) in forbidden:
                continue
            assert v not in word, ('unexpected cyclic string', word, v)
            visit((*word, v))

    for v in range(10):
        visit((v,))
    return sorted(found, key=lambda w: (len(w), w))


def verify() -> dict:
    field = qpa.Field.rational()
    quiver = qpa.Quiver([str(v) for v in range(10)],
                        [(str(s), str(t), arrow(s, t)) for s, t in EDGES])
    path = qpa.PathAlgebra(field, quiver)
    relations = [path.generator(arrow(s, t)) * path.generator(arrow(t, u))
                 for s, t, u in ZERO_TRIPLES]
    algebra = path.quotient(relations)
    assert int(algebra.dimension()) == 26

    def thin(support):
        support = set(support)
        return algebra.module_from_integer_matrices(
            [int(v in support) for v in range(10)],
            [(arrow(s, t), [[1]]) for s, t in EDGES
             if s in support and t in support])

    words = strings()
    assert len(words) == 68
    assert len({tuple(sorted(w)) for w in words}) == 68
    modules = [thin(w) for w in words]
    assert all(m.hom_dimension_to(m) == 1 for m in modules)
    upper = [thin(s) for s in U_SUPPORTS]
    lower = [thin(s) for s in D_SUPPORTS]
    labels = upper + lower
    hom = [[x.hom_dimension_to(y) for y in labels] for x in labels]
    expected = [[int(i == j) for j in range(10)] for i in range(10)]
    for i in range(5):
        expected[i][5:] = CROSS[i]
    assert hom == expected
    assert all(d.ext1_dimension(u) == 0 for d in lower for u in upper)
    assert all(x.ext1_dimension(x) == 0 for x in labels)

    torsion = [m for m in modules if all(m.hom_dimension_to(u) == 0 for u in upper)]
    free = [m for m in modules if all(d.hom_dimension_to(m) == 0 for d in lower)]
    assert all(t.hom_dimension_to(f) == 0 for t in torsion for f in free)
    assert len(torsion) == 37
    projectives = [m for m in torsion if not any(m.ext1_dimensions(torsion))]
    injectives = [m for m in free if all(f.ext1_dimension(m) == 0 for f in free)]
    assert len(projectives) == len(injectives) == 10

    def same_classes(actual, wanted):
        assert len(actual) == len(wanted)
        assert all(sum(x.isomorphic_to(y) for y in wanted) == 1 for x in actual)

    recovered_lower = []
    for m in projectives:
        others = [x for x in projectives if x is not m and x.hom_dimension_to(m)]
        quotient = (qpa.MatrixModule.right_approximation_by_add_list(others, m).cokernel()
                    if others else m)
        if not quotient.is_zero:
            recovered_lower.append(quotient)
    same_classes(recovered_lower, lower)
    recovered_upper = []
    for m in injectives:
        others = [x for x in injectives if x is not m and m.hom_dimension_to(x)]
        kernel = (m.left_approximation_by_add(qpa.MatrixModule.direct_sum(others)).kernel()
                  if others else m)
        if not kernel.is_zero:
            recovered_upper.append(kernel)
    same_classes(recovered_upper, upper)

    # Check both orthogonal descriptions on the complete string list.
    assert all((m in torsion) == all(m.hom_dimension_to(f) == 0 for f in free)
               for m in modules)
    assert all((m in free) == all(t.hom_dimension_to(m) == 0 for t in torsion)
               for m in modules)
    assert all(d.hom_dimension_to(p) == 0 for d in lower
               for p in algebra.indecomposable_projectives())
    assert all(i.hom_dimension_to(u) == 0 for i in algebra.indecomposable_injectives()
               for u in upper)
    total = qpa.MatrixModule.direct_sum(labels)
    assert not total.annihilator()

    # Natural right representation of End_A(G)^op.
    boundary_arrows = [(i, 5+j, f'b{i}_{j}') for i in range(5)
                       for j in range(5) if CROSS[i][j]]
    boundary = qpa.PathAlgebra(field, qpa.Quiver(
        [str(i) for i in range(10)],
        [(str(i), str(j), a) for i, j, a in boundary_arrows]))
    maps = {(i, j): labels[i].hom_basis_to(labels[j])[0]
            for i, j, _ in boundary_arrows}
    natural = boundary.module_from_matrices(
        [m.dimension for m in labels],
        [(a, underlying(maps[i, j])) for i, j, a in boundary_arrows])
    assert natural.ext1_dimension(natural) == 0
    assert natural.hom_dimension_to(natural) == 26

    # Representative cones: the all-parameter assertion has a separate proof.
    usum = qpa.MatrixModule.direct_sum(upper)
    dsum = qpa.MatrixModule.direct_sum(lower)
    projections = usum.direct_sum_projections()
    inclusions = dsum.direct_sum_inclusions()
    sampled = []
    for lam in [1, 2, 3]:
        phi = usum.zero_map_to(dsum)
        for i, j, _ in boundary_arrows:
            term = projections[i].compose(maps[i, j]).compose(inclusions[j-5])
            if (i, j) == (0, 6):
                term = term.scale(field.element(lam))
            phi = phi.add(term)
        ker, cok = phi.kernel(), phi.cokernel()
        sampled.append({'lambda': lam, 'kernel': ker.dimension_vector,
                        'cokernel': cok.dimension_vector})
        assert ker.dimension_vector == [1]+[0]*9
        assert cok.dimension_vector == [0, 1]+[0]*8
    simples = algebra.simple_modules()
    assert simples[1].first_syzygy().ext1_dimension(simples[0]) == 2

    return {
        'field': 'Q', 'qpa_rust': version('qpa-rust'), 'python': platform.python_version(),
        'arrows': EDGES, 'zero_relations': ZERO_TRIPLES, 'algebra_dimension': 26,
        'strings': [list(w) for w in words], 'indecomposable_count': len(modules),
        'string_counts_by_dimension': dict(sorted(Counter(map(len, words)).items())),
        'upper_supports': U_SUPPORTS, 'lower_supports': D_SUPPORTS,
        'torsion_count': len(torsion), 'torsionfree_count': len(free),
        'relative_projectives': [m.dimension_vector for m in projectives],
        'relative_injectives': [m.dimension_vector for m in injectives],
        'boundary_hom_matrix': hom, 'natural_boundary_dimension': natural.dimension_vector,
        'natural_boundary_self_ext1': 0, 'double_centralizer_dimension': 26,
        'faithful': True, 'A_in_F': True, 'dual_A_in_T': True,
        'sampled_cones': sampled, 'ext2_S1_S0': 2,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    certificate = verify()
    if args.write:
        destination = ROOT / 'data/brick-semibrick-bicompact/affine-boundary-of-repfinite-algebra.json'
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(certificate, indent=2) + '\n')
    print(json.dumps({k: certificate[k] for k in [
        'algebra_dimension', 'indecomposable_count', 'string_counts_by_dimension',
        'torsion_count', 'torsionfree_count', 'natural_boundary_dimension',
        'double_centralizer_dimension', 'sampled_cones']}, indent=2))
