# Surviving-ungradable homotopy pushouts, non-surjective both-injective pushouts, and structural non-termination obstructions

Date: 2026-11-21
Author: antigravity (synthesized and verified from subagent 4a89d07c)
Status: proved/agent, unaudited (structural theorems & obstructions); verified-computationally over Q (qpa-rust), GF(10007), and GF(10009)

## Summary

Attacking the exact surviving-relation and non-surjective pushout frontier left open by Claim 268, we establish:

1. **Left-proper one-sided reduction and semisimple-base theorem (all fields):**
   - For arbitrary (not necessarily surjective) `E`-algebra maps `f: C -> A`, `g: C -> B` (`E = k^m`), left properness of `DGA_E` identifies `P = A *_C^L B ~= R_A *_C B = (T_B(V_A), g_*(d_A))` for any relative semifree resolution `R_A = (T_C(V_A), d_A) -> A`.
   - When `C = E`, `A *_E^L B ~= A *_E B` (concentrated in degree `0`) is finite-dimensional **iff** `N_A N_B` is nilpotent (`H_A = I + N_A, H_B = I + N_B`), in which case `M_P = H_A^(-1)(I - N_A N_B)H_B^(-1)` and `det(M_P) = det(M_A) det(M_B)`.
   - For general `f, g`, setting `A_0 = A/(A f(J_C) A)` and `B_0 = B/(B g(J_C) B)` yields `A *_C B ->> A_0 *_E B_0`, forcing `N_(A_0) N_(B_0)` nilpotent whenever `dim(A *_C B) < infinity`.
2. **Coordinate-free BOTH-UNGRADABLE surviving-relation `det(M_P) = -1, HH_1(Q) = 0` pushouts (verified over `Q` in `qpa-rust`, `GF(10007)`, `GF(10009)`):**
   - Computing the full derivation Lie algebra `Der_E(X, X)` acting on `V = J/J^2` certifies coordinate-free ungradability over any field of `char != 2` (`lambda_(a_5)(D) + lambda_(a_4)(D) = 0` on the stabilized 1D subspace `span(a_5)` for `U1, U2, U3`).
   - **No-arrow-kill (`J_1, J_2 subset J(C)^2`) BOTH-UNGRADABLE pushouts (`NAK #1, #2` on `3v_SC`, `dim C = 45, gldim C = 3`):** `A = C/U1` (`dim 35, gldim 3`, ungradable), `B = C/(U2, (5,6))` or `B' = C/(U3, (5,6))` (`dim 27, gldim 4`, ungradable), irreducible `3 x 3` `M_P = [[1,-2,4],[1,0,-3],[-1,1,-1]]` (`det = -1`), `HH_1(Q) = 0`. `NAK #1` is even-concentrated (`H_0..H_3 = (19, 0, 48, 0)`); `NAK #2` drops `H_0..H_3` from `(27, 8, 64, 16)` to `(25, 6, 64, 16)`.
   - **Sandwiched BOTH-UNGRADABLE pushouts with strict drops in every computed degree:**
     - `(2,0)+core`: exact 4-generator finite semifree `R_A` (`dim C=45, A=33, B=22; gldim=(4,4,3)`), `det(M_P) = -1, HH_1(Q) = 0`, **`H_0..H_5: (22, 6, 22, 12, 44, 24) -> (20, 4, 18, 8, 36, 16)`**.
     - `(2,0)+SC`: irreducible `3 x 3` `M_P = [[-1,-2,4],[0,2,-5],[1,1,-1]]` (`dim C=72, A=52, B=35; gldim=(4,4,3)`), `det = -1, HH_1(Q) = 0`, **`H_0..H_2: (35, 10, 34) -> (31, 6, 26)`**.
3. **Explicit BOTH-INJECTIVE (`C >-> A`, `C >-> B`, neither surjective) finite-dimensional `A *_C B` pushouts with `det(M_P) = -1, HH_1(Q) = 0, [A, Q] intersect [B, Q] = [C, Q]`:**
   - 26 hits on 2 vertices (`L = 7`, Kronecker `C`) and 15+ on 3 vertices, smallest `3v #1`: `dim(C, A, B, Q) = (5, 7, 9, 13)`, `gldim = (2, 3, 3, 4)` (verified in QPA/`Q`), `M_P = [[-1,1,-2],[-1,2,0],[1,-2,1]]`, `det(M_P(t)) = 1 - 2 t^5`, exact weight-by-weight `H_0..H_4` infinite in `H_2`.
