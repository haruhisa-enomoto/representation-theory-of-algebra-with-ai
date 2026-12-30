# Non-augmented finite cell dg obstructions, Laurent-polynomial universal derivation, and F_2 Case I split retraction

Date: 2026-11-21
Author: antigravity (synthesized and verified from subagent 58b17f55)
Status: proved/agent, unaudited (computational checks over F_2 and F_10007)

## Summary

Extending Claim 257 to **non-augmented** (`d_0 != 0`) and characteristic-`2` minimal (`dim W = 6, N = 3`) finite cell dg algebras `R = (T(W), d)` over arbitrary fields `k`, we prove five structural results and pinpoint the exact remaining non-augmented loophole:

1. **Universal `p`-filtration to `N <= 2` / connective associated graded (all fields, arbitrary `N`, non-minimal, non-augmented):** Assigning `q(w) = 0` on `F_1 W`, `q(w) = 1` on `W \ F_1 W`, and `p(a) = |a| + q(a)` yields a decreasing dg-algebra filtration `F^p R` whose associated graded `gr_p(R) = (T(W), d_(0))` has filtration length `<= 2` (sign-twisting via Claim 257 Thm. 4 to a connective finite cell dg algebra).
2. **Exact `N <= 3` non-augmented `F_1 W`-spread (all fields, non-minimal, non-augmented):** Every non-acyclic proper finite cell dg algebra `R` of filtration length `N <= 3` with `H^*(R) != k[0]` contains both a `deg <= 0` generator and a `deg >= 1` generator in `F_1 W` (so `dim F_1 W >= 2`).
3. **Universal Finite-Dimensionality and Graded Laurent-Polynomial Obstruction (all fields, arbitrary `N`, non-minimal, non-augmented):** For `U = F_1 W intersect W_ev` (degrees `d_1, ..., d_r`) and `V' = W_odd \ F_1 W` (relation degrees `e_j = |d(v_j)|`, `j = 1, ..., s'`), the quotient `A = T(U) / (pi_(T(U))(d(V')))` is unconditionally finite-dimensional whenever `R` is proper. Whenever `A != 0`, the exact `Z`-graded universal derivation sequence forces
   ```text
   P(t) := 1 + sum_(j=1)^(s') t^(e_j) - sum_(i=1)^r t^(d_i) > 0     for all real t > 0.
   ```
4. **Near-complete reduction of non-augmented `dim W = 6, N = 3` anti-points to augmented ones (all fields):** Whenever `A != 0`, every non-acyclic proper non-augmented `(dim W = 6, chi(W) = 2, N = 3)` finite cell dg algebra reduces over `bar(k)` by a scalar shift `u_1' = u_1 - alpha` to an **augmented** finite cell dg algebra of the exact same `(dim W, N) = (6, 3)` (hence subject to Claim 257 Thm. 6 in char 0). Only `A = 0` escapes augmentation: we construct an explicit non-augmentable `N = 2` core `R_2` over every field `k` with `H_0(R_2^*) = k<u, v> / (1 - u v^2 - v u v - v^2 u, v^3, u^2 v) ~= M_3(k)` (proved algebraically over every field), whose syzygy bimodule `H_1(R_2^*)` has dimension `153 = 17 * 9 > 81 = dim(M_3 tensor M_3)`.
5. **`F_2` Case I exhaustive quotient scan and polynomial split-retraction obstruction:** At `(r = 2, s_1 = 0)` over `F_2` (`|u_1| = 0, |u_2| = +2, f_1 = u_1^2`), 79 of 128 degree-2 relations `f_2` yield finite-dimensional local quotients (64 of dim 10; 15 of dim 12 achieving the exact minimum `dim Tor_3^A(F_2, F_2) = 2`, e.g. `A = F_2<u_1, u_2>/(u_1^2, u_2^2 + u_2 u_1 u_2 + u_1 u_2^2 u_1)`). For `d(z_1) = alpha_1 + u_2 alpha_1^3` (`alpha_1 = u_1 y_1 - y_1 u_1`), `u_2^4 = 0` in `A` supplies an explicit polynomial lift `z_1'''` with `d(z_1''') = alpha_1`, producing a split dg-algebra retraction `(T(u_1, y_1, z_1), d_0) -> R -> (T(u_1, y_1, z_1), d_0)` that forces `H^*(R)` infinite-dimensional.

