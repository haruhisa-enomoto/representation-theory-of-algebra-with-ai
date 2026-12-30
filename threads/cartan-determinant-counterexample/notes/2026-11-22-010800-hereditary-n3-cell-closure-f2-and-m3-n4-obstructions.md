# Universal N=3 hereditary/quasi-free-core finite cell closure, elimination of local/commutative/even-matrix A=0 cores, char-0 non-minimal Case Ia closure, and M_3(k) N=4 dichotomy

Date: 2026-11-22
Author: antigravity
Status: proved/agent, unaudited (Theorems 1–5); verified-computationally over GF(2) and GF(10007) (T_2(k) formality, 735 A=0 scans, Case Ia/Ib scans, M_3(k) N=4 partitions)

## Summary

Extending Claims 267 and 277 across both surviving finite cell dg anti-point frontiers (characteristic-`2` `N = 3, dim W = 6` cells and characteristic-`0` `N = 4, dim W = 8` `M_3(k)`-core cells), we prove five general structural obstruction theorems (all without minimality or augmentation unless stated):

1. **Universal `N = 3` Hereditary / Quasi-Free-Core Closure (Theorem 1 — all fields `k`, all `dim W`):** If a proper non-acyclic `N = 3` finite cell dg algebra `R = (T(W), d)` has `F_2`-core `B = H_0(R_2^*)` such that `B tensor_k kbar` is hereditary (`gldim <= 1`, covering all separable semisimple `B` AND all finite-dimensional acyclic path algebras `kbar Q` such as `T_2(kbar)`) or quasi-free `T_E(M)` over finite-dimensional separable semisimple `E`, then `R tensor_k kbar` is Morita equivalent to `kbar[0]` (`chi(H^*(R)) = +1`, never an anti-point).
2. **Universal `B_full` Finite-Dimensionality & Elimination of Local/Commutative/Basic/Even-Matrix `A = 0` Cores (Theorem 2 — all fields `k`, all `N`, all `dim W`):** For every proper non-acyclic finite cell dg algebra `R = (T(W), d)`, `B_full := T(F_1 W) / (pi_(T(F_1 W))(d(W)))` is unconditionally finite-dimensional. Whenever `A = T(U)/(pi_(T(U))(d(V'))) = 0`, neither `B_full tensor kbar` nor (when `V' <= F_2 W` and `B` is FD) `B tensor kbar` admits any `1`-dimensional representation—eliminating all local, commutative, and basic non-augmented `A = 0` cores (e.g. `k[x]/(x^2)`, `k[x, y]/(...)`). Moreover, no finite-dimensional `B` with `B_kbar / J(B_kbar) ~= M_(2m)(kbar)` (even with arbitrary nonzero radical `J(B) != 0`) can yield an anti-point (`chi(H^*(R)) = 0`).
3. **Multi-Augmentation Kaledin Obstruction & Complete Char-0 Closure of Non-Minimal Case Ia (Theorem 3 — char `0`, `N = 3, dim W = 6`):** Shifting degree-`0` generators applies Kaledin's `B = 0` obstruction at every `Z`-graded augmentation `epsilon: R -> kbar`. In Case Ia (`r = 2, s_1 = 0, d_1 = 0 < d_2`) over char `0`, this forces `f_1(u_1)` separable and reduces every partition of `(y_1, y_2)` to Theorem 1 (`kbar Q` or `kbar^m *_kbar kbar[u_2]`), unconditionally closing Case Ia (minimal AND non-minimal) in characteristic `0`. (By contrast, over `GF(2)` the inseparable `f_1 = u_1(1 + u_1)^2` produces genuine non-hereditary finite-dimensional cores of `gldim = infinity`.)
4. **All-Field Case Ia/Ib Augmented `N = 3, dim W = 6` Obstructions (Theorem 4 — all fields `k`, including `GF(2)`):**
   - In Case Ia with non-separable `f_1` (including all minimal Case Ia), at least one `z_i` must have `|z_i| <= -2`;
   - In minimal Case Ia (`d(y_1) = u_1^a, d(y_2) = f_2`), every cocycle of `p`-weight `m d_2` is cohomologous to a `y_2`-free cocycle, forcing any non-nilpotent `y_2`-coupling in `d(z_1)` (`|z_1| = -2`) to have `p >= 6` (`q >= 7`);
   - In Case Ib (`d_1 = -2g p < 0 < d_2 = 2g q`, `gcd(p, q) = 1`), the exact Hamiltonian shift-cycle representation `T(u_1, u_2) -> M_(p + q)(k[x])` proves `A` is unconditionally infinite-dimensional whenever `|deg(f_1)|, |deg(f_2)| >= 2g(p + q)`.
