# Weight-graded and formal connective dg smoothness, all-characteristic corner HH_* vanishing, and Tor-vanishing corner rigidity

Date: 2026-11-21
Author: antigravity
Status: proved/agent, unaudited

## Summary

We prove four general theorems over an **arbitrary field `k`** (arbitrary characteristic, arbitrary rank, arbitrary global dimension, and—except where separability is explicitly stated for `HH_*`—arbitrary non-split-basic finite-dimensional algebras):

1. **Weight-Graded Smoothness Descent (Theorem 1):** If `Q = direct-sum_(w >= 0) Q^(w)` is any `Z_(>= 0)`-weight-graded smooth dg `k`-algebra (not necessarily connective or proper), then its weight-`0` dg subalgebra `Q^(0)` is smooth (`Q^(0) in Perf((Q^(0))^e)`).
2. **Weight-Graded Connective DG Cartan Rigidity (Theorem 2):** If `Q = direct-sum_(w >= 0) Q^(w)` is a `Z_(>= 0)`-weight-graded smooth proper connective (`H_(< 0)(Q) = 0`) dg `k`-algebra, then its weight-graded reduced Euler matrix `chi_t(Q) in M_m(Z[t])` is invertible in `M_m(Z[t, t^(-1)])` with constant determinant `det(chi_t(Q)) = det(chi(Q^(0)))`, forcing
   ```text
   det(chi(Q)) = det(chi(Q^(0))).
   ```
3. **Formal Connective DG Characterization & Rigidity (Theorem 3):** If `Q` is a **formal** connective proper dg `k`-algebra, so `Q ~ A = direct-sum_(p >= 0) H_p(Q)` (`d = 0`), then:
   - `Q` smooth `=>` BOTH the ordinary `Z_(>= 0)`-graded finite-dimensional algebra `A` and its degree-`0` subalgebra `H_0(Q) = A_0` have **finite global dimension** (`gldim(A_0) <= gldim(A) < infinity`), `C_A(t) in GL_m(Z[t])`, and
     ```text
     det(chi(Q)) = det(C_A(-1)) = det(C(H_0(Q))) = det(C(A)).
     ```
   - Conversely, if `A_0 / J(A_0)` is separable over `k` and `gldim(A) < infinity`, then `Q` is smooth.
4. **Formal & Tor-Vanishing Corner Rigidity + All-Characteristic Corner `HH_*` Vanishing (Theorems 4 & 5):**
   - For any finite-dimensional `k`-algebra `R` with `gldim(R) < infinity` and any idempotent `e in R` with `gldim(e R e) < infinity`, put `A = e R e`, `f = 1 - e`, and `Q = R /^L R e R`. Whenever `Q` is **formal**—in particular, whenever `Tor_k^A(R e, e R) = 0` for all `k >= 1` (e.g., `e R in proj(A)` or `R e in proj(A^op)`) AND the Hochschild obstruction class `[m_3] in HH^3(R / R e R, ker(R e tensor_A e R -> R e R))` vanishes (automatically true if `R / R e R` has separable semisimple quotient and `gldim(R / R e R) <= 2`, including semisimple or hereditary `R / R e R`, or if `R e R` is a homological ideal)—we have **`gldim(R / R e R) < infinity`** and
     ```text
     det C(e R e) = det C(R) / det C(R / R e R).
     ```
     Hence `det C(e R e) = det C(R)` whenever `R / R e R` satisfies CDC (e.g., semisimple, hereditary, `gldim <= 2`, positively graded, monomial, or small rank).
   - If `R / J(R)` is separable over `k` (e.g., split-basic or `k` perfect) and `gldim(R), gldim(A) < infinity`, then `HH_n(R) = HH_n(A) = 0` for all `n != 0` in **arbitrary characteristic**, so Keller's localization sequence forces **`HH_n(Q) = 0` for all `n != 0`** and **`HH_0(Q) = HH_0(R / R e R) ~= HH_0(f (R / J(R)) f)`**, forcing `J(R / R e R) <= [R / R e R, R / R e R]` (so `R / R e R` is loopless when split-basic).

---

## 1. Weight-Graded Smoothness Descent and Cartan Rigidity