---

## 1. Universal `p`-Filtration and `N <= 3` Spread

### Theorem 1 (Universal `p`-filtration to `N <= 2`)

Let `R = (T(W), d)` be any finite cell dg algebra over a field `k` (`0 = F_0 W subset F_1 W subset ... subset F_N W = W`, `d(F_i W) subset T(F_(i-1) W)`). Define additive weights on `T(W)` by `q(w) = 0` for `w in F_1 W`, `q(w) = 1` for `w in W \ F_1 W`, and `p(a) = |a| + q(a)`. Then `F^p R = span{monomials m : p(m) >= p}` is a decreasing dg-algebra filtration (`d = d_(0) + d_(1) + ...` with `Delta p(d_(m)) = m >= 0`), and `gr_p(R) = (T(W), d_(0))` has filtration length `<= 2` (with `d_(0)(w) = pi_(T(F_1 W))(d(w))` for `w in W \ F_1 W`).

*Proof.* For `w in F_1 W`, `d(w) = 0`. For `w in W \ F_1 W`, every monomial `t` appearing in `d(w)` has `|t| = |w| + 1` and `q(t) >= 0`, so `p(t) = |w| + 1 + q(t) = p(w) + q(t) >= p(w)`, with equality iff `q(t) = 0`, i.e., `t in T(F_1 W)`. Thus `d_(0)(W \ F_1 W) subset T(F_1 W)` and `d_(0)(F_1 W) = 0`, so `gr_p(R)` has filtration length `<= 2`. Sign-twisting via Claim 257 Thm. 4 converts `gr_p(R)` into a connective finite cell dg algebra with `H_0 = T(F_1 W)/(pi_(T(F_1 W))(d(W)))`. `QED`

### Theorem 2 (Exact `N <= 3` non-augmented `F_1 W`-spread)

Let `R = (T(W), d)` be a non-acyclic proper finite cell dg algebra of filtration length `N <= 3` over any field `k` (minimality and augmentation not assumed), normalized with `F_1 W = ker(d|_W)`. If `H^*(R) != k[0]`, then `F_1 W` contains both a generator of degree `<= 0` and a generator of degree `>= 1` (in particular `dim F_1 W >= 2`).

*Proof.*
- **Case `F_1 W subset W_(<=0)`:** By induction on `i`, if `F_(i-1) W subset W_(<=0)`, then `T(F_(i-1) W)` lies in degrees `<= 0`. Any `w in F_i W \ F_1 W` has `0 != d(w) in T(F_(i-1) W)`, so `|w| + 1 <= 0`, hence `|w| <= -1 < 0`. Thus `W subset W_(<=0)` (`R` is connective), forcing `H^*(R) = k[0]` by Claim 253 Thm. 1.
- **Case `F_1 W subset W_(>=1)`:** Then `T(F_1 W)^m = 0` for `m < 0` and `T(F_1 W)^0 = k`. For `w in F_2 W \ F_1 W`, `0 != d(w) in T(F_1 W)` forces `|w| + 1 >= 0`; if `|w| = -1`, then `d(w) in k^\times`, giving `1 in im(d)` and contradicting non-acyclicity. Hence `F_2 W subset W_(>=0)`.
  Now `T(F_2 W)^0 = T(V_0)` where `V_0 = F_2 W intersect W_0`. Since `F_1 W subset W_(>=1)`, `d|_V_0 : V_0 -> (F_1 W)^1` is injective. For any `f = c_0 + sum_(m>=1, I) c_I x_(i_1) ... x_(i_m) in T(V_0)` (with `{x_i}` a basis of `V_0`), the Leibniz rule places `sum c_I d(x_(i_1)) tensor x_(i_2) ... x_(i_m)` in the direct summand `(F_1 W)^1 tensor T(V_0)` of `T(V_0 direct-sum (F_1 W)^1)`, disjoint from all other terms (which begin with a letter in `V_0`). Linear independence of `{d(x_i)}` therefore forces `ker(d|_(T(F_2 W)^0)) = k` in every characteristic.
  Finally, for any `v in F_3 W \ F_2 W`, `0 != d(v) in T(F_2 W)` and `d(d(v)) = 0`. Since `F_2 W subset W_(>=0)`, `|v| < -1` is impossible, and `|v| = -1` would give `0 != d(v) in ker(d|_(T(F_2 W)^0)) = k`, contradicting non-acyclicity. Thus `W = F_3 W subset W_(>=0)` is coconnective. Its degree-zero cohomology `H^0(R) = ker(d|_(T(W_0))) subset T(W_0)` is a finite-dimensional unital subalgebra of a free associative algebra `T(W_0)`, forcing `H^0(R) = k` (every `a in T(W_0) \ k` has positive tensor length so `1, a, a^2, ...` are linearly independent). By Claim 257 Thm. 2, `H^*(R) = k[0]`. `QED`

