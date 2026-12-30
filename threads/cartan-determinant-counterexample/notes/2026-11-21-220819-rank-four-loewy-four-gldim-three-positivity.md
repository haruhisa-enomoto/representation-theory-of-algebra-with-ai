# Unconditional positive Cartan determinant for rank-four Loewy-four algebras of global dimension at most three

Date: 2026-11-21
Author: antigravity
Status: proved/agent, unaudited

## Summary

We prove unconditionally that every split-basic finite-dimensional algebra `A` over an arbitrary field `k` with at most `4` simple modules (`n <= 4`), `J(A)^4 = 0`, and `gldim(A) <= 3` satisfies `det C(A) = +1`.

Along the way we establish four general arbitrary-rank (`n >= 1`) structural lemmas for split-basic `J(A)^4 = 0`, `gldim(A) <= 3` algebras:

1. **Exact `gldim <= 3` two-sided peak deletion (all `n`).** If `v in H intersect H'` (`H = {i : J^3 e_i != 0}`, `H' = {j : e_j J^3 != 0}`), then `B = (1 - e_v) A (1 - e_v)` satisfies `J(B)^4 = 0`, `gldim(B) <= 3` (not merely `<= 4`), and `det C(B) = det C(A)`.
2. **Singleton-peak self-Ext-free collapse to `J^3 = 0` (all `n`).** If `H' = {v}` and `B_2[v, v] = 0`, then `B = (1 - e_v) A (1 - e_v)` satisfies `J(B)^3 = 0`, `gldim(B) <= 4`, and `det C(A) = det C(B) = +1` (by Fuller–Huisgen-Zimmermann).
3. **Exact radical-filtration matrix inequalities (all `n`).** Writing `C = I + R_1 + R_2 + R_3`, `B = C^(-1) = I - R_1 + B_2 - B_3`, and `D = B_2 - B_3 = B - I + R_1`, the embeddings `Q_3 -> J Q_2` and `Q_2[:, H'] -> J Q_1[:, H']` (and their `A^op` duals) force:
   ```text
   R_1 B_3 <= (R_2 + R_3) D,     R_2 B_3 <= R_3 D,
   B_3 R_1 <= D (R_2 + R_3),     B_3 R_2 <= D R_3,
   ```
   and `B_2 >= R_1^2 - R_2 - R_3`, together with `e_u J^2 e_x = 0` (`u notin H'`) whenever `B_3[x, *] != 0` or `B_2[x, H'] != 0` (and dually `e_y J^2 e_v = 0` for `v notin H` whenever `B_3[*, y] != 0` or `B_2[H, y] != 0`).
4. **Complete closure of `n = 4, J^4 = 0, gldim <= 3` (all fields, all dimensions).** All remaining `H intersect H' = empty` configurations at `n = 4` — `M = empty` (`|H| = |H'| = 2`), `(|H|, |H'|, |M|) = (2, 1, 1)` (and dual), and `(|H|, |H'|, |M|) = (1, 1, 2)` — force `det C(A) = +1`.

---

## 1. General arbitrary-rank lemmas for `(J^4 = 0, gldim <= 3)`

Let `A` be a split-basic finite-dimensional algebra over `k` with `n` simple modules, `J(A)^4 = 0`, and `gldim(A) <= 3`. Passing to `kbar`, `A` has no loops (`R_1[i, i] = 0`). Write `C = I + R_1 + R_2 + R_3` (`R_d[i, j] = dim_k e_i(J^d / J^(d+1))e_j`), `B = C^(-1) = I - R_1 + B_2 - B_3`, `D = B_2 - B_3`, `H = {i : J^3 e_i != 0}`, `H' = {j : e_j J^3 != 0}`, `M = {0, ..., n-1} \ (H union H')`.

### Lemma 1.1 (Support, radical-filtration inequalities, and `B_2` lower bound)

