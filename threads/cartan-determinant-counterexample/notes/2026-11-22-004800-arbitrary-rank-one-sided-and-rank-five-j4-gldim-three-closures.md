# Arbitrary-rank one-sided (h, 1, n - h - 1) closure, exact H-block quadratic relation identity, and rank-five shape (2, 1, 2) closure for (J^4 = 0, gldim <= 3)

Date: 2026-11-22
Author: antigravity
Status: proved/agent, unaudited

## Summary

We establish three arbitrary-dimension, arbitrary-field structural theorems for split-basic finite-dimensional algebras `A` with `J(A)^4 = 0` and `gldim(A) <= 3` (using the notation of Claims 262, 263, and 269: `C[i, j] = dim(e_i A e_j)`, `R_k[i, j] = dim(e_i (J^k / J^(k + 1)) e_j)`, `B_r[i, j] = dim Ext^r_A(S_j, S_i) = dim Ext^r_(A^op)(S_i^op, S_j^op)`, `B = I - R_1 + B_2 - B_3 = C^(-1)`, `H = {j : J^3 e_j != 0}`, `H' = {i : e_i J^3 != 0}`, `M = Q_0 \ (H union H')`, `R_1 = [[A_1, P_1, B_1'], [Q_1, M_1, S_1], [W_1, T_1, D_1]]`, `H_out = {h in H : B_1'[h, :] = 0}`, `H'_in = {h' in H' : B_1'[:, h'] = 0}`):

1. **Arbitrary-Rank Exact `H`-Block Quadratic Identity (Theorem 1 — all `n`, all dimensions, all fields):** Whenever `R_2[k, :] != 0` for all `k in H` (automatic in every minimal-rank counterexample, and whenever `|H'| = 1, H_out = empty, B_2[n - 1, :] != 0`), no length-`3` minimal relation in `Q_2^op(S_h^op)` terminates in `H` (`B_2^((3))[H, H] = 0`), yielding the exact matrix identity
   ```text
   R_2[H, H] + B_2[H, H] = (R_1^2)[H, H].
   ```
   Dually, whenever `R_2[:, k] != 0` for all `k in H'`, `R_2[H', H'] + B_2[H', H'] = (R_1^2)[H', H']`.
2. **Arbitrary-Rank One-Sided `(h, 1, n - h - 1)` `H_out = empty, P_1 = 0` & Dual Closure (Theorem 2 — all `n >= 3`, all `h >= 1`, all dimensions, all fields, no minimal-rank assumption):** If `H intersect H' = empty`, `R_2[H, M union H'] = 0`, `R_2[H union M, H'] = 0`, `|H'| = 1` (`H' = {n - 1}`), `H_out = empty` (`b_i = R_1[i, n - 1] >= 1` for all `i in H`), and `P_1 = R_1[H, M] = 0` (or dually `|H| = 1`, `H'_in = empty`, and `S_1 = R_1[M, H'] = 0`), then **`det C(A) = +1`** unconditionally.
   - At `n = 5` shape `(1, 1, 3)` (`B_1' >= 1`), this unconditionally closes every one-sided case (`P_1 = 0` or `S_1 = 0`), leaving **only** `(|M_L|, |M_R|) in {(1, 1), (2, 1)}` (up to `A^op`, since `B_1' = 0` is already closed by Claim 269 Corollary 2.1).
   - At `n = 5` shape `(2, 1, 2)` (`H_out = empty`), this unconditionally closes `P_1 = 0`.
