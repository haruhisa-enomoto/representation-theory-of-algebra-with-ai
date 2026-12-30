# Middle-vertex peak-syzygy vanishing, M_ss exact resolutions, A/J^3 determinant identity, and universal potential gradability for (J^4 = 0, gldim <= 3)

Date: 2026-11-21
Author: antigravity
Status: proved/agent, unaudited

## Summary

We prove four arbitrary-rank (`all n >= 1`, arbitrary field `k`, arbitrary dimension) structural theorems for split-basic finite-dimensional algebras `A` with `J(A)^4 = 0` and `gldim(A) <= 3` (with `H = {j : J^3 e_j != 0}`, `H' = {i : e_i J^3 != 0}`, `M = Q_0 \ (H union H')`, `R_1 = [[A_1, P_1, B_1'], [Q_1, M_1, S_1], [C_1, T_1, D_1]]`, `H_out = {y in H : B_1'[y, :] = 0}`, `H'_in = {x in H' : B_1'[:, x] = 0}`):

1. **Peak-Syzygy `M_2`-Vanishing (all `n`):** If `m in M` satisfies `B_2[H, m] != 0`, then `e_m J^2 (1 - e_H) = 0`, i.e., `R_2[m, M union H'] = 0`. Dually, if `B_2[m, H'] != 0`, then `(1 - e_(H')) J^2 e_m = 0`, i.e., `R_2[H union M, m] = 0`.
2. **`M_ss` Exact Resolution and `H_out`/`H'_in` Escape Theorem (all `n`):** In any minimal-rank counterexample, let `M_ss = {m in M : R_2[m, :] = 0}` and `M'_ss = {m in M : R_2[:, m] = 0}`:
   - Every `m in M_ss` satisfies `B_2[m, :] = (R_1^2)[m, :]`, `B_3[m, :] = R_1[m, :] B_2 != 0`, and `R_1[m, w] > 0 => B_3[w, :] = 0` and `B_2[w, H'] = 0`; hence **`R_1[M_ss, M_ss] = 0`** and **`C[M_ss, M_ss] = I_(M_ss)`**.
   - If `H_out != empty`, then `B_2[H_out, :]` is supported solely on `M_ss`, `B_2[H_out, M_ss] R_1[M_ss, H'] = 0`, `B_2[H_out, M_ss] = A_out R_1[H_out, M_ss] + R_1[H_out, K] C[K, M_ss]` (`K = M \ M_ss`), and `A_out^3 + R_1[H_out, K] R_2[K, H_out] = R_1[H_out, K] C[K, M_ss] R_1[M_ss, H_out]`, forcing BOTH `M_ss != empty` and `M_L \ M_ss != empty` (and dually `H'_in != empty` forces `M'_ss != empty` and `M_R \ M'_ss != empty`).
   - Consequently: (a) `H_out != empty` and `H'_in != empty` forces `|M| >= 3` (ruling out simultaneous `H_out, H'_in != empty` for all `|M| = 2`, arbitrary `n`); (b) at `n = 5`, the entire `(|H|, |H'|, |M|) = (1, 1, 3)` case with `B_1' = 0` is closed unconditionally (`det C(A) = +1`) for all dimensions and all fields via exact elementary row/column reduction on `M_0 = M_ss = M'_ss`.