5. **`M_3(k)`-Core `N = 4, dim W = 8` Char-0 Dichotomy (Theorem 5):** For all 3 surviving char-0 augmented triples `(d_(z3), d_(z4), d_(v3)) in {(-6, -2, +1), (-6, -2, +3), (-2, +2, -5)}` on `R_0 = e_1 R e_1` (`44` cells, `N_0 = 3`, `dim ker(d_1) = 10` with `chi = +2`), strict contraction of the `17` Kaledin pairings reduces `R_0` to `N_0 <= 2` (forcing `H^*(R_0) = k[0]`); otherwise `bar(I) = bar(I)^2` in the finite-dimensional algebra `B_full(R_0)` forces either `B_full(R_0) = k` or a nontrivial degree-`0` idempotent `tilde(e)_1 in H^0(R_0)` splitting off a nonzero numerical phantom direct summand `P_2 != 0` (`chi(P_2, -) = 0`) in `Perf(R_0)`.

---

## 1. Universal `N = 3` Hereditary / Quasi-Free-Core Closure

### Theorem 1 (Hereditary / quasi-free `N = 3` closure — all fields, all `dim W`)

Let `k` be an arbitrary field and `R = (T(W), d)` a proper non-acyclic `N = 3` finite cell dg algebra over `k` with `F_2`-core `R_2 = (T(F_2 W), d)` (`U = F_1 W`, `V = F_2 W \ F_1 W`) and `B := H_0(R_2^*) = T(U)/(d(V))`. Suppose `B_kbar := B tensor_k kbar` is either:
- (a) finite-dimensional with `gldim(B_kbar) <= 1` (equivalently `pd_(B_kbar^e)(B_kbar) <= 1`), or
- (b) a free tensor algebra `T_E(M)` over a finite-dimensional separable semisimple `kbar`-algebra `E` (with `M` a graded `E`-bimodule).

Then `R tensor_k kbar` is Morita equivalent to `kbar[0]` (with `H^*(R tensor kbar) ~= End_kbar(V)`, `chi(V) in {+1, -1}`, `chi(H^*(R)) = +1`, never an anti-point).

*Proof.* Extend scalars to `kbar` and write `B := B_kbar`.
1. **Strict formality of `R_2`:** In both cases (a) and (b), `pd_(B^e)(B) <= 1`, so in the universal derivation exact sequence
   ```text
   0 -> K -> B tensor V tensor B -> B tensor U tensor B -> Omega^1(B) -> 0
   ```
   (`0 -> Omega^1(B) -> B tensor B -> B -> 0`), both `Omega^1(B)` and `ker(B tensor U tensor B -> Omega^1(B))` are projective `B`-bimodules. Hence `K` is `B^e`-projective and admits a graded `B`-bimodule splitting `pi_K: B tensor V tensor B ->> K`, defining a strict dg-algebra map `phi: R_2 -> A' := (T_B(K), d = 0)`. Because `K` is `B^e`-projective (in particular projective as a right `B`-module), `0 -> K[1] tensor_B A' -> A' -> B -> 0` is a `2`-term projective right `A'`-resolution of `B` (in the connective regrading `R_2^*, A'^*`), so `B tensor_(A'^*)^L B ~= B[0] direct-sum K[2] ~= B tensor_(R_2^*)^L B`. By the exact inductive `B`-relative bar spectral sequence argument of Claim 277 Theorem 2(1) (at inductive step `q_0`, `H_(< q_0)(R_2^*) ~= T_B(K)_(< q_0)` is `B`-projective on both sides, while `C_(1, q_0) = H_(q_0)(R_2^*)` needs no flatness), `phi: R_2 -> (T_B(K), 0)` is a **quasi-isomorphism**.