3. **Near-Complete Closure of `n = 5` Shape `(2, 1, 2)` with `H_out = empty` (Theorem 3 — all dimensions, all fields):** In any minimal-rank `(n = 5, J^4 = 0, gldim <= 3)` counterexample of shape `(2, 1, 2)` (`H = {0, 1}`, `M = {2, 3}`, `H' = {4}`) with `H_out = empty`, `M_1` must be the `2`-cycle `2 <-> 3` (Claim 269(4)). We close unconditionally:
   - `P_1 = 0` (Theorem 2);
   - `S_1 = 0` (projectivity of `e_M A e_H` over `A_M`, forcing `gldim(A_M) <= 3, J(A_M)^3 = 0` and contradicting minimal rank);
   - `M_L = {2}, M_R = {3}` whenever any of `t_2 = R_1[4, 2]`, `t_3 = R_1[4, 3]`, `q_2 = R_1[2, H]`, or `q_3 = R_1[3, H]` vanishes (via four explicit positive integer arrow gradings);
   - `det(U) != 0` and `det(X) != 0` (via the exact `2 x 2` similarity `X U = U M`, `X = I_2 + B_2[H, H]`, `U = [P_1[:, 2] | B_1']`, `det(M) = det C[{2, 3, 4}, {2, 3, 4}] = det(C) det(X)`);
   - `det(U) = 0` (via `1 = v * C[:, 3] >= 1 + d_2 m_(23) => d_2 = 0`, forcing `m_(32) = alpha s_3`, `mu_M = +1`, and `mu_X = +1` from Theorem 1).
   Only the single degenerate subcase `det(X) = 0, det(U) != 0` remains in `(2, 1, 2)` with `H_out = empty`.

---

## 1. Exact `H`-Block Quadratic Relation Identity

### Theorem 1 (Arbitrary-rank `R_2[H, H] + B_2[H, H] = (R_1^2)[H, H]`)

Let `A` be a split-basic finite-dimensional `k`-algebra of arbitrary rank `n` with `J(A)^4 = 0` and `gldim(A) <= 3`. If every `k in H` satisfies `R_2[k, :] != 0` (equivalently, `e_k J^2 != 0`), then for all `h, k in H`,
```text
R_2[h, k] + B_2[h, k] = (R_1^2)[h, k].
```
Dually, if `R_2[:, k] != 0` for all `k in H'`, then `R_2[H', H'] + B_2[H', H'] = (R_1^2)[H', H']`.

*Proof.* Fix `h in H`. Since `J^3 e_h != 0`, `LL(P_h) = 4`, so `P_h` cannot occur in `Q_3(S_j)` (`B_3[h, :] = 0`), meaning `pd_(A^op)(S_h^op) <= 2`. Thus the minimal projective resolution of `S_h^op` gives an embedding `Q_2^op(S_h^op) = Omega^2(S_h^op) >-> J^op Q_1^op(S_h^op)`.

Decompose `B_2[h, k] = B_2^((2))[h, k] + B_2^((3))[h, k]`, where `B_2^((2))[h, k]` counts minimal quadratic relations (summands `P_k^op` of `Q_2^op(S_h^op)` whose top maps nontrivially into `J^op Q_1^op(S_h^op) / (J^op)^2 Q_1^op(S_h^op)`) and `B_2^((3))[h, k]` counts length-`3` minimal relations (summands `P_k^op` mapping into `(J^op)^2 Q_1^op(S_h^op)`). By exactness of `0 -> Omega^2(S_h^op) -> J^op Q_1^op(S_h^op) -> (J^op)^2 P_h^op -> 0` modulo `(J^op)^3`, the quadratic piece always satisfies `R_2[h, k] + B_2^((2))[h, k] = (R_1^2)[h, k]`.

Suppose `B_2^((3))[h, k] > 0` for some `k in H`. Then a direct summand `P_k^op` of `Q_2^op(S_h^op)` embeds into `(J^op)^2 Q_1^op(S_h^op)`. Multiplying by `(J^op)^2` embeds `(J^op)^2 P_k^op = e_k J^2` into `(J^op)^4 Q_1^op(S_h^op) = 0` (as `J^4 = 0`), forcing `R_2[k, :] = 0`, contrary to hypothesis. Hence `B_2^((3))[h, k] = 0`, and `R_2[h, k] + B_2[h, k] = (R_1^2)[h, k]`. The `H'` statement is dual via `A^op`. `QED`

---

## 2. Arbitrary-Rank One-Sided `(h, 1, n - h - 1)` Closure

