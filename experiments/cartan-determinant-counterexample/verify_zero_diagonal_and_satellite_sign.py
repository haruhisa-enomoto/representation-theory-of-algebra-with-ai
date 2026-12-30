"""Check the H=0 Euler determinants and the sign specialization at one split satellite.

Historical matrix replay. The sixth leaf row used below was superseded.
For physical Euler determinants use verify_ordered_euler_corrections.py.
"""

import json
import sys

import sympy as sp


def certificate(variant: str) -> dict:
    five = sp.eye(5)
    zero = sp.zeros(5)
    f = sp.Matrix([[int(i < j) for j in range(5)] for i in range(5)])
    edges = f + f.T
    old = variant == "original"
    h = sp.diag(3, 0, 3, 3, 4) if old else zero
    if old:
        j = sp.Matrix([[2,1,1,0,1],[1,2,1,1,0],[1,0,2,0,0],[1,0,1,2,2],[1,0,0,1,2]])
    elif variant == "single_swap":
        j = sp.Matrix([[2,1,1,0,1],[2,2,1,1,0],[2,0,2,0,0],[4,4,5,2,3],[3,6,4,2,2]])
    elif variant == "strict_three_swap":
        j = sp.Matrix([[2,1,2,0,0],[0,2,0,1,0],[1,0,2,1,0],[0,3,3,2,1],[3,0,2,2,2]])
    else:
        j = sp.Matrix([[2,1,1,1,0],[0,2,0,2,1],[1,1,2,0,0],[0,0,1,2,0],[5,4,7,1,2]])
    swapped = sp.zeros(5)
    if not old:
        swapped[3, 1] = 1
    if variant == "strict_three_swap":
        swapped[3, 0] = 1
    if variant in ("double_swap", "strict_three_swap"):
        swapped[3, 2] = 1
    left = [2*f+4*f.T-swapped, 2*f+4*f.T, 2*f+3*f.T+swapped]
    right = [edges, f, f]
    k = sp.Matrix([
        [-10,3,1,2,2,2], [-5,1,0,1,1,1], [1,0,0,0,0,0],
        [-14,3,0,3,2,2], [-14,3,0,2,3,2], [-14,3,0,2,2,3],
    ])
    mult = sp.BlockMatrix([
        [2*five,zero,zero,*right], [f,j,zero,zero,zero,zero],
        [zero,zero,h,zero,zero,zero], *[[l,zero,zero,zero,zero,zero] for l in left],
    ]).as_explicit()
    kk = sp.kronecker_product(k, five)
    euler = sp.eye(30) + mult*kk
    det = int(euler.det(method="domain-ge"))
    assert det == -1 and all(j[i,i] == 2 for i in range(5))
    assert all(0 <= j[i,t] <= (4 if i < t else 7) for i in range(5) for t in range(5) if i != t)
    lsum = sum(left, zero)
    rsum = sum(right, zero)
    paired = sum((r*l for r, l in zip(right, left, strict=True)), zero)
    reduced = sp.BlockMatrix([
        [five+2*lsum+3*f, 3*j, -10*five-h],
        [lsum+f, five+j, -5*five],
        [rsum*(2*lsum+3*f)+paired-2*five, 3*rsum*j, five-14*rsum],
    ]).as_explicit()
    minors = [int(reduced[:n,:n].det(method="domain-ge")) for n in range(1,16)]
    assert minors[-1] == det

    # The new row is the source injective S. Its raw pairings with
    # the three packet columns are (0,1,0); eliminate the packets first.
    packet = sp.Matrix([[-2,2,-3],[-2,3,-3],[2,-3,3]])
    outside = sp.Matrix([[0,2,0,-1,-1,-1],[0,3,0,-1,-1,-1],[1,-3,0,1,1,1]])
    source_row = sp.Matrix([[1,1,1,0,0,0]]) - 2*sp.Matrix([[0,1,0]])*(sp.eye(3)+2*packet).inv()*outside
    extended = sp.kronecker_product(k.col_join(source_row), five)
    marked_tail, marked_head = 1, 0
    specializations = {}
    for exterior in ("bricks", "projective_and_source"):
        column = sp.zeros(30,1)
        row = sp.zeros(1,35)
        for site in range(5):
            if site not in (marked_tail, marked_head):
                column[site] = 1
                row[site] = 1
        column[marked_tail] -= 1
        first_type = 2 if exterior == "projective_and_source" else 0
        column[5*first_type+marked_tail] += 3
        for leaf_type in (3,4):
            column[5*leaf_type+marked_head] += 1
        row[marked_tail] += 1
        row[marked_head] -= 1
        last_type = 6 if exterior == "projective_and_source" else 0
        row[5*last_type+marked_head] += 3
        row[5*5+marked_head] += 1  # At -1, the pairs of leaves 4,5 cancel.
        cross_row = row*extended
        contraction = int((cross_row*euler.inv()*column)[0])
        graded_det = det*(1-2*contraction)
        direct = int((euler-2*column*cross_row).det(method="domain-ge"))
        assert direct == graded_det and abs(graded_det) > 1
        specializations[exterior] = graded_det
    result = {
        "variant": variant, "j": [list(map(int, row)) for row in j.tolist()],
        "h": [int(h[i,i]) for i in range(5)], "determinant": det,
        "leading_minors": minors, "split_satellite_signed_determinants": specializations,
    }
    # In a vacant source-to-sink copy, negating its auxiliary parity subtracts
    # twice its multiplicity matrix. A nonunit signed determinant excludes finite Tor.
    split_results = {}
    for i in range(5):
        for t in range(5):
            if i == t:
                continue
            middles = 4 if i < t else 7
            previous_rows = 2 if i < t else 1
            if j[i, t] + previous_rows <= middles:
                continue
            signed_multiplicity = mult.as_mutable()
            signed_multiplicity[5 + i, 5 + t] -= 2
            signed = sp.eye(30) + signed_multiplicity * kk
            split_results[f"{i + 1}->{t + 1}"] = int(signed.det(method="domain-ge"))
    result["unused_source_to_sink_signed_determinants"] = split_results
    result["left_label_swaps"] = [[i + 1, t + 1] for i in range(5)
                                  for t in range(5) if swapped[i, t]]
    if variant == "strict_three_swap":
        assert not split_results
    if variant == "single_swap":
        assert split_results == {"4->5": 79788775869}
    if not old:
        z = five - 4*rsum
        c = five - lsum - 5*z.inv()*(paired - 2*five - rsum)
        assert z.det()*((j-2*five)*c + 3*(five+f)).det() == det
    return result


if __name__ == "__main__":
    print("Historical matrix only. Corrected Euler determinants: verify_ordered_euler_corrections.py", file=sys.stderr)
    print(json.dumps({
        "python": sys.version.split()[0], "sympy": sp.__version__,
        "profiles": [certificate(name) for name in ("original", "single_swap", "double_swap", "strict_three_swap")],
    }, indent=2))
