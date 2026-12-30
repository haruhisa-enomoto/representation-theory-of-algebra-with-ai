"""Certify the mixed coefficient row for the adjoint relative complex.

The row has dimension 252. Its contribution alone bounds the corresponding
corner above the current ARC record, even after the specified cancellations.
The code does not assert existence of normalized branch lifts.
"""

import argparse
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
import re
import time

import qpa


EXPECTED = {1: [96,62,56,38]}
CARTAN = [[32, 16, 16, 8], [16, 16, 8, 8],
          [16, 8, 16, 8], [8, 8, 8, 8]]


def scalar_string(value):
    return value.numerator if value.denominator == "1" else value.numerator + "/" + value.denominator


def scalar(field, value):
    fraction = Fraction(value)
    return field.element(fraction.numerator, fraction.denominator)


def sparse_matrices(matrices):
    return [[[i, j, scalar_string(value)]
             for i, row in enumerate(matrix) for j, value in enumerate(row)
             if not value.is_zero] for matrix in matrices]


def load_map(source, target, entries, field):
    matrices = []
    for rows, columns, nonzero in zip(source.dimension_vector, target.dimension_vector,
                                       entries, strict=True):
        # QPA retains a physical zero row/column at a zero-dimensional vertex.
        matrix = [[field.element(0) for _ in range(max(1, columns))]
                  for _ in range(max(1, rows))]
        for i, j, value in nonzero:
            matrix[i][j] = scalar(field, value)
        matrices.append(matrix)
    return source.homomorphism_to(target, matrices)


def make_algebra(field, record, dual):
    arrows = record["arrows"] if dual else record["arrows"][:-1]
    paths = qpa.PathAlgebra(field, qpa.Quiver(record["vertices"], [tuple(a) for a in arrows]))
    relations = []
    for expression in record["relations"] if dual else record["relations"][:21]:
        terms = re.findall(r"\((-?\d+)\)\*([A-Za-z0-9_*^]+)", expression)
        assert "+".join(f"({c})*{w}" for c, w in terms) == expression
        value = paths.zero()
        for coefficient, word in terms:
            term = None
            for factor in word.split("*"):
                name, _, exponent = factor.partition("^")
                for _ in range(int(exponent or "1")):
                    term = paths.generator(name) if term is None else term * paths.generator(name)
            value += term.scale_left(field.element(int(coefficient)))
        relations.append(value)
    return paths.quotient(relations)


def projective(algebra, description):
    indecomposables = algebra.indecomposable_projectives()
    return qpa.MatrixModule.direct_sum([indecomposables[i - 1] for i in description])


def polynomial_record(poly):
    return [[scalar_string(coefficient), [g.name for g in path.walk_or_vertex()]]
            for path, coefficient in poly.terms]


def load_polynomial(algebra, field, record):
    value = algebra.zero()
    for coefficient, names in record:
        term = None
        for name in names:
            term = algebra.generator(name) if term is None else term * algebra.generator(name)
        value += term.scale_left(scalar(field, coefficient))
    return value


def projective_map_record(differential):
    return {"source": differential.source.projective_description(),
            "range": differential.range.projective_description(),
            "matrix": [[polynomial_record(p) for p in row]
                       for row in differential.projective_matrix()]}


def load_projective_map(record, algebra, field):
    source = projective(algebra, record["source"])
    target = projective(algebra, record["range"])
    generators = [p.minimal_generating_set()[0] for p in target.direct_sum_summands()]
    inclusions = target.direct_sum_inclusions()
    answer = source.zero_map_to(target)
    for column, projection in enumerate(source.direct_sum_projections()):
        value = target.zero_element()
        for row, inclusion in enumerate(inclusions):
            coefficient = load_polynomial(algebra, field, record["matrix"][row][column])
            if not coefficient.is_zero:
                value += inclusion.image(generators[row].act_by_quotient_element(coefficient))
        if not value.is_zero:
            answer += projection.compose(value.hom_from_projective())
    return answer


