# Universal `R_2`-peak deletion and arbitrary-rank `|M| <= 1` closure for `(J^4 = 0, gldim <= 3)`

Date: 2026-11-21
Author: antigravity
Status: proved/agent, unaudited

## Summary

We prove two arbitrary-rank (`all n >= 1`, arbitrary field `k`, arbitrary dimension) structural theorems for split-basic finite-dimensional algebras `A` with `J(A)^4 = 0` and `gldim(A) <= 3`:

1. **Universal `R_2`-Peak Deletion (all `n`).** Let `H = {i : J^3 e_i != 0}`, `H' = {j : e_j J^3 != 0}`, and `M = Q_0 \ (H union H')`. If any `y in H` satisfies `e_y J^2 (1 - e_H) != 0` (i.e., `R_2[y, v] > 0` for some `v notin H`), then `B_3[:, y] = 0`, `B_2[H, y] = 0`, and `B_3[y, *] = 0`, so `B = (1 - e_y) A (1 - e_y)` satisfies `J(B)^4 = 0`, `gldim(B) <= 3`, and `det C(B) = det C(A)`. Dually, if any `x in H'` satisfies `(1 - e_(H')) J^2 e_x != 0`, then `B = (1 - e_x) A (1 - e_x)` satisfies `J(B)^4 = 0`, `gldim(B) <= 3`, and `det C(B) = det C(A)`.
2. **Arbitrary-rank `|M| <= 1` exclusion.** Consequently, in any minimal-rank counterexample `A` to `(J^4 = 0, gldim <= 3) => det C(A) = +1` (necessarily `n >= 5` by Claim 262):
   - `H intersect H' = empty`,
   - `R_2[H, M union H'] = 0`, `R_2[H union M, H'] = 0`, and `(R_1^2)[H, H'] = 0`,
   - **`|M| >= 2`** (ruling out all `|M| = 0` and `|M| = 1` configurations for every `n >= 1`, in particular closing the `(3, 2, 0)`, `(3, 1, 1)`, and `(2, 2, 1)` shapes at `n = 5` and subsuming Shapes 1–2 of Claim 262 as special cases).

---

## 1. Universal `R_2`-Peak Deletion

### Theorem 1 (Universal `R_2`-Peak Deletion — all `n`, all fields)

Let `A` be a split-basic finite-dimensional `k`-algebra with `J(A)^4 = 0` and `gldim(A) <= 3`.
1. If `y in H` satisfies `R_2[y, v] > 0` for some `v notin H`, then `B = (1 - e_y) A (1 - e_y)` satisfies `J(B)^4 = 0`, `gldim(B) <= 3`, and `det C(B) = det C(A)`.
2. Dually, if `x in H'` satisfies `R_2[u, x] > 0` for some `u notin H'`, then `B = (1 - e_x) A (1 - e_x)` satisfies `J(B)^4 = 0`, `gldim(B) <= 3`, and `det C(B) = det C(A)`.

*Proof.* By Claim 262 Lemma 1.1(2) (applied to `A^op`), whenever `B_3[:, y] != 0` or `B_2[H, y] != 0`, we have `e_y J^2 e_v = 0` for all `v notin H`, i.e., `R_2[y, v] = 0` for all `v notin H`. Taking the contrapositive, `R_2[y, v] > 0` for some `v notin H` forces `B_3[:, y] = 0` (hence `pd_A(S_y) <= 2`) and `B_2[H, y] = 0` (in particular `B_2[y, y] = 0`). Also `B_1[y, y] = 0` (no loops) and `B_3[y, *] = 0` (since `y in H`). Thus `Q_1(S_y), Q_2(S_y) in add(A e)` (`e = 1 - e_y`), so column elimination gives `det C(A) = det C(B)`, `pd_B(e P_y) <= 1`, and for every `j != y` the vanishing `B_3[y, j] = 0` makes `e Q_3(S_j)` projective over `B`, yielding `pd_B(S_j^B) <= 3` exactly as in Claim 262 Lemma 1.2(1). Hence `gldim(B) <= 3` and `J(B)^4 subseteq e J^4 e = 0`. Part (2) follows by passing to `A^op`. `QED`

