# Universal exceptional-simple deletion, arbitrary-Loewy-length gldim <= 3 peak deletion, and rank-two gldim = 4 radical-filtration closures

Date: 2026-11-22
Author: antigravity
Status: proved/agent, unaudited

## Summary

We establish three arbitrary-dimension, arbitrary-field structural theorems lifting Claims 262, 263, 269, and 276 from fixed Loewy length to arbitrary Loewy length `L` and arbitrary global dimension `d`:

1. **Universal Exceptional-Simple Deletion (Theorem 1 — all `n`, all `L`, all `gldim = d`, all fields):** If a split-basic finite-dimensional `k`-algebra `A` has `gldim(A) = d < infinity` and some simple module `S_v` satisfies `Ext^r_A(S_v, S_v) = 0` for all `r >= 1`, then for `e = 1 - e_v` and `A' = e A e`, `A e A` is a homological ideal with `A / A e A = k`, `gldim(A') <= d + pd_A(S_v) - 1 < infinity` (and `gldim(A') <= d` whenever `pd_A(S_v) <= 2` and `B_d[v, :] = 0`, or dually `pd_(A^op)(S_v^op) <= 2` and `B_d[:, v] = 0`), and **`det C(A') = det C(A)`**.
   - Consequently, **every global minimal-rank CDC counterexample** (minimizing `n` across all finite `gldim`) has `sum_(r >= 2) dim Ext^r_A(S_v, S_v) >= 1` at every vertex `v`. In particular, by Claim 269 Theorem 2(2), no global minimal-rank CDC counterexample with `(J^4 = 0, gldim <= 3)` can have `H_out != empty` or `H'_in != empty`.
2. **Arbitrary-Loewy-Length `gldim <= 3` Peak Deletion (Theorem 2 — all `n`, all `L >= 4`, all fields):** Generalizing Claims 262, 263, and 269 Theorem 1 to **every** Loewy length `L >= 4`, in any minimal-rank `gldim <= 3` counterexample (`H = {j : J^(L - 1) e_j != 0}`, `H' = {i : e_i J^(L - 1) != 0}`, `M = Q_0 \ (H union H')`):
   - `H intersect H' = empty`;
   - `R_(L - 2)[H, M union H'] = 0` and `R_(L - 2)[H union M, H'] = 0`;
   - `H_1 := H union {m in M : R_(L - 2)[H union M, m] != 0}` and `H'_1 := H' union {m in M : R_(L - 2)[m, M union H'] != 0}` are disjoint with `B_3[H_1, :] = 0`, `B_3[:, H'_1] = 0`, and `B_2[H_1, H'_1] = 0`;
   - `B_2[H, v] != 0 => R_(L - 2)[v, M union H'] = 0` and dually `B_2[v, H'] != 0 => R_(L - 2)[H union M, v] = 0`.
3. **Universal `(n = 2, gldim = 4)` Radical-Filtration Bounds & Closures (Theorem 3 — all dimensions, all fields):** In any `(n = 2, gldim = 4)` counterexample (`L = 2m >= 6`, Claim 276(3)),
   ```text
   2 b + r (B_2[0, 0] + 1) <= r d,     2 b + r (B_2[1, 1] + 1) <= r a,
   a + B_2[0, 0] <= r c + 1,           d + B_2[1, 1] <= r c + 1,
   ```
   unconditionally closing **`r <= 2, c_1 = 1` for ALL Loewy lengths `L`**, as well as **`r = 2, c_1 = 2` at `J^6 = 0`** and **`r = 3, c_1 = 1` at `J^6 = 0`**.

---

## 1. Universal Exceptional-Simple Deletion

### Theorem 1 (Exceptional-simple deletion at arbitrary `gldim` and arbitrary `L`)

Let `A` be a split-basic finite-dimensional `k`-algebra of finite global dimension `d = gldim(A) < infinity` over an arbitrary field `k`. Suppose a vertex `v in Q_0` satisfies `Ext^r_A(S_v, S_v) = 0` for all `r >= 1` (`B_r[v, v] = 0` for all `r >= 1`), and set `e := 1 - e_v`, `A' := e A e`. Then:
1. `A / A e A ~= k` and `A e A` is a **homological ideal** (`Tor_(>= 1)^(A')(e_v A e, e A e_v) = 0` and `e_v A e tensor_(A') e A e_v ~= e_v A e A e_v = e_v J e_v`).
2. `gldim(A') <= d + pd_A(S_v) - 1 < infinity` (and dually `<= d + pd_(A^op)(S_v^op) - 1`), and **`det C(A') = det C(A)`**.
3. If `pd_A(S_v) <= 2` and `B_d[v, :] = 0` (or dually `pd_(A^op)(S_v^op) <= 2` and `B_d[:, v] = 0`), then **`gldim(A') <= d`**.