def seed_module(base,vertex):
    assert vertex == 1
    choices=[('N','N'),('N','s'),('s','N'),('s','s')][vertex]
    dims=[int(all(choice=='N' or v=='f' for choice,v in zip(choices,corner))) for corner in ['ee','ef','fe','ff']]
    actions=[]
    for source,target,name in base.quiver.arrows:
        if dims[base.quiver.vertices.index(source)] and dims[base.quiver.vertices.index(target)]:
            factor=int(name[1])-1
            value=int(choices[factor]=='N' and name[0]=='u')
            actions.append((name,[[qpa.Field.rational().element(value)]]))
    n=qpa.QuiverAlgebra.from_quotient_algebra(base).right_module_over_path_algebra_with_dimensions(dims,actions)
    return n,-choices.count('N')

def generate_row(base, core, field, vertex):
    start = time.monotonic()
    seed, shift = seed_module(base, vertex)
    resolution = seed.projective_resolution()
    augmentation = resolution.differential(0)
    prefix=[]
    for n in range(1,7):
        prefix.append(projective_map_record(resolution.differential(n)))
        print("prefix",vertex,n,"seconds",time.monotonic()-start,flush=True)
    last = load_projective_map(prefix[-1], core, field)
    current = last.cokernel()
    initial = current.dimension_vector
    print(f"row {vertex}: degree 6 induced, cokernel {initial}", flush=True)
    cosyzygies = []
    for degree in range(3+shift):
        inclusion = current.injective_envelope()
        range_record = {"range_dual_projectives": inclusion.range.dual().projective_description()}
        cosyzygies.append({**range_record, "map": sparse_matrices(inclusion.vertex_matrices)})
        current = inclusion.cokernel()
        print(f"row {vertex}: cosyzygy {degree+1}, {current.dimension_vector}", flush=True)
    assert current.dimension_vector == EXPECTED[vertex]
    return {"vertex": vertex, "shift": shift, "seed_dimension_vector": seed.dimension_vector,
            "augmentation": {"source": augmentation.source.projective_description(),
                             "map": sparse_matrices(augmentation.vertex_matrices)},
            "projective_prefix": prefix, "initial_cokernel": initial,
            "cosyzygies": cosyzygies, "dimension_vector": current.dimension_vector,
            "arrow_actions": sparse_matrices(current.arrow_matrices),
            "elapsed_seconds": time.monotonic() - start}


def verify_row(row, base, core, field):
    vertex = row["vertex"]
    seed, shift = seed_module(base, vertex)
    assert shift == row["shift"] and seed.dimension_vector == row["seed_dimension_vector"]
    augmentation = row["augmentation"]
    previous = load_map(projective(base, augmentation["source"]), seed,
                        augmentation["map"], field)
    assert previous.is_surjective and previous.top().is_injective
    checks = []
    assert len(row["projective_prefix"]) == 6
    for degree, record in enumerate(row["projective_prefix"], 1):
        differential = load_projective_map(record, base, field)
        assert differential.range == previous.source
        assert differential.compose(previous).is_zero
        assert differential.image_module().dimension_vector == previous.kernel().dimension_vector
        assert differential.top().is_zero
        checks.append({"degree": degree, "projective_dimension": differential.source.dimension,
                       "kernel_dimension_vector": differential.kernel().dimension_vector})
        previous = differential
    current = load_projective_map(row["projective_prefix"][-1], core, field).cokernel()
    assert current.dimension_vector == row["initial_cokernel"]
    steps = []
    assert len(row["cosyzygies"]) == 2
    for record in row["cosyzygies"]:
        target = (projective(core, record["range_projectives"]) if "range_projectives" in record
                  else projective(core.opposite(), record["range_dual_projectives"]).dual())
        inclusion = load_map(current, target, record["map"], field)
        assert inclusion.is_injective
        # E is weakly symmetric. Equality of socles certifies essentiality
        # of this injection into the displayed injective-projective module.
        assert current.socle().dimension_vector == target.socle().dimension_vector
        current = inclusion.cokernel()
        steps.append({"injective_dimension": target.dimension,
                      "cokernel_dimension_vector": current.dimension_vector})
    assert current.dimension_vector == EXPECTED[vertex] == row["dimension_vector"]
    assert sparse_matrices(current.arrow_matrices) == row["arrow_actions"]
    return {"vertex": vertex, "projective_prefix": checks, "cosyzygies": steps,
            "dimension_vector": current.dimension_vector, "dimension": current.dimension,
            "top": current.top().dimension_vector, "socle": current.socle().dimension_vector,
            "projective_free": True}