### Theorem 1 (Weight-graded smoothness descent)

Let `k` be an arbitrary field and `Q = direct-sum_(w >= 0) Q^(w)` a `Z_(>= 0)`-weight-graded dg `k`-algebra (meaning `Q^(u) * Q^(v) <= Q^(u + v)`, `1 in Q^(0)`, and `d_Q(Q^(w)) <= Q^(w)`). If `Q` is smooth (`Q in Perf(Q^e)`), then the weight-`0` dg subalgebra `Q^(0)` is smooth (`Q^(0) in Perf((Q^(0))^e)`).

*Proof.* Because `Q^(> 0) = direct-sum_(w >= 1) Q^(w)` is a two-sided dg ideal of `Q`, the projection `pi: Q -> Q^(0)` is a dg algebra homomorphism with section `iota: Q^(0) >-> Q`. Base-changing `Q in Perf(Q^e)` along `pi^e: Q^e -> (Q^(0))^e` yields
```text
M := Q^(0) tensor_Q^L Q tensor_Q^L Q^(0) ~= Q^(0) tensor_Q^L Q^(0) in Perf((Q^(0))^e).
```
Represent `M` by the two-sided bar complex `B(Q^(0), Q, Q^(0)) = direct-sum_(r >= 0) Q^(0) tensor_k Q[1]^(tensor r) tensor_k Q^(0)`. Since `(Q^(0))^e` sits purely in weight `0` and the bar differential preserves total `w`-weight, `B(Q^(0), Q, Q^(0))` splits as a direct sum of dg `(Q^(0))^e`-modules
```text
M = direct-sum_(w >= 0) M^(w)   in D((Q^(0))^e).
```
Because `Q` has no negative weights (`Q^(< 0) = 0`), the weight-`0` direct summand `M^(0)` is literally `B(Q^(0), Q^(0), Q^(0)) ~= Q^(0)`. Since `Perf((Q^(0))^e)` is closed under direct summands, `Q^(0) in Perf((Q^(0))^e)`. `QED`

### Lemma 1 (Graded compactness equivalence)

Let `A = direct-sum_(w in Z) A^(w)` be any `Z`-weight-graded dg `k`-algebra, `D^gr(A)` the derived category of `Z`-weight-graded dg right `A`-modules, and `U: D^gr(A) -> D(A)` the forgetful functor. Then `X in D^gr(A)` is compact in `D^gr(A)` if and only if `U(X)` is compact in `D(A)`.

*Proof.* Let `P -> X` be a `Z`-graded semi-free resolution of `X` in `D^gr(A)`; then `U(P) -> U(X)` is a semi-free resolution in `D(A)`. For any `Y in D^gr(A)`, every right `A`-linear homogeneous-in-homological-degree map `P -> Y` decomposes uniquely into its `w`-homogeneous components inside the direct product `prod_(d in Z) Hom_(A, gr)(P, Y(-d))`. Since cohomology commutes with arbitrary products,
```text
Hom_(D(A))(U(X), U(Y)) ~= prod_(d in Z) Hom_(D^gr(A))(X, Y(-d)).
```
For any family `{Y_alpha}` in `D^gr(A)`, consider the natural composite
```text
direct-sum_alpha prod_d Hom_(D^gr(A))(X, Y_alpha(-d))
  -> prod_d direct-sum_alpha Hom_(D^gr(A))(X, Y_alpha(-d))
  -> prod_d Hom_(D^gr(A))(X, (direct-sum_alpha Y_alpha)(-d)).
```
If `U(X)` is compact in `D(A)`, this composite is an isomorphism. Restricting to and projecting onto the `d = 0` factor shows that `direct-sum_alpha Hom_(D^gr(A))(X, Y_alpha) -> Hom_(D^gr(A))(X, direct-sum_alpha Y_alpha)` is both injective and surjective, so `X` is compact in `D^gr(A)`. Conversely, if `X` is compact in `D^gr(A)` then `X` lies in the thick subcategory generated by `{A(-d) : d in Z}`, so `U(X)` lies in the thick subcategory generated by `A`, hence is compact in `D(A)`. `QED`

