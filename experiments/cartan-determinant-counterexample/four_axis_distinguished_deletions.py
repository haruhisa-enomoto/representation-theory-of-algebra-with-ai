"""Integral ordinary and cubic Cartan data after deleting T2 and optionally K."""

import json
from pathlib import Path
import sys
from sympy import Matrix, QQ
from sympy.polys.matrices import DomainMatrix

root = next(p for p in Path(__file__).resolve().parents if (p / "lib/four_axis_integral_qpa.py").is_file())
sys.path.insert(0, str(root))
from lib.four_axis_integral_qpa import equations, generator_models, integral_rank
from lib.four_axis_cubic_qpa import integral_hom_dimension

names, models = generator_models()
models = models[:16]
names = names[:16]


def pure_residual(kernel):
    degrees, arrows = kernel
    levels = []
    combined = [{} for _ in arrows]
    for killed, shift in ((6, 0), (8, 2)):
        keep = [x for x in range(9) if x != killed]
        offset = len(levels)
        levels.extend((degrees[x] + shift) % 3 for x in keep)
        for output, original in zip(combined, arrows):
            output.update({(keep.index(i)+offset, keep.index(j)+offset): a for (i,j),a in original.items() if i != killed and j != killed})
    # Index 5 is r3 in Y, index 15 is r4 in gY. Impose r3+r4=0.
    kill, counterpart = 5, 15
    assert levels[kill] == levels[counterpart]
    result = [{} for _ in arrows]
    for output, original in zip(result, combined):
        for (i, j), a in original.items():
            assert i != kill
            if j == kill:
                j, a = counterpart, -a
            key = i-int(i>kill), j-int(j>kill)
            output[key] = output.get(key, 0)+a
    return levels[:kill]+levels[kill+1:], result


simple = ([0], [{} for _ in range(4)])
models.extend([simple, pure_residual(models[13])])
names.extend(["k", "Z"])
permutation = [0,1,2,4,3,6,5,8,7,10,9,12,11,13,15,14,16,17]


def hom(source, target):
    variables, rows = equations(source, target)
    return variables-integral_rank(rows)


H = Matrix([[hom(x,y) for y in models] for x in models])


def sectors(base):
    reps = [i for i in base if i <= permutation[i]]
    double = [i for i in reps if i < permutation[i]]
    fixed = Matrix([[sum(H[i,x] for x in {j,permutation[j]}) for j in reps] for i in reps])
    anti = Matrix([[H[i,j]-H[i,permutation[j]] for j in double] for i in double])
    return list(map(int, [H.extract(base,base).det(), fixed.det(), anti.det()]))


def schur(base):
    Q = [13,14,15]
    c = Matrix([sum(H[i,j] for j in Q)-H[i,16] for i in base])
    w = H.extract(base,base).inv()*c
    constant = 1+sum(H[i,j] for i in Q for j in Q)-sum(H[i,16] for i in Q)-sum(w[j]*sum(H[i,x] for i in Q) for j,x in enumerate(base))
    return {"constant":int(constant), "weights": {names[i]:int(v) for i,v in zip(base,w) if v}}


def primitive(base):
    vertices = [i for i in base if i != 2]
    field = QQ.cyclotomic_field(3)
    z = field.unit
    matrix = []
    for i in vertices:
        row = []
        for j in vertices:
            row.append(sum((field(integral_hom_dimension(models[i],models[j],d))*z**d for d in range(3)),field.zero))
        matrix.append(row)
    return int(field.to_sympy(DomainMatrix(matrix,(len(vertices),len(vertices)),field).det()))


if __name__ == "__main__":
    singles = list(range(1,14))
    doubles = list(range(1,13))
    smooth = singles+[14,15]
    # The map C+gC -> T2 is the difference of the canonical quotients.
    # T3 is its pullback kernel. The rank identity proves exactness on Hom.
    for i in smooth:
        assert H[i,9]+H[i,10]-H[i,1] == H[i,0]
    families = {"smooth_host_minus_T2":smooth,"point_core_minus_T2":singles,
                "smooth_host_minus_T2_K":doubles+[14,15],"point_core_minus_T2_K":doubles,
                "pure_residual_minus_T2_K":doubles+[17],"pure_residual_minus_T2":singles+[17]}
    report = {name:{"sectors":sectors(base),"primitive_cubic":primitive(base)} for name,base in families.items()}
    assert [v["primitive_cubic"] for v in report.values()] == [1,4,-2,-2,-2,4]
    assert [v["sectors"] for v in report.values()] == [[1,1,1],[1,-1,-1],[1,1,1],[1,-1,-1],[1,-1,-1],[1,-1,-1]]
    rows = [schur(x) for x in [list(range(14)),singles,doubles]]
    assert rows[1] == rows[2]
    print(json.dumps({"families":report,"point_Schur_coefficients":rows},indent=2))