def check_adjoint_seed(field):
    paths=qpa.PathAlgebra(field,qpa.Quiver(['e','f'],[('e','e','x'),('e','f','u'),('f','e','t')]))
    x,u,t=[paths.generator(v) for v in ['x','u','t']]
    c=paths.quotient([x*x,u*t*u-(x*u).scale_left(field.element(3)),t*u*t-(t*x).scale_left(field.element(6))])
    co=c.opposite();pe=co.indecomposable_projectives()[0]
    gen=pe.minimal_generating_set()[0]
    # This left-C-linear endomorphism is right multiplication by x on Ce.
    end=gen.act_by_quotient_element(c.generator('x').opposite()).hom_from_projective()
    left_quotient=end.cokernel()
    induced=left_quotient.dual()
    assert pe.dual().is_projective
    soc=induced.socle_inclusion()
    assert soc.source.dimension_vector==[1,0]
    n=soc.cokernel()
    standard=qpa.QuiverAlgebra.from_quotient_algebra(c).right_module_over_path_algebra_with_dimensions(
        [1,1],[('u',[[field.element(1)]])])
    assert n.isomorphic_to(standard)
    return {'adjoint_image_vector':induced.dimension_vector,
            'coevaluation_image_vector':soc.source.dimension_vector,
            'cokernel_vector':n.dimension_vector,
            'right_adjoint_term_side_projective':True}


def size_bounds():
    a,b,c,d=EXPECTED[1]
    mixed=[a,a,b+c,d,d]
    corner_row=sum(mixed[:4])
    after_projectives=corner_row+2-2*64
    raw_bound=2*190+64*after_projectives
    return {'mixed_full_basic_kernel_vector':mixed,'mixed_corner_kernel_dimension':corner_row,
            'maximum_removed_projective_copies':2,'corner_projective_dimension':64,
            'mixed_corner_row_lower_bound':after_projectives,'corner_algebra_lower_bound':raw_bound,
            'allowed_additional_quotient_dimension':1980,
            'after_additional_quotient_lower_bound':raw_bound-1980}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--output',type=Path)
    mode.add_argument('--verify',type=Path)
    args=parser.parse_args();start=time.monotonic()
    source=Path('data/auslander-reiten-counterexample/tensor-first-core.json')
    saved=json.loads(args.verify.read_text()) if args.verify else None
    rec=saved['core'] if saved else json.loads(source.read_text())
    field=qpa.Field.rational()
    seed=check_adjoint_seed(field)
    base,core=make_algebra(field,rec,False),make_algebra(field,rec,True)
    assert int(base.dimension())==100 and int(core.dimension())==200
    row=saved['row'] if saved else generate_row(base,core,field,1)
    bounds=size_bounds()
    assert bounds['after_additional_quotient_lower_bound']==12608
    if saved:
        check=verify_row(row,base,core,field)
        assert saved['seed_checks']==seed and saved['bounds']==bounds
        print('Verified adjoint relative row',check,'seconds',time.monotonic()-start,flush=True)
    else:
        result={'date':datetime.now().astimezone().isoformat(),'agent':'/root',
                'backend':'Python QPA','qpa_version':version('qpa-rust'),
                'python_version':platform.python_version(),'field':'Q',
                'conventions':'Right modules; traversal-order paths; homological shifts.',
                'scope':'The mixed N tensor S_f coefficient only, through projective degree six and two cosyzygies. No normalized branch lifts or final ARC pair.',
                'input':str(source),'input_sha256':sha256(source.read_bytes()).hexdigest(),
                'core':rec,'row':row,'seed_checks':seed,'bounds':bounds,
                'elapsed_seconds':time.monotonic()-start}
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(result,indent=2)+'\n')
        print('Wrote',args.output,flush=True)


if __name__=='__main__':main()