1. `B_3[H, *] = 0`, `B_3[*, H'] = 0`, and whenever `pd_A(S_j) <= 2` (in particular for all `j in H'`), `B_2[H, j] = 0`.
2. For every `x` with `B_3[x, *] != 0` or `B_2[x, H'] != 0`, `e_u J^2 e_x = 0` for all `u notin H'` (i.e., `R_2[u, x] = 0` for all `u notin H'`). Dually, for every `y` with `B_3[*, y] != 0` or `B_2[H, y] != 0`, `e_y J^2 e_v = 0` for all `v notin H`.
3. For all `(i, j)`, `B_2[i, j] >= (R_1^2)[i, j] - R_2[i, j] - R_3[i, j]`. In particular, if `R_2[i, j] = R_3[i, j] = B_2[i, j] = 0`, then `(R_1^2)[i, j] = 0`.
4. The exact inclusions `J Q_3 -> J^2 Q_2` and `J^2 Q_3 -> J^3 Q_2` (and their `A^op` duals) yield
   ```text
   (R_1 + R_2 + R_3) B_3 <= (R_2 + R_3) B_2   <==>   R_1 B_3 <= (R_2 + R_3) D,
   (R_2 + R_3) B_3       <= R_3 B_2           <==>   R_2 B_3 <= R_3 D,
   B_3 R_1 <= D (R_2 + R_3),                         B_3 R_2 <= D R_3,
   ```
   entrywise (using `B_2 = D + B_3` and `R_3 B_3 = B_3 R_3 = 0`).

*Proof.* (1) follows from `J^3 Q_3(S_j) subseteq J^4 Q_2(S_j) = 0`, its `A^op` dual, and `J^3 Q_2(S_j) subseteq J^4 Q_1(S_j) = 0` when `Q_3(S_j) = 0`. (2) follows from `J^2 Q_3(S_j) subseteq J^3 Q_2(S_j)` (supported on `H'`) and `J^2 Q_2(S_j) subseteq J^3 Q_1(S_j)` for `j in H'`. (3) follows from `B_2[i, j] = dim_k e_i(I / (J_Q I + I J_Q))e_j >= dim ker(e_i kQ_2 e_j -> e_i J^2 e_j) >= (R_1^2)[i, j] - R_2[i, j] - R_3[i, j]`, since `J_Q I + I J_Q subseteq J_Q^3` misses `kQ_2`. (4) takes composition-factor vectors of `J Q_3 -> J^2 Q_2` and `J^2 Q_3 -> J^3 Q_2` and cancels `(R_2 + R_3) B_3` and `R_3 B_3 = 0`. `QED`

### Lemma 1.2 (Exact `gldim <= 3` deletions and singleton-peak reduction)

1. **Two-sided peak deletion:** If `v in H intersect H'`, then `B = (1 - e_v) A (1 - e_v)` satisfies `J(B)^4 = 0`, `gldim(B) <= 3`, and `det C(B) = det C(A)`.
2. **Projective-dimension-one / source / sink deletion:** If any vertex `v` has `pd_A(S_v) <= 1` or `pd_(A^op)(S_v^op) <= 1` (in particular if `R_1[*, v] = 0` or `R_1[v, *] = 0`), then `B = (1 - e_v) A (1 - e_v)` satisfies `J(B)^4 = 0`, `gldim(B) <= 3`, and `det C(B) = det C(A)`.
3. **Singleton-peak self-Ext-free collapse:** If `H' = {v}` and `B_2[v, v] = 0` (or dually `H = {v}` and `B_2[v, v] = 0`), then `B = (1 - e_v) A (1 - e_v)` satisfies `J(B)^3 = 0`, `gldim(B) <= 4`, and `det C(A) = det C(B) = +1`.
4. **Singleton-peak `H = {0}, H' = {1}` arrow forcing:** Suppose `H = {0}`, `H' = {1}`, `B_2[0, 0] >= 1`, `B_2[1, 1] >= 1`, and no vertex `w` has `pd_A(S_w) <= 1`. Then `R_1[0, 1] >= 1` and `R_1[1, 0] >= 1`.