3. **`A / J^3` Determinant Identity (all `n`):** Whenever `H intersect H' = empty`, `B C(A / J^3) = I - B R_3` is block lower-triangular with diagonal blocks `(I_H + B_1' W_3, I_M, I_(H'))`, yielding `det C(A / J^3) = det C(A) det(I_H + B_1' W_3)`. In particular, whenever `|H| = 1` or `|H'| = 1` (or `B_1' W_3 = 0`), `det C(A) = -1` forces `det C(A / J^3) <= -1 < 0`.
4. **Universal Potential Positive-Gradability for `A_1 = D_1 = M_1^2 = 0` (all `n`, all fields, arbitrary `gldim`):** Every split-basic `J(A)^4 = 0` algebra with `H intersect H' = empty`, `R_2[H, M union H'] = 0`, `R_2[H union M, H'] = 0`, `A_1 = 0`, `D_1 = 0`, and `M_1^2 = 0` (more generally acyclic `M_1` with `R_2[m_a, m_b] = 0` whenever `(M_1^2)[m_a, m_b] > 0` and `(Q_1 P_1 + S_1 T_1)[m_a, m_b] > 0`) admits an explicit positive integer arrow grading, forcing `gldim(A) < infinity => det C(A) = +1`. In particular, for `n = 5` shape `(2, 1, 2)` with `H_out = empty`, every acyclic `M_1` is unconditionally closed for all dimensions, leaving only the `2-cycle` `M_1` (`2 <-> 3`) case (verified UNSAT at `bound = 2` by Z3).

---

## 1. Peak-Syzygy `M_2`-Vanishing

### Theorem 1 (`B_2[H, m] != 0 => R_2[m, M union H'] = 0`)

Let `A` be a split-basic finite-dimensional `k`-algebra with `J(A)^4 = 0` and `gldim(A) <= 3`.
1. If `m in M` satisfies `B_2[y, m] > 0` for some `y in H`, then `e_m J^2 (1 - e_H) = 0`, i.e., `R_2[m, M union H'] = 0`.
2. Dually, if `m in M` satisfies `B_2[m, x] > 0` for some `x in H'`, then `(1 - e_(H')) J^2 e_m = 0`, i.e., `R_2[H union M, m] = 0`.

*Proof.* Since `y in H`, `B_3[y, :] = 0` (`pd_(A^op)(S_y^op) <= 2`), so the minimal resolution of `S_y^op` embeds `Q_2^op(S_y^op) >-> J^op Q_1^op(S_y^op)`. Restricting to the direct summand `P_m^op = e_m A` (as `B_2[y, m] > 0`) and multiplying by `(J^op)^2` gives an injection
```text
e_m J^2 = (J^op)^2 P_m^op >-> (J^op)^3 Q_1^op(S_y^op).
```
For every vertex `v`, `(J^op)^3 P_v^op = e_v J^3 = e_v J^3 e_H` is annihilated on the right by `1 - e_H` (by definition of `H`). Hence `e_m J^2 (1 - e_H) = 0`, i.e., `R_2[m, M union H'] = 0`. Part (2) is dual via `A^op`. `QED`

---

## 2. `M_ss` Exact Resolutions and the `H_out`/`H'_in` Escape Theorem

### Theorem 2 (`M_ss` exact resolution and `H_out`/`H'_in` bounds)

Let `A` be a minimal-rank counterexample to `(J^4 = 0, gldim <= 3) => det C(A) = +1` (arbitrary `n`, arbitrary field `k`), and put `M_ss = {m in M : R_2[m, :] = 0}`, `M'_ss = {m in M : R_2[:, m] = 0}`, `K = M \ M_ss`, `M_L = {m in M : P_1[:, m] != 0}`, `M_R = {m in M : S_1[m, :] != 0}`, `M_0 = M \ (M_L union M_R)` (disjoint by `P_1 S_1 = 0`, Claim 263).

1. For every `m in M_ss`,
   ```text
   B_2[m, :] = (R_1^2)[m, :],     B_3[m, :] = R_1[m, :] B_2 != 0,
   ```
   and every vertex `w` with `R_1[m, w] > 0` satisfies `B_3[w, :] = 0` and `B_2[w, H'] = 0`. Consequently **`R_1[M_ss, M_ss] = 0`** and **`C[M_ss, M_ss] = I_(M_ss)`**.