2. **Morita reduction to an `N_0 <= 2` cell dg algebra over `E = kbar^m`:** In case (a), `J(B)` is `Z`-homogeneous (Gordon–Green), `B / J(B) ~= prod_(a = 1)^m End_kbar(V_a)` lifts to a `Z`-graded Wedderburn complement, and choosing one primitive homogeneous idempotent `e_a in End_kbar(V_a)^0` per simple gives `e = sum_a e_a in B^0` with `B e B = B` and basic hereditary corner `e B e ~= kbar Q = T_E(Q_1)` (`E = kbar^m`, `Q` finite acyclic); case (b) similarly gives `e B e ~= T_E(M_0)` (`E = kbar^m`). Pushing out the `W_3` cell attachments along `phi` yields `R tensor kbar ~= R' := (T_B(K), 0) *_kbar T(W_3)`. Because `B e B = B`, `R' e R' = R'`, so `R_0 := e R' e` is Morita equivalent to `R tensor kbar`. Since `e K e` is a projective `T_E(Q_1)`-bimodule (`e K e ~= T_E(Q_1) tensor_E bar(K) tensor_E T_E(Q_1)`), `e T_B(K) e ~= T_E(Q_1 direct-sum bar(K))` strictly, and expanding `W_3` in matrix units identifies `R_0 = (T_E(U_0 direct-sum V_0), d_0)` with `U_0 = Q_1 direct-sum bar(K)` (`d_0(U_0) = 0`) and `V_0 = direct-sum_(a, b) V_a^* tensor W_3 tensor V_b` (`d_0(V_0) <= T_E(U_0)`), an **`N_0 <= 2` finite cell dg algebra over `E = kbar^m`**.
3. **Sign-twist and rank-`1` collapse:** Define `q(E) = q(U_0) = 0`, `q(V_0) = 1`, `p(x) = |x| + q(x)`, and twisted product `x * y = (-1)^(p(x) q(y)) x y`, producing a `p`-graded connective (`q >= 0`) smooth proper dg algebra `R_0^*` over `E` with identical bigraded cohomology. Put `A^* = H_0(R_0^*)` (finite-dimensional `p`-graded, nonzero since `R` is non-acyclic). By Gordon–Green, `A^* / J(A^*) = prod_(i = 1)^s End_kbar(U_i)` (`s >= 1`). Lift one primitive homogeneous idempotent `f_i in (A^*)_0` per simple `S_i` (`i = 1..s`) to summands `Q_1, ..., Q_s` generating `Perf^(p-gr)(R_0^*)` up to `p`-shifts. Smoothness gives `S_j in Perf^(p-gr)(R_0^*)`, and `chi_t(Q_i, S_j) = delta_(ij)` forces `M(t) = (chi_t(Q_i, Q_j)) in GL_s(Z[t, t^(-1)])`, whence `M(-1) in GL_s(Z)` has **`rank(M(-1)) = s`**.

   Since `q >= 0` is an additive grading on `H^*(R_0)` with total cohomological degree `p - q` and trivial sign twist on `q = 0`, `(A^*)_0 = H_(0, 0)(R_0)` is a unital subalgebra of `H^0(R_0)`. Lifting `f_1, ..., f_s in H^0(R_0)` gives direct summands `tilde(Q)_1, ..., tilde(Q)_s in Perf(R_0) ~= Perf(R tensor kbar)` with `chi_(R_0)(tilde(Q)_i, tilde(Q)_j) = sum_(p, q) (-1)^(p - q) dim(f_i H_(p, q)(R_0) f_j) = M(-1)_(ij)`. By the universal rank-`1` Euler identity `chi(X, Y) = (1 - chi(W)) chi(X, R) chi(R, Y)` on `R = (T(W), d)` (Claim 277 Thm 1), `rank(M(-1)) <= 1`, forcing **`s = 1`**. Forgetting the `p`-grading, `R_0^*` is a connective smooth proper dg algebra over `kbar` with `1` simple module (`A^*/J(A^*) = End_kbar(U_1)`). By Claim 253 Theorem 1, `R_0^*` is Morita equivalent to `kbar[0]`, so `H_(q > 0)(R_0^*) = 0` and `H^*(R_0) = End_kbar(U_1)`, whence `R tensor kbar` is Morita equivalent to `kbar[0]`. `QED`

---

## 2. Universal `B_full` Finite-Dimensionality and Elimination of Local/Commutative/Basic/Even-Matrix `A = 0` Cores

### Theorem 2 (All fields, all `N`, all `dim W`)

