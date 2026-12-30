"""Check exact integer matrices from the balanced orientation constructions.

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
         "Axy","Z0","S2","S0","J","X"]
u_E = s.Matrix([6,8,10,19,44,53,56,48,3,0,7,3,8,0,5,6])
v_E = s.Matrix([[7,6,6,26,60,69,69,69,2,2,14,7,0,1,5,6]])
u_J1 = s.Matrix([4,4,4,9,22,29,32,24,1,0,3,1,4,0,3,4])
u_W = u_J1 + 4*H16[:,15] + 2*H16[:,8] + 2*H16[:,12]
v_W = s.Matrix([[6,5,5,23,51,58,58,58,2,2,12,6,0,0,5,5]])
H_E = H16.row_join(u_E).col_join(v_E.row_join(s.Matrix([[11]])))
H_W = H16.row_join(u_W).col_join(v_W.row_join(s.Matrix([[30]])))
H_EW = H_E.row_join(u_W.col_join(s.Matrix([34]))).col_join(
    v_W.row_join(s.Matrix([[9,30]])))
l = s.Matrix([[1,0,0,-2,3,-6,4,0,4,0,-3,6,-1,1,-6,4]])
r = s.Matrix([1,-2,0,0,0,0,0,0,0,0,0,0,2,0,0,1])
assert H16*r == s.zeros(16,1)
assert l*H16 == s.zeros(1,16)
assert H16.cofactor(0,0) == 1
assert H16.rank() == 15
assert int(sum(H16)) == 9097
for label,u,v in [("E",u_E,v_E),("W",u_W,v_W)]:
    assert (l*u)[0] == 1, (label,"incoming")
    assert (v*r)[0] == 1, (label,"outgoing")

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", default=
    "data/cartan-determinant-counterexample/2026-10-24-balanced-negative-adjunction-arithmetic.json")
args = parser.parse_args()
records = {}
for name,matrix,extra,expected in [
    ("E",H_E,["E"],(9733,-1)),
    ("W",H_W,["W_star"],(10207,-1)),
    ("EW",H_EW,["E","W_star"],(10886,-2)),
]:
    dimension,determinant = int(sum(matrix)),int(matrix.det())
    if (dimension,determinant) != expected:
        raise ValueError((name,dimension,determinant,expected))
    records[name] = {"order":ORDER+extra,"entry_sum":dimension,
        "determinant":determinant,
        "matrix":[[int(x) for x in row] for row in matrix.tolist()]}
result = {
    "date":datetime.now(ZoneInfo("Asia/Tokyo")).isoformat(timespec="seconds"),
    "agent":"/root", "backend":"SymPy exact integer matrices",
    "sympy_version":s.__version__, "python_version":platform.python_version(),
    "scope":"Three explicitly supplied Hom matrices and the H16 nullvector/cofactor identities.",
    "conventions":"Q; source-row Hom matrices; symbolic module and basicness proofs are separate.",
    "H16":[[int(x) for x in row] for row in H16.tolist()],
    "incoming_pairings":{"E":1,"W_star":1},
    "outgoing_pairings":{"E":1,"W_star":1},
    "cross_hom":{"E_to_W_star":34,"W_star_to_E":9},
    "matrices":records,
}
output=Path(args.output)
output.parent.mkdir(parents=True,exist_ok=True)
output.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({name:{"simples":len(row["order"]),
    "dimension":row["entry_sum"],"determinant":row["determinant"]}
    for name,row in records.items()},indent=2))
print(f"Wrote {output}")