*Proof.*
- *(1)* As in Claim 256 Case 0 (and Claim 260 Theorem 3(1)): `Q_1(S_v), Q_2(S_v) in add(A e)` (`e = 1 - e_v`) gives `det C(A) = det C(B)` and `pd_B(e P_v) <= 1`. For every `j != v`, `B_3[v, j] = 0` (since `v in H`) makes `e Q_3(S_j)` projective over `B`, so breaking `0 -> e Q_3(S_j) -> e Q_2(S_j) -> e Q_1(S_j) -> e P_j -> S_j^B -> 0` into short exact sequences yields `pd_B(K_2) <= 1`, `pd_B(K_1) <= 2`, and `pd_B(S_j^B) <= 3`.
- *(2)* Zacharia's Lemma 2 and Theorem 3 (Claim 2).
- *(3)* By Lemma 1.1(1) and Claim 256 Lemma 1.2, `Q_1(S_v), Q_2(S_v) in add(A e)`, giving `det C(A) = det C(B)` and `gldim(B) <= 4`. Since `J^3 = e_v J^3`, `J(B)^3 subseteq e J^3 e = 0`, so `det C(B) = +1` by Fuller–Huisgen-Zimmermann (Claim 2).
- *(4)* If `R_1[0, 1] = 0`, then `P_0` does not occur in `Q_1(S_1)`, so `J^3 Q_1(S_1) = 0` (as `H = {0}`). Since `B_2[1, 1] >= 1`, `J^2 P_1 subseteq J^2 Q_2(S_1) -> J^3 Q_1(S_1) = 0`, so `J P_1` is semisimple, whence `Omega^2(S_1) = direct-sum_w (J P_w)^(R_1[w, 1])` is projective (`Q_2(S_1)`), forcing `pd_A(S_w) <= 1` for every `w` with `R_1[w, 1] > 0` (such `w` exists since `Q_1(S_1) != 0`), contradiction. Thus `R_1[0, 1] >= 1`. Next, `e_0(J P_1) = e_0 V_1 e_1 != 0` and `B_2[1, 1] >= 1` mean any generator `x in top(P_1)` inside `Q_2(S_1) -> J Q_1(S_1)` satisfies `0 != (e_0 V_1 e_1) * iota(x) subseteq e_0(J^2 Q_1(S_1)) = e_0(J^2 P_0^(R_1[0, 1]))` (since `e_0 J^2 e_w = 0` for `w != 0`). Thus `iota(x)` must have a nonzero component in `e_1(V_1 P_0^(R_1[0, 1]))`, forcing `R_1[1, 0] >= 1`. `QED`

---

## 2. Main Theorem: `(n <= 4, J^4 = 0, gldim <= 3) => det C(A) = +1`

### Theorem 2.1

Let `A` be a split-basic finite-dimensional algebra over an arbitrary field `k` with `n <= 4` simple modules, `J(A)^4 = 0`, and `gldim(A) <= 3`. Then `det C(A) = +1`.

*Proof.* Suppose for contradiction that `A` is a counterexample (`det C(A) = -1`). By Claim 256 (`n <= 3`), we have `n = 4` and `J^3 != 0`. By Lemma 1.2(1)–(2), `H intersect H' = empty`, no vertex has `pd_A(S_v) <= 1` or `pd_(A^op)(S_v^op) <= 1` (in particular every row and column of `R_1` is nonzero), and `C(A)` cannot be block-triangular with proper diagonal blocks (otherwise each diagonal block has `n <= 3`, `J^4 = 0`, `gldim <= 3`, giving `det = (+1)(+1) = +1`). Up to `A <-> A^op` and relabeling `{0, 1, 2, 3}`, only three shapes `(H, H', M)` exist:
- **Shape 1:** `H = {0, 1}, H' = {2, 3}, M = empty`;
- **Shape 2:** `H = {0, 1}, H' = {2}, M = {3}`;
- **Shape 3:** `H = {0}, H' = {1}, M = {2, 3}`.

---

### Shape 1: `H = {0, 1}, H' = {2, 3}, M = empty`

