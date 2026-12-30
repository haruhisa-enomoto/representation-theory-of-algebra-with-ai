"""Exact integer arithmetic on symbolically derived Hom and rank tables.

This does not implement any algebra or module operation. All tables are
proved from source presentations in the accompanying constructing note.
"""
import json
import sympy as s

r = s.Matrix([1, 3, 4, 4, 4])
b = s.Matrix([1, 3, 3, 3, 3])
L = s.Matrix([[1,2,1,1,1], [1,3,3,1,3], [1,3,4,3,4],
              [1,3,4,4,4], [1,3,3,1,4]])
hp0 = s.Matrix([[6,15,19,19,19]])
hp1 = s.Matrix([[7,18,23,23,23]])
hy = s.Matrix([[2,1,0,0,0]])
hz = s.Matrix([[3,4,5,4,5]])
ha = s.Matrix([[7,12,14,12,15]])
hs = s.Matrix([[8,16,22,24,19]])
HV = s.Matrix.vstack(hp1+2*hy, hp1+ha+hy, hp1+2*hp0+hz,
                     hp1+3*hp0, hp1+ha+hz)
HX = s.Matrix([[ri+2,3*ri+1,4*ri,4*ri,4*ri] for ri in r])
HDV = HV+HX+b*hs
rp0 = s.Matrix([[2,3,3,3,3]])
rp1, ry = r.T, hy
rz = s.Matrix([[2,1,1,0,1]])
ra = s.Matrix([[4,3,2,0,3]])
rs = s.Matrix([[0,0,1,1,1]])
RK = s.Matrix.vstack(rp1+2*ry, rp1+ra+ry, rp1+2*rp0+rz,
                     rp1+3*rp0, rp1+ra+rz)+b*rs
HR = s.Matrix([[5,4,3],[6,5,4],[8,7,5]])
VR = s.Matrix([[6,5,4],[9,8,7],[17,14,11],[21,17,13],[10,9,8]])
BR = VR+r*s.ones(1,3)+b*s.Matrix([[6,6,4]])
U = s.Matrix([[9,24,28,28,28],[11,30,35,35,35],[14,36,44,46,41]])
X = s.Matrix([[2,3,3,3,3],[1,3,4,4,4],[1,3,4,4,4]])
AR = 2*U-s.Matrix([3,4,5])*b.T-X
D = L+2*HDV+BR[:,2]*b.T-RK
H8 = HR.row_join(AR).col_join(BR.row_join(D))
H9 = H8.row_join(s.Matrix([0,1,1,3,5,5,5,5])).col_join(
    s.Matrix([[1,1,1,7,11,11,11,11,1]]))

# Adjoin the actual inflated source constituents Y, Axy, Z0, together.
R_to_W = s.Matrix([[1,10,5],[1,12,6],[1,13,6]])
E_to_W = s.Matrix([[5,23,11],[8,52,26],[8,69,34],[8,77,37],[8,56,29]])
Z_to_W = s.Matrix([[1,2,1]])
to_W = s.Matrix.vstack(R_to_W,E_to_W,Z_to_W)
W_to_R = s.Matrix([[0,0,0],[3,3,3],[1,1,1]])
W_to_E = s.Matrix.vstack(hy,2*ha+3*b.T-ra,2*hz+b.T-rz)
from_W = W_to_R.row_join(W_to_E).row_join(s.zeros(3,1))
WW = s.Matrix([[1,0,0],[2,7,5],[1,2,2]])
H12 = H9.row_join(to_W).col_join(from_W.row_join(WW))
# Adjoin the terminal simple occurring in the balanced image quotient.
to_S2 = s.Matrix([0,0,1,1,3,3,3,3,0,0,0,0])
from_S2 = s.Matrix([[6,6,4,20,44,55,59,49,1,1,9,4]])
H13 = H12.row_join(to_S2).col_join(from_S2.row_join(s.ones(1,1)))
# Adjoin all remaining indecomposable constituents of X1, X2, X.
to_targets = s.Matrix([[1,2,3],[0,3,4],[0,3,4],
    [4,8,9],[6,19,22],[6,21,27],[6,21,29],[6,21,24],
    [0,2,1],[1,0,0],[2,4,3],[1,2,1],[0,3,4]])
