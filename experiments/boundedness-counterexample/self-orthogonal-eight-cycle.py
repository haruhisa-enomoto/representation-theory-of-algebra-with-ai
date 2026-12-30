"""Verify eight external-product modules with cyclic endomorphism algebra."""
import importlib.metadata
import itertools
import json
import platform
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import qpa
import sympy as sp


def main():
    arrows = [('v0','v1','f'),('v1','v2','t'),('v2','v3','h'),('v0','v3','g')]
    algebra = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver([f'v{i}' for i in range(4)], arrows)).quotient([])
    dims = [[0,1,0,0],[0,0,1,0],[1,0,0,1],[0,1,1,0],[1,0,1,1],[1,1,0,1]]
    modules = [algebra.module_from_integer_matrices(d, [(a,[[1]]) for s,t,a in arrows
               if d[int(s[1:])] and d[int(t[1:])]]) for d in dims]
    hom = [[len(m.hom_basis_to(n) or []) for n in modules] for m in modules]
    ext = [[m.ext1(n).dimension for n in modules] for m in modules]
    words = [[0,5,0,5,0,0], [5,2,5,2,0,0], [2,4,2,4,5,5], [4,1,2,4,2,5],
             [1,3,4,4,4,2], [3,3,1,1,1,4], [0,3,1,3,3,1], [0,0,3,0,0,3]]
    profiles = []
    for i,u in enumerate(words):
        row = []
        for j,v in enumerate(words):
            polynomial = [1]
            for a,b in zip(u,v):
                product = [0]*(len(polynomial)+1)
                for p,c in enumerate(polynomial):
                    product[p] += c*hom[a][b]
                    product[p+1] += c*ext[a][b]
                polynomial = product
            assert polynomial[1:] == [0]*6, (i,j,polynomial)
            assert polynomial[0] == int(i==j or j==(i+1)%8), (i,j,polynomial)
            row.append(polynomial)
        profiles.append(row)
    # A unimodular minor in the tensor products of the three quasi-simple classes.
    vectors = [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(0,1,1),(1,0,1)]
    coordinates = [(0,0,0,0,0,0),(0,0,0,0,0,1),(0,0,1,0,0,1),(0,0,1,1,1,1),
                   (0,2,0,2,0,0),(1,0,1,1,1,2),(1,1,2,1,2,0),(2,1,2,1,0,0)]
    minor = [[int(sp.prod(vectors[a][b] for a,b in zip(w,c))) for c in coordinates] for w in words]
    assert sp.Matrix(minor).det() == 1
    end_hom = [[profile[0] for profile in row] for row in profiles]
    assert sp.Matrix(end_hom).rank() == 7
    dimensions = [int(sp.prod(sum(dims[i]) for i in w)) for w in words]
    assert dimensions == [9,36,324,108,108,12,8,4]
    result = {'date':datetime.now().astimezone().isoformat(), 'agent':'/root',
              'command':'uv run python experiments/boundedness-counterexample/self-orthogonal-eight-cycle.py',
              'engine':'qpa-rust', 'engine_version':importlib.metadata.version('qpa-rust'),
              'python_version':platform.python_version(), 'field':'GF(2)',
              'conventions':'Right modules; row action; paths left to right; Ext polynomial degrees 0 through 6',
              'arrows':arrows, 'source_dimension_vectors':dims, 'source_hom':hom, 'source_ext1':ext,
              'words':words, 'all_ext_profiles':profiles, 'module_dimensions':dimensions,
              'ambient_rank':4**6, 'ambient_dimension':11**6, 'pd_upper_bound':6,
              'endomorphism_hom_matrix':end_hom, 'endomorphism_cartan_rank':7,
              'class_minor_coordinates':coordinates, 'class_minor':minor, 'class_minor_determinant':1,
              'boundedness_counterexample':False, 'all_checks_passed':True}
    output = Path('data/boundedness-counterexample/hereditary-hom-cycles/eight-cycle-certificate.json')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'output':str(output), 'all_checks_passed':True, 'dimensions':dimensions,
                      'cartan_rank':7, 'class_minor_determinant':1}), flush=True)


if __name__ == '__main__':
    main()