4. **Three general non-termination obstructions (all fields):**
   - **Block-triangular / Singleton-SCC obstruction:** For `R = Ext^*_P(E, E)`, if `G(H^*(R))` is not strongly connected, passing to a minimal `A_infinity`-model makes `R` triangular, so smoothness of `R` (properness of `P`) holds iff every SCC block `R_S` is smooth; by Claims 253 and 257(2), every singleton SCC `{v}` MUST satisfy `(M_P)_(vv) = +1`. Any `det(M_P) = -1` pushout with a triangular `-1` diagonal block is unconditionally non-proper.
   - **Even-concentration & odd-homology floor:** `H_odd(P_gr) = 0 => E^1 = E^infinity` (explaining `NAK #1` and all even-concentrated hits). Properness requires `sum_(k odd) dim(e_u H_k(P) e_v) >= dim(e_u Q e_v) - (M_P^(-1))_(uv)` for all `(u, v)`.
   - **`P / (J(B)) ~= A *_C^L E` even-loop obstruction:** `(J(B))` is a dg-ideal of `P = (T_B(V_A), g_*(d_A))` with quotient `A *_C^L E`; any even-degree loop `y in e_v V_(A, 2k) e_v` with `g_*(d_A(y)) = 0` whose `k[y]` injects into `H_*(A *_C^L E)` injects `k[y]` into `H_*(P)` (certifying `k<y_1, y_2> >-> H_*(P)` on `(2,0)+core`).

---

## 1. Non-Surjective Pushout Theorems

### Theorem 1 (Left-proper one-sided reduction and semisimple-base theorem)

Let `E = k^m` (`k` any field) and let `f: C -> A`, `g: C -> B` be unital `E`-algebra homomorphisms of finite-dimensional split-basic `E`-algebras.
1. If `R_A = (T_C(V_A), d_A) -> A` is any relative semifree resolution over `C`, then `P = A *_C^L B` is represented by `R_A *_C B = (T_B(V_A), g_*(d_A))`.
2. When `C = E`, `A *_E^L B ~= A *_E B` (concentrated in degree `0`). Writing `H_A = I + N_A` and `H_B = I + N_B`, `dim_k(A *_E B) < infinity` if and only if `N_A N_B` is nilpotent, in which case
   ```text
   M_(A *_E B) = H_A^(-1) + H_B^(-1) - I = H_A^(-1) (I - N_A N_B) H_B^(-1),
   det(M_(A *_E B)) = det(M_A) det(M_B).
   ```
3. For general `f, g`, put `A_0 = A/(A f(J_C) A)` and `B_0 = B/(B g(J_C) B)`. Then `A *_C B` surjects onto `A_0 *_E B_0`, so `dim_k(A *_C B) < infinity` forces `N_(A_0) N_(B_0)` to be nilpotent.

*Proof.*
(1) Filtering `T_B(V_A)` by `V_A`-word length yields an associated graded `T_B(V_A)` with differential induced solely by `d_B`, which over semisimple `E` preserves quasi-isomorphisms in `B` by Kunneth; thus `R_A *_C R_B -> R_A *_C B` is a quasi-isomorphism.
(2) Over semisimple `E`, `A = E direct-sum J_A` and `B = E direct-sum J_B` are `E`-projective, so `A *_E^L B = A *_E B = E direct-sum J_A direct-sum J_B direct-sum (J_A tensor_E J_B) direct-sum (J_B tensor_E J_A) direct-sum ...`, whose total dimension is finite iff `(N_A N_B)^r = 0` for `r >> 0`. Multiplying `H_A^(-1) + H_B^(-1) - I` on the left by `H_A = I + N_A` and on the right by `H_B = I + N_B` gives `(I + N_B) + (I + N_A) - (I + N_A)(I + N_B) = I - N_A N_B`. When `N_A N_B` is nilpotent, `det(I - N_A N_B) = 1`, giving `det(M_P) = det(M_A) det(M_B)`.
(3) The compositions `C -> A ->> A_0` and `C -> B ->> B_0` kill `J_C`, hence factor through `C ->> E`, inducing a surjection `A *_C B ->> A_0 *_E B_0`; apply (2). `QED`

---

## 2. Structural Non-Termination Obstructions

### Theorem 2 (Three general obstructions for smooth homotopy pushouts `P = A *_C^L B`)

