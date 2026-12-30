# Cartan determinant one for all finite-global-dimension endomorphism algebras over tame hereditary, tame concealed, domestic/tubular canonical, and tubular algebras

Date: 2026-11-21
Author: antigravity
Status: proved/agent, unaudited

## Summary

Extending `cartan-determinant-proof:52` and Claim 76 (which closed `End_H(M)` over representation-finite hosts) into the **representation-infinite tame** regime, we prove:

1. **Arbitrary-field tame hereditary endomorphism theorem:** Let `k` be **any field** (no algebraic closure, splitness, or characteristic assumption), let `Lambda` be any finite-dimensional **tame hereditary** `k`-algebra (or any finite product of representation-finite and tame hereditary `k`-algebras), and let `M` be **any** finite-dimensional `Lambda`-module. If `A = End_Lambda(M)` has finite global dimension, then **`det C(A) = +1`**.
2. **Directed families of standard components (algebraically closed fields):** Over an algebraically closed field `k`, let `Lambda` be any finite-dimensional `k`-algebra whose indecomposable modules partition into a partially ordered family `{C_alpha}_(alpha in I)` such that `Hom_Lambda(C_beta, C_alpha) = 0` unless `alpha <= beta`, and each `C_alpha` is either a directed subcategory (no cycles of nonzero non-isomorphisms) or a standard Auslander–Reiten component (`ind(C_alpha) ~= k(C_alpha)` as `k`-categories). Then for **every** finite-dimensional `Lambda`-module `M`, `gldim End_Lambda(M) < infinity => det C(End_Lambda(M)) = +1`.
3. **Tame concealed, canonical, and tubular endomorphism corollary:** In particular, over any algebraically closed field `k`, **every** finite-global-dimension endomorphism algebra `End_Lambda(M)` over any **tame hereditary, tame concealed, domestic or tubular canonical, or tubular** algebra `Lambda` has **`det C(End_Lambda(M)) = +1`**.

Consequently, any counterexample to CDC realized as `End_Lambda(M)` over a hereditary (or concealed/tubular) host requires a **wild** host (such as the 3-Kronecker algebra `K_3` or `k<x, y>`, cf. `cartan-determinant-proof:14`).

---

## 1. Triangular-Matrix Reduction

### Lemma 1.1 (Block-triangular global dimension and Cartan determinant)

Let `A` be a finite-dimensional Artin algebra with orthogonal idempotents `1 = e_1 + ... + e_m` such that `e_i A e_j = 0` whenever `i > j`. Set `A_i = e_i A e_i`. If `gldim(A) < infinity`, then `gldim(A_i) <= gldim(A) < infinity` for every `i = 1, ..., m`, and
```text
det C(A) = prod_(i=1)^m det C(A_i).
```

*Proof.* By induction on `m`, it suffices to check `m = 2`, where `A = [[R, X], [0, S]]` (`R = e_1 A e_1`, `S = e_2 A e_2`, `X = e_1 A e_2`).
- Every left `A`-module is a triple `(U, V, phi : X tensor_S V -> U)`. The indecomposable projective left `A`-modules are `(P, 0, 0)` (`P in ind(proj R)`) and `(X tensor_S Q, Q, id)` (`Q in ind(proj S)`).
- For any left `R`-module `U`, every projective cover of `(U, 0, 0)` has `V`-component `0`, so its minimal projective `A`-resolution stays in `(mod R, 0, 0)` and equals its minimal projective `R`-resolution; hence `pd_R(U) = pd_A(U, 0, 0) <= gldim(A)`, giving `gldim(R) <= gldim(A)`.
- For any left `S`-module `V`, applying the exact `V`-coordinate functor `e_2 (-)` to a minimal projective `A`-resolution of `(0, V, 0)` sends `(P, 0, 0) |-> 0` and `(X tensor_S Q, Q, id) |-> Q`, producing a projective `S`-resolution of `V` of length `<= pd_A(0, V, 0)`; hence `gldim(S) <= gldim(A)`.
- Ordering simples by `R` then `S`, `C(A)` is block upper-triangular with diagonal blocks `C(R)` and `C(S)`, so `det C(A) = det C(R) det C(S)`. `QED`

---

## 2. Arbitrary-Field Tame Hereditary Theorem

### Theorem 2.1 (All-field tame hereditary endomorphism algebras)

Let `k` be an arbitrary field, `Lambda` a finite-dimensional tame hereditary `k`-algebra (or finite product of representation-finite and tame hereditary `k`-algebras), and `M` any finite-dimensional `Lambda`-module. If `A = End_Lambda(M)` has finite global dimension, then `det C(A) = +1`.

*Proof.* Replacing `M` by its basic direct sum preserves Morita equivalence (hence `gldim` and `det C`), and decomposing `Lambda` into connected blocks decomposes `End_Lambda(M)` into a direct product. If a block `Lambda_0` is representation-finite, then `End_(Lambda_0)(M_0)` is a corner of the Auslander algebra `Aus(Lambda_0)` (which has `gldim <= 2`), so `det C = +1` by Tang's Artin-algebra corner theorem (Claim 76).

Assume now that `Lambda` is connected and tame hereditary over `k`. By the Dlab–Ringel structure theorem for tame hereditary species over an arbitrary field (`Dlab–Ringel 1976`, Mem. AMS 173), every indecomposable finite-dimensional `Lambda`-module lies in one of:
- the preprojective component `P` (directed),
- the regular category `R = disjoint-union_(lambda) T_lambda`, a direct sum of pairwise Hom-orthogonal abelian uniserial categories (`Hom(T_lambda, T_mu) = 0` for `lambda != mu`), each a tube `T_lambda` of finite rank `p_lambda >= 1` whose simple objects `E_1, ..., E_(p_lambda)` form a cycle under `Ext^1` and whose indecomposable objects `E_j[l]` are uniquely determined by top `E_j` and regular length `l >= 1`,
- the preinjective component `I` (directed),

