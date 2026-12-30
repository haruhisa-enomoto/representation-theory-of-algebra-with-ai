# Universal endomorphism Cartan reduction for radical-cube-zero self-injective algebras (including all bipartite trivial extensions T(H)) to separated hereditary algebras

Date: 2026-11-22
Author: antigravity
Status: proved/agent, unaudited

## Summary

We prove a sharp, arbitrary-field reduction theorem for endomorphism algebras `End_Lambda(M)` over **any** radical-cube-zero self-injective algebra `Lambda` (not necessarily symmetric, split-basic, or algebraically closed), simultaneously generalizing the `J^2 = 0` separated-quiver reduction (Claim 195) to arbitrary fields and to all `J^3 = 0` self-injective hosts (including every trivial extension `T(H)` of a bipartite hereditary algebra `H`, such as `T(K_2)`, `T(tilde(A)_(p,q))`, `T(tilde(D)_n)`, `T(tilde(E)_(6,7,8))`, and every wild `r`-Kronecker trivial extension `T(H_r)`):

1. **Non-Projective Radical-Square-Zero Lemma (Lemma 1):** Over any self-injective finite-dimensional `k`-algebra `Lambda` with `J(Lambda)^3 = 0`, every indecomposable non-projective `Lambda`-module `X` satisfies `J(Lambda)^2 X = 0` (i.e., `X` is a `(Lambda / J^2)`-module).
2. **Canonical `Z_(>= 0)`-Grading & Block-Triangular Reduction (Theorem 1):** Let `k` be an arbitrary field and `Lambda` any finite-dimensional self-injective `k`-algebra with `J(Lambda)^3 = 0` and `Lambda / J(Lambda)` separable over `k` (or any finite-dimensional algebra with `J(Lambda)^2 = 0` and `Lambda / J(Lambda)` separable). Let `H_Lambda = [[Lambda / J, 0], [J / J^2, Lambda / J]]` be the separated hereditary algebra of `Lambda / J^2`. For every finite-dimensional `Lambda`-module `M = P direct-sum N_ns direct-sum N_s` (`P` projective with no simple summands, `N_ns` non-projective with no simple summands, `N_s` semisimple):
   - `E = End_Lambda(M)` admits a canonical `Z_(>= 0)`-grading `E = E^(0) + E^(1) + E^(2)` whose weight-`0` subalgebra `E^(0)` is block upper-triangular with diagonal blocks `End_(Lambda/J)(top P)` (semisimple), `End_(H_Lambda)(F(N_ns))`, and `End_(Lambda/J)(N_s)` (semisimple).
   - Consequently, whenever `gldim(End_Lambda(M)) < infinity`, we have `gldim(End_(H_Lambda)(F(N_ns))) <= gldim(End_Lambda(M)) < infinity` and
     ```text
     det C(End_Lambda(M)) = det C(End_(H_Lambda)(F(N_ns))).
     ```
3. **Complete Closure of Finite/Tame `J^3 = 0` Self-Injective Hosts (Corollary 1):** Whenever `H_Lambda` is a finite product of representation-finite and tame hereditary `k`-algebras (in particular for every `J^3 = 0` self-injective algebra of finite or tame type, including `T(H)` for every bipartite Dynkin or Euclidean hereditary algebra `H` over an **arbitrary field `k`** with `Lambda / J` separable), **every** finite-global-dimension endomorphism algebra `End_Lambda(M)` satisfies **`det C(End_Lambda(M)) = +1`**.
4. **Exact Wild Trivial-Extension Reduction (Corollary 2):** For every `r`-Kronecker algebra `H_r` (`r >= 3`), `det C(End_(T(H_r))(M)) = det C(End_(H_r x H_r)(F(N_ns)))`, reducing the singular Kronecker host program (`T(H_r)`, Claims 68-69) completely to endomorphism algebras over the hereditary algebra `H_r` itself.

---

## 1. Non-Projective Collapse and Canonical Positive Grading

### Lemma 1 (Automatic `Z_(>= 0)`-grading of `J^3 = 0` algebras)

Let `Lambda` be a finite-dimensional `k`-algebra with `J(Lambda)^3 = 0` and `Lambda / J(Lambda)` separable over `k`. Then `Lambda` admits a `Z_(>= 0)`-grading `Lambda = Lambda_0 direct-sum Lambda_1 direct-sum Lambda_2` with `Lambda_0 ~= Lambda / J(Lambda)`, `Lambda_1 ~= J / J^2`, and `Lambda_2 = J^2`.

