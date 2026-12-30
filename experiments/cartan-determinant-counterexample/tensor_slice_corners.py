"""Exterior-square minors, double cubic characters, and omitted simple profiles."""

from itertools import combinations, permutations
from math import prod
import json
from pathlib import Path
import subprocess
import sys

from sympy import Matrix, QQ
from sympy.polys.matrices import DomainMatrix

root = next(
    p
    for p in Path(__file__).resolve().parents
    if (p / "lib/four_axis_integral_qpa.py").is_file()
)
sys.path.insert(0, str(root))
from lib.four_axis_cubic_qpa import integral_hom_dimension
from lib.four_axis_integral_qpa import equations, generator_models, integral_rank


def hom(source, target):
    variables, rows = equations(source, target)
    return variables - integral_rank(rows)


def ordered_report():
    C = Matrix(
        [[21, 22, 102, 143], [22, 21, 102, 143], [56, 56, 265, 372], [88, 88, 417, 585]]
    )
    vertices = range(4)
    edges = list(combinations(vertices, 2))
    proper = [
        [int(C.extract(s, s).det()) for s in combinations(vertices, r)]
        for r in (1, 2, 3)
    ]
    assert C.det() == 1 and all(abs(v) > 1 for level in proper for v in level)
    wedge = Matrix([[C.extract(a, b).det() for b in edges] for a in edges])
    minima = [
        min(abs(int(wedge.extract(s, s).det())) for s in combinations(range(6), r))
        for r in range(1, 6)
    ]
    assert min(minima) > 1 and wedge.det() == 1
    fixed_shells = []
    for nonfixed in ([], edges):
        levels = []
        for r in range(5):
            ds = []
            for diag in combinations(vertices, r):
                pairs = nonfixed + [(i, i) for i in diag]
                invariant = Matrix(
                    [
                        [
                            C[i, k] * C[j, l] + (C[i, l] * C[j, k] if k != l else 0)
                            for k, l in pairs
                        ]
                        for i, j in pairs
                    ]
                )
                ds.append(int(invariant.det()))
            assert -1 not in ds
            levels.append(sorted(set(ds)))
        fixed_shells.append(levels)
    return {
        "proper_base_by_size": proper,
        "proper_exterior_minimum_by_size": minima,
        "fixed_shells": fixed_shells,
    }


def resolution_data():
    p = (
        root
        / "data/cartan-determinant-counterexample/2026-11-20-four-axis-integral-resolutions.json"
    )
    if p.is_file():
        return json.loads(p.read_text())["hosts"]
    executable = (
        root
        / "experiments/cartan-determinant-counterexample/four_axis_integral_resolutions.py"
    )
    result = subprocess.run(
        [sys.executable, str(executable), "--host", "both"],
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)["hosts"]


def norm(alpha):
    coefficients = [int(v) for v in alpha.to_list()]
    a, b = ([0, 0] + coefficients)[-2:]
    # a is the coefficient of omega, b the constant.
    return a * a - a * b + b * b


def perfect_matchings(vertices):
    if not vertices:
        yield ()
        return
    for index, other in enumerate(vertices[1:], 1):
        remainder = vertices[1:index] + vertices[index + 1 :]
        for matching in perfect_matchings(remainder):
            yield ((vertices[0], other),) + matching


def matching_report(euler, exceptional):
    # Two through four omitted transpose orbits with disjoint exceptional ends.
    # Each nontrivial coordinate slice omits only one exceptional simple.
    result = []
    E = [[int(c) for c in row] for row in euler.tolist()]
    for m in (2, 3, 4):
        perms = [
            (p, (-1) ** sum(i > j for i, j in combinations(p, 2)))
            for p in permutations(range(m))
        ]
        tested = 0
        for ends in combinations(exceptional, 2 * m):
            for matching in perfect_matchings(ends):
                dets = []
                for sign in (1, -1):
                    minor = [
                        [
                            E[i][k] * E[j][l] + sign * E[i][l] * E[j][k]
                            for k, l in matching
                        ]
                        for i, j in matching
                    ]
                    dets.append(
                        sum(
                            s * prod(minor[i][p[i]] for i in range(m)) for p, s in perms
                        )
                    )
                assert min(dets) >= 0 or any(abs(d) != 1 for d in dets)
                tested += 1
        result.append(tested)
    assert result == [378, 1260, 945]
    return result