### Theorem 2 (Unconditional closure of `(h, 1, n - h - 1)` with `H_out = empty, P_1 = 0` and dual)

Let `A` be a split-basic finite-dimensional `k`-algebra of arbitrary rank `n >= 3` over an arbitrary field `k` with `J(A)^4 = 0` and `gldim(A) <= 3`. Assume `H intersect H' = empty`, `R_2[H, M union H'] = 0`, `R_2[H union M, H'] = 0`, `|H'| = 1` (write `H = {0, ..., h - 1}`, `M = {h, ..., n - 2}`, `H' = {n - 1}`), `H_out = empty` (`b_i := R_1[i, n - 1] >= 1` for every `i in H`), and `P_1 = R_1[H, M] = 0`. Then **`det C(A) = +1`**.

Dually, if `|H| = 1`, `H'_in = empty`, and `S_1 = R_1[M, H'] = 0`, then **`det C(A) = +1`**.

*Proof.* Set `e_M = sum_(m in M) e_m` and `A_M = e_M A e_M`. Notice first that for every `i in H`, `LL(P_i) = 4` gives `B_3[i, :] = 0`, and `LL(P_(n - 1)^op) = 4` gives `B_3[:, n - 1] = 0` (`pd_A(S_(n - 1)) <= 2`) and `B_2[H, n - 1] = 0` (since `Q_2(S_(n - 1)) >-> J Q_1(S_(n - 1))` has Loewy length `<= 3 < LL(P_i)`). Also `(R_1^2)[H, n - 1] = 0` (since `R_2[H, n - 1] = R_3[H, n - 1] = B_2[H, n - 1] = 0`), so `A_1 B_1' = 0` with `B_1' = [b_0, ..., b_(h - 1)]^T > 0` forces `A_1 = R_1[H, H] = 0`. Since `P_1 = R_1[H, M] = 0` and `R_2[H, M] = R_3[H, M] = 0`, we have `e_H A e_M = 0` (`C[H, M] = 0`).

**Case 1: `B_2[n - 1, :] = 0`.** Then `Q_2^op(S_(n - 1)^op) = 0`, hence `Q_3^op(S_(n - 1)^op) = 0` (`pd_(A^op)(S_(n - 1)^op) <= 1`). Thus `e_(n - 1) J = direct-sum_(u != n - 1) (e_u A)^(R_1[n - 1, u])`. Setting `e' = 1 - e_(n - 1)` and `A' = e' A e'`, we get `e_(n - 1) A e' = e_(n - 1) J e' = direct-sum_(u != n - 1) (e_u A e')^(R_1[n - 1, u]) in proj((A')^op)`, so `Tor_(>= 1)^(A')(e_(n - 1) A e', e' A e_(n - 1)) = 0` and the multiplication map `e_(n - 1) A e' tensor_(A') e' A e_(n - 1) -> e_(n - 1) J e_(n - 1)` is an isomorphism. Therefore `A e' A` is a homological ideal with quotient `A / A e' A ~= k`. By Claim 274(4) (or Claim 271), `gldim(A') <= gldim(A) <= 3` and `det C(A) = det C(A')`. Because `H' = {n - 1}`, `J(A')^3 <= e' J^3 e' = 0`; every split-basic `J^3 = 0` algebra is strictly `Z_(>= 0)`-graded (`A' = k Q'_0 + k Q'_1 + k Q'_2 / I_2`), so `det C(A') = +1` (Claim 274(2) / Wilson).

**Case 2: `B_2[n - 1, :] != 0`.**
- *Step 2a (`R_2[k, :] != 0` for all `k in H` and exact `H`-block identity):* If `R_2[k, :] = 0` for some `k in H`, then `J^op P_k^op` is semisimple (`(S_(n - 1)^op)^(b_k)`), so `Omega^2(S_k^op) = (J^op P_(n - 1)^op)^(b_k)`. Since `B_3[k, :] = 0`, `Omega^2(S_k^op)` is projective; as `b_k >= 1`, `J^op P_(n - 1)^op` is projective, forcing `B_2[n - 1, :] = 0`, contradiction. Thus `R_2[k, :] != 0` for all `k in H`, and Theorem 1 yields
  ```text
  R_2[H, H] + B_2[H, H] = (R_1^2)[H, H] = B_1' W_1.
  ```