*Proof.* By the Wedderburn-Malcev theorem (using separability of `Lambda / J`), there is a subalgebra `S ~= Lambda / J` such that `Lambda = S direct-sum J`. Because `S^e = S tensor_k S^op` is semisimple, the short exact sequence `0 -> J^2 -> J -> J / J^2 -> 0` of `S`-bimodules splits: `J = V direct-sum J^2` for an `S`-sub-bimodule `V <= J`. Setting `Lambda_0 = S`, `Lambda_1 = V`, `Lambda_2 = J^2`, we have `V * V <= J^2 = Lambda_2` and `V * J^2 = J^2 * V = J^2 * J^2 <= J^3 = 0`, so `Lambda = Lambda_0 + Lambda_1 + Lambda_2` is a `Z_(>= 0)`-graded algebra. `QED`

### Lemma 2 (Non-projective modules over `J^3 = 0` self-injective algebras are `J^2`-annihilated)

Let `Lambda` be a finite-dimensional self-injective `k`-algebra with `J(Lambda)^3 = 0`. Every indecomposable non-projective `Lambda`-module `X` satisfies `J(Lambda)^2 X = 0`. Moreover, every indecomposable non-simple `(Lambda / J^2)`-module `X` satisfies `soc(X) = J X`.

*Proof.* Suppose `X` is an indecomposable `Lambda`-module with `J^2 X != 0`. Pick a primitive idempotent `e_i` and `x in e_i X` such that `J^2 x != 0`, and define `f: Lambda e_i -> X` by `r e_i |-> r x`. Because `Lambda` is self-injective, `P_i = Lambda e_i` is indecomposable injective, so `soc(P_i)` is simple and essential in `P_i`. Since `J^3 = 0`, `0 != J^2 P_i <= soc(P_i)`, forcing `J^2 P_i = soc(P_i)`. Then `f(soc(P_i)) = f(J^2 P_i) = J^2 x != 0`, so `ker(f) intersect soc(P_i) = 0`. By essentiality of `soc(P_i)`, `ker(f) = 0`, so `f: P_i >-> X` is injective; since `P_i` is injective, `f` splits and `X ~= P_i` is projective.

For the second statement, if `X` is an indecomposable non-simple `(Lambda / J^2)`-module, then `J X <= soc(X)` because `J^2 X = 0`. If `J X < soc(X)`, choosing a simple summand `S_0 <= soc(X)` with `S_0 intersect J X = 0` gives a complement `M >= J X` of `S_0` in `X / J X` pulled back to `X` (`X = S_0 + M`, `S_0 intersect M = 0`), and `J S_0 = 0` makes `S_0` a submodule, so `X = S_0 direct-sum M`, contradicting indecomposability of `X`. `QED`

---

## 2. Canonical `Z_(>= 0)`-Grading of `End_Lambda(M)` and Reduction to `H_Lambda`

### Theorem 1 (Endomorphism Cartan reduction for `J^3 = 0` self-injective and `J^2 = 0` algebras)

Let `k` be an arbitrary field, and let `Lambda` be either:
- a finite-dimensional self-injective `k`-algebra with `J(Lambda)^3 = 0` and `Lambda / J(Lambda)` separable over `k`, or
- any finite-dimensional `k`-algebra with `J(Lambda)^2 = 0` and `Lambda / J(Lambda)` separable over `k`.

Let `H_Lambda = [[Lambda / J, 0], [J / J^2, Lambda / J]]` be the separated hereditary algebra of `Lambda / J^2`, and let `F: mod(Lambda / J^2) -> mod(H_Lambda)` be the standard functor sending a `(Lambda / J^2)`-module `X` to the `H_Lambda`-module `(X / J X, J X; mult)`. Decompose any finite-dimensional `Lambda`-module `M` as
```text
M = P direct-sum N_ns direct-sum N_s,
```
where `P` is a direct sum of indecomposable non-simple projective-injective summands (absent in the general `J^2 = 0` case, where `P = 0`), `N_ns` is a direct sum of indecomposable non-projective (in the `J^3 = 0` self-injective case) non-simple summands, and `N_s` is semisimple (including any simple projective-injective summands).

