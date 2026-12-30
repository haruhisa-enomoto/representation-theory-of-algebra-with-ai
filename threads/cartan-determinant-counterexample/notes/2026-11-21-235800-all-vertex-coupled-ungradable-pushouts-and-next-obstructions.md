# All-vertex coupled ungradable homotopy pushouts, full H_3 annihilation, all-9/9 odd-rich hits, and next non-termination obstructions

Date: 2026-11-21
Author: antigravity
Status: verified-computationally over QQ (qpa-rust), GF(10007), and GF(10009); proved/agent, unaudited (obstructions)

## Summary

Addressing the three design criteria isolated in Claim 272 (strongly connected `G(H*(Ext_P))`, nonzero odd homology at all vertices, and ungradable relations coupling all vertices), we construct explicit non-ordered-monomial, all-vertex coupled, coordinate-free ungradable `det(M_P) = -1, HH_1(Q) = 0` homotopy pushouts `P = A *_C^L B` on 2 and 3 vertices, observe full `H_3` annihilation and all-9/9 Peirce-block odd-rich hits violating none of Claim 272's obstructions, and identify three sharper non-termination mechanisms.

---

## 1. Explicit Non-Ordered-Monomial, All-Vertex Coupled Ungradable Finite-`gldim` Seeds

Both seeds satisfy `(J e_v)(e_v J) != 0` at every vertex, `HH_1 = 0`, finite global dimension, and coordinate-free ungradability certified via `Der_E` on `J / J^2`:

1. **2-vertex `C6u` (`dim = 31, gldim = 5, HH_1 = 0`):** Arrow sequence `W = [(1,0), (0,1), (0,1), (1,0), (0,1), (1,0)]`, all inversions `i >= j` killed except `(1,0)` and `(3,2)`, replaced by coupled reversed relations `(1,0) - (2,3,4,5) = 0` (`0 -> 0`) and `(3,2) - (0,1,3,4) = 0` (`1 -> 1`).
2. **3-vertex `Z/3`-cyclic `C7u` (`dim = 41, gldim = 4, HH_1 = 0`):** Arrow sequence `W = [(0,1), (1,2), (2,0), (0,1), (1,2), (2,0), (0,1)]`, all inversions `i >= j` killed except `(3,1), (4,2), (5,3)`, replaced by the three `Z/3`-symmetric reversed relations `(3,1) - (0,1,2,3,4) = 0` (`0 -> 2`), `(4,2) - (1,2,3,4,5) = 0` (`1 -> 0`), and `(5,3) - (2,3,4,5,6) = 0` (`2 -> 1`) (with ideal consequences `(3,1,2) = (4,2,3) = (5,3,4) = 0` giving a finite deg-lex Groebner basis over `QQ` in `qpa-rust`).

---

## 2. Flagship Coupled `det(M_P) = -1, HH_1(Q) = 0` Pushouts (`QQ` [QPA], `GF(10007)`, `GF(10009)`)

Across extensions of `C7u`, `65` explicit both-ungradable, all-3-vertex coupled, irreducible `det(M_P) = -1, HH_1(Q) = 0` hits were found (`1` flat 9-arrow hit, `20` endpoint 8-arrow hits, `44` middle-inserted 8-arrow hits with `H_1 != 0`). None terminates; four flagship behaviors exhibit the exact next layer of obstructions (all `dim, gldim, M_P` verified over `QQ` in `qpa-rust`, `H_*` cross-checked over `GF(10007)` and `GF(10009)`):

1. **Completely flat 9-arrow hit `(0,2) + C7u + (2,1)` (`A = C/(0,)`, `B = C/(8,)`, `Q = C7u`):**
   - `dim(C, A, B, Q) = (61, 50, 50, 41)`, `gldim = (4, 4, 4, 4)`, `HH_1(Q) = 0`, all four algebras ungradable & all-3-vertex coupled, `M_P = [[0, -2, 3], [1, 0, -2], [-2, 3, -1]]` (`det = -1`, irreducible).
   - `H_0..H_3(P_u) = H_0..H_3(P_gr) = [41, 0, 0, 0]`, `dim H_4 = 81`.
   - `X := I - H_Q M_P = [[0, 0, 4], [0, 0, 3], [0, 0, 2]]` is **rank-1 with `X^2 = 2 X`**, producing a purely even-concentrated geometric tail `H_(4k) = 2^(k - 1) X H_Q` (formal alternating sum `1 + 2 + 4 + ... = -1` matching `M_P^(-1) = H_Q - X H_Q`).