Write `R_1 = [[A_1, B_1'], [C_1, D_1]]`, `B_2 = [[A_2, 0], [C_2, D_2]]`, `B_3 = [[0, 0], [C_3, 0]]` in `(H, H')`-block form, with `A_1 = [[0, a_(01)], [a_(10), 0]]`, `D_1 = [[0, d_(23)], [d_(32), 0]]`, `B_1' = [[b_(02), b_(03)], [b_(12), b_(13)]]`.
- If `B_1' = 0`, then `e_H A e_(H') = 0` and `C(A)` is block lower triangular, contradiction.
- If `D_2 = 0`, then `pd_A(S_2) <= 1`, contradiction; dually `A_2 != 0`.
- Relabeling within `H` and `H'`, assume row `2` of `D_2` is nonzero (`B_2[2, H'] != 0`) and column `0` of `A_2` is nonzero (`B_2[H, 0] != 0`). By Lemma 1.1(2)–(3) and `B_2[H, H'] = 0`, we have `e_u J^2 e_2 = 0` (`u in H`) and `e_0 J^2 e_v = 0` (`v in H'`), hence `(R_1^2)[H, 2] = 0` and `(R_1^2)[0, H'] = 0`, i.e.:
  ```text
  a_(01) b_(12) = a_(10) b_(02) = b_(03) d_(32) = b_(13) d_(32) = a_(01) b_(13) = b_(02) d_(23) = 0.
  ```
- **Case 1a (`b_(02) > 0`).** Forces `a_(10) = d_(23) = 0`. If `a_(01) = d_(32) = 0`, then `Q` is bipartite (`H <-> H'`), so `A` is positively graded by Claim 256 Lemma 1.1 (`det C = +1`). If `a_(01) > 0`, then `b_(12) = b_(13) = 0`, giving row `1` of `R_1` equal to `0`, contradiction. If `d_(32) > 0`, then `b_(03) = b_(13) = 0`, giving column `3` of `R_1` equal to `0`, contradiction.
- **Case 1b (`b_(02) = 0`).** Since column `2` of `[B_1'; D_1]` is nonzero, either `b_(12) > 0` or `d_(32) > 0`. If `b_(12) = 0`, then `d_(32) > 0` forces `b_(03) = b_(13) = 0`, giving `B_1' = 0`, contradiction. Hence `b_(12) > 0`, forcing `a_(01) = 0`; since row `0` of `[A_1, B_1']` is nonzero, `b_(03) > 0`, forcing `d_(32) = 0`.
  If row `3` of `D_2` were also nonzero, `(R_1^2)[H, 3] = 0` would give `a_(10) b_(03) = 0 => a_(10) = 0` and `b_(12) d_(23) = 0 => d_(23) = 0`, making `Q` bipartite (`det C = +1`). Thus `D_2[3, *] = 0`; dually `A_2[*, 1] = 0`.
  Now row `0` of `B` is `[1 + A_2[0, 0], 0, 0, -b_(03)]`. Since `b_(02) = a_(01) = d_(32) = 0` and `0 notin H'`, we have `C[0, 2] = 0`. From `0 = (B C)[0, 2] = -b_(03) C[3, 2]` and `b_(03) > 0`, we get `C[3, 2] = 0`. Together with `B_2[3, 2] = D_2[3, 2] = 0`, Lemma 1.1(3) forces `(R_1^2)[3, 2] = 0`, so `c_(31) b_(12) = 0`, whence `c_(31) = 0`. Since `a_(01) = c_(31) = 0` and `0 notin H'`, `C[0, 1] = 0`. Then `0 = (B C)[0, 1] = -b_(03) C[3, 1]` forces `C[3, 1] = 0`. Thus `C[{0, 3}, {1, 2}] = 0`, making `C(A)` block triangular with `{0, 3}` and `{1, 2}`, contradiction.

---

### Shape 2: `H = {0, 1}, H' = {2}, M = {3}`