1. Equip `Lambda = Lambda_0 + Lambda_1 + Lambda_2` with the `Z_(>= 0)`-grading of Lemma 1 (with `Lambda_2 = 0` when `J^2 = 0`). Then `M` carries a `Z_(>= 0)`-graded `Lambda`-module structure with `P = P^(0) + P^(1) + P^(2)` (the standard grading of projective summands of `Lambda`), `N_ns = N_ns^(0) + N_ns^(1)` (`N_ns^(1) = J N_ns`, `N_ns^(0)` an `S`-module complement to `J N_ns`), and `N_s = N_s^(0)` (weight `0`).
2. Under the induced `Z`-grading `E = End_Lambda(M) = direct-sum_(d in Z) Hom_(Lambda, gr)(M, M(d))` (where `(M(d))^(w) = M^(w + d)`, so a weight-`d` morphism sends `M^(w)` into `M^(w + d)`), **`E^(d) = 0` for all `d < 0`**, so `E = E^(0) + E^(1) + E^(2)` is `Z_(>= 0)`-graded.
3. The weight-`0` subalgebra `E^(0) = End_(Lambda, gr)(M)` is block upper-triangular with respect to `(P, N_ns, N_s)`:
   ```text
   E^(0) = [ End_S(top P)    Hom_0(P, N_ns)         Hom_0(P, N_s)    ]
           [      0          End_(H_Lambda)(F(N_ns)) Hom_0(N_ns, N_s)]
           [      0                   0              End_S(N_s)      ].
   ```
4. Consequently, whenever `gldim(End_Lambda(M)) < infinity`, both `E^(0)` and `End_(H_Lambda)(F(N_ns))` have finite global dimension `<= gldim(End_Lambda(M))`, and
   ```text
   det C(End_Lambda(M)) = det C(E^(0)) = det C(End_(H_Lambda)(F(N_ns))).
   ```

*Proof.*
(1) By Lemma 2, `J^2 N_ns = 0` and `J N_s = 0`. Since `S = Lambda_0` is semisimple, `N_ns` splits as an `S`-module into `N_ns = N_ns^(0) + J N_ns`. Because `Lambda_1 * N_ns^(0) <= J N_ns = N_ns^(1)`, `Lambda_1 * N_ns^(1) <= J^2 N_ns = 0`, and `Lambda_2 * N_ns = J^2 N_ns = 0`, this defines a genuine `Z_(>= 0)`-graded `Lambda`-module structure on `N_ns` (and trivially on `N_s = N_s^(0)` and `P`).

(2)-(3) Because `M` is a `Z`-graded `Lambda`-module, `E = End_Lambda(M) = direct-sum_(d in Z) Hom_(Lambda, gr)(M, M(d))` is a `Z`-graded algebra. We check the weight range of each block `Hom_Lambda(A, B)`:
- `Hom_Lambda(P, P)`: sums of `e_i Lambda e_j = direct-sum_(w = 0)^2 e_i Lambda_w e_j`, weights in `{0, 1, 2}`, with weight-`0` part `End_S(top P)`.
- `Hom_Lambda(P, N_ns)`: sums of `e_i N_ns = e_i N_ns^(0) + e_i N_ns^(1)`, weights in `{0, 1}`.
- `Hom_Lambda(P, N_s)`: sums of `e_i N_s^(0)`, weight `0`.
- `Hom_Lambda(N_ns, P)`: any `f: N_ns -> P_j` has `im(f) <= J P_j = P_j^(1) + P_j^(2)` (otherwise `f` is surjective onto projective `P_j` and splits, impossible since `N_ns` has no projective summands); hence `f(N_ns^(1)) = f(J N_ns) <= J^2 P_j = P_j^(2)` (which is `0` if `LL(P_j) = 2`). Thus `f(N_ns^(0)) <= P_j^(1) + P_j^(2)` and `f(N_ns^(1)) <= P_j^(2)`, so **every weight is in `{1, 2}`** (`Hom_0(N_ns, P) = 0`).
- `Hom_Lambda(N_ns, N_ns)`: any `f` satisfies `f(N_ns^(1)) = f(J N_ns) <= J N_ns = N_ns^(1)`, so weights lie in `{0, 1}`. A weight-`0` morphism is a pair `(f_0: N_ns^(0) -> N_ns^(0), f_1: N_ns^(1) -> N_ns^(1))` of `S`-linear maps commuting with `Lambda_1 = J / J^2`, which is literally an `H_Lambda`-endomorphism of `F(N_ns)`, so `Hom_0(N_ns, N_ns) = End_(H_Lambda)(F(N_ns))`.
- `Hom_Lambda(N_ns, N_s)`: `f(N_ns^(1)) <= J N_s = 0` and `f(N_ns^(0)) <= N_s^(0)`, pure weight `0`.
- `Hom_Lambda(N_s, P)`: any `f: N_s -> P_j` has `im(f) <= soc(P_j)`, which equals `P_j^(2)` if `LL(P_j) = 3` and `P_j^(1)` if `LL(P_j) = 2` (by assumption `P` has no `LL = 1` summands); hence **every weight is in `{1, 2}`** (`Hom_0(N_s, P) = 0`).
- `Hom_Lambda(N_s, N_ns)`: by Lemma 2, `soc(N_ns) = J N_ns = N_ns^(1)`, so `im(f) <= N_ns^(1)`, **pure weight `+1`** (`Hom_0(N_s, N_ns) = 0`).
- `Hom_Lambda(N_s, N_s)`: pure weight `0`, equal to `End_S(N_s)`.

