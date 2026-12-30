"""Exact endpoint-multiplication certificate for the four-simple out-fork.

Reads a frozen owner-applet snapshot; performs only face-ring linear algebra.
Run from the repository root with uv run python experiments/wide-sperner/
endpoint_face_ring_probe.py. The note records the resulting product obstruction.
"""

import json
from itertools import combinations, combinations_with_replacement
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/wide-sperner/endpoint_face_ring_v1.json"
record = json.loads(DATA.read_text())
raw = record["raw"]
indecs = list(map(str, raw["indecomposables"]))
assert indecs == ["1", "2", "3", "4", "a", "b", "c", "!b*c"]
tors = [frozenset(map(str, s)) for s in raw["tors"]]
stt = [frozenset(map(str, s)) for s in raw["support_tau_tilting"]]
semibricks = [frozenset(map(str, s)) for s in raw["semibricks"]]
wides = [frozenset(map(str, s)) for s in raw["wides"]]
assert len(tors) == len(stt) == len(semibricks) == len(wides) == 32

supports = {
    "1": {1}, "2": {2}, "3": {3}, "4": {4}, "a": {1, 2},
    "b": {2, 3}, "c": {2, 4}, "!b*c": {2, 3, 4},
}


def least_container(classes, subset):
    candidates = [s for s in classes if subset <= s]
    minimal = min(candidates, key=len)
    assert all(minimal <= s for s in candidates)
    return minimal


facets = {}
for modules in stt:
    support = set().union(*(supports[m] for m in modules))
    facet = modules | {f"q{i}" for i in range(1, 5) if i not in support}
    assert len(facet) == 4
    torsion = least_container(tors, modules)
    assert torsion not in facets
    facets[torsion] = facet

wide_by_tors, semibrick_by_tors = {}, {}
for semibrick in semibricks:
    torsion = least_container(tors, semibrick)
    assert torsion not in wide_by_tors
    wide_by_tors[torsion] = least_container(wides, semibrick)
    semibrick_by_tors[torsion] = semibrick

order = sorted(tors, key=lambda s: (len(s), tuple(sorted(s))))
old_faces, restrictions = set(), {}
for torsion in order:
    facet = facets[torsion]
    faces = {frozenset(c) for r in range(5) for c in combinations(facet, r)}
    restriction = frozenset(v for v in facet if facet - {v} in old_faces)
    assert faces - old_faces == {face for face in faces if restriction <= face}
    assert len(restriction) == len(semibrick_by_tors[torsion])
    restrictions[torsion] = restriction
    old_faces.update(faces)

rank_tors = {r: [t for t in order if len(restrictions[t]) == r] for r in range(5)}
assert [len(rank_tors[r]) for r in range(5)] == [1, 8, 14, 8, 1]
xs = sp.symbols("x1 x2 x3 x4 xa xb xc xf")
symbol = dict(zip(indecs, xs))
gvec = {name: sp.Matrix(g) for name, g in record["g_vectors"].items()}
for i in range(4):
    qi = f"q{i + 1}"
    gvec[qi] = -sp.eye(4)[:, i]
    symbol[qi] = sum(gvec[name][i] * symbol[name] for name in indecs)
assert {abs(sp.Matrix.hstack(*(gvec[v] for v in f)).det()) for f in facets.values()} == {1}

vertices = list(symbol)
# Check flagness in the captured complex before using its quadratic ideal.
for size in range(3, len(vertices) + 1):
    for subset in combinations(vertices, size):
        if all(frozenset(pair) in old_faces for pair in combinations(subset, 2)):
            assert frozenset(subset) in old_faces
ideal2 = [sp.expand(symbol[u] * symbol[v]) for u, v in combinations(vertices, 2)
          if frozenset((u, v)) not in old_faces]


def restriction_monomial(torsion):
    return sp.prod(symbol[v] for v in restrictions[torsion])


