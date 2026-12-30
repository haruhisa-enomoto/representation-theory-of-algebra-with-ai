# Strictly homology-dropping ungradable homotopy pushouts and the acyclic-quiver obstruction

Date: 2026-11-21
Author: antigravity (synthesized and verified from subagent 58b17f55)
Status: proved/agent (general obstructions and Stallings–Quillen mechanism); verified-computationally over F_10007 (explicit ungradable pushout homology drops)

## Summary

We settle the spectral-sequence collapse question left open by Claim 258 for ordinary homotopy pushouts `P = A *_C^L B` of finite-dimensional finite-global-dimension algebras:

1. **Acyclic-quiver obstruction (1-line proof, all fields):** Every finite-dimensional quotient of an acyclic quiver path algebra `kQ/I` is positively gradable (choose a topological potential `phi : Q_0 -> Z` with `phi(v) > phi(u)` for every arrow `u -> v` and set `w(u -> v) = phi(v) - phi(u) > 0`; then all paths between two fixed vertices have the exact same positive weight, making every ideal homogeneous). Hence any genuinely ungradable smooth base `C` or ideal `J` requires an oriented cycle.
2. **Stallings–Quillen homology-drop mechanism (all fields):** For any quotient pushout `P = (C/J_1) *_C^L (C/J_2)`, `H_1(P) ~= (J_1 intersect J_2) / (J_1 J_2 + J_2 J_1)`. An ungradable relation `x a = p` in `C` (`wt(p) = wt(x a) + r`, `r >= 1`) with `x in J_1`, `a in J_2`, and `p in (J_1 intersect J_2) \ (J_1 J_2 + J_2 J_1)` in `C_gr` triggers a nonzero higher spectral-sequence differential `d_r : H_2(P_gr) -> H_1(P_gr)`, strictly dropping `dim H_1(P)` and `dim H_2(P)` below `P_gr`.
3. **Explicit flat genuinely ungradable `det(M_P) = -1, HH_1(Q) = 0` pushouts with strict multi-degree homology drops (verified over `F_10007`):** There is **no** blanket `E^1 = E^infinity` obstruction keeping `dim H_k(P) = dim H_k(P_gr)`. Using 3-vertex `gldim = 3` ungradable smooth algebras with the 2-relation ungradable ideal `r_1: (0,2) = (1,2,4,5)`, `r_2: (1,3) = (0,3,4,5)` (forcing `2(w(4)+w(5)) = 0`, so no positive grading exists):
   - **Proper `det(M_P) = +1` benchmark (`Cu3`, `dim 22`, `gldim 3`, flat `gldim A = 4, gldim B = 3`):** `H_0..H_5(P_gr) = (11, 1, 3, 3, 0, 0) -> H_0..H_5(P) = (11, 0, 2, 3, 0, 0)`.
   - **Cascading `det(M_P) = -1, HH_1(Q) = 0` drop (`Cu7`, `dim 32`, `gldim 3`, flat `gldim A = 4, gldim B = 2`, `dim Q = 8`):** `H_0..H_3(P_gr) = (8, 1, 9, 12) -> H_0..H_3(P) = (8, 0, 8, 6)` (drops of `-1` in `H_1`, `-1` in `H_2`, `-6` in `H_3`).
   - **Strongly connected 3-vertex `det(M_P) = -1, HH_1(Q) = 0` drops (`SC Cu`, `dim 35`, `gldim 3`, `HH_1(C) = 0`, arrows `[(0,1),(0,1),(1,2),(1,2),(2,1),(1,2),(2,0)]`):**
     - **SC HIT #1** (`J_1 = ((0,), (1,2,4,5))`, `J_2 = ((2,), (4,), (6,))`, flat `dim A = 25, dim B = 10, dim Q = 7`, `M_P = [[1,-2,3],[0,1,-2],[0,0,-1]]`, `det(M_P) = -1`): `H_0..H_2(P_gr) = (7, 1, 19) -> H_0..H_2(P) = (7, 0, 14)` (drops of `-1` in `H_1`, `-5` in `H_2`).
     - **SC HIT #2** (`J_1 = ((0,), (1,2,4,5))`, `J_2 = ((2,), (5,), (6,))`, flat `dim A = 25, dim B = 10, dim Q = 7`, `M_P = [[1,-2,3],[0,1,-1],[0,-1,0]]`, `det(M_P) = -1`): `H_0..H_2(P_gr) = (7, 1, 10) -> H_0..H_2(P) = (7, 0, 7)` (drops of `-1` in `H_1`, `-3` in `H_2`).
4. **Sharp diagnostic boundary:** In both strongly connected `det(M_P) = -1` hits above, the ungradable relations vanish inside `A` and `B` themselves (leaving `A, B` positively graded and `H_2(P)` nonzero). Killing the full infinite tail of a `det(M_P) = -1` homotopy pushout requires ungradable relations that survive nontrivially inside `A` and `B` themselves, not merely in `C`.

## Verification

- Verified directly over `F_10007` via `.research-scratch/cartan-determinant-counterexample/2026-11-21-sub4-f2pushout/final_verify.py` (exact flatness `H_(Au) = H_(Ag)`, `H_(Bu) = H_(Bg)`, `H_(Qu) = H_(Qg)`, `HH_1(Q) = 0`, `det(M_P) = -1`, and relative semifree DGA homology `H_0..H_2`).