### Theorem 2 (Weight-graded connective dg Cartan rigidity)

Let `Q = direct-sum_(w >= 0) Q^(w)` be a `Z_(>= 0)`-weight-graded smooth proper connective (`H_(< 0)(Q) = 0`) dg `k`-algebra. Let `S_1, ..., S_m` be the isomorphism classes of simple right `H_0(Q)`-modules (which coincide with the simple right `H_0(Q^(0))`-modules, since `H_0(Q^(> 0))` is a nilpotent ideal of the finite-dimensional algebra `H_0(Q)`), put `D_j = End_(H_0(Q))(S_j)` and `d_j = dim_k D_j`, and let `Q ~= direct-sum_(i = 1)^m P_i^(a_i)` be the Krull-Schmidt decomposition in `D^gr(Q)` lifted from primitive orthogonal idempotents of the finite-dimensional algebra `End_(D^gr(Q))(Q) = H_0(Q^(0))`. Define the weight-graded reduced Euler matrix `chi_t(Q) in M_m(Z[t])` by
```text
(chi_t(Q))_(ij) := sum_(p >= 0, w >= 0) (-1)^p [H_p(P_i)^(w) : S_j] t^w
                 = (1 / d_j) sum_(w >= 0) chi(RHom_(D^gr(Q))(P_j, P_i(-w))) t^w,
```
so `chi_1(Q) = chi(Q)` and `chi_0(Q) = chi(Q^(0))`. Then `chi_t(Q) in GL_m(Z[t, t^(-1)])` has constant determinant:
```text
det(chi_t(Q)) = det(chi(Q^(0))) in {+1, -1},   and in particular   det(chi(Q)) = det(chi(Q^(0))).
```

*Proof.* Replacing `Q` by its good truncation `tau_(>= 0) Q` (which preserves the `w`-grading because `d_Q` preserves `w`), we may assume `Q_p = 0` for `p < 0`. Because `Q` is smooth and proper, every `X in D^b_fd(Q)` lies in `Perf(Q)` (write `X ~= X tensor_Q^L Q` and note `Q in Perf(Q^e)` and `dim_k H^*(X) < infinity`). In particular, viewing each `S_r` in homological degree `0` and weight `0` via `Q -> Q^(0) -> H_0(Q^(0)) -> S_r`, we have `U(S_r) in Perf(Q)`, hence `S_r in Perf^gr(Q)` by Lemma 1.

Therefore `RHom_(D(Q))(U(S_j), U(S_r)) ~= prod_(d in Z) RHom_(D^gr(Q))(S_j, S_r(-d))` has finite-dimensional total cohomology, so only finitely many `d in Z` contribute and
```text
(E_t)_(jr) := (1 / d_r) sum_(d in Z) chi(RHom_(D^gr(Q))(S_j, S_r(-d))) t^d in Z[t, t^(-1)]
```
is a well-defined Laurent polynomial. Define the additive functional `phi_r: K_0(D^b_fd(Q_gr)) -> Z[t, t^(-1)]` by `phi_r([X]) = (1 / d_r) sum_(d in Z) chi(RHom_(D^gr(Q))(X, S_r(-d))) t^d`. With `t` acting on `K_0` by `t [X] = [X(-1)]` (where `(X(-1))^(w) = X^(w - 1)`), we have `phi_r([X(-1)]) = t * phi_r([X])`.

Since `Q` is proper and connective, each `P_i` has finite-dimensional total homology supported in `w >= 0`; filtering `P_i` by homological degree, weight, and Jordan-Holder series over `H_0(Q^(0))` gives in `K_0(D^b_fd(Q_gr))`:
```text
[P_i] = sum_(j = 1)^m (chi_t(Q))_(ij) [S_j].
```
Applying `phi_r` yields `phi_r([P_i]) = delta_(ir)` (as `RHom_(D^gr(Q))(Q, S_r(-d)) = S_r(-d)` is concentrated in homological degree `0` and weight `d = 0`), while `phi_r([S_j]) = (E_t)_(jr)`. Hence
```text
chi_t(Q) * E_t = I_m   in M_m(Z[t, t^(-1)]).
```
Consequently `det(chi_t(Q)) in Z[t] intersect Z[t, t^(-1)]^x = {eps * t^k : eps in {+1, -1}, k >= 0}`. By Theorem 1, `Q^(0)` is smooth (and proper and connective), so applying the same argument at `w = 0` shows `chi_0(Q) = chi(Q^(0)) in GL_m(Z)`, whence `det(chi_0(Q)) = det(chi(Q^(0))) in {+1, -1}` is nonzero. Evaluating `det(chi_t(Q)) = eps * t^k` at `t = 0` forces `k = 0` and `eps = det(chi(Q^(0)))`. Evaluating at `t = 1` gives `det(chi(Q)) = det(chi(Q^(0)))`. `QED`

