"""Exhaustive sweep: all 2^18 chart points for class (6,9), type J5+J3+J1,
over GF(2).  A stable must be a brick; count bricks (End = 1) exactly.
Chart covers every V with V + soc = Z direct; V meeting soc is never stable.
"""
import time
import qpa

F = qpa.Field.prime(2)
quiver = qpa.Quiver(["v1", "v2"], [("v1", "v2", "b"), ("v2", "v2", "a")])
parent = qpa.PathAlgebra(F, quiver)
ag = parent.generator("a")
A = parent.quotient([ag * ag * ag * ag * ag])

aZ = [[0] * 9 for _ in range(9)]
for i in range(4):
    aZ[i][i + 1] = 1
aZ[5][6] = 1
aZ[6][7] = 1

LIFT = [0, 1, 2, 3, 5, 6]
FREE = [4, 7, 8]

t0 = time.time()
bricks = 0
for code in range(1 << 18):
    bits = [(code >> j) & 1 for j in range(18)]
    rows = []
    for i in range(6):
        r = [0] * 9
        r[LIFT[i]] = 1
        for j, c in enumerate(FREE):
            r[c] = bits[3 * i + j]
        rows.append(r)
    X = A.module_from_integer_matrices([6, 9], [("b", rows), ("a", aZ)])
    if len(X.hom_basis_to(X)) == 1:
        bricks += 1
        print("BRICK:", bits)
print(f"swept all {1 << 18} chart points: {bricks} bricks, "
      f"{time.time() - t0:.0f}s")