with `Hom_Lambda(I, R) = Hom_Lambda(I, P) = Hom_Lambda(R, P) = 0`.

Decompose basic `M = M_P direct-sum (direct-sum_(r=1)^t M_(lambda_r)) direct-sum M_I` with `M_P in add(P)`, `M_(lambda_r) in add(T_(lambda_r))` (`lambda_1, ..., lambda_t` distinct), and `M_I in add(I)`. Ordering the summands `M_I, M_(lambda_1), ..., M_(lambda_t), M_P` (noting that `End_Lambda(M)` acts by composition: if `Hom(X, Y) = 0` then `e_Y End(M) e_X = 0`), `A = End_Lambda(M)` is block upper-triangular with diagonal blocks `End_Lambda(M_I)`, `End_Lambda(M_(lambda_r))`, and `End_Lambda(M_P)`. By Lemma 1.1, each diagonal block has finite global dimension and `det C(A)` is the product of their Cartan determinants:
1. Because `P` and `I` are directed (no cycles of nonzero non-isomorphisms among indecomposables), `End_Lambda(M_P)` and `End_Lambda(M_I)` are directed Artin algebras; their Cartan matrices are upper-triangular with `1`s on the diagonal, so `det C = +1`.
2. Fix a tube `T = T_lambda` of rank `p`, and let `L = max{rl(X) : X in ind(add(M_lambda))}`. Let `T^(<=L)` be the full abelian subcategory of objects of `T` of Loewy length `<= L`. Every indecomposable `E_j[L]` (`1 <= j <= p`) is projective in `T^(<=L)` (any nonsplit extension of `E_j[L]` by a simple in `T` has regular length `L + 1 > L`), and `G_L = direct-sum_(j=1)^p E_j[L]` is a projective generator of `T^(<=L)`. Hence `T^(<=L) ~= mod(B_L)` where `B_L = End_T(G_L)^op` is a finite-dimensional `k`-algebra with only `p L` isomorphism classes of indecomposable modules (`{E_j[l] : 1 <= j <= p, 1 <= l <= L}`), i.e., `B_L` is **representation-finite**. Thus `End_Lambda(M_lambda) ~= End_(B_L)(M_lambda)` is a finite-global-dimension corner of the Auslander algebra `Aus(B_L)` (`gldim Aus(B_L) <= 2`), so **`det C(End_Lambda(M_lambda)) = +1`** by Tang's theorem (Claim 76).

Multiplying over all diagonal blocks gives `det C(A) = +1`. `QED`

---

## 3. Directed Families of Standard Components (Tame Concealed, Canonical, Tubular)

### Theorem 3.1 (Directed families of standard AR components)

Let `k` be an algebraically closed field and `Lambda` a finite-dimensional `k`-algebra whose indecomposable modules partition into a partially ordered family `{C_alpha}_(alpha in I)` such that `Hom_Lambda(C_beta, C_alpha) = 0` unless `alpha <= beta`, and each `C_alpha` is either a directed subcategory or a standard Auslander–Reiten component (`ind(C_alpha) ~= k(C_alpha)`, the mesh category of its translation quiver). Then for every finite-dimensional `Lambda`-module `M`,
```text
gldim End_Lambda(M) < infinity  ==>  det C(End_Lambda(M)) = +1.
```

*Proof.* Passing to a basic direct sum `M = direct-sum_(j=1)^s M_(alpha_j)` (`alpha_1, ..., alpha_s in I` distinct, linearly extended from the partial order on `I`), `A = End_Lambda(M)` is block upper-triangular with diagonal blocks `A_j = End_Lambda(M_(alpha_j))`. By Lemma 1.1, each `A_j` has finite global dimension and `det C(A) = prod_j det C(A_j)`.
- If `C_(alpha_j)` is directed, `A_j` is directed and `det C(A_j) = +1`.
- If `C_(alpha_j)` is a standard AR component (`ind(C_(alpha_j)) ~= k(C_(alpha_j))`), the mesh category `k(C_(alpha_j))` is naturally `N`-graded by path length in the AR quiver (every mesh relation is homogeneous of length `2`, and degree `0` consists solely of scalar multiples of identity morphisms). Therefore its finite-dimensional full endomorphism algebra `A_j = End_(k(C_(alpha_j)))(M_(alpha_j))` inherits a positive `N`-grading with semisimple degree-`0` part `k^(m_j)`. Since `gldim(A_j) < infinity`, Wilson's / Saorin's graded Cartan theorem gives `det C(A_j) = +1`. `QED`

### Corollary 3.2 (Tame concealed, domestic/tubular canonical, and tubular algebras)

Over any algebraically closed field `k`, if `Lambda` is a tame hereditary, tame concealed, domestic or tubular canonical, or tubular `k`-algebra, then every finite-dimensional `Lambda`-module `M` with `gldim End_Lambda(M) < infinity` satisfies `det C(End_Lambda(M)) = +1`.

*Proof.* By Ringel (1984, *Tame Algebras and Integral Quadratic Forms*, §§4–5), `mod(Lambda)` decomposes into a linearly ordered family of directed components (`P_0`, `I_infinity`) and separating tubular families of standard (uniserial, ray, or coray) tubes, so Theorem 3.1 applies directly. `QED`