- *Step 2b (`e_(n - 1) A e_M in proj(A_M^op)` and `det C(A_M) = +1`):* For each `i in H`, since `A_1 = 0` and `P_1 = 0`, `Q_1^op(S_i^op) = (P_(n - 1)^op)^(b_i)`, and `0 -> Q_2^op(S_i^op) -> (P_(n - 1)^op)^(b_i) -> P_i^op -> S_i^op -> 0` is exact (`B_3[i, :] = 0`). Applying the exact functor `(-) e_M` (using `P_H^op e_M = e_H A e_M = 0`, `S_i^op e_M = 0`, and `B_2[i, n - 1] = 0`) gives an isomorphism of right `A_M`-modules
  ```text
  direct-sum_(m in M) (e_m A_M)^(B_2[i, m])  ~=  Q_2^op(S_i^op) e_M  ~=  (e_(n - 1) A e_M)^(b_i).
  ```
  Since `b_i >= 1`, Krull–Schmidt over `A_M^op` forces `e_(n - 1) A e_M ~= direct-sum_(m in M) (e_m A_M)^(v_m) in proj(A_M^op)` for a unique nonnegative integer row vector `v = (v_m)_(m in M)` independent of `i`, with `B_2[H, M] = B_1' v` and `C[n - 1, M] = v C[M, M]`. Because `P_v^op e_M in proj(A_M^op)` for every `v in Q_0`, applying `(-) e_M` to minimal right `A`-resolutions of `S_m^op` (`m in M`) gives `gldim(A_M) <= 3`. Moreover `J(A_M)^3 <= e_M J^3 e_M = 0`, so `A_M` is strictly `Z_(>= 0)`-graded and `det C(A_M) = +1`.
- *Step 2c (Row reduction and unimodular `SL_h(Z)` splitting):* Subtracting `v * Row(M)` from `Row(n - 1)` in `C(A)` eliminates `C[n - 1, M]` while `C[H, M] = 0`, making `C(A)` block upper-triangular with diagonal blocks `C(A_M)` (`det = +1`) and the `(h + 1) x (h + 1)` matrix
  ```text
  D_(h + 1) = [ C[H, H],                   B_1'                     ]
              [ C[n - 1, H] - v C[M, H],   1 + R_2[n - 1, n - 1] - v C[M, n - 1] ].
  ```
  Put `X := B[H, H] = I_h + B_2[H, H]` and `e_(11) := 1 + R_2[n - 1, n - 1] - v C[M, n - 1]`. From `(C B)[H, n - 1] = 0` (using `C[H, M] = 0`) we get `C[H, H] B_1' = (1 + B_2[n - 1, n - 1]) B_1'`; from `(B C)[H, n - 1] = 0` (using `B[H, M] = B_1' v` and `B[H, n - 1] = -B_1'`) we get `X B_1' = e_(11) B_1'`.

  Let `g = gcd(b_0, ..., b_(h - 1)) >= 1`, `u_0 = B_1' / g in Z^h` (primitive), and choose `P = [u_0 | U_rest] in SL_h(Z)` with `P^(-1) = [r_0^T; Y]` (`r_0^T u_0 = 1`, `r_0^T U_rest = 0`, `Y u_0 = 0`, `Y U_rest = I_(h - 1)`). Since `Y C[H, H] u_0 = 0` and `Y B_1' = 0`, conjugating `D_(h + 1)` by `diag(P, 1) in SL_(h + 1)(Z)` puts `D_(h + 1)` in the block form (ordering `(u_0, U_rest, n - 1)`)
  ```text
  [ c_(00),  c_(0, rest),  g     ]
  [ 0,       T,            0     ]
  [ d_0,     d_rest,       e_(11) ]
  ```
  where `c_(00) = 1 + B_2[n - 1, n - 1]`, `T = Y C[H, H] U_rest in M_(h - 1)(Z)`, and `d_0 = (C[n - 1, H] - v C[M, H]) u_0`. Hence `det(D_(h + 1)) = det(T) * (c_(00) e_(11) - g d_0)`.
  - Put `S := Y X U_rest in M_(h - 1)(Z)`. Because `Y B_1' = 0`, we have `Y B[H, :] = [Y X, 0, 0]` and `Y X u_0 = 0` (so `Y X = S Y`). Multiplying `(B C)[H, H] = I_h` on the left by `Y` and on the right by `U_rest` gives `S T = Y X C[H, H] U_rest = Y U_rest = I_(h - 1)`. Multiplying `C[H, H] + X = 2 I_h + B_1' W_1` (Step 2a) on the left by `Y` and on the right by `U_rest` gives `T + S = 2 I_(h - 1)`. Therefore `(T - I_(h - 1))^2 = T(T + S - 2 I_(h - 1)) = 0`, so every eigenvalue of `T` is `+1`, yielding **`det(T) = +1`**.
  - Multiplying `(B C)[H, H] = I_h` on the left by `r_0^T` and on the right by `u_0` gives
    ```text
    1 = r_0^T X C[H, H] u_0 + (r_0^T B_1') v C[M, H] u_0 - (r_0^T B_1') C[n - 1, H] u_0
      = r_0^T X (c_(00) u_0) - g d_0 = c_(00) e_(11) - g d_0.
    ```
  Therefore `det C(A) = det C(A_M) * det(T) * (c_(00) e_(11) - g d_0) = (+1)(+1)(+1) = +1`. The dual statement follows by passing to `A^op`. `QED`