def quotient_coordinates(degree):
    exponents = []
    for indices in combinations_with_replacement(range(len(xs)), degree):
        exponent = [0] * len(xs)
        for i in indices:
            exponent[i] += 1
        exponents.append(tuple(exponent))

    def vector(polynomial):
        poly = sp.Poly(sp.expand(polynomial), *xs)
        return sp.Matrix([poly.coeff_monomial(m) for m in exponents])

    relations = ideal2 if degree == 2 else [f * x for f in ideal2 for x in xs]
    ideal = sp.Matrix.hstack(*(vector(f) for f in relations))
    quotient = sp.Matrix.vstack(*(v.T for v in ideal.T.nullspace()))
    basis = sp.Matrix.hstack(*(vector(restriction_monomial(t)) for t in rank_tors[degree]))
    assert quotient.rows == len(rank_tors[degree])
    coords = (quotient * basis).inv() * quotient
    assert coords * ideal == sp.zeros(coords.rows, ideal.cols)
    assert coords * basis == sp.eye(coords.rows)
    return lambda poly: coords * vector(poly)


coord2, coord3 = quotient_coordinates(2), quotient_coordinates(3)
matrices = [sp.Matrix.hstack(*(coord3(restriction_monomial(u) * restriction_monomial(t))
                              for t in rank_tors[1])) for u in rank_tors[2]]
forbidden = [(r, c) for r, v in enumerate(rank_tors[3])
             for c, t in enumerate(rank_tors[1]) if not wide_by_tors[t] <= wide_by_tors[v]]
support_system = sp.Matrix([[m[r, c] for m in matrices] for r, c in forbidden])
assert support_system.rank() == 4
assert len(support_system.nullspace()) == 10

# An integral class with an invertible endpoint-supported multiplication map.
x1, x2, x3, x4, xa, xb, xc, xf = xs
q = 2 * xa * xf + xa * x2 + 2 * x3 * x4 + 2 * xa * xb
qmatrix = sp.Matrix.hstack(*(coord3(q * restriction_monomial(t)) for t in rank_tors[1]))
assert all(qmatrix[r, c] == 0 for r, c in forbidden)
assert qmatrix.det() == 64

# In contrast, every endpoint-supported square of a linear class is singular.
z = sp.symbols("a0:8")
square_coords = sum((z[j] * z[k] * coord2(xs[j] * xs[k])
                     for j in range(8) for k in range(8)), sp.zeros(14, 1))
equations = list(dict.fromkeys(sp.factor(e) for e in support_system * square_coords if e != 0))
expected_equations = [
    2 * z[4] * (2 * z[1] - z[5] - z[6]),
    2 * (z[1] - z[5]) * (z[1] - z[6]),
    2 * z[0] * z[2] - 2 * z[2] * z[4] + 2 * z[2] * z[7] - z[6]**2 + 2 * z[6] * z[7] - z[7]**2,
    2 * z[0] * z[3] - 2 * z[3] * z[4] + 2 * z[3] * z[7] - z[5]**2 + 2 * z[5] * z[7] - z[7]**2,
]
assert len(equations) == len(expected_equations), equations
assert all(sp.expand(a-b) == 0 for a,b in zip(equations,expected_equations)), equations
square_matrix = sum((square_coords[j] * matrices[j] for j in range(14)), sp.zeros(8))
branches = [
    {z[4]: 0, z[1]: z[5]},
    {z[4]: 0, z[1]: z[6]},
    {z[5]: z[1], z[6]: z[1]},
]
# The first two support equations imply the union of these three branches.
assert all(square_matrix.subs(branch).det(method="domain-ge") == 0 for branch in branches)

certificate = {
    "whitney": [1, 8, 14, 8, 1],
    "source_semibricks": [sorted(semibrick_by_tors[t]) for t in rank_tors[1]],
    "target_semibricks": [sorted(semibrick_by_tors[t]) for t in rank_tors[3]],
    "support_system_rank": 4,
    "supported_degree_two_dimension": 10,
    "q": str(q),
    "q_matrix": [[str(e) for e in row] for row in qmatrix.tolist()],
    "q_determinant": 64,
    "square_support_equations": [str(e) for e in equations],
    "square_branch_determinants": [0, 0, 0],
}
if "certificate" in record:
    assert record["certificate"] == certificate
else:
    record["certificate"] = certificate
    DATA.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
print("PASS: full degree-two support space has dimension 10; q has determinant 64.")
print("PASS: every endpoint-supported square has determinant zero (three exact branches).")