2. Suppose `H_out != empty`. Then:
   - `B_2[H_out, :]` is supported solely on `M_ss`, and `B_2[H_out, M_ss] R_1[M_ss, H'] = 0` (so every `m in M_ss` with `B_2[H_out, m] != 0` lies in `M_L union M_0`, disjoint from `M_R`);
   - `(R_1^2)[H_out, K] = 0` (in particular `A_out R_1[H_out, K] = 0`);
   - `B_2[H_out, M_ss] = A_out R_1[H_out, M_ss] + R_1[H_out, K] C[K, M_ss]`;
   - `A_out^3 + R_1[H_out, K] R_2[K, H_out] = R_1[H_out, K] C[K, M_ss] R_1[M_ss, H_out]`.
   In particular, `H_out != empty` forces **`(M_L union M_0) intersect M_ss != empty`** AND **`M_L \ M_ss != empty`**.
3. Dually, `H'_in != empty` forces **`(M_R union M_0) intersect M'_ss != empty`** AND **`M_R \ M'_ss != empty`**.
4. Consequently, if BOTH `H_out != empty` and `H'_in != empty`, then **`|M| >= 3`**.

*Proof.*
(1) Since `m in M_ss` has `R_2[m, :] = R_3[m, :] = 0`, `J^op P_m^op = direct-sum_w (S_w^op)^(R_1[m, w])` is semisimple. Hence `Omega^2_(A^op)(S_m^op) = direct-sum_w (J^op P_w^op)^(R_1[m, w])`, giving `Q_2^op(S_m^op) = direct-sum_w (Q_1^op(S_w^op))^(R_1[m, w])` (so `B_2[m, :] = (R_1^2)[m, :]`) and `Omega^3_(A^op)(S_m^op) = direct-sum_w (Omega^2_(A^op)(S_w^op))^(R_1[m, w])`. Because `gldim(A) <= 3`, this module is projective (`Q_3^op(S_m^op)`), so every `w` with `R_1[m, w] > 0` has `Omega^2_(A^op)(S_w^op) = Q_2^op(S_w^op)` projective (`B_3[w, :] = 0`) and `B_3[m, :] = R_1[m, :] B_2`. Since no vertex has `R_1[m, :] = 0` or `B_2[w, :] = 0` by minimal rank, `B_3[m, :] != 0` for all `m in M_ss`. Hence no `w in M_ss` can have `R_1[m, w] > 0`, proving `R_1[M_ss, M_ss] = 0` and `C[M_ss, M_ss] = I_(M_ss)`. Finally `0 = B_3[m, H'] = R_1[m, :] B_2[:, H']` gives `B_2[w, H'] = 0` whenever `R_1[m, w] > 0`.

(2) For `y in H_out`, `B_1'[y, :] = 0` and `A_1[y, H_in] = 0` (`A_1 B_1' = 0`), so `Q_1^op(S_y^op) in add(P_(H_out union M_L)^op)` satisfies `(J^op)^3 Q_1^op(S_y^op) = 0`. Since `B_3[y, :] = 0`, `(J^op)^2 Q_2^op(S_y^op) = 0`, so every `z` with `B_2[y, z] > 0` satisfies `R_2[z, :] = 0`. As in Claim 263 Subcase 2b, no `z in H` can satisfy `R_2[z, :] = 0` (else `pd_(A^op)(S_w^op) <= 1` for `R_1[z, w] > 0`), and `B_2[H, H'] = 0`. Thus `B_2[H_out, :]` is supported solely on `M_ss`, with `B_2[y, M_ss] != 0` for all `y in H_out` (minimal rank).