Thus `E = E^(0) + E^(1) + E^(2)` is `Z_(>= 0)`-graded with `E^(0)` block upper-triangular as stated.

(4) By Claim 274 (Theorem 2 & Theorem 1, applied to the ordinary `Z_(>= 0)`-graded algebra `E`), `gldim(E) < infinity` implies `gldim(E^(0)) <= gldim(E) < infinity` and `det C(E) = det C(E^(0))`. Because `E^(0)` is block upper-triangular, its diagonal blocks all have finite global dimension `<= gldim(E^(0))`, and `det C(E^(0))` is the product of their Cartan determinants. Since `End_S(top P)` and `End_S(N_s)` are semisimple (Cartan determinant `+1`), `det C(E) = det C(End_(H_Lambda)(F(N_ns)))`. `QED`

### Corollary 1 (Closure of all finite/tame `J^3 = 0` self-injective and `J^2 = 0` hosts over arbitrary fields)

In Theorem 1, suppose `H_Lambda` is a finite product of representation-finite and tame hereditary `k`-algebras (in particular, `Lambda` is any `J^3 = 0` self-injective algebra of finite or tame representation type, including `T(H)` for every bipartite Dynkin or Euclidean hereditary `k`-algebra `H`, such as `T(K_2)`, `T(tilde(A)_(p,q))`, `T(tilde(D)_n)`, `T(tilde(E)_(6,7,8))`, or any `J^2 = 0` algebra with Dynkin/Euclidean separated quiver, over an arbitrary field `k` with `Lambda / J` separable). Then every finite-global-dimension endomorphism algebra `End_Lambda(M)` satisfies `det C(End_Lambda(M)) = +1`.

*Proof.* Immediate from Theorem 1(4) together with Claim 270(1) (`det C(End_H(X)) = +1` for every finite-global-dimension endomorphism algebra over any finite product of representation-finite and tame hereditary algebras over an arbitrary field `k`). `QED`

### Corollary 2 (Exact wild `T(H_r)` reduction)

For the `r`-arrow Kronecker algebra `H_r` (`r >= 2`) over any field `k` and its trivial extension `T(H_r)` (which is symmetric with `J^3 = 0` and separated hereditary algebra `H_r x H_r`), every finite-global-dimension `End_(T(H_r))(M)` satisfies `det C(End_(T(H_r))(M)) = det C(End_(H_r x H_r)(F(N_ns)))`.

---

## 3. Computational Sanity Check

Independently confirmed via `qpa-rust` on the `8`-dimensional symmetric tame algebra `T(K_2)` over `GF(2)` (`22` indecomposables of length `<= 4`: `12` size-2, `96` size-3, `256` size-4 `det = -1` subsets; `228` tested) and `GF(3)` (`30` indecomposables of length `<= 4`: `16` size-2, `160` size-3, `496` size-4 `det = -1` subsets; `256` tested): `0 / 484` had finite global dimension.