---

## 2. Universal Derivation Laurent-Polynomial Obstruction and Non-Augmented `(6, 3)` Reduction

### Theorem 3 (Universal Finite-Dimensionality and Graded Laurent-Polynomial Obstruction)

Let `R = (T(W), d)` be a proper finite cell dg algebra over any field `k` (arbitrary `N`, non-minimal, non-augmented). Set `U = F_1 W intersect W_ev` (with even degrees `d_1, ..., d_r`) and `V' = W_odd \ F_1 W` (with even relation degrees `e_j = |d(v_j)|`, `j = 1, ..., s'`), and put `A = T(U) / (pi_(T(U))(d(V')))`.
1. `A` is unconditionally **finite-dimensional**.
2. Whenever `A != 0`, its `Z`-graded Hilbert polynomial `H_A(t) in Z_(>=0)[t, t^(-1)]` satisfies `H_A(t) > 0` for all real `t > 0`, and
   ```text
   P(t) := 1 + sum_(j=1)^(s') t^(e_j) - sum_(i=1)^r t^(d_i) > 0     for all real t > 0.
   ```

*Proof.*
1. Every element of `T(U)` is a cycle (`U subset F_1 W`), so `T(U) / (T(U) intersect d(R))` injects into `H^*(R)` and is finite-dimensional. Let `m in T(W)` be any monomial of odd cohomological degree. If `m` contains `>= 2` letters from `W \ U`, then by the Leibniz rule every term of `d(m)` still contains `>= 1` letter from `W \ U`, so `pi_(T(U))(d(m)) = 0`. Since `U subset W_ev`, `m` cannot contain `0` letters from `W \ U`. If `m` contains exactly `1` letter from `W \ U`, that letter lies in `W_odd`, either in `F_1 W intersect W_odd` (killed by `d`) or in `V'` (giving `pi_(T(U))(d(m)) in (pi_(T(U))(d(V')))`). Therefore `T(U) intersect d(R) subset (pi_(T(U))(d(V')))`, so `A` is a quotient of `T(U)/(T(U) intersect d(R))` and is finite-dimensional.
2. Since `A = T(U)/(R_V)` is a graded quotient of the free algebra `T(U)` by the homogeneous ideal generated by the `s'` relations `R_V = pi_(T(U))(d(V'))` of degrees `e_1, ..., e_(s')`, the exact `Z`-graded universal derivation sequence of `A`-bimodules
   ```text
   0 -> K -> A tensor R_V tensor A -> A tensor U tensor A -> A tensor A -> A -> 0
   ```
   (where `K` is finite-dimensional since `A` is) yields the exact Laurent-polynomial Euler identity
   ```text
   H_K(t) + H_A(t) = (1 + sum_(j=1)^(s') t^(e_j) - sum_(i=1)^r t^(d_i)) H_A(t)^2.
   ```
   For every real `t > 0`, `A != 0` gives `H_A(t) > 0` and `H_K(t) >= 0`, forcing `P(t) = (H_K(t) + H_A(t))/H_A(t)^2 > 0`. `QED`