from_targets = s.Matrix([[0]*13,
    [3,3,3,13,29,33,33,33,1,1,6,3,0],
    [4,4,4,16,38,44,44,44,1,1,8,4,0]])
target_mutual = s.Matrix([[1,0,0],[2,3,3],[3,3,4]])
H16 = H13.row_join(to_targets).col_join(from_targets.row_join(target_mutual))
# The quotient P0/bP1 detects the actual H16 nullvector.
to_Yb = s.Matrix([3,3,3,7,19,25,26,23,2,0,4,2,2,0,6,8])
from_Yb = s.Matrix([[4,4,3,11,33,41,41,41,0,0,8,4,0,1,2,3]])
H17 = H16.row_join(to_Yb).col_join(from_Yb.row_join(s.Matrix([[3]])))
# The quotient of Yb by its canonical y coefficient S1 line.
to_Ybq = s.Matrix([3,2,3,9,19,23,24,21,1,1,4,2,2,1,5,7,3])
from_Ybq = from_Yb.row_join(s.Matrix([[2]]))
H18 = H17.row_join(to_Ybq).col_join(from_Ybq.row_join(s.Matrix([[3]])))

# This file is a one-off arithmetic experiment, not a module-category library.
import argparse
import platform
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output', default='data/cartan-determinant-counterexample/2026-10-24-balanced-source-cartan-arithmetic.json')
args = parser.parse_args()
expected = {'H9': (7417,142), 'H12': (8159,-8), 'H13': (8432,0),
            'H16': (9097,0), 'H17': (9429,2), 'H18': (9760,1)}
matrices = {'H9':H9, 'H12':H12, 'H13':H13, 'H16':H16, 'H17':H17, 'H18':H18}
records = {}
for name, matrix in matrices.items():
    dimension, determinant = int(sum(matrix)), int(matrix.det())
    if (dimension,determinant) != expected[name]:
        raise ValueError((name,dimension,determinant,expected[name]))
    records[name] = {'order':matrix.rows, 'entry_sum':dimension,
                     'determinant':determinant,
                     'matrix':[[int(x) for x in row] for row in matrix.tolist()]}
r0=s.Matrix([1,-2,0,0,0,0,0,0,0,0,0,0,2,0,0,1])
l0=s.Matrix([[1,0,0,-2,3,-6,4,0,4,0,-3,6,-1,1,-6,4]])
r13=s.Matrix([-3,0,-6,-1,0,0,0,1,3,2,0,0,8])
assert H13*r13 == s.zeros(13,1)
assert H16*r0 == s.zeros(16,1)
assert l0*H16 == s.zeros(1,16)
assert H16.cofactor(0,0) == 1
assert (from_Yb*r0)[0] == -1
assert (l0*to_Yb)[0] == 2
assert (l0*to_Ybq[:16,0])[0] == 1
result = {
    'date':datetime.now(ZoneInfo('Asia/Tokyo')).isoformat(timespec='seconds'),
    'agent':'/root', 'backend':'SymPy exact integer matrices',
    'sympy_version':s.__version__, 'python_version':platform.python_version(),
    'scope':'Arithmetic of six explicitly supplied Hom matrices and their displayed nullvector/cofactor certificates.',
    'input_provenance':'Symbolic right-module Hom and image-rank proofs in the linked research notes; no module operation is performed by this program.',
    'conventions':'Q; source-row Hom matrices; actual basicness and algebra interpretation are separate constructing-agent proofs.',
    'matrices':records,
    'certificates':{'H13_right_nullvector':[int(x) for x in r13],
                    'H16_right_nullvector':[int(x) for x in r0],
                    'H16_left_nullvector':[int(x) for x in l0],
                    'H16_P0_diagonal_cofactor':1,
                    'Yb_pairing':[2,-1], 'Qb_pairing':[1,-1]},
    'checks_passed':True,
}
output=Path(args.output)
output.parent.mkdir(parents=True,exist_ok=True)
output.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'output':str(output),'versions':[s.__version__,platform.python_version()],
                  'stages':{name:{'order':item['order'],'entry_sum':item['entry_sum'],'determinant':item['determinant']} for name,item in records.items()},
                  'checks_passed':True},indent=2))