2. **8-arrow `3v_cyc8_p7_(0,1) #1` (`A = C/(7,)`, `B = C/((0,4),)`):**
   - `dim(C, A, B, Q) = (54, 41, 47, 36)`, `gldim = (4, 4, 7, 7)`, `M_P = [[0, -1, 1], [1, -1, 0], [-2, 5, -4]]` (`det = -1`, irreducible), zero-diff generators `= 0`.
   - `H_0..H_4(P_gr) = [38, 0, 0, 0, 36]` -> `H_0..H_4(P_u) = [36, 0, 0, 0, 55]`, with exact matrix `H_4(P_u) = [[8, 8, 4], [8, 8, 4], [6, 6, 3]] = X H_Q` where `X = I - H_Q M_P = [[0, -4, 8], [0, -4, 8], [0, -3, 6]]` again satisfies `X^2 = 2 X`.
3. **Full `H_3` annihilation across all 3 vertices (`3v_cyc8_p0_(0,2) #1` & `p7_(2,1) #2`):**
   - `dim(C, A, B, Q) = (50, 36, 36, 36)`, `gldim = (4, 7, 7, 7)`, `HH_1(Q) = 0`, `det(M_P) = -1` irreducible.
   - `H_0..H_3(P_gr) = [38, 11, 1, 6]` -> **`H_0..H_3(P_u) = [36, 13, 1, 0]`**: `H_3` drops identically to `0` across all 3 rows and columns, yet `H_0 - H_1 + H_2 - H_3 != M_P^(-1)` (residual `[[6, 4, 4], [12, 8, 8], [6, 4, 4]]`) and `p7_(2,1)` retains a zero-diff degree-`4` even loop (`2 -> 2`).
4. **All-9/9 Peirce-block odd-rich hits (`3v_cyc8_p2_(2,0) #1`, `p4_(1,2) #3`, plus `A != B` hits `p1_(1,2)`, `p5_(2,0)`):**
   - `p2_(2,0) #1` (`A = B = C/((2,), (0,5))`, `dim = (59, 36, 36, 36)`, `gldim = (4, 7, 7, 7)`): `M_P = [[1, -3, 3], [0, -1, 2], [-1, 6, -8]]` (`det = -1`, irreducible), `M_P^(-1) = [[4, 6, 3], [2, 5, 2], [1, 3, 1]]` (all `9` entries strictly positive), **`H_1(P_gr)` and `H_1(P_u)` nonzero on all `9/9` Peirce blocks**, and `H_1(P_u) = [[4, 5, 2], [2, 3, 1], [2, 3, 1]] >= H_Q - M_P^(-1)` everywhere—evading all three obstructions of Claim 272. Nevertheless `H_0..H_3(P_gr) = [38, 21, 30, 54]` -> `H_0..H_3(P_u) = [36, 23, 42, 56]` (exponential growth).
   - Asymmetric `A != B` hits `p1_(1,2)` and `p5_(2,0)` (`dim = (59, 36, 36, 32)`, `nzH1 = 6/9`) similarly grow from `H_0..H_3(P_gr) = [35, 16, 25, 24]` to `H_0..H_3(P_u) = [32, 16, 32, 25]`.

---

## 3. Next Non-Termination Mechanisms Identified

1. **Rank-1 `X^2 = 2 X` even-concentrated geometric trap:** Even when `C, A, B, Q` are flat, finite-`gldim`, all-vertex coupled, and coordinate-free ungradable, whenever `H_1 = H_2 = H_3 = 0` and `X = I - H_Q M_P` satisfies `X^2 = 2 X`, `H_*(P)` concentrates in `4 Z` with `H_(4k) = 2^(k - 1) X H_Q` (no odd homology to drive differentials).
2. **`A = B` zero-diff `V_(A, 1)` cycles and non-flat homology inflation:** All `9/9` odd-rich hits on `C7u` have `A = B` (forcing `g_*(d_A)(V_(A, 1)) = 0`, creating oriented 2-cycles of zero-diff degree-1 generators and zero-diff degree-2 even loops), while non-flatness (`dim A_u < dim A_gr`) breaks spectral-sequence monotonicity `dim H_k(P_u) <= dim H_k(P_gr)`, causing `H_1, H_2, H_3` to inflate rather than contract.
3. **2-vertex flat opposite-sign dual-core rigidity:** On 2 vertices, combining opposite-sign ungradable cores at `0 -> 0` and `1 -> 1` faces a flatness-vs-`gldim` trade-off: overlapping cores lose flatness (`dim 29` vs `30`), while truncating `J^5` or separating non-adjacent cores destroys finite global dimension.
