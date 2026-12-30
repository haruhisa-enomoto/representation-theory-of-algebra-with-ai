"""Exact integer matrices for the deaugmented evaluation construction.

This verifies two specified Hom matrices. Their module maps and Hom dimensions
are symbolic constructing-agent inputs; no module computation or search occurs.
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

ORDER=["P0","P1","P2","F1_N","F2_N","F3_N","F4_N","F5_N",
       "Z","Y","Axy","Z0","S2","S0","J","X","W40"]
r=s.Matrix([1,-2,0,0,0,0,0,0,0,0,0,0,2,0,0,1])
l=s.Matrix([[1,-2,0,2,-3,6,-4,0,0,-2,3,-6,1,-1,0,0]])
f=s.Matrix([[0,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0]])
u_n=s.Matrix([3,5,5,11,24,28,30,25,2,0,3,1,4,0,4,4])
host=H16+u_n*f
assert host*r==s.zeros(16,1) and l*host==s.zeros(1,16)
assert host.rank()==15 and host.cofactor(0,0)==1
assert host.adjugate()==r*l
assert sum(host)==9842 and sum(u_n)==149
incoming=s.Matrix([10,13,15,31,72,88,94,78,5,0,10,4,13,0,9,11])
outgoing=s.Matrix([[7,6,6,34,68,77,77,77,2,2,14,7,0,1,5,6]])
cartan=host.row_join(incoming).col_join(outgoing.row_join(s.Matrix([[20]])))
assert (l*incoming)[0]==(outgoing*r)[0]==1
assert sum(incoming)==453 and sum(outgoing)==389
assert sum(cartan)==10704 and cartan.det()==-1
radical_in=cartan[:,0]-s.eye(17)[:,0]
radical_out=s.Matrix([[6,5,5,29,57,64,64,64,2,2,12,6,0,0,5,5,16]])
radical=cartan.row_join(radical_in).col_join(radical_out.row_join(s.Matrix([[6]])))
assert sum(radical)==11252 and radical.det()==4
schur=6-(radical_out*cartan.inv()*radical_in)[0]
assert schur==-4
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',default='data/cartan-determinant-counterexample/2026-10-24-deaugmented-evaluation-cartan-arithmetic.json')
args=parser.parse_args()
def ints(mat):return [[int(x) for x in row] for row in mat.tolist()]
record={
 'date':datetime.now(ZoneInfo('Asia/Tokyo')).isoformat(timespec='seconds'),
 'agent':'/root', 'backend':'SymPy exact integer matrices',
 'sympy_version':s.__version__, 'python_version':platform.python_version(),
 'scope':'One rank-one host update and two specified basic endomorphism matrices; no global-dimension computation.',
 'conventions':'Over Q; source-row Hom matrices. Symbolic module proofs are separate, unaudited and not owner-checked.',
 'order':ORDER, 'matrix':ints(cartan), 'host_matrix':ints(host),
 'host_dimension':9842,'host_rank':15,'host_cofactor00':1,
 'host_right_kernel':list(map(int,r)), 'host_left_kernel':list(map(int,l)),
 'dimension':10704,'determinant':-1,'new_diagonal':20,
 'incoming_sum':453,'outgoing_sum':389,
 'radical_adjunction':{'order':ORDER+['R0'],'matrix':ints(radical),
  'dimension':11252,'determinant':4,'schur_factor':int(schur)},
 'global_dimension':'Not checked by this program. A separate symbolic return proves the W40 algebra singular; the radical adjunction is nonunit.'
}
p=Path(args.output);p.parent.mkdir(parents=True,exist_ok=True)
p.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({k:record[k] for k in ['dimension','determinant','host_dimension','new_diagonal']},indent=2))
print('Radical adjunction: dimension11252, determinant4.')
print(f'Wrote {p}')
