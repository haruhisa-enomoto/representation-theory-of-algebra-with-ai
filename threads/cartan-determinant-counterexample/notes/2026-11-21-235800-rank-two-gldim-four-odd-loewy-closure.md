# Unconditional closure of all odd Loewy lengths for rank-two global-dimension-four algebras and arbitrary-rank diagonal Loewy-peak positivity

Date: 2026-11-21
Author: antigravity
Status: proved/agent, unaudited

## Summary

We prove three exact structural theorems for split-basic finite-dimensional algebras `A` of global dimension at most `4` over an **arbitrary field `k`** (all characteristics, all dimensions):

1. **Arbitrary-Rank Diagonal Loewy-Peak Positivity at `gldim <= 4` (Theorem 1):** If `A` has Loewy length `L` (`J(A)^(L - 1) != 0, J(A)^L = 0`) and `gldim(A) <= 4`, then every vertex `v` carrying a diagonal Loewy peak `e_v J(A)^(L - 1) e_v != 0` satisfies `B_4[v, :] = 0`, `B_4[:, v] = 0` (`pd_A(S_v) <= 3` and `pd_(A^op)(S_v^op) <= 3`), `B_3[v, v] = 0`, and
   ```text
   (C(A)^(-1))_(v, v) = 1 + B_2[v, v] >= +1.
   ```
2. **Unconditional Closure of ALL Odd Loewy Lengths at `(n = 2, gldim <= 4)` (Theorem 2):** Every split-basic two-simple finite-dimensional algebra `A` over an arbitrary field `k` with `gldim(A) <= 4` and **odd Loewy length** `L = 2m + 1` (`m >= 0`; in particular `J^5 = 0`, `J^7 = 0`, `J^9 = 0`, ...) satisfies **`det C(A) = +1`** (for all dimensions).
3. **Exact One-Sided Peak Collapse for Even Loewy Lengths at `(n = 2, gldim = 4)` (Theorem 3):** Any split-basic two-simple counterexample of `gldim(A) = 4` must have **even Loewy length** `L = 2m >= 6` (`J^6 = 0, J^8 = 0, ...`), a strictly one-sided top layer (up to relabeling: `e_0 J^(2m - 1) e_1 != 0` and `e_1 J^(2m - 1) e_0 = 0`), `LL(P_1) = LL(P_0^op) = 2m`, `LL(P_0) = LL(P_1^op) = 2m - 1`, **`B_4 = [[0, 0], [B_4[1, 0], 0]]`**, **`B_3[0, 1] = 0`**, **`B_2[0, 1] = b + r`** (with `C[i, j] = dim(e_j A e_i)`, so `b = C[0, 1] = dim(e_1 A e_0)`, `c = C[1, 0] = dim(e_0 A e_1)`), and the four exact socle-embedding inequalities (`c_(2m - 1) = dim(e_0 J^(2m - 1) e_1)`)
   ```text
   a_(2m - 2) B_3[0, 0] <= c_(2m - 1) B_2[0, 1],     d_(2m - 2) B_3[1, 1] <= c_(2m - 1) B_2[0, 1],
   a_(2m - 2) B_4[1, 0] <= c_(2m - 1) B_3[1, 1],     d_(2m - 2) B_4[1, 0] <= c_(2m - 1) B_3[0, 0].
   ```

---

## 1. Diagonal Loewy-Peak Positivity and Odd Loewy-Length Closure

### Theorem 1 (Arbitrary-rank diagonal Loewy-peak positivity at `gldim <= 4`)

Let `A` be a split-basic finite-dimensional `k`-algebra of arbitrary rank `n`, Loewy length `L` (`J^(L - 1) != 0, J^L = 0`), and `gldim(A) <= 4`. Put `B_r[i, j] = dim_k Ext^r_A(S_i, S_j)` (multiplicity of `P_j` in `Q_r(S_i)` and of `P_i^op` in `Q_r^op(S_j^op)`). If a vertex `v` satisfies `e_v J^(L - 1) e_v != 0`, then:
1. `B_4[:, v] = 0` and `B_4[v, :] = 0` (hence `pd_A(S_v) <= 3` and `pd_(A^op)(S_v^op) <= 3`);
2. `B_3[v, v] = 0`;
3. `(C(A)^(-1))_(v, v) = 1 + B_2[v, v] >= +1`.

