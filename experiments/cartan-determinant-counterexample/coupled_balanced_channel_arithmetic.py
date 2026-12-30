"""Check the exact integer matrix for the shared-root action quotient.

All module maps, Hom dimensions, and basicness are separate symbolic proofs.
This program performs only integer matrix arithmetic, not module operations.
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

ORDER = ["P0","P1","P2","F1","F2","F3","F4","F5","Z","Y",
         "Axy","Z0","S2","S0","J","X","W_c"]
u = s.Matrix([13,18,20,44,104,126,135,112,6,0,12,4,20,0,14,18])
v = s.Matrix([[6,5,5,23,51,58,58,58,2,2,12,6,0,0,5,5]])
H = H16.row_join(u).col_join(v.row_join(s.Matrix([[25]])))
l = s.Matrix([[1,0,0,-2,3,-6,4,0,4,0,-3,6,-1,1,-6,4]])
r = s.Matrix([1,-2,0,0,0,0,0,0,0,0,0,0,2,0,0,1])
assert H16*r == s.zeros(16,1)
assert l*H16 == s.zeros(1,16)
assert H16.rank() == 15 and H16.cofactor(0,0) == 1
assert (l*u)[0] == (v*r)[0] == 1
assert int(sum(u)) == 646 and int(sum(v)) == 296
assert int(sum(H)) == 10064 and H.det() == -1
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output",default="data/cartan-determinant-counterexample/2026-10-24-coupled-balanced-channel-arithmetic.json")
args=parser.parse_args()
record={
    "date":datetime.now(ZoneInfo("Asia/Tokyo")).isoformat(timespec="seconds"),
    "agent":"/root", "backend":"SymPy exact integer matrices",
    "sympy_version":s.__version__, "python_version":platform.python_version(),
    "scope":"One explicit 17-by-17 Hom matrix and its H16 nullvector/cofactor border certificate.",
    "conventions":"Q; source-row Hom matrix; module and basicness proofs are separate.",
    "order":ORDER,"matrix":[[int(x) for x in row] for row in H.tolist()],
    "dimension":10064,"determinant":-1,"incoming_pairing":1,"outgoing_pairing":1,
    "new_diagonal":25,
}
output=Path(args.output)
output.parent.mkdir(parents=True,exist_ok=True)
output.write_text(json.dumps(record,indent=2)+"\n")
print(json.dumps({k:record[k] for k in ["dimension","determinant","incoming_pairing","outgoing_pairing","new_diagonal"]},indent=2))
print(f"Wrote {output}")