*Proof.*
(1) Since `gldim(A) < infinity`, `Q(A)` is loopless (`B_1[v, v] = 0`), so every path `v -> v` of length `>= 1` passes through `Q_0 \ {v}`; hence `e_v A e A e_v = e_v J e_v` and `A / A e A = e_v A e_v / e_v J e_v = k`. Let `0 -> Q_p -> ... -> Q_1 -> P_v -> S_v -> 0` be a minimal left `A`-projective resolution of `S_v` (`p = pd_A(S_v) <= d`). Since `B_r[v, v] = 0` for all `r >= 1`, no `P_v` occurs in `Q_1, ..., Q_p`, so `Q_r in add(A e)` for all `1 <= r <= p`. Applying the exact functor `e(-)` gives an `A'`-projective resolution
```text
0 -> e Q_p -> ... -> e Q_1 -> e A e_v -> 0,
```
showing `pd_(A')(e A e_v) <= p - 1`. Tensoring with `e_v A e tensor_(A') -` and using `e_v A e tensor_(A') e Q_r ~= e_v Q_r` (valid for all `Q_r in add(A e)`) produces the complex `0 -> e_v Q_p -> ... -> e_v Q_1 -> 0`, which is `e_v(-)` applied to the exact sequence `0 -> Q_p -> ... -> Q_1 -> J P_v -> 0`. Hence `H_r(e_v A e tensor_(A')^L e A e_v) = 0` for all `r >= 1` and `H_0 ~= e_v J e_v = e_v A e A e_v`, proving `A e A` is a homological ideal.

(2) For every `u != v`, apply `e(-)` to the minimal left `A`-projective resolution `0 -> Q_d(S_u) -> ... -> Q_1(S_u) -> P_u -> S_u -> 0`. Every `e Q_r(S_u)` lies in `add(A' direct-sum e A e_v)`, hence has `pd_(A')(e Q_r(S_u)) <= p - 1`. Standard dimension shifting gives `pd_(A')(e S_u) <= d + p - 1 < infinity`, so `gldim(A') <= d + p - 1`. Since `A e A` is a homological ideal with `A / A e A = k`, Claim 271 (or Claim 274(4)) gives `det C(A') = det C(A)`.

(3) If `p <= 2` and `B_d[v, :] = 0`, then `pd_(A')(e A e_v) <= 1` and `Q_d(S_u) in add(A e)` (`e Q_d(S_u)` is projective over `A'`). Setting `K_r = ker(e Q_(r - 1) -> e Q_(r - 2))` in `0 -> e Q_d -> e Q_(d - 1) -> ... -> e P_u -> e S_u -> 0`, `0 -> e Q_d -> e Q_(d - 1) -> K_(d - 1) -> 0` gives `pd_(A')(K_(d - 1)) <= max(1, 0 + 1) = 1`; inductively `pd_(A')(K_(d - t)) <= t` for `1 <= t <= d - 1`, and `0 -> K_1 -> e P_u -> e S_u -> 0` yields `pd_(A')(e S_u) <= d`. The dual statement follows via `A^op`. `QED`

### Corollary 1.1 (No exceptional simples or `H_out` / `H'_in` in global minimal-rank counterexamples)

In any global minimal-rank CDC counterexample `A` (minimizing `n` across all finite global dimensions), every simple `S_v` satisfies `sum_(r >= 2) dim Ext^r_A(S_v, S_v) >= 1`. In particular, if `A` has `J(A)^4 = 0` and `gldim(A) <= 3`, then `H_out = empty` and `H'_in = empty` (since Claim 269 Theorem 2(2) proves `B_2[H_out, H_out] = 0` and `B_3[H_out, :] = 0`, making every `y in H_out` exceptional, and dually for `H'_in`). `QED`

---

## 2. Arbitrary-Loewy-Length `gldim <= 3` Peak Deletion

### Theorem 2 (Arbitrary-`L` `H intersect H'` and `R_(L - 2)`-peak deletion at `gldim <= 3`)