By Lemma 1.2(3), `B_2[2, 2] >= 1` (else vertex `2` deletes to `J^3 = 0, gldim <= 4`, giving `det C = +1`). By Lemma 1.1(2)–(3) and `B_2[0, 2] = B_2[1, 2] = 0`, we have `e_u J^2 e_2 = 0` for `u in {0, 1, 3}` and `(R_1^2)[0, 2] = (R_1^2)[1, 2] = 0`:
```text
r_(01) r_(12) = r_(03) r_(32) = r_(10) r_(02) = r_(13) r_(32) = 0.
```
At least one of `r_(02), r_(12)` is positive (otherwise `Q_1(S_2) = P_3^(r_(32))` has `J^3 Q_1(S_2) = 0 => J^2 P_2 = 0 => J P_2` semisimple `=> pd_A(S_3) <= 1`, contradiction).
- **Case 2a (WLOG `r_(02) > 0, r_(12) = 0`).** Then `r_(10) = 0`. If `r_(32) > 0`, then `r_(13) = 0`, making row `1` of `R_1` zero, contradiction. Hence `r_(32) = 0`, so `C[:, 2] = [r_(02), 0, 1 + R_2[2, 2], 0]^T`. Since `1 in H`, row `1` of `B` is `[B_2[1, 0], 1 + B_2[1, 1], 0, -r_(13) + B_2[1, 3]]`. Now `0 = (B C)[1, 2] = B_2[1, 0] r_(02)` gives `B_2[1, 0] = 0`. If `B_2[1, 1] = 0`, then deleting vertex `1` in `A^op` gives a `3`-simple algebra `B` with `gldim(B) <= 4`, `J(B)^4 = 0`, and `J(B)^3 = e_2 J(B)^3 e_0`, which is positively graded by Claim 256 Corollary 2.2 (`det C = +1`). Hence `B_2[1, 1] >= 1`. Since `r_(10) = r_(12) = 0`, `Q_1^op(S_1^op) = (P_3^op)^(r_(13))` (`r_(13) > 0`), which has `(J^op)^3 Q_1^op(S_1^op) = 0` (as `3 notin H'`), forcing `(J^op)^2 P_1^op = 0`, `J^op P_1^op` semisimple, and `pd_(A^op)(S_3^op) <= 1`, contradiction.
- **Case 2b (`r_(02) > 0` and `r_(12) > 0`).** Then `r_(01) = r_(10) = 0`. As in Case 2a, if `B_2[0, 0] = 0` or `B_2[1, 1] = 0`, deleting that vertex in `A^op` leaves a `3`-simple `J^4 = 0` algebra of `gldim <= 4` with singleton opposite peaks, positively graded by Claim 256 Corollary 2.2 (`det C = +1`). Thus `B_2[0, 0] >= 1` and `B_2[1, 1] >= 1`.
  - If `r_(32) > 0`: then `r_(03) = r_(13) = 0`. Assign positive weights `wt({0, 1} -> 2) = 1`, `wt(2 -> {0, 1}) = 2`, `wt(2 -> 3) = 1`, `wt(3 -> 2) = 2`, `wt({0, 1} -> 3) = 2`. Every length-2 path `{0, 1} -> 2` (`i -> 3 -> 2`) and every length-3 path `{0, 1} -> 2` (`i -> 2 -> {0, 1, 3} -> 2`) has weight `4`, and every other block `(u, v)` has all length-2 paths of equal weight (`3` on diagonal, `4` on `2 -> 3` and `3 -> {0, 1}`, `2` on `{0, 1} -> 3`, empty otherwise). Thus `I` is homogeneous and `det C = +1`.
  - If `r_(32) = 0`: assign positive weights `wt({0, 1} -> 2) = 1`, `wt(2 -> {0, 1}) = 2`, `wt({0, 1} -> 3) = 2`, `wt(3 -> {0, 1}) = 1`, `wt(3 -> 2) = 2`. Every length-2 path `{0, 1} -> 2` (`i -> 3 -> 2`) and every length-3 path `{0, 1} -> 2` (`i -> 2 -> {0, 1} -> 2`, `i -> 3 -> {0, 1} -> 2`) has weight `4`, and every other block `(u, v)` has all length-2 paths of equal weight (`3` on `{0, 1} -> {0, 1}`, `2 -> 2`, `3 -> 3`; `4` on `2 -> 3` and `3 -> {0, 1}`; `2` on `3 -> 2`; empty otherwise). Thus `I` is homogeneous and `det C = +1`.

---

### Shape 3: `H = {0}, H' = {1}, M = {2, 3}`

By Lemma 1.2(3)–(4), `B_2[0, 0] >= 1`, `B_2[1, 1] >= 1`, `r_(01) >= 1`, and `r_(10) >= 1`. By Lemma 1.1(2)–(3) and `B_2[0, 1] = 0`, we have `R_2[u, 1] = 0` (`u != 1`), `R_2[0, w] = 0` (`w != 0`), and `(R_1^2)[0, 1] = 0`, i.e., `r_(02) r_(21) = r_(03) r_(31) = 0`. Since `B[0, 1] = -r_(01)` and `det C = -1`, Cramer's rule gives `cof(C, 1, 0) = +r_(01)`. Up to `A <-> A^op` (swapping `0 <-> 1`) and swapping `2 <-> 3`, there are two subcases:

#### Subcase 3a: `r_(21) = r_(31) = 0`

Here `Q_1(S_1) = P_0^(r_(01))`, while `e_2(J P_1) = e_3(J P_1) = 0` and `e_2 P_1 = e_3 P_1 = 0`. In `0 -> Q_2(S_1) -> P_0^(r_(01)) -> J P_1 -> 0` with `Q_2(S_1) = P_1^(b_1) + P_2^(b_2) + P_3^(b_3)`, the summand `P_2^(b_2) + P_3^(b_3)` maps isomorphically onto `P_0^(r_(01))` at vertices `2` and `3`.
- If `b_2 = b_3 = 0`: then `e_2 P_0 = e_3 P_0 = 0`, so `C[{2, 3}, {0, 1}] = 0`, block triangular, contradiction.
- If WLOG `b_2 > 0, b_3 = 0`: by Lemma 1.1(2), `e_u J^2 e_2 = 0` for `u != 1`. Then `e_3(J P_2^(b_2)) = e_3(P_2^(b_2)) -> e_3(J P_0^(r_(01)))` is surjective while `P_2^(b_2) subseteq J P_0^(r_(01))` sends `J P_2^(b_2)` into `J^2 P_0^(r_(01))`, forcing `r_(30) = 0` (by Nakayama). Now assign positive weights
  ```text
  wt(0->1) = 1,  wt(1->0) = 2,  wt(0->2) = 1,  wt(2->0) = 2,  wt(2->3) = 1,
  wt(3->1) = 2,  wt(2->1) = 3,  wt(3->2) = 1,  wt(3->0) = 3.
  ```
  On `(0, 1)` (the only `J^3` block), the length-2 path `0->2->1` and all length-3 paths `0->1->0->1`, `0->2->0->1`, `0->2->3->1` have weight `4`. Every other block `(u, v)` either has `e_v J^2 e_u = 0` (`(1, 0), (1, 2), (1, 3), (2, 0), (2, 2), (2, 3), (3, 0)`) or all length-2 paths of equal weight (`3` on `(0, 0), (1, 1), (2, 1)`; `2` on `(0, 3), (3, 3)`; `4` on `(3, 1), (3, 2)`; empty on `(0, 2)`). Thus `I` is homogeneous and `det C = +1`.
- If `b_2 > 0` and `b_3 > 0`: by Lemma 1.1(2), `R_2[u, 2] = R_2[u, 3] = 0` for all `u != 1`. Hence `C[2, 1] = C[3, 1] = 0` and `C[{2, 3}, {2, 3}] = [[1, r_(23)], [r_(32), 1]]`. Computing `cof(C, 1, 0) = r_(01) (r_(23) r_(32) - 1) = r_(01)` forces `r_(23) r_(32) = 2`; WLOG `r_(23) = 2, r_(32) = 1`.
  From `Q_2(S_1) subseteq J P_0^(r_(01))`, surjection modulo `J^2 P_0^(r_(01))` gives `b_2 >= r_(20) r_(01)` and `b_3 >= r_(30) r_(01)`, while comparing `e_2`- and `e_3`-dimensions gives
  ```text
  b_2 + 2 b_3 = (r_(20) + R_2[2, 0]) r_(01) <= (r_(20) + 2 r_(30)) r_(01),
  b_3 + b_2   = (r_(30) + R_2[3, 0]) r_(01) <= (r_(30) + r_(20)) r_(01).
  ```
  Equality holds throughout: `b_2 = r_(20) r_(01)`, `b_3 = r_(30) r_(01)`, `R_2[2, 0] = 2 r_(30)`, `R_2[3, 0] = r_(20)`.
  Now Lemma 1.1(4) (`R_1 B_3 <= (R_2 + R_3) D`) at row `3` reads `B_3[2, j] <= R_2[3, 0] B_2[0, j] = r_(20) B_2[0, j]` (since `B_3[0, *] = 0`, `r_(31) = 0`, `R_2[3, *] = [r_(20), 0, 0, 0]`, `R_3[3, *] = 0`), and at row `2` reads `2 B_3[3, j] <= 2 r_(30) B_2[0, j]`, i.e., `B_3[3, j] <= r_(30) B_2[0, j]`.
  Put `u = B[2, :] + r_(20) B[0, :]` and `v = B[3, :] + r_(30) B[0, :]`. Then `u_1 = b_2 - r_(20) r_(01) = 0` and `v_1 = b_3 - r_(30) r_(01) = 0`. Since `C[:, 1] = [r_(01), 1 + R_2[1, 1], 0, 0]^T`, `0 = u * C[:, 1] = u_0 r_(01)` gives `u_0 = 0`, and similarly `v_0 = 0`. Thus `[[u_2, u_3], [v_2, v_3]] * C[{2, 3}, {2, 3}] = I_2`, forcing `u_2 = ([[1, 2], [1, 1]]^(-1))_(1,1) = -1`. Yet by Lemma 1.1(3) (`B_2[2, 2] >= (R_1^2)[2, 2] = r_(20) r_(02) + 2`) and `B_3[2, 2] <= r_(20) B_2[0, 2]`:
  ```text
  u_2 = 1 + B_2[2, 2] - B_3[2, 2] + r_(20)(B_2[0, 2] - r_(02)) >= 1 + (r_(20) r_(02) + 2) - r_(20) r_(02) = 3,
  ```
  contradicting `u_2 = -1`.