*Proof.* Since `e_v J^(L - 1) e_v != 0`, both the indecomposable projective left module `P_v = A e_v` (`J^(L - 1) P_v >= e_v J^(L - 1) e_v != 0`) and the indecomposable projective right module `P_v^op = e_v A` (`P_v^op J^(L - 1) >= e_v J^(L - 1) e_v != 0`) have maximal Loewy length `L`.

For any minimal projective resolution `0 -> Q_d -> ... -> Q_1 -> Q_0 -> M -> 0` of a left `A`-module `M` of projective dimension `d`, minimality gives an embedding `Q_d = Omega^d(M) >-> J Q_(d - 1)`. Because `J^L = 0`, we have `J^(L - 1)(J Q_(d - 1)) = J^L Q_(d - 1) = 0`, so `LL(J Q_(d - 1)) <= L - 1`. Consequently no projective module of Loewy length `L` can occur as a direct summand of `Q_d`.

1. Applying this at `d = 4` to every simple left module `S_i` shows `P_v` never appears in `Q_4(S_i)`, so `B_4[:, v] = 0`. Dually, applying it to every simple right module `S_j^op` over `A^op` shows `P_v^op` never appears in `Q_4^op(S_j^op)`, so `B_4[v, :] = 0`. In particular `Q_4(S_v) = 0` (`pd_A(S_v) <= 3`) and `Q_4^op(S_v^op) = 0` (`pd_(A^op)(S_v^op) <= 3`).
2. Since `pd_A(S_v) <= 3`, `Q_3(S_v) = Omega^3(S_v)` is projective and embeds in `J Q_2(S_v)`, which has Loewy length `<= L - 1`. Thus `P_v` cannot occur in `Q_3(S_v)`, giving `B_3[v, v] = 0`.
3. Since `gldim(A) < infinity`, `A` has no loops in its quiver (Lenzing), so `B_1[v, v] = 0`. Therefore
   ```text
   (C(A)^(-1))_(v, v) = 1 - B_1[v, v] + B_2[v, v] - B_3[v, v] + B_4[v, v] = 1 + B_2[v, v] >= +1.   QED
   ```

### Theorem 2 (All odd Loewy lengths closed for `(n = 2, gldim <= 4)`)

Let `A` be any split-basic finite-dimensional `k`-algebra over an arbitrary field `k` with `n = 2` simples, `gldim(A) <= 4`, and **odd Loewy length** `L = 2m + 1` (`m >= 0`, i.e., `J^(2m) != 0` and `J^(2m + 1) = 0`). Then `det C(A) = +1`.

*Proof.* Because `gldim(A) < infinity`, the quiver of `A` is loopless on `{0, 1}`, hence bipartite: every arrow runs `0 -> 1` or `1 -> 0`. Therefore every path of even length `2m` begins and ends at the same vertex, so
```text
J^(2m) = e_0 J^(2m) e_0 direct-sum e_1 J^(2m) e_1 != 0.
```
Without loss of generality `e_0 J^(2m) e_0 != 0`. By Theorem 1, `(C(A)^(-1))_(0, 0) = 1 + B_2[0, 0] >= +1`. On the other hand, writing `C(A) = [[a, b], [c, d]]` (`a, d >= 1`), Cramer's rule gives `(C(A)^(-1))_(0, 0) = d / det C(A)`. Since `d >= 1` and `(C(A)^(-1))_(0, 0) >= +1`, we must have `det C(A) = +1`. `QED`

*Remark.* Theorem 2 unconditionally closes `(n = 2, J^5 = 0, gldim <= 4)` (the smallest non-positively-gradable Loewy length at `n = 2`, since `J^4 = 0` at `n = 2` is bipartite and positively gradable by Claim 256), as well as `J^7 = 0`, `J^9 = 0`, and every higher odd Loewy length, for all dimensions and all fields.

---

## 2. Exact Peak Collapse for Even Loewy Lengths at `(n = 2, gldim = 4)`

### Theorem 3 (Even-Loewy-length structure at `(n = 2, gldim = 4)`)