Let `A` be a minimal-rank `gldim(A) <= 3` counterexample of **arbitrary** Loewy length `L >= 4` (`J^(L - 1) != 0, J^L = 0`) over an arbitrary field `k` (all dimensions). Put `H = {j : J^(L - 1) e_j != 0}`, `H' = {i : e_i J^(L - 1) != 0}`, `M = Q_0 \ (H union H')`. Then:
1. `H intersect H' = empty`, `B_3[H, :] = 0`, `B_3[:, H'] = 0`, and `B_2[H, H'] = 0`.
2. `R_(L - 2)[H, M union H'] = 0` and `R_(L - 2)[H union M, H'] = 0`.
3. Setting `H_1 := H union {m in M : R_(L - 2)[H union M, m] != 0}` and `H'_1 := H' union {m in M : R_(L - 2)[m, M union H'] != 0}`, we have `H_1 intersect H'_1 = empty`, `B_3[H_1, :] = 0`, `B_3[:, H'_1] = 0`, and `B_2[H_1, H'_1] = 0`.
4. If `B_2[H, v] != 0` then `R_(L - 2)[v, M union H'] = 0`; dually if `B_2[v, H'] != 0` then `R_(L - 2)[H union M, v] = 0`.

*Proof.*
(1) For `j in H`, `LL(P_j) = L > LL(J Q_2(S_u))`, so `B_3[j, :] = 0`; dually `i in H'` gives `B_3[:, i] = 0` (`pd_A(S_i) <= 2`), and then `Q_2(S_i) >-> J Q_1(S_i)` (`LL <= L - 1 < LL(P_j)`) forces `B_2[j, i] = 0`. If `v in H intersect H'`, then `B_3[v, :] = B_3[:, v] = B_2[v, v] = 0`; by Theorem 1(3), deleting `v` preserves `gldim <= 3` and `det C = -1`, contradicting minimal rank. Thus `H intersect H' = empty`.

(2)-(3) Because `H intersect H' = empty`, for every `w in Q_0`, `J^(L - 1) P_w = e_(H') J^(L - 1) e_w` is annihilated on the left by `e_i` for every `i notin H'` (`i in H union M`). Suppose a vertex `v in Q_0` satisfies `R_(L - 2)[H union M, v] != 0`, i.e., `e_i J^(L - 2) e_v != 0` for some `i in H union M`. For any injection `P_v >-> J Q`, multiplying by `J^(L - 2)` and applying `e_i` yields `0 != e_i J^(L - 2) P_v >-> e_i J^(L - 1) Q = 0`, contradiction. Applying this to `Q_3(S_u) >-> J Q_2(S_u)` gives **`B_3[v, :] = 0`**, and applying it to `Q_2(S_w) >-> J Q_1(S_w)` (whenever `B_3[:, w] = 0`, i.e., `pd_A(S_w) <= 2`) gives **`B_2[v, w] = 0`**. Dually, whenever `R_(L - 2)[v, M union H'] != 0`, we get **`B_3[:, v] = 0`** and **`B_2[w, v] = 0`** for every `w` with `B_3[w, :] = 0`.

Now:
- If `h' in H'` had `R_(L - 2)[H union M, h'] != 0`, then `B_3[h', :] = B_3[:, h'] = B_2[h', h'] = 0`, contradicting minimal rank by Theorem 1(3). Hence `R_(L - 2)[H union M, H'] = 0`.
- Dually, `R_(L - 2)[H, M union H'] = 0`.
- If `m in H_1 intersect H'_1`, then `B_3[m, :] = B_3[:, m] = B_2[m, m] = 0`, again contradicting minimal rank by Theorem 1(3). Hence `H_1 intersect H'_1 = empty`, with `B_3[H_1, :] = 0`, `B_3[:, H'_1] = 0`, and `B_2[H_1, H'_1] = 0`.

(4) If `B_2[h, v] > 0` (`h in H`), then `B_3[h, :] = 0` embeds `P_v^op >-> J^op Q_1^op(S_h^op)`. Multiplying by `(J^op)^(L - 2)` embeds `e_v J^(L - 2)` into `(J^op)^(L - 1) Q_1^op(S_h^op) <= A J^(L - 1) e_H`, which is annihilated on the right by `1 - e_H`, yielding `R_(L - 2)[v, M union H'] = 0`. The second statement is dual via `A^op`. `QED`

---

## 3. Universal `(n = 2, gldim = 4)` Radical-Filtration Bounds and Closures

### Theorem 3 (Universal `(n = 2, gldim = 4)` inequalities & arrow-count closures)

Let `A` be a split-basic two-simple finite-dimensional `k`-algebra of `gldim(A) = 4` and `det C(A) = -1` over an arbitrary field `k` (using the notation of Claim 276(3): `L = 2m >= 6`, `C = [[a, b], [c, d]]`, `r = b_1 = R_1[0, 1]`, `c_1 = R_1[1, 0]`, `e_0 J^(2m - 1) e_1 != 0`, `B_4 = [[0, 0], [B_4[1, 0], 0]]`, `B_3[0, 1] = 0`, `B_2[0, 1] = b + r`, `B_3[0, 0] = d + 1 + B_2[0, 0]`, `B_3[1, 1] = a + 1 + B_2[1, 1]`). Then:
1. For every even Loewy length `L = 2m >= 6`,
   ```text
   2 b + r (B_2[0, 0] + 1) <= r d,     2 b + r (B_2[1, 1] + 1) <= r a,
   a + B_2[0, 0] <= r c + 1,           d + B_2[1, 1] <= r c + 1.
   ```
