"""Exact scalar arithmetic for two specified D_x operations, with proved Hom input.

This does not implement algebra/module operations or perform a candidate search.
Run from the repository root with uv run python <this file>.
"""

import argparse
import json
from datetime import datetime
from zoneinfo import ZoneInfo
import platform
from pathlib import Path

import sympy as sp


H16 = sp.Matrix([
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

u_N=sp.Matrix([2,4,6,11,24,27,28,25,2,0,2,1,5,0,3,3])
f=sp.Matrix([[0,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0]])
H=H16+u_N*f
u_D = u_N - H[:, 8] - 2 * H[:, 12]
row_D = sp.Matrix([[1, 1, 1, 10, 14, 14, 14, 14, 1, 1, 2, 1, 0, 0, 2, 1]])
u_W = sp.Matrix([9, 12, 14, 30, 68, 85, 91, 73, 4, 0, 8, 3, 13, 0, 8, 10, 5])
r = sp.Matrix([1, -2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 1, 0])
B = H.row_join(u_D).col_join(row_D.row_join(sp.Matrix([[2]])))


def record(matrix, incoming, right):
    adj = matrix.adjugate()
    cofactor = int(adj[0, 0])
    primitive_left = adj[0, :] / cofactor
    assert matrix.det() == 0
    assert matrix.rank() == matrix.rows - 1
    assert matrix * right == sp.zeros(matrix.rows, 1)
    assert primitive_left * matrix == sp.zeros(1, matrix.cols)
    assert adj == cofactor * right * primitive_left
    alpha = int((primitive_left * incoming)[0])
    # The final W outgoing pairing is 1; its D_x coordinate has weight zero.
    determinant_after_W = -cofactor * alpha
    return {
        "matrix": [[int(x) for x in row] for row in matrix.tolist()],
        "dimension_before_W": int(sum(matrix)),
        "rank": matrix.rows - 1,
        "cofactor_00": cofactor,
        "primitive_right_kernel": [int(x) for x in right],
        "primitive_left_kernel": [int(x) for x in primitive_left],
        "incoming_W": [int(x) for x in incoming],
        "incoming_pairing": alpha,
        "outgoing_pairing": 1,
        "determinant_after_W": determinant_after_W,
        "checked": ["rank", "determinant_zero", "both_nullvectors", "full_adjugate_identity"],
    }


addition = record(B, u_W, r)
keep = [i for i in range(17) if i != 14]  # The single specified exchange J -> D_x.
exchange = record(B.extract(keep, keep), u_W.extract(keep, [0]), r.extract(keep, [0]))
assert addition["determinant_after_W"] == 3
assert exchange["determinant_after_W"] == 15
output = {
    "date": datetime.now(ZoneInfo("Asia/Tokyo")).isoformat(timespec="seconds"),
    "constructing_agent": "/root/field_reductions",
    "scope": "Exact integer arithmetic for the actual D_x adjunction and the specified J-to-D_x exchange; no module computation or search.",
    "Hom_proof": "See the linked symbolic notes in the matching results record.",
    "host_input": "Complete original H16 and target column are embedded in this program.",
    "sympy_version": sp.__version__,
    "python_version": platform.python_version(),
    "old_order": ["P0", "P1", "P2", "F1_N", "F2_N", "F3_N", "F4_N", "F5_N", "Z", "Y", "Axy", "Z0", "S2", "S0", "J", "X"],
    "u_Dx": [int(x) for x in u_D],
    "row_Dx": [int(x) for x in row_D],
    "End_Dx": 2,
    "Hom_Dx_W42": 5,
    "addition": addition,
    "exchange_J_to_Dx": exchange,
}

old_l=sp.Matrix([[1,0,0,-2,3,-6,4,0,4,0,-3,6,-1,1,-6,4]])
old_r=r[:16,0]
projective_cases={}
for label,vertex,ann_counts in [
    ('P0_plus_Z_W45',0,(11,14,5,0,9,11)),
    ('P2_plus_Z_W38',2,(9,12,5,0,9,11)),
]:
    col=H16[:,vertex]+H16[:,8]
    host=H16+col*f
    assert host.adjugate()==old_r*old_l
    assert host.rank()==15 and host.cofactor(0,0)==1
    d0,d1,hZ,hY,hJ,hX=ann_counts
    ann_alpha=d0-d1+2*hZ-hY-3*hJ+2*hX
    operator_pairing=-2+3-6+4
    alpha=ann_alpha+operator_pairing
    beta=7-2*6+6
    assert alpha==beta==1
    projective_cases[label]={
      'host_matrix':[[int(x) for x in row] for row in host.tolist()],
      'host_dimension':int(sum(host)),'host_rank':15,'cofactor00':1,
      'annihilator_entries_P0_P1_Z_Y_J_X':list(ann_counts),
      'annihilator_pairing':ann_alpha,'operator_pairing':operator_pairing,
      'incoming_pairing':alpha,'outgoing_pairing':beta,'bordered_determinant':-1,
    }
assert projective_cases['P0_plus_Z_W45']['host_dimension']==10212
assert projective_cases['P2_plus_Z_W38']['host_dimension']==9937
l42=sp.Matrix([[1,-1,0,0,0,0,0,0,2,-1,0,0,0,0,-3,2]])
assert H.adjugate()==old_r*l42
added_target_pairing=int((l42*u_N)[0])
assert added_target_pairing==-1
independent_image_alpha=1+added_target_pairing
assert independent_image_alpha==0
output['projective_target_cases']=projective_cases
output['independent_image_successor']={
 'original_pairing':1,'added_target_pairing':added_target_pairing,
 'incoming_pairing':independent_image_alpha,'outgoing_pairing':1,
 'bordered_determinant':0,
}
output['scope']='Exact host matrices and determinant pairings for the two specified projective-target sources, the independent-image source, and two specified D_x generator operations; no module computation, search, or resolution verification.'
output['arithmetic_prepared_by']='/root'
output['full_final_matrices_computed']=False
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',default='data/cartan-determinant-counterexample/2026-10-24-evaluation-target-repairs-arithmetic.json')
args=parser.parse_args()
p=Path(args.output);p.parent.mkdir(parents=True,exist_ok=True)
p.write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps({
 'projective_target_determinants':[-1,-1],
 'independent_image_determinant':0,
 'Dx_adjunction_determinant':addition['determinant_after_W'],
 'J_to_Dx_determinant':exchange['determinant_after_W'],
}))
print(f'Wrote {p}')