Let `R = (T(W), d)` be any proper non-acyclic finite cell dg algebra over an arbitrary field `k`. Put `B_full := T(F_1 W) / (pi_(T(F_1 W))(d(W)))` and `A := T(U) / (pi_(T(U))(d(V')))` (`U = F_1 W intersect W_ev`, `V' = W_odd \ F_1 W`). Then:
1. **`B_full` is unconditionally finite-dimensional.**
2. **If `A = 0`, `B_full tensor kbar` admits no `1`-dimensional representation** (and likewise `B tensor kbar` admits no `1`-dimensional representation whenever `V' <= F_2 W` and `B = H_0(R_2^*)` is finite-dimensional). In particular, no non-augmented `A = 0` core `B` or `B_full` can be local, commutative, or basic; every simple quotient of `B_full tensor kbar` is `M_r(kbar)` with `r >= 2`.
3. **If `V' <= F_2 W` and `B = H_0(R_2^*)` is finite-dimensional with `B_kbar / J(B_kbar) ~= M_(2m)(kbar)` (arbitrary radical `J(B)`), then `chi(H^*(R)) = 0` (never an anti-point).**

*Proof.*
(1) Every word in `T(F_1 W)` is a cycle (`d(F_1 W) = 0`), and by the Leibniz rule any monomial in `T(W)` containing `>= 2` letters from `W \ F_1 W` maps under `d` into words containing `>= 1` letter from `W \ F_1 W`, hence has zero projection to `T(F_1 W)`. Thus `T(F_1 W) intersect d(R) <= (pi_(T(F_1 W))(d(W)))`, so `B_full` is a quotient of the subalgebra `T(F_1 W)/(T(F_1 W) intersect d(R)) <= H^*(R)` of the finite-dimensional algebra `H^*(R)`.
(2) By Gordon–Green, `J(B_full tensor kbar)` is `Z`-homogeneous, so any `1`-dimensional representation `epsilon: B_full tensor kbar -> kbar` is `Z`-graded (`kbar[0]`), hence kills all odd-degree generators `V_1 = F_1 W intersect W_odd`. Since `pi_(T(F_1 W))(d(V')) == pi_(T(U))(d(V')) mod (V_1)`, `epsilon` factors through `A tensor kbar = 0`, contradicting `epsilon(1) = 1`. The exact same proof applies to `B tensor kbar`.
(3) Because `M_(2m)(kbar)` is `Z`-graded separable in every characteristic (`HH^2_0 = 0`), graded Wedderburn–Malcev lifts `M_(2m)(kbar)` to a unital `Z`-graded subalgebra of `B_kbar`, which maps injectively into `H^*(R tensor kbar)` (as `M_(2m)` is simple and `1 != 0`). By Claim 277 Theorem 1, `2m` even forces `chi(H^*(R)) = 0`. `QED`

---

## 3. Multi-Augmentation Kaledin Obstruction & All-Field Case Ia/Ib Obstructions

### Theorem 3 (Multi-augmentation Kaledin obstruction & char-`0` non-minimal Case Ia closure)

Let `char(k) = 0` and let `R = (T(W), d)` be a proper finite cell dg algebra. For **every** `Z`-graded augmentation `epsilon: R -> kbar` (obtained by shifting degree-`0` generators `u'_i = u_i - alpha_i` so `d_0^((alpha)) = 0`), Kaledin's `B = 0` obstruction (Claim 257 Theorem 6) yields `F_1 W <= d_1^((alpha))(W)`.

Consequently, in Case Ia (`r = 2, s_1 = 0, d_1 = 0 < d_2`) at `N = 3, dim W = 6` over char `0` (minimal OR non-minimal), `d(y_1) = f_1(u_1) in k[u_1]` is forced for every filtration partition, shifting `u'_1 = u_1 - alpha` at each root `alpha in kbar` of `f_1` preserves augmentation (since `|d(y_2)| = d_2 > 0` and `|d(z_i)|` is odd), and multi-augmentation Kaledin forces `f'_1(alpha) != 0` at every root, so `f_1` is separable (`kbar[u_1]/(f_1) ~= kbar^m`). If `y_1, y_2 in F_2 W`, then `f_2` is linear in `u_2` so `B = A = kbar Q` is finite-dimensional acyclic hereditary (Theorem 1(a)); if `y_1 in F_2 W, y_2 in F_3 W`, then `B = kbar^m *_kbar kbar[u_2]` is quasi-free (Theorem 1(b)); `y_2 in F_2 W, y_1 in F_3 W` is impossible since `T(u_1, u_2, y_2)^0 = k[u_1]`. Hence Case Ia is unconditionally closed in characteristic `0`. `QED`