### Corollary 3.1 (Reduction of non-augmented `dim W = 6, N = 3` anti-points with `A != 0`)

Let `R = (T(W), d)` be a non-acyclic proper non-augmented (`d_0 != 0`) finite cell dg algebra with `dim W = 6`, `chi(W) = 2` (`dim W_odd = 2`), and `N = 3`. Choose a filtration-compatible basis `{v_1, v_2}` of `W_odd` with `d_0(v_1) = 1`, `|v_1| = -1`, `d_0(v_2) = 0`, and write `r = dim(F_1 W intersect W_ev)`, `s_1 = dim(F_1 W intersect W_odd) in {0, 1}`. If `A = T(U)/(pi_(T(U))(d(V'))) != 0`, then `R tensor_k bar(k)` is isomorphic to an **augmented** finite cell dg algebra of the same `(dim W, N) = (6, 3)`.

*Proof.* By Claim 257 Thm. 5 (`r + s_1 <= 2`,Wait: `dim F_1 W >= 2` by Thm. 2, and `dim(F_1 W) <= dim(W_odd) = 2` for augmented? For non-augmented, `s' = 2 - s_1`, and `P(1) = 1 + s' - r = 3 - (r + s_1) > 0` gives `r + s_1 <= 2`! Together with Thm. 2 (`r + s_1 >= 2`), this forces **`r + s_1 = 2`**!).
- **Case `s_1 = 0` (`r = 2, s' = 2`):** By Thm. 2, `d_1 <= 0 < d_2` (both even) and `e_1 = |d(v_1)| = 0`. Thus `P(t) = 2 + t^(e_2) - t^(d_1) - t^(d_2) > 0` for all `t > 0`. If `d_1 < 0`, then `P(t) -> -infinity` as `t -> 0^+` (if `e_2 >= 0` or `e_2 > d_1`) or as `t -> +infinity` (if `e_2 <= d_1 < 0` since `d_2 > 0`). Hence `d_1 = 0`, so `P(t) = 1 + t^(e_2) - t^(d_2) > 0`, forcing `e_2 >= d_2 > 0` (in particular `e_2 != 0`). Thus `f_1 = pi_(T(U))(d(v_1))` lies in `k[u_1]` (degree `0`) with constant term `1`; since `A` is finite-dimensional and `A != 0`, `f_1(u_1)` is nonconstant and has a root `alpha in bar(k)^x`. Shifting `u_1' = u_1 - alpha` kills the constant term of `d(v_1)` without introducing constant terms in any other differential (`e_2 > 0`, and `d(z_i)` has odd degree), making `R tensor_k bar(k)` augmented.
- **Case `s_1 = 1` (`r = 1, s' = 1`):** Here `e_1 = 0`, so `P(t) = 2 - t^(d_1) > 0` for all `t > 0`, forcing `d_1 = 0`. Again `f_1(u_1) in k[u_1]` has constant term `1` and must be nonconstant since `A != 0` is finite-dimensional; shifting `u_1' = u_1 - alpha` at a root `alpha in bar(k)^x` makes `R tensor_k bar(k)` augmented. `QED`

### Proposition 3.2 (The exact surviving `A = 0` non-augmented `M_3(k)` core — all fields)

Over **every** field `k`, the non-augmentable 3-relation presentation
```text
B = k<u, v> / (1 - u v^2 - v u v - v^2 u,  v^3,  u^2 v)
```
(realizing `H_0(R_2^*)` of the `s_1 = 1` `N = 2` core with `F_1 W = (u_1, v_2)` of degrees `(+2, -1)` and `F_2 W \ F_1 W = (v_1, z_1, z_2)` of degrees `(-1, -4, +2)`, `d(v_1) = 1 - u_1 v_2^2 - v_2 u_1 v_2 - v_2^2 u_1`, `d(z_1) = v_2^3`, `d(z_2) = u_1^2 v_2`) is **isomorphic to `M_3(k)`** (`dim_k B = 9`).