### Corollary 2.1 (`n = 5` shape `(1, 1, 3)` reduction)

In any minimal-rank `(n = 5, J^4 = 0, gldim <= 3)` counterexample of shape `(1, 1, 3)` (`H = {0}, M = {1, 2, 3}, H' = {4}`), `B_1'[0, 4] >= 1` (Claim 269 Corollary 2.1), `P_1 != 0`, and `S_1 != 0` (Theorem 2); up to `A^op` duality, only `(|M_L|, |M_R|) in {(1, 1), (2, 1)}` remain.

---

## 3. Near-Complete Closure of `n = 5` Shape `(2, 1, 2)` with `H_out = empty`

### Theorem 3 (Closure of `(2, 1, 2)` with `H_out = empty` except `det(X) = 0, det(U) != 0`)

Let `A` be a minimal-rank `(n = 5, J^4 = 0, gldim <= 3)` counterexample of shape `(2, 1, 2)` (`H = {0, 1}`, `M = {2, 3}`, `H' = {4}`) over an arbitrary field `k`, with `H_out = empty` (`b_0, b_1 >= 1`, `A_1 = 0`). Then:
1. `M_1` is the `2`-cycle `2 <-> 3` (`m_(23), m_(32) >= 1`), `P_1 != 0`, and `S_1 != 0`; up to relabeling `{2, 3}`, `M_L = {2}` (`P_1 = R_1[H, 2] != 0`, `R_1[H, 3] = 0`) and `M_R = {3}` (`s_3 = R_1[3, 4] >= 1`, `R_1[2, 4] = 0`).
2. All four arrows/blocks `t_2 = R_1[4, 2]`, `t_3 = R_1[4, 3]`, `q_2 = R_1[2, H]`, `q_3 = R_1[3, H]` are nonzero; moreover `R_2[M, M] = 0`, `B_2[H, 2] = B_1' t_2`, `B_2[H, 3] = P_1 m_(23) + B_1' t_3`, `R_2[4, 3] = t_2 m_(23)`, `B_2[3, 4] = q_3 B_1'`, and `X U = U M`, where `X = I_2 + B_2[H, H]`, `U = [P_1 | B_1']`, and
   ```text
   M = [ 1 - m_(23) m_(32),         -m_(23) s_3              ]
       [ R_2[4, 2] - t_3 m_(32),    1 + R_2[4, 4] - t_3 s_3  ]
   ```
   satisfies `det(M) = det C[{2, 3, 4}, {2, 3, 4}] = det(C) * det(X)`.
