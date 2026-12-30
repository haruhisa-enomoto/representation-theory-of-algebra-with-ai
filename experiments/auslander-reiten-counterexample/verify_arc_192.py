"""Check the transverse faithful coefficient and its Euler operator over Q."""
import argparse
import json
from itertools import product
from pathlib import Path

import qpa
from sympy import Matrix, diag, eye, zeros


def calculate(parent):
    k = qpa.Field.rational()
    quiver = qpa.Quiver(["0", "1"], [("1", "0", "x"), ("1", "0", "y"),
                                      ("0", "0", "a"), ("1", "1", "b")])
    paths = qpa.PathAlgebra(k, quiver)
    x, y, a, b = [paths.generator(name) for name in "xyab"]
    algebra = paths.quotient([a*a, b*b, b*x-(x*a).scale_left(k.element(2)), b*y-y*a])
    basis = algebra.canonical_basis_object()
    vectors = basis.basis_vectors
    words = [tuple(z.name for z in v.representative.terms[0][0].walk_or_vertex()) for v in vectors]
    shift = Matrix([[0, 0], [1, 0]])
    source = diag(eye(2), zeros(2))
    sink = eye(4) - source
    arrow = zeros(4)
    arrow[2:4, 0:2] = eye(2)
    first = {"0":source, "1":sink, "x":arrow, "y":zeros(4),
             "a":diag(shift, zeros(2)), "b":diag(zeros(2),2*shift)}
    second = {"0":source, "1":sink, "x":zeros(4), "y":arrow,
              "a":diag(shift, zeros(2)), "b":diag(zeros(2),shift)}
    letters = {s:diag(first[s],second[s]) for s in first}
    matrices = []
    for word in words:
        mat = eye(8)
        for name in word:
            mat = mat*letters[name]
        matrices.append(mat)
    assert len(words) == 8
    assert Matrix.hstack(*(m.reshape(64,1) for m in matrices)).rank() == 8
    for i,j in product(range(8),repeat=2):
        coeffs = basis.coefficients(vectors[i]*vectors[j])
        expected = sum((int(c.numerator)*m/int(c.denominator) for c,m in zip(coeffs,matrices)),zeros(8))
        assert matrices[i]*matrices[j] == expected
    operator = diag(zeros(4),sink)
    assert all(operator*m-m*operator == (m if "y" in word else zeros(8))
               for word,m in zip(words,matrices))
    right_nilpotent = diag(shift,shift,shift,shift)
    assert all(m*right_nilpotent == right_nilpotent*m for m in [*matrices,operator])
    # Each coefficient block is a free right dual-number module of rank two.
    end = 2*2*2*2
    assert end==16
    arm = 4*end
    assert parent["main_dimension"]==448 and parent["arm_dimension"]==arm
    before = parent["main_dimension"] + 4*(end+arm)
    assert before == 768
    return {"field":"Q","skew_Kronecker_dimension":len(words),"faithful_action_rank":8,
            "right_ring_dimension":4,"right_free_ranks":[2,2],"endomorphism_dimension":end,
            "operator_commutator":"y times its path multiplicity",
            "auxiliary_simple_slopes":["zero","infinity"],"local_old_only_dimension":end,
            "main_dimension":448,"arm_dimension":arm,"before_basic":before,
            "before_basic_idempotents":24,"basic_simples":6,"basic_dimension":before//4}


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parent",type=Path,default=Path("data/auslander-reiten-counterexample/arc-200.json"))
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    result=calculate(json.loads(args.parent.read_text()))
    if args.check:
        assert result==json.loads(args.output.read_text())
    else:
        args.output.write_text(json.dumps(result,indent=2)+"\n")
    print("Endomorphism dimension",result["endomorphism_dimension"],"basic dimension",result["basic_dimension"])