def one_orbit_report(host, resolutions, names, models):
    ids = list(range(14)) + ([14, 15] if host == "Y" else [16, 17])
    labels = [names[i] for i in ids]
    C = Matrix([[hom(models[i], models[j]) for j in ids] for i in ids])
    assert C.det() == 1
    E = C.inv()
    sub = [i for i in ids if i != 2]
    reduced = [names[i] for i in sub]
    omega = QQ.cyclotomic_field(3)
    z = omega.unit
    graded = DomainMatrix(
        [
            [
                sum(
                    (
                        omega(integral_hom_dimension(models[i], models[j], r)) * z**r
                        for r in range(3)
                    ),
                    omega.zero,
                )
                for j in sub
            ]
            for i in sub
        ],
        (len(sub), len(sub)),
        omega,
    )
    assert norm(graded.det()) == 1
    inverse = graded.inv().to_list()
    terms = {r["target"]: r["steps"] for r in resolutions["resolutions"]}

    def ext(x, y):
        return {
            s["degree"]: s["projectives"].count(y)
            for s in terms[x]
            if y in s["projectives"]
        }

    graded_obstructions = []
    exceptional = []
    other = []
    for i, j in combinations(range(len(ids)), 2):
        a, b = labels[i], labels[j]
        p, q = E[i, i] * E[j, j], E[i, j] * E[j, i]
        fixed, anti = int(p + q), int(p - q)
        if (fixed, anti) not in ((-1, -1), (-1, 1), (1, -1)):
            continue
        if p == 0:
            assert host == "W" and {a, b} == {"L", "gL"} and (fixed, anti) == (1, -1)
            assert not E[i, i] and not E[j, j]
            assert ext(a, a) == ext(b, b) == {3: 1, 4: 2, 5: 1, 7: 1}
            ii, jj = reduced.index(a), reduced.index(b)
            assert (
                not inverse[ii][ii] * inverse[jj][jj]
                and inverse[ii][jj] * inverse[jj][ii] == omega.one
            )
            other.append([a, b, fixed, anti])
        elif {a, b}.intersection(("T3", "T4")):
            t, s = (a, b) if a in ("T3", "T4") else (b, a)
            assert not ext(t, t) and not ext(s, t)
            self_ext = ext(s, s)
            assert self_ext in ({3: 3, 4: 1}, {3: 1, 5: 1})
            exceptional.append([t, s, self_ext])
        else:
            ii, jj = reduced.index(a), reduced.index(b)
            x = inverse[ii][ii] * inverse[jj][jj]
            y = inverse[ii][jj] * inverse[jj][ii]
            assert norm(x) != 1 or y
            graded_obstructions.append([a, b, norm(x), norm(y)])
    if host == "Y":
        assert {a for a in labels if ext(a, "T4")} == {"T3"}
        assert {a for a in labels if ext(a, "T3")} == {"T2", "C", "gC"}
    assert [len(graded_obstructions), len(exceptional), len(other)] == (
        [22, 8, 0] if host == "Y" else [12, 4, 1]
    )
    exc = [i for i, x in enumerate(labels) if not ext(x, x)]
    assert [labels[i] for i in exc] == [
        "T2",
        "T3",
        "T4",
        "B",
        "gB",
        "C",
        "gC",
        "D",
        "gD",
    ]
    return {
        "exceptional_matching_counts_by_size": matching_report(E, exc),
        "cubic_obstructions_with_norms": graded_obstructions,
        "exceptional_zero_cross_and_positive_self_ext": exceptional,
        "zero_slice_determinants": other,
    }


if __name__ == "__main__":
    names, models = generator_models()
    resolutions = resolution_data()
    four_axis = {
        h: one_orbit_report(h, resolutions[h], names, models) for h in ("Y", "W")
    }
    print(json.dumps({"ordered": ordered_report(), "four_axis": four_axis}, indent=2))