3. Both `det(U) != 0, det(X) != 0` and `det(U) = 0` are unconditionally impossible; thus **`det(X) = 0` and `det(U) != 0`** is the sole surviving subcase of `(2, 1, 2)` with `H_out = empty`.

*Proof.*
**(1)** Claim 269(4) closes every acyclic `M_1`, so `m_(23), m_(32) >= 1`. Theorem 2 closes `P_1 = 0`. Suppose `S_1 = 0`. Then `e_M A e_4 = 0`, `Q_1(S_4) = P_0^(b_0) + P_1^(b_1)`, and `0 -> Q_2(S_4) -> Q_1(S_4) -> P_4 -> S_4 -> 0` is exact (`B_3[:, 4] = 0`, `B_2[H, 4] = 0`); applying `e_M(-)` gives `e_M Q_2(S_4) ~= (e_M A e_0)^(b_0) + (e_M A e_1)^(b_1)`, so `e_M A e_0, e_M A e_1 in proj(A_M)`. Applying `e_M(-)` to minimal left resolutions of `S_2, S_3` gives `gldim(A_M) <= 3` and `J(A_M)^3 = 0`. On the `2`-cycle `2 <-> 3`, `det C(A_M) = (1 + R_2[2, 2])(1 + R_2[3, 3]) - m_(23) m_(32) = +1` with `R_2[2, 2], R_2[3, 3] <= m_(23) m_(32)` forces one of `R_2[2, 2], R_2[3, 3]` to be `0` and the other to equal `m_(23) m_(32)` (if both were nonzero, `P_2, P_3` would both have Loewy length `3` in `A_M`, forcing `gldim(A_M) <= 2` and `B_2^(A_M) = 0`, hence `R_2[2, 2] = R_2[3, 3] = m_(23) m_(32)` and `det C(A_M) > 1`). WLOG `R_2[3, 3] = m_(23) m_(32) > 0` and `R_2[2, 2] = 0`. By Claim 269 Theorem 1 (`B_2[H, 3] != 0 => R_2[3, M] = 0` and dual `B_2[3, 4] != 0 => R_2[M, 3] = 0`), we get `B_2[H, 3] = 0` (forcing `(R_1^2)[H, 3] = P_1[:, 2] m_(23) + B_1' t_3 = 0 => P_1[:, 2] = 0, t_3 = 0`) and `B_2[3, 4] = 0` (forcing `(R_1^2)[3, 4] = q_3 B_1' = 0 => q_3 = 0`). Now `R_2[2, :] = 0` (`2 in M_ss`), so `J^op P_2^op` is semisimple, while `R_1[3, :]` is supported solely on `2` (`Q_1^op(S_3^op) = (P_2^op)^(m_(32))`). Thus `Omega^2(S_3^op) <= J^op Q_1^op(S_3^op)` is semisimple: if `B_2[3, :] = 0` this contradicts minimal rank, and if `B_2[3, v] > 0` for some `v` then `J^op P_v^op` is a direct summand of `Omega^3(S_3^op) = Q_3^op(S_3^op)`, forcing `pd_(A^op)(S_v^op) <= 1` (`B_2[v, :] = 0`), again contradicting minimal rank. Hence `P_1 != 0` and `S_1 != 0`; since `M_L intersect M_R = empty` (`P_1 S_1 = 0`), WLOG `M_L = {2}, M_R = {3}`.