### Corollary 1.1 (Minimal-rank `(J^4 = 0, gldim <= 3)` constraints)

Let `A` be a minimal-rank counterexample to `(J^4 = 0, gldim <= 3) => det C(A) = +1`. Then `n >= 5` (Claim 262), `H intersect H' = empty`, no vertex has `pd_A(S_v) <= 1` or `pd_(A^op)(S_v^op) <= 1`, `C(A)` is not block-triangular with proper diagonal blocks, and
```text
R_2[H, M union H'] = 0,       R_2[H union M, H'] = 0,       (R_1^2)[H, H'] = 0.
```
Writing `R_1 = [[A_1, P_1, B_1'], [Q_1, M_1, S_1], [C_1, T_1, D_1]]` in `(H, M, H')`-block form, `(R_1^2)[H, H'] = 0` is equivalent to
```text
A_1 B_1' = 0,       P_1 S_1 = 0,       B_1' D_1 = 0.
```

*Proof.* `R_2[H, M union H'] = 0` and `R_2[H union M, H'] = 0` follow from Theorem 1. Since `B_2[H, H'] = 0`, `R_3[H, H'] = 0`, and `R_2[H, H'] = 0`, Claim 262 Lemma 1.1(3) forces `(R_1^2)[H, H'] = 0`. Nonnegativity splits `A_1 B_1' + P_1 S_1 + B_1' D_1 = 0` into `A_1 B_1' = P_1 S_1 = B_1' D_1 = 0`. `QED`

---

## 2. Arbitrary-rank exclusion of `|M| = 0` and `|M| = 1`

### Theorem 2 (No minimal-rank `(J^4 = 0, gldim <= 3)` counterexample has `|M| <= 1`)

Let `A` be a minimal-rank counterexample to `(J^4 = 0, gldim <= 3) => det C(A) = +1` (arbitrary `n`, arbitrary field `k`). Then `|M| >= 2`.

*Proof.* Put `H_in = {i in H : B_1'[i, :] != 0}`, `H_out = H \ H_in`, `H'_out = {j in H' : B_1'[:, j] != 0}`, `H'_in = H' \ H'_out`. From `A_1 B_1' = 0` and `B_1' D_1 = 0`, we have `A_1[:, H_in] = 0` and `D_1[H'_out, :] = 0`.

**Case 1: `|M| = 0` (`Q_0 = H union H'`).**
- No arrow enters `H_out` from `H_in union H'` (since `B_1'[H_out, :] = 0` and `A_1[H_out, H_in] = 0`). If `H_out != empty`, then `C(A)` is block triangular with `H_out` isolated (`H_out != Q_0` since `H' != empty`), contradicting minimal rank. Thus `H_out = empty`, `H_in = H`, and `A_1 = 0`.
- Dually, no arrow leaves `H'_in` into `H union H'_out` (since `B_1'[:, H'_in] = 0` and `D_1[H'_out, H'_in] = 0`), forcing `H'_in = empty`, `H'_out = H'`, and `D_1 = 0`.
- With `A_1 = 0` and `D_1 = 0`, `Q` is bipartite (`H <-> H'`), so `A` is positively graded by Claim 256 Lemma 1.1 and `det C(A) = +1`, contradiction.

