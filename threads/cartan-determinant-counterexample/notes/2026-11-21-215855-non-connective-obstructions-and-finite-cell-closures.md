# Non-connective smooth proper obstructions and finite cell dg-algebra closures

Date: 2026-11-21
Author: antigravity (with Non-Connective DG Researcher subagent)
Status: proved/agent, unaudited

## Summary

We establish six structural obstructions closing broad classes of non-connective smooth proper dg algebras (over arbitrary fields, including positive characteristic) and extending Claim 253 to non-minimal, non-augmented, and positive-characteristic finite cell dg algebras `R = (T(W), d)`:

1. **Even-degree triviality (all fields).** Every smooth proper dg algebra `R` with `H^(even)(R) = k[0]` satisfies `R ~= k[0]`. In particular, any rank-one anti-point (`chi = -1`) has `dim H^(even) >= 2`, `dim H^(odd) >= 3`, and `dim H^* >= 5`.
2. **Coconnective Koszul equivalence (all fields).** Every smooth proper coconnective dg algebra `R` (`H^(<0)(R) = 0`) with separable semisimple `E = H^0(R)` is Morita equivalent to the connective smooth proper dg algebra `A = RHom_R(E, E)`. In particular, no coconnective anti-point with `H^0(R) = k` exists.
3. **Formal non-connective reduction (all fields).** If `R` is formal smooth proper, then `H = H^*(R)` is a finite-dimensional `Z`-graded algebra of finite global dimension with Euler matrix `C_H(-1)`. No formal anti-point exists, and any formal `det(chi_R) = -1` compiles via Claim 255's smash product `H # (k[Z/2])^*` to an ordinary CDC counterexample.
4. **Complete closure of filtration length `N <= 2` (all fields, non-minimal, non-augmented).** Every non-acyclic proper finite cell dg algebra `R = (T(W), d)` of filtration length `N <= 2` satisfies `H^*(R) = k[0]`, via an explicit sign-twist `a * b = (-1)^(p(a)q(b)) a b` to a connective finite cell dg algebra.
5. **Universal derivation, Golod–Shafarevich, and `dim W_odd <= 1` closure (all fields).** Every non-acyclic proper finite cell dg algebra with `dim W_odd <= 1` has `H^*(R) = k[0]`, closing all finite cell anti-points with `dim W <= 4` (even non-minimal and non-augmented). Augmented finite cell anti-points require `dim(F_1 W) <= dim(W_odd)` and `dim W >= 6` (`N >= 3`); minimal finite cell anti-points over `F_p` are non-quadratic and obey `s - s_1 > r^2 / 4`.
6. **Non-minimal augmented Kaledin obstruction (characteristic zero).** Extending Claim 253 Theorem 3 to arbitrary (non-minimal) augmented finite cell dg algebras over `E = k^m`, every loop in `F_1 W` is killed by the linear differential: `e_i (F_1 W) e_i subseteq d_1(e_i W e_i)` for all `i`.

---

## 1. General smooth proper non-connective obstructions

### Theorem 1 (Even-degree triviality — all fields)

Let `k` be any field and `R` a smooth proper dg algebra over `k` with `H^(even)(R) = k` concentrated in degree `0`. Then `H^(odd)(R) = 0` and `R ~= k[0]`.

*Proof.* Pass to a strictly unital minimal `A_infinity`-model `H = k * 1 + V` with `V = H^(odd)(R)`. For `v_1, ..., v_n in V` (`n >= 2`),
```text
|m_n(v_1, ..., v_n)| = sum_(i=1)^n |v_i| + 2 - n = sum_(i=1)^n (|v_i| - 1) + 2,
```
which is even for every `n >= 2` (both even and odd `n`), so `m_n(V^(tensor n)) subseteq k * 1`.
- If `dim V = 1` (`V = k x`, `|x| = 2r + 1`), then `|m_n(x, ..., x)| = 2rn + 2 != 0` for all `n >= 2` (since `rn = -1` is impossible for `n >= 2`), so `m_n(V^(tensor n)) = 0` for all `n >= 2`.
- If `dim V >= 2`, induct on `n >= 2`. For `n = 2`, associativity `m_2(m_2(v_1, v_2), w) = m_2(v_1, m_2(v_2, w))` gives `c_1 w = c_2 v_1` in `V`; choosing `w notin k v_1` forces `c_1 = 0`, so `m_2(V, V) = 0`. For `n >= 3` with `m_r(V^(tensor r)) = 0` (`2 <= r < n`), the `(n+1)`-st Stasheff identity on `(v_1, ..., v_n, w)` reduces to
  `+- m_2(m_n(v_1, ..., v_n), w) +- m_2(v_1, m_n(v_2, ..., v_n, w)) = 0`,
  i.e., `+- c_1 w +- c_2 v_1 = 0` in `V` by strict unitality; choosing `w notin k v_1` forces `c_1 = 0`, hence `m_n(V^(tensor n)) = 0`.