*Proof.* Sending `u |-> E_13`, `v |-> E_21 + E_32` defines a surjective homomorphism `B ->> M_3(k)` (since `v^2 = E_31`, `v^3 = 0`, `u^2 = 0`, `u v^2 = E_11`, `v u v = E_22`, `v^2 u = E_33`, and all 9 matrix units lie in the image). Conversely, in `B`:
1. `u^2 = u^2(u v^2 + v u v + v^2 u) = u(u^2 v)v + (u^2 v)uv + (u^2 v)vu = 0`.
2. `u = (u v^2 + v u v + v^2 u) u = u v^2 u + v u v u` and `u = u (u v^2 + v u v + v^2 u) = u v u v + u v^2 u`, so `v u v u = u v u v`.
3. `v^2 u v^2 = v^2(1 - v u v - v^2 u) = v^2`, whence `v^2 u = v^2(u v u v + u v^2 u) = v^2 u v u v + v^2 u`, forcing `v^2 u v u v = 0`.
4. Setting `e_1 = u v^2`, `e_2 = v u v`, `e_3 = v^2 u`, we have `e_1 + e_2 + e_3 = 1` and all six products `e_i e_j = 0` (`i != j`: `e_3 e_1 = v^2 u^2 v^2 = 0`, `e_3 e_2 = v^2 u v u v = 0`, `e_2 e_1 = v(u v u v)v = v(v u v u)v = v^2 u v u v = 0`, and `e_1 e_3 = e_2 e_3 = e_1 e_2 = 0` via `v^3 = 0`). Thus `e_1, e_2, e_3` are orthogonal idempotents.
5. From `0 = u^2 = u(u v^2 + v u v + v^2 u)u = u v u v u`, we get `e_2 u = v u v u = (v u v u) e_2 = v (u v u v u) v = 0`.
6. Finally `e_1 v = 0`, `v e_3 = 0`, `v e_1 = e_2 v`, `v e_2 = e_3 v`, `e_3 u = 0`, `u e_1 = 0`, and `e_2 u = u e_2 = 0` give `v = e_2 v e_1 + e_3 v e_2` and `u = e_1 u e_3`, so every word in `u, v` reduces to the 9-element span `{e_1, e_2, e_3, u, v e_1, v e_2, v^2, u v, v u}`. Hence `dim_k B <= 9`, proving `B ~= M_3(k)`. `QED`

Numerically (over `F_2` and `F_10007`), `dim H_1(R_2^*) = 153 = 17 * 9 > 81 = dim(M_3 tensor M_3)`, so a single `F_3 W` cell `z_3` cannot kill `H_1(R_2^*)` in one step.

---

## 3. `F_2` Case I Scan and Polynomial Split-Retraction Obstruction

In Case I (`r = 2, s_1 = 0`) over `F_2` with `|u_1| = 0, |u_2| = +2, f_1 = u_1^2`, exhaustive testing of all 128 degree-2 relations `f_2` (`target_a_deep.py`, `target_a_crucial.py`) finds 79 finite-dimensional local quotients (64 of dim 10; 15 of dim 12 attaining the minimum `dim Tor_3^A(F_2, F_2) = 2`, e.g. `A = F_2<u_1, u_2>/(u_1^2, u_2^2 + u_2 u_1 u_2 + u_1 u_2^2 u_1)`).

For `d(z_1) = alpha_1 + u_2 alpha_1^3` (`alpha_1 = u_1 y_1 - y_1 u_1`), `u_2^4 = 0` in `A` is witnessed by an explicit 7-term element `eta in R_2` with `d(eta) = u_2^4` (`target_a_final.py`). Iterating `z_1' = z_1 + u_2 z_1 alpha_1^2`, `z_1'' = z_1' + u_2^2 z_1' alpha_1^4`, `z_1''' = z_1'' + eta alpha_1^9` produces an exact polynomial lift `d(z_1''') = alpha_1` in `R`, defining a split dg-algebra retraction `(T(u_1, y_1, z_1), d_0) -> R -> (T(u_1, y_1, z_1), d_0)` that forces the infinite-dimensional `H^*(T(u_1, y_1, z_1), d_0)` to be a direct summand of `H^*(R)`.
