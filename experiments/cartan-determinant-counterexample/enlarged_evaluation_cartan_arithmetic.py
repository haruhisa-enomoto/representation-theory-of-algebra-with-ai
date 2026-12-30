"""Exact scalar arithmetic for the enlarged-evaluation Cartan construction.

Module maps, Hom dimensions and basicness are proved symbolically in the
linked notes. This program does not perform algebra or module operations.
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

ORDER = ["P0", "P1", "P2", "F1++", "F2++", "F3++", "F4++", "F5++",
         "Z", "Y", "Axy", "Z0", "S2", "S0", "J", "X", "W31"]
r = s.Matrix([1,-2,0,0,0,0,0,0,0,0,0,0,2,0,0,1])
l = s.Matrix([[1,0,0,-2,3,-6,4,0,4,0,-3,6,-1,1,-6,4]])
f = s.Matrix([[0,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0]])
u_d = s.Matrix([1,2,2,4,8,9,9,9,1,0,2,1,1,0,1,1])
v_d = s.Matrix([0,-1,0,0,0,0,0,0,1,0,0,1,2,0,0,0])
u_n = u_d + H16[:,8]
v_n = v_d + s.eye(16)[:,8]
assert H16*v_d == u_d and H16*v_n == u_n
assert f*v_d == f*v_n == s.zeros(1,1)
assert f*r == s.zeros(1,1)
assert l*u_d == l*u_n == s.zeros(1,1)
assert H16*r == s.zeros(16,1) and l*H16 == s.zeros(1,16)
assert H16.rank() == 15 and H16.cofactor(0,0) == 1
h_d = H16 + u_d*f
h_n = H16 + u_n*f
for updated, witness in [(h_d, v_d), (h_n, v_n)]:
    change = s.eye(16)+witness*f
    assert updated == H16*change and change.det() == 1
    assert change.inv() == s.eye(16)-witness*f
    assert updated*r == s.zeros(16,1) and l*updated == s.zeros(1,16)
    assert updated.rank() == 15 and updated.cofactor(0,0) == 1
assert sum(h_d) == 9352 and sum(h_n) == 9497
incoming = s.Matrix([7,10,12,24,55,66,70,59,4,0,7,3,10,0,7,8])
outgoing = s.Matrix([[7,6,6,32,66,75,75,75,2,2,14,7,0,1,5,6]])
cartan = h_n.row_join(incoming).col_join(outgoing.row_join(s.Matrix([[16]])))
assert (l*incoming)[0] == (outgoing*r)[0] == 1
assert sum(incoming) == 342 and sum(outgoing) == 379
assert sum(cartan) == 10234 and cartan.det() == -1
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output', default='data/cartan-determinant-counterexample/2026-10-24-enlarged-evaluation-cartan-arithmetic.json')
args = parser.parse_args()
record = {
    'date': datetime.now(ZoneInfo('Asia/Tokyo')).isoformat(timespec='seconds'),
    'agent': '/root', 'backend': 'SymPy exact integer matrices',
    'sympy_version': s.__version__, 'python_version': platform.python_version(),
    'scope': 'Two exact rank-one host updates and one explicit 17-by-17 Cartan matrix; no global-dimension computation.',
    'conventions': 'Q; source-row Hom matrix; symbolic module and basicness proofs are separate.',
    'order': ORDER,
    'matrix': [[int(x) for x in row] for row in cartan.tolist()],
    'host_dimensions': [9352,9497], 'host_rank': 15, 'host_cofactor00': 1,
    'dimension': 10234, 'determinant': -1,
    'incoming_pairing': 1, 'outgoing_pairing': 1, 'new_diagonal': 16,
    'incoming_sum': 342, 'outgoing_sum': 379,
    'global_dimension': 'Not established by this arithmetic certificate.'
}
output = Path(args.output)
output.parent.mkdir(parents=True,exist_ok=True)
output.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({k:record[k] for k in ['dimension','determinant','host_dimensions','new_diagonal']},indent=2))
print(f'Wrote {output}')