Thus `H` is strictly isomorphic to the square-zero extension `k + V`. Since `k + V` is augmented and smooth, `k in D_fd(k + V) subseteq per(k + V)`, forcing `dim_k Ext^*_(k+V)(k, k) < infinity`. Because `B(k + V) = T(V[1])` has zero differential, `Ext^*_(k+V)(k, k) ~= T(V^*[-1])`, which is finite-dimensional only when `V = 0`. `QED`

Consequently, no rank-one anti-point (`chi(H^*(R)) = -1`) has `dim H^*(R) = 3`; the minimum possible cohomology dimension is `5` (`dim H^(even) >= 2`, `dim H^(odd) >= 3`).

### Theorem 2 (Coconnective Koszul equivalence — all fields)

Let `k` be any field and `R` a smooth proper coconnective dg algebra (`H^(<0)(R) = 0`) whose degree-zero cohomology `E = H^0(R)` is separable semisimple. Then `E` is a compact generator of `per(R)`, and `R` is Morita equivalent to the connective smooth proper dg algebra `A = RHom_R(E, E)` (`H^(>0)(A) = 0`).

*Proof.* Because `E` is separable semisimple, `R` admits an `E`-linear strictly unital minimal `A_infinity`-model `H = E + H^(>=1)`. For `n >= 3`, strict unitality over `E` requires all inputs in `H^(>=1)`; if `a_j in H^(>=r)` (`r >= 1`), then `|m_n(a_1, ..., a_n)| = d_j + sum_(i != j) (d_i - 1) + 1 >= r + 1`. Likewise `H^(>=r) H^(>=1) subseteq H^(>=r+1)` and `H^(>=r) E subseteq H^(>=r)`. Hence each `H^(>=r)` is a strict `A_infinity`-ideal of `H` with quotient `H^r[-r] in add(E[-r])`. Properness makes `H^(>=r) = 0` for `r >> 0`, so `R in thick(E)`. Smoothness puts `E in D_fd(R) subseteq per(R)`, so `per(R) = thick(E) ~= per(A)`. In the `E`-relative bar construction `B_E(H) = T_E(H^(>=1)[1])`, every element has cohomological degree `>= 0`, so its dual `A ~= B_E(H)^vee` is concentrated in cohomological degrees `<= 0` (connective). `QED`

By Claim 253 Theorem 1, every smooth proper coconnective dg algebra with `H^0(R) = k` satisfies `R ~= k[0]`.

### Theorem 3 (Formal non-connective dg algebras — all fields)

Let `R` be a formal smooth proper dg algebra over a field `k`, with `H = H^*(R)` finite-dimensional `Z`-graded. Then `gldim(H) < infinity` (as an ordinary ungraded algebra), the Euler matrix of `per(R)` is `C_H(-1)`, no formal anti-point exists, and any formal `R` with `det(chi_R) = -1` yields an ordinary CDC counterexample via Claim 255's smash product `H # (k[Z/2])^*`.

