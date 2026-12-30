"""Reproduce the exact 73-dimensional nonsplit-return example over F_2.

This is one algebra, not a search or an independent proof audit. QPA performs
all algebra and module operations; the saved output contains exact stopping
degrees and syzygy dimension vectors on both sides.
"""
import json,sys,time
from pathlib import Path
sys.path.insert(0,str(Path.cwd()))
import qpa
from lib.gorenstein_symmetry_qpa import gorenstein_symmetry_verdict

field=qpa.Field.prime(2)

def make_C(parallel=False,kill_extra=False):
    vertices=[f'a{i}' for i in range(4)]+[f'm{i}' for i in range(4)]+['l']
    arrows=[('a0','a1','a'),('a1','a2','b'),('a2','a3','c'),
            ('m0','l','u'),('l','m2','v'),('l','a0','g'),
            ('m1','a1','h1'),('m2','a2','h2'),('m3','a3','h3')]
    if parallel: arrows.append(('a1','a2','z'))
    P=qpa.PathAlgebra(field,qpa.Quiver(vertices,arrows))
    a,b,c,u,v,g,h1,h2=[P.generator(s) for s in ['a','b','c','u','v','g','h1','h2']]
    rel=[a*b*c,u*v,u*g*a,g*a*b-v*h2,h1*b,h2*c]
    if parallel:
        z=P.generator('z');rel += [g*a*z,h1*z]
        if kill_extra:rel.append(a*z*c)
    return P.quotient(rel)

def mirror(C):
    W=qpa.QuiverAlgebra.from_quotient_algebra(C)
    T=W.trivial_extension();pi=W.trivial_extension_projection()
    S=T.quotient_algebra if T.is_quotient else T.path_algebra
    E=qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(S.indecomposable_projectives()+[p.restrict_scalars(pi) for p in C.indecomposable_projectives()[:4]])
    assert not E.relations_may_be_incomplete
    return E.quotient_algebra if E.is_quotient else E.path_algebra


if __name__ == "__main__":
    import argparse
    import importlib.metadata
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    start=time.monotonic()
    C=make_C()
    dimensions=[s.projective_dimension(10) for s in C.simple_modules()]
    assert all(x is not None for x in dimensions) and max(dimensions)==3
    R=mirror(C)
    assert int(C.dimension())==23 and int(R.dimension())==73
    verdict=gorenstein_symmetry_verdict(R,bound=14,dimension_cap=1200)
    assert verdict.left_id==13 and verdict.right_id==13
    row={"schema":"gsc-nonsplit-partial-mirror-v1", "field":"F_2",
         "backend":"qpa-rust "+importlib.metadata.version("qpa-rust"),
         "conventions":"QPA right modules, traversal-order paths",
         "C_dimension":23,"C_global_dimension":3,"R_dimension":73,
         "C_simple_projective_dimensions":dimensions,
         "verdict":verdict.to_dict(),"elapsed_seconds":time.monotonic()-start}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(row,indent=2)+"\n")
    print("Verified: dim C=23, gl.dim C=3, dim R=73, regular injective dimensions13/13 over F_2.")