From `(R_1^2)[H_out, K] <= R_2[H_out, K] + R_3[H_out, K] + B_2[H_out, K] = 0` we get `(R_1^2)[H_out, K] = 0`, hence `A_out R_1[H_out, K] = 0`.
Evaluating `(B C)[H_out, H'] = 0` using `B[H_out, H_in union H'] = 0`, `C[H_out, H'] = 0`, `C[M, H'] = S_1`, and `R_1[H_out, M] S_1 = (P_1 S_1)[H_out, :] = 0` gives `B_2[H_out, M_ss] R_1[M_ss, H'] = 0`.
Evaluating `(B C)[H_out, M_ss] = 0` using `C[H_out, M_ss] = R_1[H_out, M_ss]` and `C[M_ss, M_ss] = I_(M_ss)` gives
```text
(I - A_out) R_1[H_out, M_ss] - R_1[H_out, K] C[K, M_ss] + (-R_1[H_out, M_ss] + B_2[H_out, M_ss]) = 0,
```
whence `B_2[H_out, M_ss] = A_out R_1[H_out, M_ss] + R_1[H_out, K] C[K, M_ss]`.
Using `R_2[H_out, H_out] = (R_1^2)[H_out, H_out] = A_out^2 + R_1[H_out, M_ss] R_1[M_ss, H_out] + R_1[H_out, K] R_1[K, H_out]` (since `B_2[H_out, H_out] = 0`), evaluating `(B C)[H_out, H_out] = I` and substituting `B_2[H_out, M_ss]` and `A_out R_1[H_out, K] = 0` cancels all `M_ss`-cross and `R_1[H_out, K] R_1[K, H_out]` terms, yielding
```text
A_out^3 + R_1[H_out, K] R_2[K, H_out] = R_1[H_out, K] C[K, M_ss] R_1[M_ss, H_out].
```
If `R_1[H_out, K] = 0`, this gives `A_out^3 = 0`; a zero row `y_0` of the nonnegative nilpotent matrix `A_out` then satisfies `B_2[y_0, M_ss] = (A_out R_1[H_out, M_ss])[y_0, :] = 0`, contradicting `B_2[y_0, M_ss] != 0`. Thus `R_1[H_out, K] != 0`, forcing `M_L \ M_ss != empty`, while `B_2[H_out, M_ss] != 0` and `B_2[H_out, M_ss] R_1[M_ss, H'] = 0` force `(M_L union M_0) intersect M_ss != empty`.

(3) Dual via `A^op`.
(4) Pick `m_2 in M_L \ M_ss`, `m_2' in M_R \ M'_ss`, and `m_1 in (M_L union M_0) intersect M_ss`. Then `m_2 != m_2'` (`M_L intersect M_R = empty`), `m_1 != m_2` (`m_1 in M_ss, m_2 notin M_ss`), and `m_1 != m_2'` (`m_1 notin M_R, m_2' in M_R`), so `|M| >= 3`. `QED`

### Corollary 2.1 (Unconditional closure of `n = 5` shape `(1, 1, 3)` with `B_1' = 0` — all dimensions, all fields)

No minimal-rank `(J^4 = 0, gldim <= 3)` counterexample has `|H| = |H'| = 1`, `|M| = 3`, and `B_1' = 0`.

*Proof.* Write `H = {0}`, `H' = {4}`, `M = {1, 2, 3}`. Since `B_1'[0, 4] = 0`, we have `H_out = {0}` (`A_out = 0`) and `H'_in = {4}` (`D_in = 0`). By Theorem 2(2)-(3), `|M_L \ M_ss| >= 1`, `|M_R \ M'_ss| >= 1`, `|(M_L union M_0) intersect M_ss| >= 1`, and `|(M_R union M_0) intersect M'_ss| >= 1`. Since `|M| = 3`, if `M_0 = empty` then `(|M_L|, |M_R|) in {(2, 1), (1, 2)}`; in `(2, 1)`, `M_R = M_R \ M'_ss` leaves `(M_R union M_0) intersect M'_ss = empty`, contradiction (and dually `(1, 2)` fails). Thus `|M_L| = |M_R| = |M_0| = 1`, say `M_L = {1} = M_L \ M_ss`, `M_R = {2} = M_R \ M'_ss`, and `M_0 = {3} = M_ss = M'_ss`.