#### Subcase 3b: `r_(02) >= 1, r_(21) = 0` and `r_(31) >= 1, r_(03) = 0`

Here `(R_1^2)[2, 3] = r_(20) r_(03) + r_(21) r_(13) = 0`, so `R_2[2, 3] = 0`; similarly `R_2[1, 3] <= (R_1^2)[1, 3] = r_(12) r_(23)`, `B_2[0, 2] >= r_(01) r_(12)`, and `B_2[0, 3] >= r_(01) r_(13) + r_(02) r_(23)`. Expanding `0 = (B C)[0, 3] = -r_(01)(r_(13) + R_2[1, 3]) + (B_2[0, 2] - r_(02)) r_(23) + B_2[0, 3](1 + R_2[3, 3])` yields
```text
B_2[0, 2] r_(23) + B_2[0, 3] R_2[3, 3] + (B_2[0, 3] - (R_1^2)[0, 3])
  = r_(01) R_2[1, 3] <= r_(01) r_(12) r_(23) <= B_2[0, 2] r_(23).
```
Hence equality holds throughout: `B_2[0, 3] = r_(01) r_(13) + r_(02) r_(23)`, `B_2[0, 3] R_2[3, 3] = 0`, `R_2[1, 3] = r_(12) r_(23)`, and `(B_2[0, 2] - r_(01) r_(12)) r_(23) = 0`. Dually from `0 = (B C)[2, 1]`: `B_2[2, 1] = r_(20) r_(01) + r_(23) r_(31)`, `B_2[2, 1] R_2[2, 2] = 0`, `R_2[2, 0] = r_(23) r_(30)`, and `(B_2[3, 1] - r_(30) r_(01)) r_(23) = 0`.
- Next, `R_2[2, 2] = R_2[3, 3] = 0`: if `r_(23) >= 1` this follows from `B_2[0, 3] >= r_(02) r_(23) >= 1` and `B_2[2, 1] >= r_(23) r_(31) >= 1`; if `r_(23) = 0`, then `R_2[2, 2] > 0` gives `B_2[2, 1] = 0 => r_(20) = 0 => (R_1^2)[2, 2] = 0`, contradiction (and dually `R_2[3, 3] = 0`).
- Now computing `cof(C, 1, 0) = r_(01)` on `M_(1, 0) = [[r_(01), r_(02), 0], [0, 1, r_(23)], [r_(31), C_(32), 1]]` (`C_(32) = r_(32) + R_2[3, 2]`) gives
  ```text
  r_(23) (r_(01) C_(32) - r_(02) r_(31)) = 2 r_(01) >= 2.
  ```
  In particular `r_(23) >= 1`, so `B_2[0, 2] = r_(01) r_(12)` and `B_2[3, 1] = r_(30) r_(01)`.