2. **`r <= 2, c_1 = 1` is unconditionally closed for ALL Loewy lengths `L` (all dimensions, all fields).**
3. At `J^6 = 0`, **`r = 2, c_1 = 2`** and **`r = 3, c_1 = 1`** are unconditionally closed (all dimensions, all fields).

*Proof.*
(1) Since `pd_A(S_0) = 3`, `Q_3(S_0) = P_0^(B_3[0, 0]) >-> J Q_2(S_0)` (`Q_2(S_0) = P_0^(B_2[0, 0]) direct-sum P_1^(b + r)`).
- Taking `S_0`-multiplicities of `Q_3(S_0) >-> J Q_2(S_0)` gives `B_3[0, 0] a <= B_2[0, 0](a - 1) + (b + r) c`. Substituting `B_3[0, 0] = d + 1 + B_2[0, 0]` and `a d = b c - 1` cancels `a B_2[0, 0]` and `b c`, yielding `a + B_2[0, 0] <= r c + 1`.
- Taking `S_1`-multiplicities of `J Q_3(S_0) >-> J^2 Q_2(S_0)` (using bipartiteness: `[J P_0 : S_1] = b`, `[J^2 P_0 : S_1] = b - r`, `[J^2 P_1 : S_1] = d - 1`) gives
  ```text
  (d + 1 + B_2[0, 0]) b  <=  B_2[0, 0](b - r) + (b + r)(d - 1).
  ```
  Canceling `b d` and `b B_2[0, 0]` yields `2 b + r (B_2[0, 0] + 1) <= r d`.
The dual inequalities follow verbatim from `Q_3^op(S_1^op) >-> J^op Q_2^op(S_1^op)` over `A^op`.

(2) If `c_1 = 1`, then `Q_1(S_1) = P_0 ->> J P_1` gives `c = [J P_1 : S_0] <= [P_0 : S_0] = a`, and dually `c <= d`. Plugging `c <= a` into `a d + 1 = b c` yields `a d + 1 <= a b`, so `(b - d) a >= 1` and hence **`d <= b - 1`**. Substituting into `2 b + r (B_2[0, 0] + 1) <= r d <= r (b - 1)` gives `(2 - r) b + r (B_2[0, 0] + 2) <= 0`, impossible for `r <= 2`.

(3) At `J^6 = 0` (`a = 1 + a_2 + a_4`, `d = 1 + d_2 + d_4`, `b = r + b_3`), Lenzing's `J(A) <= [A, A]` mod `J^3` gives `a_2 + d_2 <= r c_1`, while `J^4 = J^2 * J^2` gives `a_4 <= a_2^2`, `d_4 <= d_2^2`, and quadratic relations give `B_2[0, 0] >= r c_1 - a_2`, `B_2[1, 1] >= r c_1 - d_2`.
- **`r = 2, c_1 = 2`:** Part (1) divided by `r = 2` gives `d >= b + B_2[0, 0] + 1 >= 3 + b_3 + (4 - a_2) = 7 + b_3 - a_2` and `a >= 7 + b_3 - d_2`. Since `a_2, d_2 >= 1` and `a_2 + d_2 <= 4`, if `a_2 = 1` then `a <= 1 + 1 + 1 = 3 < 7 + b_3 - d_2` (as `d_2 <= 3`), contradiction; dually `d_2 != 1`. Hence `a_2 = d_2 = 2`, so `B_2[0, 0], B_2[1, 1] >= 2`, `a, d <= 1 + 2 + 4 = 7`, and `a, d >= 5 + b_3`, forcing `b_3 in {1, 2}`. If `b_3 = 1` (`b = 3`), then `a, d in {6, 7}` gives `a d in {0, 1} mod 3`, contradicting `a d == -1 mod 3`. If `b_3 = 2` (`b = 4`), then `a = d = 7` gives `a d + 1 = 50`, not divisible by `b = 4`.
- **`r = 3, c_1 = 1`:** `a_2 + d_2 <= 3` forces `min(a_2, d_2) = 1`, hence `min(a, d) <= 1 + 1 + 1 = 3`. Yet `b = 3 + b_3 >= 4`, so Part (1) gives `3 min(a, d) >= 2 b + 3 >= 11`, contradicting `3 min(a, d) <= 9`. `QED`