Now `R_1[0, :] = [0, R_1[0,1], 0, 0, 0]` (`R_1[0,1] > 0`), `R_2[0, :] = [R_1[0,1] R_1[1,0], 0, 0, 0, 0]`, `B_2[0, :] = [0, 0, 0, B_2[0,3], 0]` with `B_2[0,3] = R_1[0,1] R_1[1,3]` (Theorem 2(2), since `R_2[:, 3] = 0`), and `R_1[1, 2] = 0` (from `(R_1^2)[0, 2] = 0`).
From `(B C)[0, 0] = 1`, `(B C)[0, 1] = 0`, `(B C)[0, 2] = 0`, dividing by `R_1[0, 1] > 0` yields:
```text
R_2[1, 0] = R_1[1, 3] R_1[3, 0],     R_2[1, 1] = R_1[1, 3] R_1[3, 1],     R_2[1, 2] = R_1[1, 3] R_1[3, 2].
```
Since `R_2[3, :] = 0`, `R_1[3, 3] = R_1[3, 4] = 0`, and `R_2[1, 3] = R_2[1, 4] = R_1[1, 4] = 0`, subtracting `R_1[1, 3] * Row(3)` from `Row(1)` transforms rows `{0, 1}` of `C(A)` into
```text
Row(0)  = [ 1 + R_1[0,1] R_1[1,0],  R_1[0,1],  0, 0, 0 ],
Row(1)' = [ R_1[1,0],               1,         0, 0, 0 ],
```
whose `2 x 2` leading block has determinant `(1 + R_1[0,1] R_1[1,0]) - R_1[0,1] R_1[1,0] = +1`. Hence `det C(A) = det C[{2, 3, 4}, {2, 3, 4}]`.
By the exact dual calculation on `Col(4)` and `Col(2)` (giving `R_2[2, 2] = R_1[2, 3] R_1[3, 2]` and `R_2[4, 2] = R_1[4, 3] R_1[3, 2]`), subtracting `R_1[3, 2] * Col(3)` from `Col(2)` transforms `C[{2, 3, 4}, {2, 3, 4}]` into
```text
[ 1,         R_1[2,3],  R_1[2,4]                 ]
[ 0,         1,         0                        ]
[ R_1[4,2],  R_1[4,3],  1 + R_1[2,4] R_1[4,2]    ]
```
whose determinant is `(1 + R_1[2,4] R_1[4,2]) - R_1[2,4] R_1[4,2] = +1`. Thus `det C(A) = +1`, contradiction. `QED`

### Corollary 2.2 (Unconditional closure of `n = 5` shape `(2, 1, 2)` with `H_out != empty` — all dimensions, all fields)

No minimal-rank `(J^4 = 0, gldim <= 3)` counterexample has `|H| = 2`, `|H'| = 1`, `|M| = 2`, and `H_out != empty`.