### Theorem 4 (All-field Case Ia and Case Ib obstructions at `N = 3, dim W = 6`, including `GF(2)`)

Over an **arbitrary** field `k` (all characteristics):
1. **Case Ia degree-sign obstruction:** If `f_1(u_1)` is non-separable (in particular whenever `R` is minimal), at least one of `z_1, z_2` must satisfy `|z_i| <= -2`. Indeed, if `|z_1|, |z_2| >= 0`, then `|d(z_i)| >= 1`, so `d(z_i) in (u_2, y_2)`, making `R_1 = (T(u_1, y_1), d(y_1) = f_1(u_1)) >-> R ->> R/(u_2, y_2, z_1, z_2) = R_1` a strict split dg retraction; since `H^*(R_1)` is infinite-dimensional for non-separable `f_1`, `H^*(R)` is infinite-dimensional.
2. **Minimal Case Ia zero `y_2`-homology at `p = m d_2`:** For minimal Case Ia `R_2 = (T(u_1[0], u_2[+d_2], y_1[-1], y_2[+m d_2 - 1]), d)` (`d(y_1) = u_1^a`, `a >= 2`, `d(y_2) = f_2(u_1, u_2)` with nonzero `u_2^m`-coefficient since `A` is FD), every cocycle `c in Z^*(R_2)` of `p`-weight `m d_2` is cohomologous to a `y_2`-free cocycle. Writing `c = c_1 + B` (`c_1 in R_1 tensor k y_2 tensor R_1`, `B` having `m` copies of `u_2`), `c_1` is a cocycle in `R_1 tensor R_1`; projecting `d(c_1)|_(y_2 -> f_2) + d(B) = 0` onto the `d`-stable direct summand `R_1 tensor k u_2^m tensor R_1` yields `(c_(00) + N)(c_1) = -d(B_adj)` with `c_(00) != 0` and `N = sum_((i, j) != (0, 0)) c_(ij) L_(u_1)^i R_(u_1)^j` nilpotent on `H^*(R_1 tensor R_1)`, forcing `[c_1] = 0` in `H^*(R_1 tensor R_1)` and eliminating `y_2`. Thus any non-nilpotent `y_2`-coupling in `d(z_1)` (`|z_1| = -2`) requires `p >= 6` (`q >= 7`).
3. **Case Ib Hamiltonian shift-cycle obstruction:** If `d_1 = -2g p < 0 < d_2 = 2g q` (`p, q >= 1, gcd(p, q) = 1`, `N = p + q`), define `rho: T(u_1, u_2) -> M_N(k[x])` on basis `e_0, ..., e_(N - 1)` by `rho(u_2)(e_0) = x e_q`, `rho(u_2)(e_i) = e_(i + q)` (`1 <= i < p`, `0` for `i >= p`), and `rho(u_1)(e_i) = e_(i - p)` (`p <= i < N`, `0` for `i < p`). Every homogeneous word `w` of degree `2g k` shifts index strictly by `+k` without wraparound, so `rho(w) = 0` whenever `|deg(w)| >= 2g(p + q)`, while the unique Hamiltonian cycle word `c_0` of degree `0` satisfies `rho(c_0^m)(e_0) = x^m e_0` (`m >= 0`), proving `A = T(u_1, u_2)/(f_1, f_2)` is **unconditionally infinite-dimensional** whenever `|deg(f_1)|, |deg(f_2)| >= 2g(p + q)`. `QED`

---

## 4. `M_3(k)`-Core `N = 4, dim W = 8` Char-0 Dichotomy & Computational Verification

### Theorem 5 (`M_3(k)` `N = 4` `B_full` idempotent / numerical-phantom dichotomy)