**(2)** Since `B_2[H, 3] >= P_1 m_(23) != 0` and `B_2[2, 4] >= m_(23) s_3 >= 1`, Claim 269 Theorem 1 gives `R_2[3, M] = 0` and `R_2[M, 2] = 0`; since `(R_1^2)[2, 3] = 0`, we have `R_2[M, M] = 0`.
Because `R_3` is supported solely on `(4, H)`, every ideal component `I_(u, v)` with `(u, v) != (4, H)` contains all length-`3` paths `u -> v` and is therefore generated by length-`2` relations plus length-`3` monomials. Consequently, `A` is positively graded (hence `det C(A) = +1`) whenever positive integer arrow weights `w(u -> v) >= 1` equate all surviving length-`2` path types at each `(u, v) != (4, H)` with `R_2[u, v] != 0` and equate all length-`2` and length-`3` path types at `(4, H)`:
- `t_2 = 0`: `w(3 -> H) = 2`, all other arrows `= 1`;
- `t_3 = 0`: `w(2 -> H) = w(4 -> H) = 2`, `w(4 -> 2) = 3`, all other arrows `= 1`;
- `q_2 = 0`: `w(3 -> H) = 3`, `w(4 -> H) = w(4 -> 3) = 2`, all other arrows `= 1`;
- `q_3 = 0`: `w(4 -> 2) = 2`, all other arrows `= 1`.
Hence `t_2, t_3, q_2, q_3` are all nonzero.

By Claim 269 Theorem 2(1), `2 in M_ss` would force `B_2[3, 4] = 0 => q_3 = 0`, and `3 in M_ss` would force `B_2[2, 4] = 0 => m_(23) s_3 = 0`; hence `2, 3 notin M_ss`. Because `Q_2^op(S_h^op) >-> J^op Q_1^op(S_h^op)` is injective (`h in H`), any length-`3` minimal relation `P_m^op >-> (J^op)^2 Q_1^op(S_h^op)` (`m in {2, 3}`) would embed `(J^op)^2 P_m^op != 0` into `(J^op)^4 Q_1^op(S_h^op) = 0`, impossible. Hence `B_2^((3))[H, 2] = B_2^((3))[H, 3] = 0`, giving `B_2[H, 2] = (R_1^2)[H, 2] = B_1' t_2` and `B_2[H, 3] = (R_1^2)[H, 3] = P_1 m_(23) + B_1' t_3`. Evaluating `(B C)[H, 3] = 0` yields `B_1'(t_2 m_(23) - R_2[4, 3]) = 0`, so `R_2[4, 3] = t_2 m_(23) >= 1`. In particular `3 notin M'_ss`, so dually `B_2^((3))[3, 4] = 0` and `B_2[3, 4] = (R_1^2)[3, 4] = q_3 B_1'`.

Now evaluating `(B C)[H, 2] = 0` and `(B C)[H, 4] = 0` gives directly `X P_1 = P_1 (1 - m_(23) m_(32)) + B_1' (R_2[4, 2] - t_3 m_(32))` and `X B_1' = P_1 (-m_(23) s_3) + B_1' (1 + R_2[4, 4] - t_3 s_3)`, i.e., **`X U = U M`**. Eliminating column `3` in `C[{2, 3, 4}, {2, 3, 4}]` using `C[3, 3] = 1` and `C[4, 3] = t_3 + t_2 m_(23)` cancels `t_2` and gives `det C[{2, 3, 4}, {2, 3, 4}] = det(M)`; Jacobi's complementary minor identity on `B = C^(-1)` gives `det(M) = det(C) * det(X)`.

**(3)** If `det(U) != 0` and `det(X) != 0`, then `X U = U M` implies `det(M) = det(X) != 0`, forcing `det(C) = det(M) / det(X) = +1`.