*Proof.* Write `H = {0, 1}`, `M = {2, 3}`, `H' = {4}`.
- If `H_out = {0, 1}` (`B_1' = 0`), then `H'_in = {4}` is also nonempty, contradicting Theorem 2(4) (`|M| >= 3`).
- Thus `|H_out| = |H_in| = 1`, say `H_in = {0}`, `H_out = {1}` (`A_out = 0`, `R_1[0, 4] > 0`, `R_1[1, 4] = 0`, `R_1[1, 0] = 0`). By Theorem 2(2), `|M_L \ M_ss| >= 1` and `|(M_L union M_0) intersect M_ss| >= 1`; since `|M| = 2`, we must have `M_ss = {3}` (`R_2[3, :] = 0`, `R_1[3, 4] = 0`), `K = {2}` (`R_1[1, 2] > 0`, `R_1[2, 4] = 0`), and therefore **`S_1 = R_1[M, 4] = 0`** (so `C[1, 4] = C[2, 4] = C[3, 4] = 0`).
- From `(B C)[1, 0] = 0`, `(B C)[1, 1] = 1`, `(B C)[1, 2] = 0` and `B_2[1, 3] = R_1[1, 2] C[2, 3]` (Theorem 2(2)), dividing by `R_1[1, 2] > 0` yields `R_2[2, v] = C[2, 3] R_1[3, v]` for `v in {0, 1, 2}`. Together with `R_2[3, :] = 0`, `R_1[3, 3] = R_1[3, 4] = 0`, and `R_2[2, 4] = R_1[2, 4] = 0`, setting `Row(2)' = Row(2) - C[2, 3] Row(3)` gives `Row(2)' = [R_1[2, 0], R_1[2, 1], 1, 0, 0]`.
- Next, since `R_2[1, 0] = (R_1^2)[1, 0]`, `R_2[1, 1] = (R_1^2)[1, 1]`, and `(R_1^2)[1, 2] = 0` (Theorem 2(2)), setting `Row(1)' = Row(1) - R_1[1, 3] Row(3) - R_1[1, 2] Row(2)'` gives **`Row(1)' = [0, 1, 0, 0, 0] = e_1^T`**.
- Now eliminate columns `{1, 2, 3}` from `Row(0)` and `Row(4)` using only linear combinations of `Row(1)'`, `Row(2)'`, and `Row(3)` (none of which involves `Row(0)`, and all three of which have entry `0` in column `4`). Writing `L C = C_block` for this unit-determinant row-operation matrix `L`:
  - column `0` of `L` equals `e_0` (as `Row(0)` was never added to another row), and
  - `C_block` is block-triangular with diagonal blocks `[1]` (at `1`), `[[1, 0], [R_1[3, 2], 1]]` (at `{2, 3}`, det `+1`), and a `2 x 2` block `M_2` on `{0, 4}` whose right column is `[R_1[0, 4], 1 + R_2[4, 4]]^T` and whose determinant equals `det C(A)`.
  Hence `(C^(-1))_(0, 0) = (C_block^(-1) L)_(0, 0) = (M_2^(-1))_(0, 0) = (1 + R_2[4, 4]) / det C(A)`.
- On the other hand, since `C[1, 4] = C[2, 4] = C[3, 4] = 0`, `B[0, 0] = 1 + B_2[0, 0]`, and `B[0, 4] = -R_1[0, 4]`, the identity `(B C)[0, 4] = 0` reads `(1 + B_2[0, 0]) R_1[0, 4] - R_1[0, 4] (1 + R_2[4, 4]) = 0`. Dividing by `R_1[0, 4] > 0` gives `(C^(-1))_(0, 0) = B[0, 0] = 1 + R_2[4, 4]`.
- Comparing the two expressions for `(C^(-1))_(0, 0)` gives `1 + R_2[4, 4] = (1 + R_2[4, 4]) / det C(A)`. Since `1 + R_2[4, 4] >= 1 > 0`, we conclude `det C(A) = +1`, contradiction. `QED`

---

## 3. Exact `A / J^3` Determinant Identity

### Theorem 3 (`det C(A / J^3) = det C(A) det(I_H + B_1' W_3)`)

Let `A` be any split-basic `(J^4 = 0, gldim <= 3)` algebra with `H intersect H' = empty`, and write `W_3 = R_3[H', H]`. Then
```text
det C(A / J^3) = det C(A) * det(I_H + B_1' W_3).
```

*Proof.* We have `C(A / J^3) = C(A) - R_3`, so `B C(A / J^3) = I - B R_3`. Since `R_3` is nonzero only in block `(H', H)`, `B R_3` is nonzero only in column block `H`, and its `(H, H)` block is `B[H, H'] W_3 = -B_1' W_3` (because `B_2[H, H'] = 0` and `B_3[:, H'] = 0`). Thus `I - B R_3` is block lower-triangular in `(H, M, H')` order with diagonal blocks `(I_H + B_1' W_3, I_M, I_(H'))`. Taking determinants and using `det(B) = det(C(A))^(-1) = det(C(A))` gives `det C(A / J^3) = det C(A) det(I_H + B_1' W_3)`. `QED`

---