---

## 2. Formal Connective DG Characterization and Rigidity

### Theorem 3 (Formal connective dg smoothness <=> finite global dimension)

Let `k` be an arbitrary field and `Q` a **formal** connective proper dg `k`-algebra, so `Q` is quasi-isomorphic to the `Z_(>= 0)`-graded finite-dimensional algebra `A = direct-sum_(p >= 0) H_p(Q)` with zero differential (`H_p(Q)` in homological degree `p`).

1. If `Q` is smooth, then BOTH `A` (viewed as an ordinary `Z_(>= 0)`-graded finite-dimensional algebra) and its degree-`0` subalgebra `A_0 = H_0(Q)` have **finite global dimension**, with `gldim(A_0) <= gldim(A) < infinity`; the graded Cartan matrix `C_A(t) = sum_(p >= 0) [A_p] t^p` lies in `GL_m(Z[t])`; and
   ```text
   det(chi(Q)) = det(C_A(-1)) = det(C(H_0(Q))) = det(C(A)).
   ```
2. Conversely, if `A_0 / J(A_0)` is separable over `k` and `gldim(A) < infinity`, then `Q` is smooth.

*Proof.*
(1) Equip `A` with the `Z_(>= 0)`-weight grading `w(A_p) = p` (so `A^(0) = A_0 = H_0(Q)`). By Theorem 2, `A_0` is smooth and `det(chi(Q)) = det(chi(A_0)) = det(C(A_0))`. To obtain the stronger statement `gldim(A) < infinity` and `C_A(t) in GL_m(Z[t])`, let `S_i` be a simple right `A_0`-module (placed in weight `0`) and let `... -> P_2 -> P_1 -> P_0 -> S_i -> 0` be a minimal graded projective resolution of `S_i` in `GrMod(A)`, with `P_r = direct-sum_alpha e_(j_(r, alpha)) A(-w_(r, alpha))` and `im(d_r) <= J_A P_(r - 1)` (where `J_A = J(A_0) + A_(> 0)`). Since `A` is non-negatively graded and `S_i` sits in weight `0`, every `w_(r, alpha) >= 0`.

Totalize `P_.` into a dg right `A`-module `T = Tot(P_.)`: as a graded right `A`-module, `T = direct-sum_(r >= 0) P_r[r]`, where an element `x in (P_r)_d` has total homological degree `r + d`, and the differential is `d_T = d_r: P_r -> P_(r - 1)`. Because `d_A = 0`, the right dg Leibniz rule `d_T(x * a) = d_T(x) * a + (-1)^(|x|) x * d_A(a)` reduces to ordinary right `A`-linearity `d_T(x * a) = d_T(x) * a`. Filtering `T` by `F_p T = direct-sum_(r <= p) P_r[r]` shows `T` is semi-free (hence K-projective), and for each weight `d >= 0` the `d`-th weight strand `(P_.)_d -> (S_i)_d` is exact in `r > 0` with `H_0 = (S_i)_d`, so `T -> S_i` is a quasi-isomorphism.