Let `char(k) = 0` and let `R_0 = e_1 R e_1 = (T(C_K direct-sum M_3^*(W_3 direct-sum W_4)), d_0)` (`44` cells, `N_0 = 3`) be an augmented proper finite cell dg algebra arising from any of the `3` surviving Claim 277 triples `(d_(z3), d_(z4), d_(v3)) in {(-6, -2, +1), (-6, -2, +3), (-2, +2, -5)}`.
1. If the `17` Kaledin linear pairings (`C_K <= d_1(M_3^*(W_3 + W_4))`) strictly contract to `(T(K_3 + K_4), bar(d)_0)` of filtration length `N_0 <= 2`, then `H^*(R_0) = k[0]` (Claim 257 Thm 4).
2. Otherwise, Kaledin surjectivity `C_K <= d_1(W_0)` forces the augmentation ideal `bar(I) = (C_K)` of the finite-dimensional algebra `B_full(R_0)` (Theorem 2(1)) to satisfy `bar(I) = bar(I)^2`. Therefore **either**:
   - **(i)** `B_full(R_0) = k`, **or**
   - **(ii)** `bar(I)` is not contained in `J(B_full(R_0))`, so `B_full(R_0)^0` contains a nonzero degree-`0` idempotent `e_1 in bar(I)^0`, which lifts across the finite-dimensional surjection `S^0 ->> B_full(R_0)^0` (`S = T(C_K)/(T(C_K) intersect d_0(R_0)) <= H^*(R_0)`) to a nonzero idempotent `tilde(e)_1 in H^0(R_0)` with `epsilon(tilde(e)_1) = 0`, splitting `R_0 = P_1 direct-sum P_2` in `Perf(R_0)` with `P_2 != 0` a **numerical phantom direct summand** (`chi(P_2, X) = 0` for all `X in Perf(R_0)`).

*Proof.* (1) Quotienting by the acyclic contractible ideal reduces `R_0` to an `N_0 <= 2` cell dg algebra. (2) Every `c in C_K` equals a sum of degree-`>= 2` products in `B_full(R_0)`, so `bar(I) = bar(I)^2`. In a finite-dimensional algebra, `bar(I) = bar(I)^2 != 0` cannot lie in the nilpotent radical `J(B_full(R_0))`; its image in the `Z`-graded semisimple quotient `B_full(R_0)/J` contains a nonzero homogeneous degree-`0` idempotent `bar(e)_1`, which lifts along the splitting `S^0/J(S^0) ->> B_full(R_0)^0/J(B_full(R_0)^0)` and modulo `J(S^0)` to `tilde(e)_1 in S^0 <= H^0(R_0)` with `epsilon(tilde(e)_1) = 0`. Splitting `R_0 = P_1 direct-sum P_2` gives `chi(P_2, k) = 0`; since `chi(R_0, k) = 1` and `1 - chi(W_0) = -1` (anti-point), the rank-`1` Euler identity `0 = chi(P_2, k) = (-1) chi(P_2, R_0) chi(R_0, k)` forces `chi(P_2, R_0) = 0`, whence `chi(P_2, X) = (-1) chi(P_2, R_0) chi(R_0, X) = 0` for all `X in Perf(R_0)`. `QED`

### Computational Verification Summary (`.research-scratch/cartan-determinant-counterexample/2026-11-22-sub8-f2cell-m3/`)

- **Theorem 1 on `T_2(GF(10007))`:** Exact universal derivation computation confirms `dim B = 3`, `rk(d_1) = 6`, `rk(d_2) = 12`, `dim K = 6`, and `K ~= P_(01)^2 direct-sum P_(10)` (`B`-bimodule projective).
- **Target 1(b) `A = 0` scan over `GF(2)`:** Exhaustive scan of `735` three-relation presentations `F_2<u, y>/(r_1, r_2, r_3)` (`max_len = 9..10`) yields exclusively semisimple `M_3(F_2)` (`dim = 9, J = 0`), closed by Claim 277 / Theorem 1.
- **Target 1(a) scans over `GF(2)`:** `0/64` FD quotients in minimal Case Ib `(p, q) = (1, 2)` and `0/64` non-trivial FD quotients in non-minimal Case Ib `(|u_1|, |u_2|) = (-2, +2)`; verified `dim Z_5 = 34 = dim B_5` (`0` non-boundary `y_2`-classes at `p = 4`) on dim-`12` Case Ia; inseparable `f_1 = u_1(1 + u_1)^2` over `GF(2)` produces non-hereditary `gldim = infinity` Case Ia cores (`dim = 3, 4, 5`).
- **Target 2 `M_3(k)` `N = 4` exact linear algebra:** Across all 6 partitions of all 3 triples, `dim ker(d_1) = 10` (`6` even, `4` odd, `chi = +2`), at least `3` cells of `C_K` require `W_4` coverage, and Triple 2 `(-6, -2, +3)` forces `d_1(W_4 -> W_3) = 0` identically with rigid `H^0(E_0) = k[0]`.