## 4. Universal Potential Positive-Gradability for `A_1 = D_1 = M_1^2 = 0`

### Theorem 4 (Automatic positive gradability when `A_1 = D_1 = M_1^2 = 0` — all `n`, all fields, arbitrary `gldim`)

Let `A` be a split-basic finite-dimensional `k`-algebra with `J(A)^4 = 0`, `H intersect H' = empty`, `R_2[H, M union H'] = 0`, `R_2[H union M, H'] = 0`, `A_1 = R_1[H, H] = 0`, and `D_1 = R_1[H', H'] = 0`. Suppose `M_1 = R_1[M, M]` is acyclic with topological height `h : M -> {1, ..., k}` (`h(m_a) < h(m_b)` for every arrow `m_a -> m_b` in `M_1`), and suppose `R_2[m_a, m_b] = 0` whenever BOTH `(M_1^2)[m_a, m_b] > 0` and `(Q_1 P_1 + S_1 T_1)[m_a, m_b] > 0` (which holds automatically whenever `M_1^2 = 0`, in particular for every acyclic `M_1` when `|M| = 2`).

Set `N = k + 2` and assign strictly positive integer arrow weights:
```text
w(H' -> H) = 1,                  w(H -> H') = 2N,
w(H' -> m) = h(m) + 1,           w(m -> H)  = 2N + 1 - h(m),
w(H -> m)  = h(m),               w(m -> H') = 2N - h(m),
w(m_a -> m_b) = h(m_b) - h(m_a)  (for arrows in M_1).
```
Then `A` is positively graded by `w` (for every admissible ideal of relations `I subset J^2` realizing these radical blocks), and consequently `gldim(A) < infinity => det C(A) = +1`.

*Proof.* Every arrow weight is strictly positive (since `1 <= h(m) <= k = N - 2`). Write `A = kQ/I` with `I subset J^2`. On each Peirce block `e_u (kQ)_(>=2) e_v`:
- For `(u, v) in (H, M) union (M, H') union (H, H')`: `e_u J^2 e_v = 0`, so `e_u I e_v = e_u (kQ)_(>=2) e_v` is monomial, hence `w`-homogeneous.
- For `(u, v) in (H', H)`: every length-2 path `H' -> m -> H` has weight `(h(m)+1) + (2N+1-h(m)) = 2N+2`, and every length-3 path (`H' -> H -> H' -> H`, `H' -> H -> m -> H`, `H' -> m -> H' -> H`, `H' -> m_a -> m_b -> H`) also has weight `2N+2` (since `A_1 = D_1 = 0`). All paths of length `>= 4` lie in `I`. Hence `e_u I e_v` is `w`-homogeneous.
- For `(u, v)` in `(H, H)` or `(H', H')`: `e_u J^3 e_v = 0`, and every length-2 path (`H -> H' -> H`, `H -> m -> H`, `H' -> H -> H'`, `H' -> m -> H'`) has weight `2N+1`.
- For `(m_a, H)` (resp. `(H', m_b)`): `e_u J^3 e_v = 0`, and every length-2 path (`m_a -> H' -> H`, `m_a -> m_b -> H`; resp. `H' -> H -> m_b`, `H' -> m_a -> m_b`) has weight `2N+1-h(m_a)` (resp. `1+h(m_b)`).
- For `(m_a, m_b)`: `e_(m_a) J^3 e_(m_b) = 0`. Every length-2 path through `H` or `H'` has weight `2N+1+h(m_b)-h(m_a)`, while every length-2 path through `M` has weight `h(m_b)-h(m_a)`. By hypothesis, whenever both types exist we have `e_(m_a) J^2 e_(m_b) = 0` (`e_(m_a) I e_(m_b)` is monomial); otherwise all existing length-2 paths have a single common weight.

Hence `I` is `w`-homogeneous, so `A` is positively graded with `A_0 = k^n`, and `gldim(A) < infinity => det C(A) = +1`. `QED`