Because `im(d_r) <= J_A P_(r - 1)` and `S_j * J_A = 0`, the differential on `Hom_(A_dg)(T, S_j)` is identically zero, giving
```text
dim_k Ext^n_(D(A_dg))(S_i, S_j) = sum_(r + w = n) dim_k Ext^r_(GrMod(A))(S_i, S_j(-w)).
```
Since `Q` is smooth and proper, `S_i in Perf(Q)`, so there exists `N` such that `Ext^n_(D(A_dg))(S_i, S_j) = 0` for all `n > N` and all `i, j`. Because `r >= 0` and `w >= 0`, this forces `Ext^r_(GrMod(A))(S_i, S_j(-w)) = 0` whenever `r + w > N`. In particular `gldim(A) = gldim(GrMod(A)) <= N < infinity`, and taking the `w = 0` strand gives `gldim(A_0) <= N < infinity`. The inverse of `C_A(t)` has `(i, j)`-entry `(1 / d_j) sum_(r, w) (-1)^r dim_k Ext^r_(GrMod(A))(S_i, S_j(-w)) t^w in Z[t]`, so `C_A(t) in GL_m(Z[t])`, forcing `det(C_A(t)) = det(C_A(0)) = det(C(A_0))` identically in `t`. Evaluating at `t = -1` and `t = +1` yields `det(chi(Q)) = det(C_A(-1)) = det(C(A_0)) = det(C_A(1)) = det(C(A))`.

(2) If `A_0 / J(A_0)` is separable and `gldim(A) = d < infinity`, then `A` has finite projective dimension `d` in `GrMod(A^e)` (where `A^e` is the graded enveloping algebra with Koszul signs; its graded Jacobson radical quotient `(A_0 / J(A_0))^e` is semisimple by separability, and every graded `A^e`-module has projective dimension `<= gldim(A) = d`—equivalently, `A` has a finite minimal graded `A^e`-projective resolution `Q_. -> A` of length `<= d`). Totalizing `Q_.` gives a finite semi-free resolution of `A` in `D(A_dg^e)`, proving `A_dg in Perf(A_dg^e)`. `QED`

---

## 3. Formal & Tor-Vanishing Corner Rigidity and All-Characteristic `HH_*` Vanishing

### Theorem 4 (Formal and Tor-vanishing corner rigidity — arbitrary codimension)

Let `k` be an arbitrary field, `R` a finite-dimensional `k`-algebra with `gldim(R) < infinity`, and `e in R` an idempotent such that `A = e R e` has `gldim(A) < infinity`. Put `f = 1 - e` and let `Q = R /^L R e R` be the connective dg localization quotient (`Perf(A) -> Perf(R) -> Perf(Q)`).

1. `Q` is smooth, proper, and connective, with `H_0(Q) = R / R e R`, `H_1(Q) = ker(R e tensor_A e R -> R e R)`, `H_p(Q) = Tor_(p - 1)^A(R e, e R)` for `p >= 2`, and reduced Euler determinant
   ```text
   det(chi(Q)) = det C(R) / det C(A).
   ```
2. If `Q` admits any `Z_(>= 0)`-weight grading `Q = direct-sum_(w >= 0) Q^(w)`, then `Q^(0)` is smooth and `det C(A) = det C(R) / det(chi(Q^(0)))`.
3. If `Q` is **formal**, then `gldim(R / R e R) < infinity` and
   ```text
   det C(A) = det C(R) / det C(R / R e R).
   ```
4. Suppose `Tor_k^A(R e, e R) = 0` for all `k >= 1` (for instance, `e R in proj(A)` or `R e in proj(A^op)`). Put `B = R / R e R` and `M = ker(R e tensor_A e R -> R e R)`. Then `H_(>= 2)(Q) = 0`, and `Q` is formal if and only if its Kadeishvili `A_infinity` obstruction class `[m_3] in HH^3(B, M)` vanishes. In particular, whenever `HH^3(B, M) = 0` (e.g., `B / J(B)` is separable over `k` and `gldim(B) <= 2`, including semisimple or hereditary `B`, or `M = 0`, i.e., `R e R` is a homological ideal), `gldim(B) < infinity` and `det C(A) = det C(R) / det C(B)`.

*Proof.*
(1) Since `gldim(R) < infinity` and `gldim(A) < infinity`, `(-) tensor_A^L e R: Perf(A) -> Perf(R)` is fully faithful with finite-dimensional Hom spaces, and `Q` is the compact generator of the Verdier quotient `Perf(R) / Perf(A)`, hence smooth and proper. The localization triangle `R e tensor_A^L e R -> R -> Q` computes `H_*(Q)` immediately. Taking `e_i (-) e_j` (`i, j in f`) and dividing Euler characteristics by `d_j = dim_k End_(R)(S_j)` gives the Schur complement identity
```text
chi(Q) = C_(ff) - C_(fe) C_(ee)^(-1) C_(ef),
```
whose determinant is `det C(R) / det C(A)`.

