import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))

def compute_H(n, arrows, tau):
    dprime = [[0] * n for _ in range(n)]
    for (s, t) in arrows:
        dprime[s][t] += 1

    cap = 4 * n + 2
    H = [[0] * n for _ in range(n)]

    chi0 = [[1 if x == y else 0 for y in range(n)] for x in range(n)]
    for x in range(n):
        for y in range(n):
            H[x][y] += chi0[x][y]

    prev2 = None
    prev1 = chi0
    for i in range(1, cap + 2):
        cur = [[0] * n for _ in range(n)]
        for x in range(n):
            row_prev1 = prev1[x]
            crow = cur[x]
            for z in range(n):
                c = row_prev1[z]
                if c:
                    dz = dprime[z]
                    for y in range(n):
                        if dz[y]:
                            crow[y] += c * dz[y]
            if prev2 is not None:
                for y in range(n):
                    ty = tau.get(y)
                    if ty is not None:
                        crow[y] -= prev2[x][ty]

        any_nonzero = False
        for x in range(n):
            for y in range(n):
                H[x][y] += cur[x][y]
                if cur[x][y] != 0:
                    any_nonzero = True

        if not any_nonzero and not any(any(row) for row in prev1):
            break
        prev2, prev1 = prev1, cur

    return H

def analyze(tq, idx):
    n = tq["n"]
    arrows = tq["arrows"]
    tau = tq["tau"]
    projectives = [i for i in range(n) if i not in tau.values()]

    print(f"\n=== Counterexample {idx} ===")
    print(f"n = {n}, projectives = {projectives}")

    H = compute_H(n, arrows, tau)

    # Restrict H to projectives
    P_idx = {p: i for i, p in enumerate(projectives)}
    k = len(projectives)
    A = [[0] * k for _ in range(k)]
    for p in projectives:
        for q in projectives:
            A[P_idx[p]][P_idx[q]] = H[p][q]

    print("Hom matrix between projectives (A_ij = dim Hom(P_i, P_j)):")
    for i in range(k):
        print(f"P{projectives[i]:<2}: {A[i]}")

    # Compute radical
    rad = [[A[i][j] if i != j else A[i][j] - 1 for j in range(k)] for i in range(k)]

    # Compute rad^2
    rad2 = [[0] * k for _ in range(k)]
    for i in range(k):
        for j in range(k):
            for m in range(k):
                rad2[i][j] += rad[i][m] * rad[m][j]

    # Gabriel quiver arrows
    print("\nGabriel Quiver Arrows:")
    for i in range(k):
        for j in range(k):
            arrows_ij = rad[i][j] - rad2[i][j]
            if arrows_ij > 0:
                print(f"  P{projectives[i]} -> P{projectives[j]} : {arrows_ij} arrow(s)")

    # Check if there are disconnected components
    print("\nNote: some projectives might have 0 arrows in or out and dim End = 1. These are simple projective-injectives.")

if __name__ == "__main__":
    cert_path = REPO_ROOT / "data" / "op-invariance" / "counterexample_tq_size10_20260713.json"
    with open(cert_path, 'r') as f:
        data = json.load(f)

    for idx, tq in enumerate(data["counterexamples"]):
        tq["tau"] = {int(k): int(v) for k, v in tq["tau"].items()}
        tq["arrows"] = [tuple(a) for a in tq["arrows"]]
        analyze(tq, idx + 1)