*Proof.* Extending scalars to `kbar` preserves smoothness, properness, formality, and `gldim(H)`. For any two finite-dimensional `Z`-graded `H`-modules `M, N`, taking a graded projective resolution `P_bullet -> M` and totalizing to the cofibrant dg module `Tot(P_bullet) ~= (M, 0)` gives
```text
Hom_(D(H))^q((M, 0), (N, 0)) ~= direct-sum_(r >= 0) Ext^r_(H-gr)(M, N(q - r)).
```
Since `(H, 0)` is smooth and proper, the left side is finite-dimensional and vanishes for `|q| >> 0`. Summing over `q in Z` shows `direct-sum_(r >= 0) Ext^r_H(M, N)` is finite-dimensional. Because `J(H)` is homogeneous (Gordon–Green), every simple `H`-module is gradable, so `gldim(H) < infinity`. On graded projectives `P_i`, `chi_(dg)(P_i, P_j) = sum_q (-1)^q dim (Hom_H(P_i, P_j))^q = C_H(-1)_(i,j)`. If `rk K_0^num(per(R tensor kbar)) = 1`, `H tensor kbar` is graded-local of finite global dimension, hence `M_r(kbar)[0]` with `chi = r^2 > 0`. If `det(chi_R) = -1` (after basicization over `kbar`), `det C_H(-1) = -1`, so either `det C_H(1) = -1` already or `det(C_0 - C_1) = -det(C_0 + C_1)` gives a split-basic counterexample `H # (kbar[Z/2])^*` of finite global dimension by Claim 255. `QED`

---

## 2. Finite cell dg algebras `R = (T(W), d)`

### Theorem 4 (Complete closure of filtration length `N <= 2` — all fields, non-minimal, non-augmented)

Let `k` be any field and `R = (T(W), d)` any non-acyclic proper finite cell dg algebra over `k` of filtration length `N <= 2` (`W = U + V`, `d(U) subseteq k`, `d(V) subseteq T(U)`, with no minimality, augmentation, or connectivity assumption). Then `H^*(R) = k[0]`; if `R` is minimal then `W = 0`.

*Proof.* Non-acyclicity (`1 notin im d`) forces `d(U) = 0`. Define two additive `Z`-gradings on `T(U + V)`: `q(a) = wt_V(a) >= 0` (number of `V`-letters) and `p(a) = |a| + q(a) in Z`. Since `d(U) = 0` and `d(V) subseteq T(U)` has `q(d(v)) = 0 = q(v) - 1` and `p(d(v)) = |d(v)| = |v| + 1 = p(v)`, the derivation `d` has bidegree `(Delta q, Delta p) = (-1, 0)`. Define a twisted multiplication
```text
a * b := (-1)^(p(a) q(b)) a b.
```
Then `(a * b) * c = (-1)^(p(a)q(b) + p(a)q(c) + p(b)q(c)) a b c = a * (b * c)`, `1` is the unit, and
```text
d(a * b) = (-1)^(p(a)q(b)) (d(a) b + (-1)^(p(a)-q(a)) a d(b))
         = d(a) * b + (-1)^(-q(a)) a * d(b),
```
since `p(d(a)) = p(a)` and `-q(a) + p(a)(q(b) - 1) == p(a)q(b) + p(a) - q(a) (mod 2)`. Thus `R^* = (T(U + V), *, d)` is a **connective** (cohomological degree `-q <= 0`, with `U` in degree `0` and `V` in degree `-1`) finite cell dg algebra with the same underlying cochain complex `(R, d)`, hence smooth, proper, and non-acyclic. Because `1 notin im d`, `H_0(R^* tensor kbar) != 0`, so any simple `H_0(R^* tensor kbar)`-module `S` lies in `D_fd subseteq per(R^* tensor kbar)` with `chi(R^* tensor kbar, S) = dim S > 0`, giving `rk K_0^num(per(R^* tensor kbar)) >= 1`. By Claim 253 Prop. 2, this rank is `<= 1`, hence `= 1`. By Claim 253 Theorem 1, `R^* tensor kbar` is Morita equivalent to `kbar`, so `H_*(R^* tensor kbar) ~= M_(d_1)(kbar)[0]` with `H_* = d_1^2`. Claim 253 Prop. 2 forces `(1 - w^*) d_1^4 = d_1^2`, whence `d_1 = 1` and `H^*(R) = H_*(R^*) = k[0]`. If `R` is minimal, `k = H_0(R^*) = T(U)/(d(V)) ->> k + U` gives `U = 0` and then `V = 0`. `QED`

