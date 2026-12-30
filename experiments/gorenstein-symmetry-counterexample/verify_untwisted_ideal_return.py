"""Compute the saturated kernel for the untwisted point ideal on P^3 over Q."""

import argparse
import json
from pathlib import Path
import subprocess
import tempfile

import sympy as sp


def macaulay_matrix(matrix):
    def coefficient(value):
        return str(value).replace("**", "^")

    return (
        "matrix{"
        + ",".join(
            "{" + ",".join(coefficient(value) for value in row) + "}"
            for row in matrix.tolist()
        )
        + "}"
    )


def macaulay_program():
    x, y, z, h = sp.symbols("x y z h")
    basis = sp.eye(3)
    traceless = [
        basis[:, i] * basis[:, j].T for i in range(3) for j in range(3) if i != j
    ] + [sp.diag(1, -1, 0), sp.diag(0, 1, -1)]
    top_evaluation = sp.Matrix.hstack(*traceless)
    linear_generators = sp.Matrix.hstack(*top_evaluation.nullspace())
    parameters = sp.Matrix([[x, y, z]])
    ideal_generators = sp.diag(*([parameters] * 8)) * linear_generators
    assert ideal_generators.shape == (8, 21)

    fibre = sp.eye(4)
    socle = fibre[:, 0]
    zero = sp.zeros(4, 1)
    # E_2 has one socle vector and three tangent vectors; h homogenizes
    # multiplication without changing the sheaf on the chart h=1.
    point_relations = sp.Matrix.hstack(
        *[
            variable * fibre[:, j] - (h * socle if j == i + 1 else zero)
            for i, variable in enumerate((x, y, z))
            for j in range(4)
        ]
    )
    # D(m/m^3) comprises three linear and six symmetric quadratic forms.
    point_maps = []
    for i in range(3):
        point_maps.extend(h * socle if j == i else zero for j in range(3))
    for i in range(3):
        for j in range(i, 3):
            point_maps.extend(
                h * fibre[:, j + 1]
                if v == i
                else (h * fibre[:, i + 1] if v == j else zero)
                for v in range(3)
            )
    return f"""
R=QQ[x,y,z,h];
I=ideal(x,y,z);
QI={macaulay_matrix(ideal_generators)};
Z=coker QI;
CZ=res Z;
assert(degrees CZ_0==toList(8:{{0}}));
assert(degrees CZ_1==toList(21:{{1}}));
assert(degrees CZ_2==join(toList(15:{{2}}),{{{{3}}}}));
assert(degrees CZ_3==toList(3:{{4}}));
Qrels=CZ.dd_2;
Er={macaulay_matrix(point_relations)};
Eg={macaulay_matrix(sp.Matrix.hstack(*point_maps))};
targetM=(R^4)++(target Qrels);
cubic=map(R^4,source Qrels,(i,j)->if i==0 and first (degrees source Qrels)#j==3 then h^3 else 0_R);
assert(cubic*CZ.dd_3 % Er==0);
Mr=(Er++Qrels) + map(targetM,source Er++source Qrels,(i,j)->if i<4 and j>=12 then cubic_(i,j-12) else 0_R);
M=coker Mr;
Ip=module I;
F=(directSum apply(9,j->Ip))++R^{{21:-1}};
fm=map(M,F,Eg++id_(R^{{21:-1}}));
assert(isWellDefined fm);
assert(dim(coker fm)==0);
N=minimalPresentation kernel fm;
P=res N;
expected={{join(toList(23:{{1}}),toList(16:{{2}}),{{{{3}}}}),join(toList(16:{{2}}),toList(3:{{3}}),toList(3:{{4}})),toList(4:{{4}})}};
assert(length P == 2);
scan(3,j->assert(degrees P_j == expected#j));
assert((P.dd_2)^{{19..21}} == 0);
scan(3,j->print("Degrees " | toString j | " " | toString apply(degrees P_j,first)));
Fminus=(directSum apply(6,j->Ip))++R^{{21:-1}};
onlyQuadratic=Eg_{{9..26}};
fmMinus=map(M,Fminus,onlyQuadratic++id_(R^{{21:-1}}));
assert(isWellDefined fmMinus);
assert(dim(coker fmMinus)==0);
Pminus=res(minimalPresentation kernel fmMinus);
expectedMinus={{join(toList(15:{{1}}),toList(15:{{2}}),{{{{3}}}}),join(toList(10:{{2}}),toList(3:{{4}})),{{{{5}}}}}};
assert(length Pminus==2);
scan(3,j->assert(degrees Pminus_j==expectedMinus#j));
scan(3,j->print("Minus " | toString j | " " | toString apply(degrees Pminus_j,first)));
Fdouble=R^{{3:-2}}++R^{{21:-1}};
tangentTop=matrix{{{{0,0,0}},{{h^2,0,0}},{{0,h^2,0}},{{0,0,h^2}}}};
fmDouble=map(M,Fdouble,tangentTop++id_(R^{{21:-1}}));
assert(isWellDefined fmDouble);
assert(dim(coker fmDouble)==0);
Pdouble=res(minimalPresentation kernel fmDouble);
expectedDouble={{join(toList(15:{{2}}),toList(9:{{3}})),toList(9:{{4}}),{{{{6}}}}}};
assert(length Pdouble==2);
scan(3,j->assert(degrees Pdouble_j==expectedDouble#j));
scan(3,j->print("Double " | toString j | " " | toString apply(degrees Pdouble_j,first)));
print "All assertions passed";
"""


def verify(m2):
    with tempfile.TemporaryDirectory() as directory:
        script = Path(directory) / "untwisted-ideal.m2"
        script.write_text(macaulay_program())
        run = subprocess.run(
            [m2, "--script", str(script)], capture_output=True, text=True
        )
    if run.returncode != 0 or "All assertions passed" not in run.stdout:
        raise RuntimeError(run.stdout + run.stderr)
    tables = {"Degrees": [], "Minus": [], "Double": []}
    for line in run.stdout.splitlines():
        if line.startswith(("Degrees ", "Minus ", "Double ")):
            label, degree, entries = line.split(" ", 2)
            rows = tables[label]
            assert int(degree) == len(rows)
            shifts = [int(value) for value in entries.strip("{}").split(",")]
            rows.append(
                {str(value): shifts.count(value) for value in sorted(set(shifts))}
            )
    assert all(len(rows) == 3 for rows in tables.values())
    m2_version = subprocess.check_output([m2, "--version"], text=True).strip()
    return dict(
        field="Q",
        macaulay2=m2_version,
        sympy=sp.__version__,
        free_resolution_by_homological_degree=tables["Degrees"],
        minus_five_free_resolution=tables["Minus"],
        minus_six_free_resolution=tables["Double"],
        last_differential_to_three_degree_four_rows="zero",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--output", type=Path)
    action.add_argument("--verify", type=Path)
    parser.add_argument("--macaulay2", default="M2")
    args = parser.parse_args()
    result = json.dumps(verify(args.macaulay2), indent=2) + "\n"
    if args.verify:
        if json.loads(result) != json.loads(args.verify.read_text()):
            raise SystemExit(
                "The untwisted ideal certificate differs from the exact calculation."
            )
        print("Untwisted ideal certificate verified.")
    elif args.output:
        args.output.write_text(result)
    else:
        print(result, end="")