(2)-(3) Immediate from Theorems 2 and 3(1).

(4) When `Tor_(>= 1)^A(R e, e R) = 0`, `H_*(Q) = B + M[1]` is concentrated in homological degrees `{0, 1}`. On a minimal `A_infinity`-model `(B + M[1], m_2, m_3, ...)`, an operation `m_k` (`k >= 3`) has homological degree `k - 2`; on `r` inputs from `M[1]` and `k - r` inputs from `B`, its output lies in homological degree `r + k - 2 <= 1`, forcing `k = 3, r = 0`. Thus `m_k = 0` for all `k >= 4`, `m_3` vanishes on `M[1]`, and the `A_infinity` Stasheff identity reduces exactly to the Hochschild 3-cocycle condition `delta(m_3) = 0`, defining `[m_3] in HH^3(B, M)`. If `m_3 = -delta(h_2)` for a Hochschild 2-cochain `h_2: B tensor_k B -> M`, then `f = (id, h_2, 0, ...)` is an `A_infinity`-isomorphism `(B + M[1], m_2, 0) -> (B + M[1], m_2, m_3)` (all terms of arity `>= 4` vanish because `M * M = 0` in `H_2(Q) = 0` and `m_3` vanishes on `M[1]`). Conversely, any `A_infinity`-quasi-isomorphism with `f_1 = id` gives `m_3 = -delta(f_2)`. Finally, if `B / J(B)` is separable over `k` and `gldim(B) <= 2`, then `pdim_(B^e)(B) = gldim(B) <= 2`, so `HH^3(B, M) = Ext^3_(B^e)(B, M) = 0`. `QED`

### Corollary 4.1 (Endomorphism algebra extension rigidity)

Let `Lambda` be any finite-dimensional `k`-algebra, `M, N in mod(Lambda)` finite-dimensional modules such that BOTH `A = End_Lambda(M)` and `R = End_Lambda(M direct-sum N)` have finite global dimension. If either `Hom_Lambda(M, N) in proj(A)` or `Hom_Lambda(N, M) in proj(A^op)`, and the quotient `B = End_Lambda(N) / [add(M)]` satisfies `HH^3(B, H_1(Q)) = 0` (in particular, if `B` is semisimple or has separable `B / J(B)` and `gldim(B) <= 2`), then `det C(End_Lambda(M direct-sum N)) = det C(End_Lambda(M)) * det C(B)`. If in addition `B` satisfies CDC (e.g., `B` is semisimple or `gldim(B) <= 2` and `B` is positively graded/monomial/small-rank), then `det C(End_Lambda(M direct-sum N)) = det C(End_Lambda(M))`.

*Proof.* Apply Theorem 4(4) to `R = End_Lambda(M direct-sum N)` and the idempotent `e = id_M`, noting `e R e = A`, `e R = Hom_Lambda(M, M direct-sum N) = A direct-sum Hom_Lambda(M, N)`, `R e = A direct-sum Hom_Lambda(N, M)`, and `R / R e R = End_Lambda(N) / [add(M)]`. `QED`

### Theorem 5 (All-characteristic `HH_*` vanishing for finite-`gldim` algebras and corners)

Let `k` be an arbitrary field (arbitrary characteristic).

1. Let `Lambda` be any finite-dimensional `k`-algebra of finite global dimension such that `E = Lambda / J(Lambda)` is separable over `k` (e.g., split-basic or `k` perfect). Then
   ```text
   HH_n(Lambda) = 0   for all n != 0,     and     HH_0(Lambda) ~= HH_0(E) = E / [E, E].
   ```