Now suppose `det(U) = 0`, so `P_1 = alpha B_1'` for a positive rational `alpha = p_0 / b_0 = p_1 / b_1 > 0`. Put `y^T = [b_1, -b_0]`. Since `C[H, 2] = alpha B_1'`, `C[H, 3] = 0`, `C[H, 4] = B_1'`, `B[H, 2] = (-alpha + t_2) B_1'`, `B[H, 3] = (alpha m_(23) + t_3) B_1'`, `B[H, 4] = -B_1'`, we have `y^T C[H, :] = [y^T C[H, H], 0, 0, 0]` and `y^T B[H, :] = [y^T X, 0, 0, 0]`, while `X B_1' = lambda B_1'` and `[alpha, 1] M = lambda [alpha, 1]` with `lambda = 1 + R_2[4, 4] - t_3 s_3 - alpha m_(23) s_3`. Thus `y^T` is a left eigenvector of `X` with eigenvalue `mu_X` and of `C[H, H]` with eigenvalue `mu_X^(-1)`; since both `C` and `B` are integral, `mu_X in {+1, -1}`. By Theorem 1, `R_2[H, H] + B_2[H, H] = (R_1^2)[H, H] = B_1' (alpha q_2 + W_1)`, so multiplying on the left by `y^T` gives `(mu_X^(-1) - 1 + mu_X - 1) y^T = 0`. If `mu_X = -1`, this reads `-4 y^T = 0`, contradiction; hence **`mu_X = +1`**.

On the other hand, the second eigenvalue of `M` is `mu_M = tr(M) - lambda = 1 + m_(23)(alpha s_3 - m_(32))`, and `det(M) = det(C) det(X)` gives `mu_M = det(C) mu_X = det(C)` (note `lambda = 1 + R_2[4, 4] - t_3 s_3 - alpha m_(23) s_3`: if `lambda = 0`, then `det(X) = lambda mu_X = 0`, contradicting `X > 0` having `tr(X) >= 2` and `mu_X = +1`, as `lambda = tr(X) - 1 >= 1`).

Finally, Claim 262's radical-filtration inequality `R_1 B_3 <= (R_2 + R_3)(B_2 - B_3)` at row `2` yields `m_(23) B_3[3, j] <= R_2[2, H] B_2[H, j] <= m_(23) q_3 B_2[H, j]`, hence `B_3[3, j] <= q_3 B_2[H, j]` for all `j`. Set `v := B[3, :] + q_3 B[H, :]`. Then:
- `v_4 = (-s_3 + B_2[3, 4]) - q_3 B_1' = -s_3` (as `B_2[3, 4] = q_3 B_1'`);
- `v_2 = -m_(32) + s_3 t_2 + d_2`, where `d_2 := (B_2[3, 2] - q_3 P_1 - s_3 t_2) + (q_3 B_2[H, 2] - B_3[3, 2]) >= 0`;
- `v_3 = 1 + B_2[3, 3] - B_3[3, 3] + q_3 B_2[H, 3] >= 1 + m_(32) m_(23) + s_3 t_3` (since `B_2[3, 3] >= (R_1^2)[3, 3] = m_(32) m_(23) + s_3 t_3`).

Evaluating `1 = v * C[:, 3] = v_2 m_(23) + v_3 + v_4 (t_3 + t_2 m_(23)) = d_2 m_(23) + (v_3 - m_(32) m_(23) - s_3 t_3) >= 1 + d_2 m_(23)` forces **`d_2 = 0`** and `v_3 = 1 + m_(32) m_(23) + s_3 t_3`. Substituting `v_2 = -m_(32) + s_3 t_2`, `v_3 = 1 + m_(32) m_(23) + s_3 t_3`, `v_4 = -s_3` into `0 = v * C[:, 2]` and `0 = v * C[:, 4]` yields `v_H * U = [m_(32), s_3] (M - I_2)`. Multiplying on the right by `[1, -alpha]^T` (using `U [1, -alpha]^T = P_1 - alpha B_1' = 0` and `[alpha, 1] M = lambda [alpha, 1]`) gives
```text
0 = [m_(32), s_3] (M - I_2) [1, -alpha]^T = -m_(23) (alpha s_3 - m_(32))^2.
```
Hence `alpha s_3 = m_(32)`, so `mu_M = +1`, forcing `det(C) = mu_M / mu_X = +1`, contradiction. `QED`
