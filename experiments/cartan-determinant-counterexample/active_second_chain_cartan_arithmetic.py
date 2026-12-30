"""Exact host and pairings for two active-second-chain constructions.

The inputs are symbolic constructing-agent Hom dimensions. The program checks
one sixteen-object host and two determinant pairings, not full seventeen-object
Hom matrices, module operations, or projective resolutions.
"""
import argparse
import json
import platform
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import sympy as s

H16 = s.Matrix([
    [5, 4, 3, 13, 36, 44, 44, 44, 0, 1, 10, 5, 0, 1, 2, 3],
    [6, 5, 4, 17, 45, 54, 54, 54, 1, 1, 12, 6, 0, 0, 3, 4],
    [8, 7, 5, 22, 54, 69, 73, 63, 1, 1, 13, 6, 1, 0, 3, 4],
    [13, 12, 9, 49, 104, 121, 125, 115, 3, 5, 23, 11, 1, 4, 8, 9],
    [30, 29, 22, 106, 240, 290, 298, 273, 5, 8, 52, 26, 3, 6, 19, 22],
    [39, 36, 27, 125, 300, 367, 377, 349, 5, 8, 69, 34, 3, 6, 21, 27],
    [43, 39, 29, 133, 326, 399, 411, 381, 5, 8, 77, 37, 3, 6, 21, 29],
    [32, 31, 24, 112, 258, 313, 320, 297, 5, 8, 56, 29, 3, 6, 21, 24],
    [1, 1, 1, 7, 11, 11, 11, 11, 1, 1, 2, 1, 0, 0, 2, 1],
    [0, 0, 0, 2, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0],
    [3, 3, 3, 13, 30, 35, 33, 36, 0, 2, 7, 5, 0, 2, 4, 3],
    [1, 1, 1, 5, 10, 12, 11, 12, 0, 1, 2, 2, 0, 1, 2, 1],
    [6, 6, 4, 20, 44, 55, 59, 49, 1, 1, 9, 4, 1, 0, 3, 4],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
    [3, 3, 3, 13, 29, 33, 33, 33, 1, 1, 6, 3, 0, 2, 3, 3],
    [4, 4, 4, 16, 38, 44, 44, 44, 1, 1, 8, 4, 0, 3, 3, 4],
])

r=s.Matrix([1,-2,0,0,0,0,0,0,0,0,0,0,2,0,0,1])
l=s.Matrix([[1,-1,0,0,0,0,0,0,2,-1,0,0,0,0,-3,2]])
f=s.Matrix([[0,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0]])
u_n=s.Matrix([2,4,6,11,24,27,28,25,2,0,2,1,5,0,3,3])
host=H16+u_n*f
assert sum(u_n)==143 and sum(host)==9812
assert host*r==s.zeros(16,1) and l*host==s.zeros(1,16)
assert host.rank()==15 and host.cofactor(0,0)==1
assert host.adjugate()==r*l
cases={
 'W37':{'incoming_used':dict(zip(['P0','P1','Z','Y','J','X'],[8,10,3,0,7,9])),
        'outgoing_used':dict(zip(['P0','P1','S2','X'],[7,6,0,6]))},
 'W42':{'incoming_used':dict(zip(['P0','P1','Z','Y','J','X'],[9,12,4,0,8,10])),
        'outgoing_used':dict(zip(['P0','P1','S2','X'],[9,8,0,8]))},
}
for case in cases.values():
 a=case['incoming_used'];b=case['outgoing_used']
 alpha=a['P0']-a['P1']+2*a['Z']-a['Y']-3*a['J']+2*a['X']
 beta=b['P0']-2*b['P1']+2*b['S2']+b['X']
 assert alpha==beta==1
 case.update(incoming_pairing=alpha,outgoing_pairing=beta,bordered_determinant=-alpha*beta)
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',default='data/cartan-determinant-counterexample/2026-10-24-active-second-chain-cartan-arithmetic.json')
args=parser.parse_args()
record={
 'date':datetime.now(ZoneInfo('Asia/Tokyo')).isoformat(timespec='seconds'),
 'agent':'/root','backend':'SymPy exact integer matrices',
 'sympy_version':s.__version__,'python_version':platform.python_version(),
 'scope':'One sixteen-object host and the incoming/outgoing determinant pairings for W37 and W42; not their full seventeen-object matrices.',
 'conventions':'Q; source-row Hom. Symbolic module, Hom and basicness proofs are separate, unaudited and not owner-checked.',
 'host_matrix':[[int(x) for x in row] for row in host.tolist()],
 'host_dimension':9812,'host_rank':15,'host_cofactor00':1,
 'host_right_kernel':list(map(int,r)),'host_left_kernel':list(map(int,l)),
 'cases':cases,'full_seventeen_object_matrices_computed':False,
 'global_dimension':'Not tested by this program. Consult the separate symbolic resolution evidence.'
}
p=Path(args.output);p.parent.mkdir(parents=True,exist_ok=True)
p.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'host_dimension':9812,'cases':cases},indent=2))
print(f'Wrote {p}')