Let `A` be a split-basic two-simple `k`-algebra with `gldim(A) <= 4` and `det C(A) = -1`. Then:
1. `gldim(A) = 4`, and the Loewy length `L = 2m` is **even** with `L >= 6` (`m >= 3`).
2. Up to relabeling `{0, 1}`, `e_0 J^(2m - 1) e_1 != 0` and `e_1 J^(2m - 1) e_0 = 0`; moreover `e_0 J^(2m - 2) e_0 != 0` and `e_1 J^(2m - 2) e_1 != 0`, so `LL(P_1) = LL(P_0^op) = 2m` and `LL(P_0) = LL(P_1^op) = 2m - 1`.
3. `B_4 = [[0, 0], [B_4[1, 0], 0]]` with `B_4[1, 0] >= 1`, `B_3[0, 1] = 0`, and `B_2[0, 1] = b + r` (where `C[i, j] = dim(e_j A e_i)`, so `b = C[0, 1] = dim(e_1 A e_0)`, `c = C[1, 0] = dim(e_0 A e_1)`, and `r = R_1[0, 1] = dim(e_1 (J / J^2) e_0)`).
4. Writing `a_(2m - 2) = dim(e_0 J^(2m - 2) e_0)`, `d_(2m - 2) = dim(e_1 J^(2m - 2) e_1)`, `c_(2m - 1) = dim(e_0 J^(2m - 1) e_1)`:
   ```text
   a_(2m - 2) B_3[0, 0] <= c_(2m - 1) B_2[0, 1],     d_(2m - 2) B_3[1, 1] <= c_(2m - 1) B_2[0, 1],
   a_(2m - 2) B_4[1, 0] <= c_(2m - 1) B_3[1, 1],     d_(2m - 2) B_4[1, 0] <= c_(2m - 1) B_3[0, 0].
   ```

*Proof.*
(1) `gldim <= 3` at `n = 2` is closed by Claim 11, `L <= 4` is closed by Claim 256 (bipartite `J^4 = 0`), and all odd `L` are closed by Theorem 2. Thus `L = 2m >= 6`.
(2) Because `Q` is bipartite, `J^(2m - 1) = e_0 J^(2m - 1) e_1 direct-sum e_1 J^(2m - 1) e_0 != 0`. If both summands were nonzero, then `LL(P_0) = LL(P_1) = 2m`, forcing `B_4 = 0` and `gldim(A) <= 3`, contradiction. Thus WLOG `e_0 J^(2m - 1) e_1 != 0` and `e_1 J^(2m - 1) e_0 = 0`, giving `LL(P_1) = LL(P_0^op) = 2m`. Since `e_0 J^(2m - 1) e_1 = (e_0 J e_1)(e_1 J^(2m - 2) e_1) = (e_0 J^(2m - 2) e_0)(e_0 J e_1)`, both `e_0 J^(2m - 2) e_0` and `e_1 J^(2m - 2) e_1` are nonzero, so `LL(P_0) = LL(P_1^op) = 2m - 1`.
(3) Since `LL(P_1) = 2m` and `LL(P_0^op) = 2m`, no `P_1` occurs in `Q_4` (`B_4[:, 1] = 0`) and no `P_0^op` occurs in `Q_4^op` (`B_4[0, :] = 0`). Hence `B_4 = [[0, 0], [B_4[1, 0], 0]]` with `B_4[1, 0] >= 1` (`gldim = 4`). Consequently `pd_A(S_0) <= 3`, so `Q_3(S_0) >-> J Q_2(S_0)` cannot contain `P_1`, giving `B_3[0, 1] = 0`. Evaluating `(C(A)^(-1))_(0, 1) = b = -r + B_2[0, 1] - B_3[0, 1] + B_4[0, 1]` yields `B_2[0, 1] = b + r`.
(4) Since `Q_3(S_0) = P_0^(B_3[0, 0]) >-> J Q_2(S_0)`, multiplying by `J^(2m - 2)` gives an injection `(e_0 J^(2m - 2) e_0)^(B_3[0, 0]) >-> J^(2m - 1) Q_2(S_0) = (e_0 J^(2m - 1) e_1)^(B_2[0, 1])`, yielding `a_(2m - 2) B_3[0, 0] <= c_(2m - 1) B_2[0, 1]`. Dually `Q_3^op(S_1^op) = (P_1^op)^(B_3[1, 1]) >-> J^op Q_2^op(S_1^op)` gives `d_(2m - 2) B_3[1, 1] <= c_(2m - 1) B_2[0, 1]`. Finally `Q_4(S_1) = P_0^(B_4[1, 0]) >-> J Q_3(S_1)` and `Q_4^op(S_0^op) = (P_1^op)^(B_4[1, 0]) >-> J^op Q_3^op(S_0^op)` multiplied by `J^(2m - 2)` yield `a_(2m - 2) B_4[1, 0] <= c_(2m - 1) B_3[1, 1]` and `d_(2m - 2) B_4[1, 0] <= c_(2m - 1) B_3[0, 0]`. `QED`