### Theorem 5 (Universal derivation, Golod–Shafarevich, and `dim W_odd <= 1` closure — all fields)

Let `k` be any field and `R = (T(W), d)` any non-acyclic proper finite cell dg algebra over `k`. Put `U = F_1 W intersect W_ev` (`r = dim U`), `V_1 = F_1 W intersect W_odd` (`s_1 = dim V_1`), `V = W_odd` (`s = dim V`), `W_above = W_ev \ U`, and `J = (pi_(T(U))(d(V))) subseteq T(U)` where `pi_(T(U)): R -> T(U)` kills `V` and `W_above`.

1. `I = (J, V, W_above)` is a two-sided dg ideal of `R` (by parity `d(W_above) subseteq (V)` and `d(U) = 0`) with `R/I = (T(U)/J, 0)`. Since `T(U) subseteq Z^*(R)`, `T(U) -> H^*(R) -> T(U)/J` is surjective, so `A := T(U)/J` is finite-dimensional.
2. Since `d(V_1) = 0`, `J` is generated by `s' <= s - s_1` relations. The universal derivation sequence `0 -> K -> A^(s') tensor A -> A tensor U tensor A -> A tensor A -> A -> 0` yields `(r - s' - 1)(dim A)^2 + dim A + dim K = 0`, forcing `r <= s' <= s - s_1` whenever `A != 0` and `r >= 1`.
3. If `R` is augmented (`d_0 = 0`), then `A != 0`, so `dim(F_1 W) = r + s_1 <= dim(W_odd)`. Hence every augmented finite cell anti-point (`chi(W) = 2`) has `dim(W_ev \ F_1 W) >= 2` and `dim W >= 6` (`dim W_odd >= 2`, `dim W_ev >= 4`, `N >= 3`).
4. If `R` is minimal (`d(W) subseteq T(W)_(>=2)`) and `W != 0`: purely quadratic `d` is impossible over every field (`H^*(R) = Ext^*_E(k, k)` for `E = k + W^*[-1]`, whose finite graded free resolution forces `dim E | 1`); Golod–Shafarevich on the nilpotent quotient `A / I_aug^N A` forces `s - s_1 > r^2 / 4` when `r >= 1`; and `F_1 W` must contain both a degree `<= 0` and a degree `>= 1` generator (by Claim 253 Thm. 1 and Theorem 2), so `dim F_1 W >= 2`.
5. **Complete closure of `dim W_odd <= 1` (all fields, even non-augmented).** Every non-acyclic proper finite cell dg algebra with `dim W_odd <= 1` satisfies `H^*(R) = k[0]`. Consequently, no finite cell anti-point exists with `dim W <= 4` over any field.