**Case 2: `|M| = 1` (`M = {m}`).**
Here `P_1 = R_1[H, m]` is a column vector and `S_1 = R_1[m, H']` is a row vector, so `P_1 S_1 = 0` forces `P_1 = 0` or `S_1 = 0`. Passing to `A^op` if necessary, assume `S_1 = 0` (no arrows `H' -> m`).
- Because `S_1 = 0`, `B_1'[:, H'_in] = 0`, and `D_1[H'_out, H'_in] = 0`, no arrow leaves `H'_in` into `H union {m} union H'_out`. By minimal rank, `H'_in = empty`, so `H'_out = H'` and `D_1 = 0`.
- **Subcase 2a (`H_out = empty`).** Then `H_in = H` and `A_1 = 0`. Together with `D_1 = 0` and `S_1 = 0`, assign positive weights `wt(H -> H') = 1`, `wt(H' -> H) = 2`, `wt(H -> m) = 2`, `wt(m -> H) = 1`, `wt(m -> H') = 2`. On `H -> H'` (the only `J^3` block), all length-2 paths (`H -> m -> H'`) and all length-3 paths (`H -> H' -> H -> H'`, `H -> m -> H -> H'`) have weight `4`. Every other block has all length-2 paths of equal weight (`3` on `H -> H`, `H' -> H'`, `m -> m`; `4` on `H' -> m`, `m -> H`; `2` on `m -> H'`; empty on `H -> m` and `H' -> H`). Thus `A` is positively graded and `det C(A) = +1`, contradiction.
- **Subcase 2b (`H_out != empty`).** For every `y in H_out`, since `B_1'[y, :] = 0` and `A_1[y, H_in] = 0`, all arrows entering `y` come from `H_out union {m}`, so `Q_1^op(S_y^op) in add(P_(H_out union {m})^op)`. As `(H_out union {m}) intersect H' = empty`, `(J^op)^3 Q_1^op(S_y^op) = 0`. Since `y in H` (`pd_(A^op)(S_y^op) <= 2`), `(J^op)^2 Q_2^op(S_y^op) -> (J^op)^3 Q_1^op(S_y^op) = 0`.
  No vertex `z in H` can satisfy `(J^op)^2 P_z^op = 0`: otherwise `J^op P_z^op` is semisimple, so `Omega^2_(A^op)(S_z^op) = direct-sum_w (J^op P_w^op)^(R_1[z, w])` is projective (`Q_2^op(S_z^op)`), forcing `pd_(A^op)(S_w^op) <= 1` for every `w` with `R_1[z, w] > 0` and deleting `w` (contradicting minimal rank).
  Therefore `B_2[H_out, H] = 0`. Together with `B_2[H, H'] = 0`, this gives `Q_2^op(S_y^op) = (P_m^op)^(B_2[y, m])` with `B_2[y, m] >= 1` for every `y in H_out` (else `pd_(A^op)(S_y^op) <= 1` deletes `y`), and `(J^op)^2 P_m^op = 0`, i.e., `R_2[m, :] = 0`.
  Put `A_out = A_1[H_out, H_out]`. Because `B_2[H_out, H_out] = 0`, `R_3[H_out, H_out] = 0`, and `R_1[H_out, H_in union H'] = 0`, Claim 262 Lemma 1.1(3) forces
  ```text
  R_2[H_out, H_out] = (R_1^2)[H_out, H_out] = A_out^2 + R_1[H_out, m] R_1[m, H_out].
  ```
  Moreover, for `y in H_out`, row `y` of `B = I - R_1 + B_2 - B_3` vanishes on `H_in` and `H'`, equals `(I - A_out)[y, :]` on `H_out`, and equals `-R_1[y, m] + B_2[y, m]` at `m`. Using `C[H_out, m] = R_1[H_out, m]` (`R_2[H, m] = 0`) and `C[m, m] = 1` (`R_2[m, m] = 0`), the identity `(B C)[H_out, m] = 0` reads
  ```text
  (I - A_out) R_1[H_out, m] + (-R_1[H_out, m] + B_2[H_out, m]) = 0   ==>   B_2[H_out, m] = A_out R_1[H_out, m].
  ```
  Now using `C[H_out, H_out] = I + A_out + A_out^2 + R_1[H_out, m] R_1[m, H_out]` and `C[m, H_out] = R_1[m, H_out]` (`R_2[m, :] = 0`), the identity `(B C)[H_out, H_out] = I` reads
  ```text
  I = (I - A_out)(I + A_out + A_out^2 + R_1[H_out, m] R_1[m, H_out])
      - (I - A_out) R_1[H_out, m] R_1[m, H_out]
    = I - A_out^3,
  ```
  forcing `A_out^3 = 0`. Since `A_out` is a nonnegative nilpotent matrix, it has a zero row `y_0 in H_out`. Then `B_2[y_0, m] = (A_out R_1[H_out, m])[y_0] = 0`, contradicting `B_2[y_0, m] >= 1`. `QED`