2. Let `R` be a finite-dimensional `k`-algebra with `R / J(R)` separable and `gldim(R) < infinity`, and let `e in R` be an idempotent such that `A = e R e` has `gldim(A) < infinity`. Put `f = 1 - e` and `Q = R /^L R e R`. Then
   ```text
   HH_n(Q) = 0   for all n != 0,     and     HH_0(Q) = HH_0(R / R e R) ~= HH_0(f (R / J(R)) f).
   ```
   In particular, `J(R / R e R) <= [R / R e R, R / R e R]`; when `R` is split-basic, `R / R e R` has no loops in its quiver.

*Proof.*
(1) Since `Lambda` is an ordinary algebra in homological degree `0`, `HH_n(Lambda) = 0` for all `n < 0`. Because `gldim(Lambda) < infinity`, `E = Lambda / J(Lambda)` is a compact generator of `D(Lambda)`, so `Lambda` is derived Morita equivalent to the dg algebra `B = RHom_Lambda(E, E)`. Using a minimal injective resolution `I^.` of `E` (or Kadeishvili's minimal `A_infinity`-model `Ext^*_Lambda(E, E)` over the separable algebra `E`), `B` is quasi-isomorphic to a dg (or `A_infinity`) algebra over `E` concentrated in non-positive homological degrees (`B_0 = E`, `B_(> 0) = 0`, `B_(-p)` for `p >= 1`). By Keller's derived invariance of Hochschild homology (valid over any field `k` of arbitrary characteristic) and separability of `E`, `HH_*(Lambda) ~= HH_*(B) ~= HH_*^E(B)` is computed by the normalized `E`-relative bar complex `C_*^E(B)`. Every normalized chain `b_0 tensor_E b_1 tensor_E ... tensor_E b_r` (`b_1, ..., b_r in ker(B -> E)`) has total homological degree
```text
|b_0| + sum_(i = 1)^r (|b_i| + 1) <= 0 + sum_(i = 1)^r (-1 + 1) = 0,
```
so `HH_n(B) = 0` for all `n > 0`. In degree `0`, Lenzing's theorem (additivity of the Hattori-Stallings trace on short exact sequences in `mod(Lambda)` when `gldim(Lambda) < infinity`, valid in arbitrary characteristic) gives `J(Lambda) <= [Lambda, Lambda]`, hence `HH_0(Lambda) = Lambda / [Lambda, Lambda] ~= E / [E, E]`.

(2) Since `E_R = R / J(R)` is separable, `E_A = e E_R e = A / J(A)` is also separable, and `e |-> e` induces a split injection `HH_0(A) ~= HH_0(E_A) >-> HH_0(E_R) ~= HH_0(R)` with cokernel `HH_0(f E_R f)`. Applying Keller's localization long exact sequence in Hochschild homology (valid in arbitrary characteristic) to `Perf(A) -> Perf(R) -> Perf(Q)` together with `HH_n(A) = HH_n(R) = 0` for all `n != 0` gives `HH_n(Q) = 0` for all `n != 0` and `HH_0(Q) ~= HH_0(f E_R f)`. Since `Q` is connective, `HH_0(Q) = H_0(Q) / [H_0(Q), H_0(Q)] = HH_0(R / R e R)`, forcing `J(R / R e R) <= [R / R e R, R / R e R]`. When `R` is split-basic, `e_v [B, B] e_v <= e_v J(B)^2 e_v` for every vertex `v`, so `R / R e R` has no loops. `QED`

---

## 4. Relevance to CDC

1. **Structural barrier for corner counterexamples:** Any counterexample `A = e R e` obtained as a finite-`gldim` corner of a positive-determinant finite-`gldim` algebra `R` (such as an Auslander or quasi-hereditary ADR algebra) MUST have a **non-formal** derived quotient `Q = R /^L R e R` that admits **no** `Z_(>= 0)`-weight grading reducing to a CDC-positive `Q^(0)`, while simultaneously satisfying `HH_n(Q) = 0` for all `n != 0` and `J(R / R e R) <= [R / R e R, R / R e R]`.
2. **Unification and generalization of Claim 271:** Theorem 4(4) extends codimension-1 corner rigidity to arbitrary codimension whenever `Tor_(>= 1)^A(R e, e R) = 0` and `[m_3] = 0 in HH^3(R / R e R, H_1(Q))`.