*Proof of (5).* If `dim W_odd = 0`, then `d = 0` and `R = T(W_ev)` is proper iff `W = 0`. Suppose `W_odd = k y`.
- If `y in F_1 W` (`d(y) = 0`), then `im(d) subseteq (y)` (by parity, `d(W_ev) subseteq (y)`). If `r >= 1`, `T(U)` injects into `H^*(R)`, contradicting properness; hence `F_1 W = k y`. If `d_1(x) = c y` (`c != 0`) for some `x in W_ev`, quotienting the contractible pair reduces to `W_odd = 0`? Wait: if `|y| > 0`, every nonzero word in `T(F_(k-1) W)` of degree `|x| + 1` has degree `> 0`, so inductively every generator in `F_k W` (`k >= 2`) has degree `>= |y| - 1 >= 0` (and even, hence `>= 0`; if `|y| = 1`, `|x| = 0` is only possible if `d(x) = c y` — otherwise every word in `T(F_1 W) = T(y)` of length `>= 2` has degree `>= 2`, forcing `|x| >= 1`, i.e., `|x| >= 2`, making `R` coconnective with `H^0(R) = k`, closed by Theorem 2!). More cleanly: if `|y| <= -1`, every word in `T(y)` of length `>= 1` has degree `<= -1`, so inductively every generator of `W` has degree `<= -1` (or `0` if `|y| = -1`, still `<= 0`), making `R` connective (closed by Claim 253 Thm. 1). If `|y| >= 3`, every word in `T(y)` has degree `>= 3`, so inductively every generator of `W` has degree `>= 2`, making `R` coconnective with `H^0(R) = k` (closed by Theorem 2). If `|y| = 1`, any generator `x in W_ev` with `|x| = 0` satisfies `d(x) = c_x y` (`c_x in k`), and `d(y) = 0`; changing basis in `W_0` leaves at most one `x_0` with `d(x_0) = y` and remaining `x_i` in `F_1 W` (excluded since `r = 0`), while `d(x_0) = y` makes `1 in H^0` and any further `z in W_ev` must have `|z| >= 0` (since `T(x_0, y)` lies in degrees `>= 0`, `|d(z)| >= 1 => |z| >= 0`, and `|z| = 0` forces `z in F_1 W` after subtracting a multiple of `x_0`), so `R` is coconnective (`W` in degrees `>= 0`) with `H^0(R) = k` (since `x_0` is not a cycle!), closed by Theorem 2!
- If `y notin F_1 W`, then `y in F_2 W` with `d(y) = f in T(U)`. Non-acyclicity forces `1 notin (f)` in `T(U)` (else `1 in d(T(U) y T(U))`), so `A = T(U)/(f) != 0` and Part (2) forces `r = dim U <= 1`. If `r = 0`, `f = 0` contradicts `y notin F_1 W`. If `r = 1` (`U = k x_1`), `|x_1|` is even:
  - If `|x_1| = 0`, then `|y| = -1`, so `T(x_1, y)` lies in degrees `<= 0`; inductively every `z in F_k W` (`k >= 3`) has `|z| = |d(z)| - 1 <= -1`, so `R` is connective (closed by Claim 253 Thm. 1).
  - If `|x_1| <= -2`, then `|y| = m|x_1| - 1 <= -3` (`m >= 1` since `1 notin (f)`), so inductively every generator has degree `<= -2`, making `R` connective.
  - If `|x_1| >= 2`, then `|y| = m|x_1| - 1 >= 1`, so `T(x_1, y)` has `k` in degree `0` and all positive-length words in degrees `>= 1`; inductively every `z in W_above` has `|z| = |d(z)| - 1 >= 0` (even, and `|z| = 0` would force `d(z) in T(x_1, y)^1`, which is `k y` when `|y| = 1`, impossible since `d^2(z) = d(y) = f != 0`!), so `|z| >= 2`, making `R` coconnective with `H^0(R) = k` (closed by Theorem 2). `QED`

### Theorem 6 (Non-minimal augmented Kaledin obstruction — characteristic zero)

Let `k` be a field of characteristic `0`, `E = k^m`, and `R = (T_E(W), d)` any proper **augmented** (`d(W) subseteq T_E(W)_(>=1)`, not assumed minimal or connective) finite cell dg algebra over `E`. Then every loop in the first cell layer `F_1 W` is killed by the linear differential `d_1`:
```text
e_i (F_1 W) e_i subseteq d_1(e_i W e_i)      for all i = 1, ..., m.
```

*Proof.* In the small Hochschild complex `C_*^small(R) = T_E(W)_cyc + (T_E(W) tensor_E W[1])_cyc`, augmentation (`d(W) subseteq T_E(W)_(>=1)`) ensures that `d + beta` and Connes' `B`-operator preserve the subspace `F^(>=2) C_*^small(R) = T_E(W)_(>=2, cyc) + (T_E(W)_(>=1) tensor_E W[1])_cyc`. The quotient mixed complex is `M = E[0] + (W_cyc, d_1) + (W_cyc[1], d_1)`, where `B_M: H^*(W_cyc, d_1) -> H^*(W_cyc[1], d_1)` sends `[w]` to `[e_i tensor w]` and is an isomorphism. By Kaledin's theorem (`B = 0` on `HH_*(R)` in characteristic `0`), the projection `HH_*(R) -> H^*(W_cyc, d_1)` vanishes. Any `w in e_i (F_1 W) e_i` satisfies `d(w) = 0`, defining a cycle in `C_*^small(R)` whose image in `H^*(W_cyc, d_1)` is `[w]_(d_1)`. Hence `[w]_(d_1) = 0`, i.e., `w in d_1(e_i W e_i)`. `QED`