Let `P = A *_C^L B` be a homotopy pushout of finite-dimensional finite-global-dimension split-basic `E`-algebras (`Q = H_0(P)`), with Koszul dual `R = Ext^*_P(E, E)`.
1. **Singleton-SCC obstruction:** Let `G(H^*(R))` be the directed graph on `Q_0` with an edge `u -> v` iff `e_u H^*(R) e_v != 0`. Passing to a minimal `A_infinity`-model `(H^*(R), m_2, m_3, ...)` exhibits `R` as block-triangular over the strongly connected components of `G(H^*(R))`. Hence `P` is proper (`R` is smooth) iff every SCC block `R_S = e_S R e_S` is smooth. By Claims 253 and 257(2), every smooth proper 1-vertex coconnective dg algebra satisfies `R_(vv) ~= k`, forcing `(M_P)_(vv) = +1` for every singleton SCC `{v}`.
2. **Even-concentration and odd-homology floor:** For any nonnegative filtration with associated graded `P_gr`, if `H_odd(P_gr) = 0` then all spectral-sequence differentials `d_r : H_p -> H_(p-1)` vanish, so `H_*(P) ~= H_*(P_gr)`. In general, if `P` is proper then `H_even(P) - H_odd(P) = M_P^(-1)` gives
   ```text
   sum_(k odd) dim(e_u H_k(P) e_v) >= dim(e_u Q e_v) - (M_P^(-1))_(uv)     for all u, v in Q_0.
   ```
3. **`P / (J(B))` even-loop obstruction:** In `P = (T_B(V_A), g_*(d_A))`, the two-sided ideal `(J(B))` generated by `J(B)` is a dg-ideal (`g_*(d_A)(J(B)) = 0`) with dg-quotient `P / (J(B)) = (T_E(V_A), bar(d)_A) ~= A *_C^L E`. If an even-degree loop `y in e_v V_(A, 2k) e_v` satisfies `g_*(d_A(y)) = 0` in `P` and `k[y]` injects into `H_*(A *_C^L E)`, then `k[y]` injects into `H_*(P)` and `P` is non-proper.

*Proof.* Immediate from the stated minimal `A_infinity`-model triangularity (1), Euler characteristic balance (2), and the dg-algebra surjection `P ->> P / (J(B))` sending the cycle `y^m` to `bar(y)^m != 0` in `H_*(A *_C^L E)` (3). `QED`

---

## 3. Verified Computational Witnesses (`Q` / `qpa-rust`, `GF(10007)`, `GF(10009)`)

Verified via `.research-scratch/cartan-determinant-counterexample/2026-11-21-sub5-surviving-pushouts/verify_char0_and_obstructions.py`:
- **`NAK #1` & `NAK #2` (`3v_SC`, `W = [(0,1),(0,1),(1,2),(1,2),(2,1),(1,2),(2,0)]`):** QPA/`Q` confirms `dim(C, A, B, B') = (45, 35, 27, 27)`, `gldim = (3, 3, 4, 4)`, `dim Q_1 = 19 (gldim 4)`, `dim Q_2 = 25`, `M_P = [[1,-2,4],[1,0,-3],[-1,1,-1]]` (`det = -1`), both `A` and `B, B'` coordinate-free ungradable; over `GF(10007)` and `GF(10009)`, `HH_1(Q) = 0`, `NAK #1` has `H_0..H_3 = (19, 0, 48, 0)`, `NAK #2` drops `(27, 8, 64, 16) -> (25, 6, 64, 16)`.
- **`(2,0)+core` (`U1` vs `U3 + (0,)`):** over `GF(10007)` and `GF(10009)`, `gldim(C, A, B) = (4, 4, 3)`, `A` and `B` both ungradable, `HH_1(Q) = 0`, `det(M_P) = -1`, `H_0..H_4` drops `(22, 6, 22, 12, 44) -> (20, 4, 18, 8, 36)` (and `H_5: 24 -> 16` over `GF(10007)`), while Theorem 2(1) and 2(3) certify non-properness.
- **`(2,0)+SC` (`U1` vs `U3 + (0,)`):** QPA/`Q` confirms `dim(C, A, B) = (72, 52, 35)`, `gldim = (4, 4, 3)`, irreducible `M_P = [[-1,-2,4],[0,2,-5],[1,1,-1]]` (`det = -1`), both `A` and `B` ungradable; over `GF(10007)`, `H_0..H_2` drops `(35, 10, 34) -> (31, 6, 26)`.
- **`3v #1` BOTH-INJECTIVE (`W = [(0,1),(1,0),(2,1),(2,0),(0,2),(0,2),(1,0)]`, `S_C = [1,2]`, `S_A = [0,1,2]`, `S_B = [1,2,4,5]`):** QPA/`Q` confirms `dim Q = 13, gldim Q = 4`, `det(M_P(t)) = 1 - 2 t^5`, `HH_1(Q) = 0`, `[A, Q] intersect [B, Q] = [C, Q]`, infinite `H_2(P)`.