- By Lemma 1.1(4), `(B_3 R_2)[i, 2] <= (D R_3)[i, 2] = 0` (since `R_3` is nonzero only in column `0`). Because `R_2[:, 2] = [0, R_2[1, 2], 0, R_2[3, 2]]^T` and `B_3[:, 1] = 0`, this gives `B_3[i, 3] R_2[3, 2] = 0` for all `i`.
- **If `R_2[3, 2] > 0`:** then `B_3[:, 3] = 0`, so `pd_A(S_3) <= 2`. By Lemma 1.1(1), `B_2[0, 3] = 0` (since `0 in H`), contradicting `B_2[0, 3] = r_(01) r_(13) + r_(02) r_(23) >= r_(02) r_(23) >= 1`.
- **If `R_2[3, 2] = 0` (so `C_(32) = r_(32)`):** Lemma 1.1(4) (`R_1 B_3 <= (R_2 + R_3) D`) at row `2` gives `r_(23) B_3[3, j] <= r_(23) r_(30) B_2[0, j]`, hence `B_3[3, j] <= r_(30) B_2[0, j]` for all `j`. Set `v = B[3, :] + r_(30) B[0, :]`. Then:
  - `v_1 = (r_(30) r_(01) - r_(31)) - r_(30) r_(01) = -r_(31)`;
  - `v_2 = -r_(32) + B_2[3, 2] - B_3[3, 2] + r_(30)(B_2[0, 2] - r_(02)) >= -r_(32) + (r_(30) r_(02) + r_(31) r_(12)) - r_(30) r_(02) = -r_(32) + r_(31) r_(12)`;
  - `v_3 = 1 + B_2[3, 3] - B_3[3, 3] + r_(30) B_2[0, 3] >= 1 + r_(31) r_(13) + r_(32) r_(23)`.
  Since `C[:, 3] = [0, r_(13) + r_(12) r_(23), r_(23), 1]^T`, we have
  ```text
  1 = v * C[:, 3] = -r_(31)(r_(13) + r_(12) r_(23)) + v_2 r_(23) + v_3 >= 1,
  ```
  forcing equality: `v_2 = -r_(32) + r_(31) r_(12)` and `v_3 = 1 + r_(31) r_(13) + r_(32) r_(23)`.
  Next, `0 = v * C[:, 1]` gives `v_0 r_(01) = r_(31)(R_2[1, 1] - r_(13) r_(31) - r_(32) r_(23))`, while `0 = v * C[:, 2]` gives `v_0 r_(02) - r_(31) R_2[1, 2] + r_(31) r_(13) r_(32) + r_(23) r_(32)^2 = 0`. Eliminating `v_0` yields
  ```text
  r_(31) (r_(01) R_2[1, 2] - r_(02) R_2[1, 1])
    = r_(32) r_(23) (r_(01) r_(32) - r_(02) r_(31)) + r_(31) r_(13) (r_(01) r_(32) - r_(02) r_(31)).
  ```
  On the other hand, `0 = B[0, :] * C[:, 1]` gives `r_(01) R_2[1, 1] = r_(01) B_2[0, 0] + (r_(01) r_(13) + r_(02) r_(23)) r_(31)` and `0 = B[0, :] * C[:, 2]` gives `r_(01) R_2[1, 2] = r_(02) B_2[0, 0] + (r_(01) r_(13) + r_(02) r_(23)) r_(32)`; subtracting `r_(02)` times the first from `r_(01)` times the second, multiplying by `r_(23)`, substituting `r_(23)(r_(01) r_(32) - r_(02) r_(31)) = 2 r_(01)`, and dividing by `r_(01) >= 1` yields
  ```text
  r_(23) (r_(01) R_2[1, 2] - r_(02) R_2[1, 1]) = 2 (r_(01) r_(13) + r_(02) r_(23)).
  ```
  Multiplying the eliminated `v_0` equation by `r_(23)` and substituting both identities gives
  ```text
  2 r_(01) r_(13) r_(31) + 2 r_(02) r_(23) r_(31) = 2 r_(01) r_(23) r_(32) + 2 r_(01) r_(13) r_(31),
  ```
  whence `r_(23) (r_(01) r_(32) - r_(02) r_(31)) = 0`, contradicting `2 r_(01) >= 2`. `QED`
