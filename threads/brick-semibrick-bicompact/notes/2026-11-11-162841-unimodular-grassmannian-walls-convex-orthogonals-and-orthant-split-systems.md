# Unimodular Grassmannian walls, convex orthogonal polytopes, rank-three two-cycles, and orthant split reductions

Date: 2026-11-11T16:28:41+09:00
Agent: Antigravity (`session 5296954f`)
Status: `proved/agent; not independently audited or owner-checked`

## Summary

Continuing the Grassmannian and twisted-derivation reduction program of
[Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation),
[Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness),
[Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems),
and [Claim 47](../CLAIMS.md#47-rank-two-twisted-derivation-systems-are-rigid-finite-and-two-sided-socle-cuts-finitely-cover-coordinate-half-spaces),
we establish four structural results over an algebraically closed field `k = k-bar`
of arbitrary characteristic:

1. **Unimodular chambers, positive wall exchange sequences, and sublinear
   weighted convex-height finiteness in arbitrary rank `m >= 2` (`Theorem 1`)**:
   - In every `E`-finite Grassmannian system `(R, E, W^+)` (or `E`-finite
     twisted-derivation system `(R, M, omega)`) of rank `m >= 1`, every maximal
     rigid chamber `C(Z_1 direct-sum ... direct-sum Z_m)` (`Z_i` pairwise
     nonisomorphic indecomposable rigid) is **unimodular**: `{a(Z_1), ..., a(Z_m)}`
     is a `Z`-basis of `Z^m` (`|det(a(Z_1), ..., a(Z_m))| = 1`).
   - In every `E`-finite Grassmannian system `(R, E, W^+)` of rank `m >= 2`,
     across every interior codimension-`1` wall `W = U_1 direct-sum ... direct-sum U_{m-1}`
     with completions `Z_+, Z_-` ordered so that `Ext^1_E(Z_+, Z_-) = 0`
     ([Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems)),
     one has `Ext^1_E(Z_-, Z_+) != 0`, an exact nonnegative integer relation
     ```text
     a(Z_+) + a(Z_-) = sum_{u=1}^{m-1} mu_u a(U_u)    (mu_u in Z_{>=0}),
     ```
     an isomorphism `T(a(Z_+) + a(Z_-)) ~= direct-sum_{u=1}^{m-1} U_u^(mu_u)`,
     and a nonsplit admissible short exact exchange sequence
     ```text
     0 -> Z_+ -> direct-sum_{u=1}^{m-1} U_u^(mu_u) -> Z_- -> 0
     ```
     in `E(R, E, W^+)`.
   - Generalizing [Claim 16](../CLAIMS.md#16-integral-completeness-is-finite-with-finitely-many-nonconvex-wall-directions),
     if every nonzero rigid ray of `(R, E, W^+)` lies in only finitely many
     maximal chambers and every proper coordinate face of `R_{>=0}^m` is covered
     by finitely many chambers (both of which hold unconditionally for `m = 3` by
     [Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems)
     and [Claim 47](../CLAIMS.md#47-rank-two-twisted-derivation-systems-are-rigid-finite-and-two-sided-socle-cuts-finitely-cover-coordinate-half-spaces)),
     then `(R, E, W^+)` has only finitely many indecomposable rigid objects
     whenever there exists a weight `nu(Z) >= 1` on indecomposable rigid
     objects satisfying `nu(Z) = o(|a(Z)|_1)` as `|a(Z)|_1 -> infinity` and
     `sum_{u=1}^{m-1} mu_u nu(U_u) <= nu(Z_+) + nu(Z_-)` across every interior
     wall.
2. **Convex orthogonal polytopes, convex stars, and half-space wall separation in
   arbitrary rank `m >= 2` (`Theorem 2`)**:
   - Let `Delta^(m-1) = {alpha in R_{>=0}^m : sum_r alpha_r = 1}` and write
     `bar(a)(X) = a(X) / |a(X)|_1 in Delta^(m-1)` for `a(X) != 0`. For every
     object `M in E(R, E, W^+)`, there exist **closed convex rational polytopes**
     `P_left(M), P_right(M) <= Delta^(m-1)` such that for every nonzero rigid
     object `U in E(R, E, W^+)`,
     ```text
     Ext^1_E(U, M) = 0  <==>  bar(a)(U) in P_left(M),
     Ext^1_E(M, U) = 0  <==>  bar(a)(U) in P_right(M).
     ```
   - If `M` is indecomposable rigid and its interior/boundary star has finitely
     many maximal chambers, then the normalized star support
     `Star(bar(a)(M)) = union_{C ni M} (C intersect Delta^(m-1))` equals the
     closed convex rational polytope `P_left(M) intersect P_right(M)`.
   - Across every interior codimension-`1` wall `W = U_1 direct-sum ... direct-sum U_{m-1}`
     whose hyperplane `H_W = span_R(a(U_1), ..., a(U_{m-1}))` separates `Delta^(m-1)`
     into open half-spaces `H_W^+` (containing `bar(a)(Z_+)`) and `H_W^-`
     (containing `bar(a)(Z_-)`), one has
     ```text
     P_left(Z_+) <= cl(H_W^+),        P_right(Z_-) <= cl(H_W^-).
     ```
     In particular, `Ext^1_E(Y, Z_+) != 0` for every rigid `Y` with
     `bar(a)(Y) in H_W^-`, and `Ext^1_E(Z_-, Y) != 0` for every rigid `Y` with
     `bar(a)(Y) in H_W^+`.
3. **Global `Ext^1_E` slope triangularity in rank `m <= 2` versus an explicit
   rank-`3` directed two-cycle (`Theorem 3`)**:
   - In every `E`-finite Grassmannian system `(R, E, W^+)` of rank `m = 2`,
     ordering all indecomposable rigid objects `Z_0, Z_1, ..., Z_N` monotonically
     by normalized slope `a_2(Z_i) / (a_1(Z_i) + a_2(Z_i))` makes `Ext^1_E`
     globally triangular: either `Ext^1_E(Z_i, Z_j) = 0` for all `0 <= i <= j <= N`,
     or `Ext^1_E(Z_j, Z_i) = 0` for all `0 <= i <= j <= N`. Consequently, no
     directed `Ext^1_E`-cycle of any length exists in rank `m <= 2`, and in any
     `E`-finite Grassmannian system of arbitrary rank `m >= 2` no two rigid
     objects supported on a common two-vertex coordinate face form a directed
     `Ext^1_E`-cycle.
   - In rank `m = 3`, global directed `Ext^1_E`-acyclicity **fails**: we exhibit
     an explicit `10`-dimensional basic algebra `R` and split Grassmannian system
     `(R, W^+ direct-sum W^-, W^+)` (`dim_k W^+ = 3`, `dim_k W^- = 3`) certified
     over `Z` by Smith normal form invariant factors `(1, ..., 1)` to be `E`-finite
     and chamber-complete (`13` indecomposable rigid classes, `17` unimodular
     chambers covering `Z_{>=0}^3`) over **every** algebraically closed field `k`
     of arbitrary characteristic, yet satisfying
     ```text
     dim_k Ext^1_E(T(0, 1, 1), T(2, 0, 1)) >= 2,
     dim_k Ext^1_E(T(2, 0, 1), T(0, 1, 1)) >= 1.
     ```
4. **Orthant-by-orthant split bipartite reduction for arbitrary `E`-finite
   algebras (`Theorem 4`)**:
   - Let `A` be any basic finite-dimensional `E`-finite algebra of rank `n >= 2`
     over `k = k-bar` (`left A-modules`, `P_i = A e_i`), and let
     `{1, ..., n} = I_- union.disjoint I_+` be any nontrivial bipartition
     (`e_- = sum_{i in I_-} e_i`, `e_+ = sum_{j in I_+} e_j`). Put
     `R := (e_- A e_-) x (e_+ A e_+)` and view `M := e_- A e_+` as an `R`-bimodule
     by `(u, v) . m . (u', v') = u m v'`. Then `(R, M, 0)` is an `E`-finite
     **split** (`omega = 0`) bipartite twisted-derivation system of rank `n`, and
     assigning `(c, b) in Z_{>=0}^{I_-} x Z_{>=0}^{I_+}` to the minimal two-term
     complex `Q^(-1)(c) -> Q^0(b)` gives a `g`-vector-preserving bijection
     between all indecomposable rigid classes `(c, b)` of `E(R, M, 0)` and all
     indecomposable `X in 2-psilt(A)` whose `g`-vector `[X] = b - c` lies in the
     orthant `O_{I_-, I_+} := {sum_{j in I_+} x_j [P_j] - sum_{i in I_-} y_i [P_i] : x_j, y_i >= 0}`.
   - In particular, Demonet's conjecture in rank `3` reduces completely to
     finiteness of indecomposable rigid classes in split bipartite systems
     `((e_{12} A e_{12}) x (e_3 A e_3), e_{12} A e_3, 0)` where `e_{12} A e_{12}`
     is a brick-finite algebra of rank `2` and `e_3 A e_3` is a local algebra of
     rank `1`.

---

## 1. Unimodular chambers, positive exchange sequences, and weighted convex height

Throughout Sections 1–4, let `k = k-bar` be an algebraically closed field of
arbitrary characteristic. We follow the conventions of
[Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness)
([note](2026-11-11-124311-hereditary-exact-realization-and-grassmannian-reduction-for-demonet.md)),
[Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems)
([note](2026-11-11-135733-diagonal-socle-fan-invariance-and-jasso-corner-descent.md)),
and [Claim 47](../CLAIMS.md#47-rank-two-twisted-derivation-systems-are-rigid-finite-and-two-sided-socle-cuts-finitely-cover-coordinate-half-spaces)
([note](2026-11-11-152349-rank-two-grassmannian-finiteness-and-socle-halfspace-coverage.md)).

### Lemma 1.1 (Unimodularity of maximal chambers)

Let `(R, M, omega)` be an `E`-finite twisted-derivation system of rank `m >= 1`
over `k = k-bar`, and let `Z_1, ..., Z_m in E(R, M, omega)` be `m` pairwise
nonisomorphic indecomposable rigid objects that are mutually `Ext^1_E`-orthogonal
(`Ext^1_E(Z_i, Z_j) = 0` for all `1 <= i, j <= m`). Then:

1. `{a(Z_1), ..., a(Z_m)}` is a **`Z`-basis of `Z^m`** (`|det(a(Z_1), ..., a(Z_m))| = 1`).
2. For every lattice point `z = sum_{i=1}^m c_i a(Z_i)` in the chamber
   `C = sum_{i=1}^m R_{>=0} a(Z_i) intersect Z_{>=0}^m`, one has `c_i in Z_{>=0}`
   for all `i` and `T(z) ~= direct-sum_{i=1}^m Z_i^(c_i)`.

#### Proof

By [Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness)
(`Theorem 1(3)`), `a(Z_1), ..., a(Z_m) in Z_{>=0}^m` are `R`-linearly independent,
hence form a `Q`-basis of `Q^m`. Let `D := |det(a(Z_1), ..., a(Z_m))| in Z_{>=1}`
be the index of the sublattice `L_0 := sum_{i=1}^m Z a(Z_i)` in `Z^m`.

Pick any `z in C intersect Z_{>=0}^m`; we may write `z = sum_{i=1}^m q_i a(Z_i)`
with rational `q_i >= 0` such that `D q_i in Z_{>=0}` for all `1 <= i <= m`. By
`E`-finiteness, there exists a rigid object `T(z) in E(R, M, omega)` of class
`a(T(z)) = z`. Then `T(z)^D` is rigid of class `D z`, and
`direct-sum_{i=1}^m Z_i^(D q_i)` is also rigid of class `D z` because
`Z_1 direct-sum ... direct-sum Z_m` is rigid. By uniqueness of the rigid
isomorphism class at `D z`
([Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness),
`Theorem 1(2)`),
```text
T(z)^D ~= direct-sum_{i=1}^m Z_i^(D q_i)
```
in the Krull--Schmidt category `E(R, M, omega) <= mod-Lambda(R, M, omega)`. By the
Krull--Schmidt theorem, each indecomposable summand of `T(z)` is isomorphic to one
of `Z_1, ..., Z_m`, say `T(z) ~= direct-sum_{i=1}^m Z_i^(c_i)` with
`c_i in Z_{>=0}`. Comparing multiplicities of `Z_i` in `T(z)^D` gives
`D c_i = D q_i`, hence `q_i = c_i in Z_{>=0}` and `z in L_0`.

Since the full-dimensional cone `C = sum_{i=1}^m R_{>=0} a(Z_i)` contains a heavy
interior ball, `C intersect Z^m` generates `Z^m` as an abelian group (`if x in Z^m
and z_0 in int(C) intersect Z^m, then N z_0 + x in C intersect Z^m for N >> 1, so
x = (N z_0 + x) - N z_0 in L_0`). Thus `L_0 = Z^m` and `D = 1`. `QED`

### Theorem 1 (Positive wall exchange sequences and sublinear convex height)

Let `(R, E, W^+)` be an `E`-finite Grassmannian system of rank `m >= 2` over
`k = k-bar`.

1. Let `W = U_1 direct-sum ... direct-sum U_{m-1}` be any basic rigid object of
   `m - 1` indecomposable summands whose cone `C(W) = sum_{u=1}^{m-1} R_{>=0} a(U_u)`
   meets `R_{>0}^m` (`an interior codimension-1 wall`), and let `Z_+, Z_-` be its
   two completions in `E(R, E, W^+)` ordered so that `Ext^1_E(Z_+, Z_-) = 0`
   ([Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems),
   `Corollary 3.3`). Then `Ext^1_E(Z_-, Z_+) != 0`, there exist unique integers
   `mu_1, ..., mu_{m-1} in Z_{>=0}` such that
   ```text
   a(Z_+) + a(Z_-) = sum_{u=1}^{m-1} mu_u a(U_u),
   ```
   `T(a(Z_+) + a(Z_-)) ~= direct-sum_{u=1}^{m-1} U_u^(mu_u)`, and there exists a
   nonsplit admissible short exact sequence in `E(R, E, W^+)`
   ```text
   0 -> Z_+ -> direct-sum_{u=1}^{m-1} U_u^(mu_u) -> Z_- -> 0.
   ```
2. Assume that every nonzero rigid ray of `E(R, E, W^+)` belongs to only finitely
   many maximal chambers and that every proper coordinate face of `R_{>=0}^m` is
   covered by finitely many chambers (`both hold automatically for m <= 3` by
   [Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems)
   and [Claim 47](../CLAIMS.md#47-rank-two-twisted-derivation-systems-are-rigid-finite-and-two-sided-socle-cuts-finitely-cover-coordinate-half-spaces)).
   Then `E(R, E, W^+)` has only finitely many nonisomorphic indecomposable rigid
   objects if there exists a function `nu` assigning a real number `nu(Z) >= 1`
   to each indecomposable rigid object `Z` such that `nu(Z) = o(|a(Z)|_1)` as
   `|a(Z)|_1 -> infinity` and
   ```text
   sum_{u=1}^{m-1} mu_u nu(U_u) <= nu(Z_+) + nu(Z_-)
   ```
   across every interior wall `W = U_1 direct-sum ... direct-sum U_{m-1}`.

#### Proof

**(1)** If `Ext^1_E(Z_-, Z_+) = 0`, then `U_1 direct-sum ... direct-sum U_{m-1}
direct-sum Z_+ direct-sum Z_-` would be a basic rigid object with `m + 1`
indecomposable summands, contradicting linear independence of `a(X)` on basic
rigid objects ([Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness),
`Theorem 1(3)`). Hence `Ext^1_E(Z_-, Z_+) != 0`.

By `Lemma 1.1(1)`, both `{a(U_1), ..., a(U_{m-1}), a(Z_+)}` and
`{a(U_1), ..., a(U_{m-1}), a(Z_-)}` are `Z`-bases of `Z^m`. In particular,
`L_W := sum_{u=1}^{m-1} Z a(U_u) = span_R(a(U_1), ..., a(U_{m-1})) intersect Z^m`
is a saturated rank-`(m - 1)` sublattice of `Z^m`, and a primitive integer linear
form `ell_W : Z^m -> Z` vanishing on `L_W` satisfies `|ell_W(a(Z_+))| = 1` and
`|ell_W(a(Z_-))| = 1`. Because the two maximal chambers `C_+ = C(W direct-sum Z_+)`
and `C_- = C(W direct-sum Z_-)` have disjoint interiors (`distinct rigid chambers
meet along a common face by unique decomposition at rational points`) and share
the codimension-`1` facet `C(W)`, `a(Z_+)` and `a(Z_-)` lie on strictly opposite
sides of `H_W = ker(ell_W)_R` (`if both lay on the same side, moving slightly from
relint(C(W)) toward a(Z_+) and a(Z_-) after scaling would produce overlapping
chamber interiors; or directly in the rank-1 Jasso corner B-bar_W of Claim 46,
red_W(Z_+) = P_1^{B-bar_W} and red_W(Z_-) = P_1^{B-bar_W}[1] have opposite
g-vectors`). Choosing the sign of `ell_W` so that `ell_W(a(Z_+)) = +1`, we have
`ell_W(a(Z_-)) = -1`, so `ell_W(a(Z_+) + a(Z_-)) = 0` and
`a(Z_+) + a(Z_-) in L_W`.

Write `a(Z_+) + a(Z_-) = sum_{u=1}^{m-1} mu_u a(U_u)` with `mu_u in Z`. We must
show `mu_u >= 0` for all `u`! Since `Ext^1_E(Z_+, Z_-) = 0`, **Unconditional
Versality** ([Claim 47](../CLAIMS.md#47-rank-two-twisted-derivation-systems-are-rigid-finite-and-two-sided-socle-cuts-finitely-cover-coordinate-half-spaces),
`Lemma 1.1`) provides a short exact sequence in `E(R, E, W^+)`
```text
0 -> Z_+ -> T(a(Z_+) + a(Z_-)) -> Z_- -> 0.                           (1.1)
```
For every `1 <= u <= m - 1`, applying `Hom_Lambda(U_u, -)` and `Hom_Lambda(-, U_u)`
to `(1.1)` and using `Ext^1_E(U_u, Z_+) = Ext^1_E(U_u, Z_-) = 0` and
`Ext^1_E(Z_-, U_u) = Ext^1_E(Z_+, U_u) = 0` (`with Ext^2_Lambda = 0 on E`) yields
```text
Ext^1_E(U_u, T(a(Z_+) + a(Z_-))) = 0 = Ext^1_E(T(a(Z_+) + a(Z_-)), U_u).
```
Thus `T_0 := T(a(Z_+) + a(Z_-))` is rigid and mutually `Ext^1_E`-orthogonal to
`W = U_1 direct-sum ... direct-sum U_{m-1}`. If `T_0` had any indecomposable summand
`Y` not isomorphic to one of `U_1, ..., U_{m-1}`, then `W direct-sum Y` would
be a basic rigid completion of `W` with `m` indecomposable summands, so by
[Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems)
(`Corollary 3.3`, under which `W` has exactly two completions `Z_+` and `Z_-`),
`Y` would be isomorphic to `Z_+` or `Z_-`. Because `T_0` is rigid while
`Ext^1_E(Z_-, Z_+) != 0`, `Z_+` and `Z_-` cannot both occur as direct summands of
`T_0`. Writing `T_0 ~= Z_+^(k_+) direct-sum Z_-^(k_-) direct-sum
direct-sum_{u=1}^{m-1} U_u^(nu_u)` (`nu_u >= 0`) with `min(k_+, k_-) = 0`, we obtain
`0 = ell_W(a(T_0)) = k_+ - k_-`, forcing `k_+ = k_- = 0`. Hence
`T(a(Z_+) + a(Z_-)) ~= direct-sum_{u=1}^{m-1} U_u^(mu_u)` with `mu_u = nu_u >= 0`,
and `(1.1)` cannot split because `Z_+` is not among `U_1, ..., U_{m-1}`. This
proves `(1)`.

**(2)** Following the convex-height method of
[Claim 16](../CLAIMS.md#16-integral-completeness-is-finite-with-finitely-many-nonconvex-wall-directions)
([note](2026-09-23-183733-pairwise-g-convexity-and-integral-completeness.md),
lines 89--191), adapted to `R_{>=0}^m` and general positive weights `nu(Z) >= 1`,
let `Sigma_E <= R_{>=0}^m` be the union of all chambers `C(T)` of `E(R, E, W^+)`.
Define `h_nu : R_{>=0}^m -> R_{>=0}` by
```text
h_nu(sum_{i=1}^m b_i a(Z_i)) := sum_{i=1}^m b_i nu(Z_i)    (b_i >= 0)
```
on each maximal chamber `C(Z_1 direct-sum ... direct-sum Z_m)` (well-defined on
shared faces) and `h_nu(x) := 0` for `x in R_{>=0}^m \ Sigma_E`.

- *Continuity on `R_{>=0}^m`*: By the finite-star hypothesis at every nonzero rigid
  ray and finite coverage of `bd(R_{>=0}^m)` (`every point of bd(R_{>=0}^m) lies
  in Sigma_E`), `Sigma_E \ {0}` is open in `R_{>=0}^m \ {0}` and locally a finite
  union of chambers at every `x in Sigma_E \ {0}`. Suppose `x_k in Sigma_E`
  converges to `x in R_{>=0}^m \ Sigma_E` (`note x in R_{>0}^m` since
  `bd(R_{>=0}^m) <= Sigma_E`). Let `sigma_k = C(Z_1^(k) direct-sum ... direct-sum Z_m^(k))`
  contain `x_k`. The minimum norm `m_k := min_{1 <= i <= m} |a(Z_i^(k))|_1` must
  tend to `+infinity` (`otherwise, after passing to a subsequence, one fixed rigid
  ray Z_* occurs in infinitely many sigma_k, contradicting that Z_* belongs to only
  finitely many chambers, whose finite closed union would contain x`). Writing
  `x_k = sum_i b_i^(k) a(Z_i^(k))` (`b_i^(k) >= 0`), coordinate nonnegativity gives
  `sum_i b_i^(k) |a(Z_i^(k))|_1 = |x_k|_1`, hence
  ```text
  0 <= h_nu(x_k) = sum_{i=1}^m (b_i^(k) |a(Z_i^(k))|_1) * (nu(Z_i^(k)) / |a(Z_i^(k))|_1)
                 <= |x_k|_1 * sup_{|a(Z)|_1 >= m_k} (nu(Z) / |a(Z)|_1) -> 0
  ```
  because `nu(Z) = o(|a(Z)|_1)` and `m_k -> infinity`! Since `nu(Z) / |a(Z)|_1` is
  globally bounded above by some constant `M_0 > 0` (`nu(Z) = o(|a(Z)|_1)` leaves
  at most finitely many lattice points below any threshold), `0 <= h_nu(y) <= M_0 |y|_1`
  for all `y in R_{>=0}^m`, giving continuity at `0` as well.
- *Global convexity on the convex cone `R_{>=0}^m`*: Across every interior wall
  `W = U_1 direct-sum ... direct-sum U_{m-1}` between `C_+ = C(W direct-sum Z_+)`
  and `C_- = C(W direct-sum Z_-)`, let `f_+` be the linear functional extending
  `h_nu|_{C_+}`. By `(1)`, `a(Z_+) + a(Z_-) = sum_{u=1}^{m-1} mu_u a(U_u)`, so
  ```text
  f_+(a(Z_-)) = sum_{u=1}^{m-1} mu_u nu(U_u) - nu(Z_+) <= nu(Z_-) = h_nu(a(Z_-)).
  ```
  Hence `h_nu` bends convexly across every codimension-`1` interior wall, so `h_nu`
  is locally convex at every interior point of `Sigma_E` (`and by continuity up to
  bd(R_{>=0}^m), along every compact segment in R_{>=0}^m wherever h_nu > 0`). As in
  [Claim 16](../CLAIMS.md#16-integral-completeness-is-finite-with-finitely-many-nonconvex-wall-directions),
  a continuous nonnegative function on the convex set `R_{>=0}^m` that is locally
  convex on `{h_nu > 0}` is globally convex on `R_{>=0}^m`.
- *Boundedness of `{x in R_{>=0}^m : h_nu(x) <= 1}`*: Let
  `K := {x in R_{>=0}^m : h_nu(x) <= 1}`. It is closed and convex in `R_{>=0}^m`,
  and by `h_nu(y) <= M_0 |y|_1` it contains `{y in R_{>=0}^m : |y|_1 <= 1 / M_0}`.
  At every nonzero lattice point `z in Z_{>=0}^m \ {0}`, `E`-finiteness and
  `Lemma 1.1(2)` give `z = sum_{i=1}^m c_i a(Z_i)` with integers `c_i >= 0` not all
  zero, so `h_nu(z) = sum_i c_i nu(Z_i) >= 1`; by positive `1`-homogeneity of `h_nu`,
  no `z in Z_{>=0}^m \ {0}` can satisfy `h_nu(z) < 1` or have `(1 + eps) z in K` for
  `eps > 0`. Suppose `K` were unbounded: then a sequence `x_k in K` with
  `|x_k|_1 -> infinity` yields a unit ray `u = lim (x_k / |x_k|_1) in R_{>=0}^m \ {0}`
  with `t u in K` (`h_nu(t u) <= 1` for all `t >= 0`, hence **`h_nu(u) = 0`** by
  `1`-homogeneity!). Since `bd(R_{>=0}^m) \ {0} <= Sigma_E <= {h_nu > 0}`, the ray
  `u` must lie strictly inside `R_{>0}^m`. Set `delta_0 := 1 / (4 m M_0) > 0` and
  `p_0 := (delta_0, ..., delta_0) in R_{>0}^m`. For every `w in R^m` with
  `|w|_infinity < delta_0`, we have `2(p_0 + w) in R_{>0}^m` and
  `|2(p_0 + w)|_1 < 4 m delta_0 = 1 / M_0`, so `(1 + eps) 2(p_0 + w) in K` for
  sufficiently small `eps > 0`. Since `(1 + eps)(2 t u) in K` (`as h_nu(u) = 0`),
  midpoint convexity of `K` implies `(1 + eps)(t u + p_0 + w) in K` for every
  `t >= 0` and every `|w|_infinity < delta_0`. By Dirichlet's pigeonhole principle
  on `(j u mod Z^m)_{j >= 0}`, choosing `j_2 > j_1` with `(j_2 - j_1) u` within
  `delta_0 / 2` of `Z^m` in `|-|_infinity` and scaling by a large integer multiple so
  that `t u + p_0` has coordinates `> 1`, the open cube
  `t u + p_0 + (-delta_0, delta_0)^m` contains a lattice point `z in Z_{>0}^m`
  satisfying `(1 + eps) z in K`, contradicting `h_nu(z) >= 1`.
  Thus `K` is bounded: there exists `B_K > 0` with `|y|_1 <= B_K` for all `y in K`.
  For every indecomposable rigid `Z`, `h_nu(a(Z) / nu(Z)) = 1` gives
  `a(Z) / nu(Z) in K`, hence `|a(Z)|_1 / nu(Z) <= B_K`, i.e.,
  `nu(Z) / |a(Z)|_1 >= 1 / B_K > 0`. Since `nu(Z) = o(|a(Z)|_1)` as
  `|a(Z)|_1 -> infinity`, only finitely many lattice points `a(Z)` can satisfy this
  bound, so `E(R, E, W^+)` has only finitely many indecomposable rigid objects. `QED`

---

## 2. Convex orthogonal polytopes, convex stars, and half-space wall separation

Let `(R, E, W^+)` be an `E`-finite Grassmannian system of rank `m >= 2` over
`k = k-bar`, embedded via
[Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness)
(`Theorem 2(2)`) as `E_Gamma <= mod-Gamma` (`Gamma = [R, E; 0, k]` of rank `m + 1`),
sending `(a, L)` to `M_Gamma(a, L)` of `pd_Gamma <= 1` and `g`-vector
`g_Gamma(M_Gamma(a, L)) = (a, -d^-(a)) in Z^m x Z = K_0(proj-Gamma)`. For every
`alpha in Delta^(m-1)`, define the real weight
`theta_alpha := (alpha, -d^-(alpha)) in K_0(proj-Gamma)_R`.

### Theorem 2 (Convex orthogonal polytopes and wall separation)

1. For every `M in E(R, E, W^+)`, let `Q_dim(M_Gamma) <= Z_{>=0}^{m+1}` be the
   **finite** set of dimension vectors of `Gamma`-module quotients `M_Gamma ->> Q`.
   Define
   ```text
   Phi_M(alpha) := max_{v in Q_dim(M_Gamma)} (-theta_alpha(v)) >= 0    (alpha in Delta^(m-1))
   ```
   and `P_left(M) := {alpha in Delta^(m-1) : Phi_M(alpha) = 0} = {alpha in Delta^(m-1) : theta_alpha(v) >= 0 forall v in Q_dim(M_Gamma)}`.
   Dually, via the opposite Grassmannian equivalence
   `D_E : E(R, E, W^+)^op ->~ E(R', E', W'^+)` (`R' = R^op`, `E' = D(E)`,
   `W'^+ = (E / W^+)^*`;
   [Claim 47](../CLAIMS.md#47-rank-two-twisted-derivation-systems-are-rigid-finite-and-two-sided-socle-cuts-finitely-cover-coordinate-half-spaces),
   `Proof of Theorem 1, Step 2`), define `P_right(M) := P_left(D_E(M)) <= Delta^(m-1)`.
   Then `P_left(M)` and `P_right(M)` are **closed convex rational polytopes** in
   `Delta^(m-1)`, and for every nonzero rigid `U in E(R, E, W^+)`,
   ```text
   Ext^1_E(U, M) = 0  <==>  bar(a)(U) in P_left(M),
   Ext^1_E(M, U) = 0  <==>  bar(a)(U) in P_right(M).
   ```
2. Let `M in E(R, E, W^+)` be a nonzero rigid object. Every rational point of
   `P_left(M) intersect P_right(M)` lies in the normalized star
   `Star(bar(a)(M)) := union_{W rigid : M | W} (C(W) intersect Delta^(m-1))`. If
   `Star(bar(a)(M))` is a finite union of chambers (`for instance whenever m <= 3`,
   by [Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems)
   and [Claim 47](../CLAIMS.md#47-rank-two-twisted-derivation-systems-are-rigid-finite-and-two-sided-socle-cuts-finitely-cover-coordinate-half-spaces)),
   then
   ```text
   Star(bar(a)(M)) = P_left(M) intersect P_right(M),
   ```
   and in particular `Star(bar(a)(M))` is a closed convex rational polytope.
3. Let `W = U_1 direct-sum ... direct-sum U_{m-1}` be any interior codimension-`1`
   wall with completions `Z_+, Z_-` (`Ext^1_E(Z_+, Z_-) = 0`), and let `H_W^+` and
   `H_W^-` be the two open half-spaces of `Delta^(m-1) \ H_W` containing
   `bar(a)(Z_+)` and `bar(a)(Z_-)`, respectively. Then
   ```text
   P_left(Z_+) <= cl(H_W^+),        P_right(Z_-) <= cl(H_W^-).
   ```
   Consequently, `Ext^1_E(Y, Z_+) != 0` for every rigid `Y` with
   `bar(a)(Y) in H_W^-`, and `Ext^1_E(Z_-, Y) != 0` for every rigid `Y` with
   `bar(a)(Y) in H_W^+`.

#### Proof

**(1)** Since `dim_k M_Gamma < infinity`, `Q_dim(M_Gamma)` is a finite subset of
`Z_{>=0}^{m+1}` containing `0 = dimvec(0)` (`so Phi_M >= 0`), and each map
`alpha |-> -theta_alpha(v)` is an affine-linear form with rational coefficients on
`Delta^(m-1)`. Thus `Phi_M` is convex and piecewise-linear, and `P_left(M)` is a
closed convex rational polytope.

Now let `U in E(R, E, W^+)` be nonzero rigid, so `U_Gamma in mod-Gamma` has
`pd_Gamma(U_Gamma) <= 1` and `Ext^1_Gamma(U_Gamma, U_Gamma) = 0`. By
Auslander--Reiten duality for modules of projective dimension at most `1`, for
every `X in mod-Gamma` one has
`Ext^1_Gamma(U_Gamma, X) ~= D Hom_Gamma(X, tau_Gamma U_Gamma)` (`with no stable
quotient needed`), so `U_Gamma` is `tau`-rigid (`Hom_Gamma(U_Gamma, tau_Gamma U_Gamma) = 0`)
and
```text
g_Gamma(U_Gamma)(X) = dim_k Hom_Gamma(U_Gamma, X) - dim_k Hom_Gamma(X, tau_Gamma U_Gamma).
```
Note that `g_Gamma(U_Gamma) = |a(U)|_1 theta_{bar(a)(U)}` with `|a(U)|_1 > 0`.
- If `Ext^1_E(U, M) = Ext^1_Gamma(U_Gamma, M_Gamma) = 0`, then
  `Hom_Gamma(M_Gamma, tau_Gamma U_Gamma) = 0`. For every quotient `M_Gamma ->> Q`,
  `Hom_Gamma(Q, tau_Gamma U_Gamma)` embeds into `Hom_Gamma(M_Gamma, tau_Gamma U_Gamma) = 0`,
  so `g_Gamma(U_Gamma)(Q) = dim_k Hom_Gamma(U_Gamma, Q) >= 0`, giving
  `theta_{bar(a)(U)}(Q) >= 0` and hence `bar(a)(U) in P_left(M)`.
- Conversely, suppose `Ext^1_E(U, M) != 0`, so there exists a nonzero morphism
  `f : M_Gamma -> tau_Gamma U_Gamma`. Let `Q := im(f) != 0`. Then `Q` is a quotient
  of `M_Gamma` (`dimvec(Q) in Q_dim(M_Gamma)`) and a nonzero submodule of
  `tau_Gamma U_Gamma`. Since `Q <= tau_Gamma U_Gamma` and `U_Gamma` is `tau`-rigid,
  `Hom_Gamma(U_Gamma, Q) <= Hom_Gamma(U_Gamma, tau_Gamma U_Gamma) = 0`, while the
  inclusion `Q -> tau_Gamma U_Gamma` gives `dim_k Hom_Gamma(Q, tau_Gamma U_Gamma) >= 1`.
  Hence `g_Gamma(U_Gamma)(Q) <= -1 < 0`, so `theta_{bar(a)(U)}(Q) < 0` and
  `bar(a)(U) notin P_left(M)`.

Applying this characterization to the dual Grassmannian system `(R', E', W'^+)`
(`where D_E preserves a(-) and reverses Ext^1_E`:
`Ext^1_E(M, U) ~= Ext^1_{E'}(D_E(U), D_E(M))`) yields the `P_right(M)` equivalence.

**(2)** If `M` is nonzero rigid and `W` is any rigid object containing `M` as a
summand, every summand `U` of `W` satisfies `Ext^1_E(U, M) = 0 = Ext^1_E(M, U)`, so
`bar(a)(U) in P_left(M) intersect P_right(M)` by `(1)`. By convexity of
`P_left(M) intersect P_right(M)`, `C(W) intersect Delta^(m-1) <= P_left(M) intersect P_right(M)`,
so `Star(bar(a)(M)) <= P_left(M) intersect P_right(M)`. Conversely, for any rational
point `beta in P_left(M) intersect P_right(M)`, write `beta = b / |b|_1` with
`b in Z_{>=0}^m \ {0}`; by `E`-finiteness `T(b)` is rigid, and by `(1)`
`Ext^1_E(T(b), M) = 0 = Ext^1_E(M, T(b))`, so `T(b) direct-sum M` is rigid and
`beta = bar(a)(T(b)) in C(T(b) direct-sum M) intersect Delta^(m-1) <= Star(bar(a)(M))`.
Because rational points are dense in every rational polytope `P_left(M) intersect P_right(M)`
(`every vertex of a rational polytope in Q^m has rational coordinates, so rational
convex combinations of its vertices are dense in it!`), if `Star(bar(a)(M))` is a
finite union of closed chambers it is closed in `Delta^(m-1)` and therefore equals
`cl(Star(bar(a)(M))) = P_left(M) intersect P_right(M)`.

**(3)** By `(1)` and `Ext^1_E(U_u, Z_+) = Ext^1_E(Z_+, Z_+) = 0`, the convex
polytope `P_left(Z_+)` contains `bar(a)(U_1), ..., bar(a)(U_{m-1})` and
`bar(a)(Z_+)`, hence contains the entire full-dimensional simplex
`C_+ := C(W direct-sum Z_+) intersect Delta^(m-1) <= cl(H_W^+)`. Suppose for
contradiction that `P_left(Z_+)` contained some point `p_- in H_W^-`! Since `C_+`
has nonempty interior in `Delta^(m-1)` and meets `H_W` along the `(m - 2)`-simplex
`F_W := relint(C(W) intersect Delta^(m-1))`, choosing `p_0 in F_W` and shifting
slightly toward `bar(a)(Z_+)` gives `p_+ in int(C_+)` such that the line segment
`[p_+, p_-]` pierces `H_W` inside `F_W` and therefore enters the adjacent chamber
`int(C(W direct-sum Z_-) intersect Delta^(m-1))` immediately on the `H_W^-`-side!
By convexity of `P_left(Z_+)`, `P_left(Z_+)` would contain a nonempty open subset
of `C(W direct-sum Z_-) intersect Delta^(m-1)`, hence a rational point
`bar(a)(T(b))` with `b = c_- a(Z_-) + sum_u c_u a(U_u)` (`c_- in Z_{>=1}`,
`c_u in Z_{>=0}`). By `Lemma 1.1(2)`, `Z_-` is a direct summand of `T(b)`, while
`(1)` would give `Ext^1_E(T(b), Z_+) = 0` and hence `Ext^1_E(Z_-, Z_+) = 0`,
contradicting `Theorem 1(1)` (`Ext^1_E(Z_-, Z_+) != 0`)! Thus
`P_left(Z_+) <= cl(H_W^+)`. Applying this to `D_E` (`which swaps Z_+ and Z_-`
and swaps `H_W^+` and `H_W^-`) gives `P_right(Z_-) <= cl(H_W^-)`. `QED`

---

## 3. Rank-two `Ext^1_E` triangularity versus an explicit rank-three two-cycle

### Theorem 3 (Slope triangularity in rank `m <= 2` and a rank-`3` counterexample)

1. Let `(R, E, W^+)` be any `E`-finite Grassmannian system of rank `m = 2` over
   `k = k-bar`. By
   [Claim 47](../CLAIMS.md#47-rank-two-twisted-derivation-systems-are-rigid-finite-and-two-sided-socle-cuts-finitely-cover-coordinate-half-spaces)
   (`Theorem 1`), `E(R, E, W^+)` has finitely many indecomposable rigid objects
   `Z_0, Z_1, ..., Z_N` (`N >= 1`), ordered by strictly increasing slope
   `s(Z_i) := a_2(Z_i) / (a_1(Z_i) + a_2(Z_i))` from `s(Z_0) = 0` (`a(Z_0) = (1, 0)`)
   to `s(Z_N) = 1` (`a(Z_N) = (0, 1)`), with adjacent chambers `[s(Z_{i-1}), s(Z_i)]`.
   Then **either**:
   - `Ext^1_E(Z_i, Z_j) = 0` for all `0 <= i <= j <= N` (and `Ext^1_E(Z_j, Z_i) != 0`
     whenever `j >= i + 2`), **or**
   - `Ext^1_E(Z_j, Z_i) = 0` for all `0 <= i <= j <= N` (and `Ext^1_E(Z_i, Z_j) != 0`
     whenever `j >= i + 2`).
   In particular, no directed `Ext^1_E`-cycle of any length exists in `E(R, E, W^+)`.
   In any `E`-finite Grassmannian system of arbitrary rank `m >= 2`, no finite
   collection of rigid objects supported on a common two-vertex face `{r_1, r_2}`
   forms a directed `Ext^1_E`-cycle.
2. Over **every** algebraically closed field `k` of arbitrary characteristic, let
   `E := W^+ direct-sum W^- = k^6` with basis `w_0, w_1, w_2` of `W^+` (`at vertices
   1, 2, 2`, so `b_+ = (1, 2, 0)`) and `w_3, w_4, w_5` of `W^-` (`at vertex 3`, so
   `c_- = (0, 0, 3)`), and let `R <= End_k(E)` be the `10`-dimensional basic
   subalgebra generated by the vertex idempotents
   `f_1 = E_{0,0}`, `f_2 = E_{1,1} + E_{2,2}`, `f_3 = E_{3,3} + E_{4,4} + E_{5,5}`
   together with the four radical operators
   ```text
   alpha = E_{1,2} in f_2 R f_2,         beta  = E_{3,4} in f_3 R f_3,
   gamma = E_{0,4} + E_{0,5} in f_1 R f_3,  delta = E_{2,3} + E_{2,5} in f_2 R f_3
   ```
   (`with basis {f_1, f_2, f_3, alpha, beta, gamma, delta, alpha delta, delta beta,
   alpha delta beta}`). Then `(R, E, W^+)` is a complete `E`-finite Grassmannian
   system of rank `3` with **exactly `13` indecomposable rigid classes**
   ```text
   (0,0,1), (0,1,0), (1,0,0), (0,1,1), (1,0,1), (0,1,2), (1,1,1),
   (2,0,1), (1,1,2), (2,1,1), (2,1,2), (3,1,2), (4,1,2)
   ```
   and `17` unimodular chambers covering `Z_{>=0}^3`, yet the two boundary-face
   indecomposable rigid objects `T(0, 1, 1)` and `T(2, 0, 1)` satisfy
   ```text
   dim_k Ext^1_E(T(0, 1, 1), T(2, 0, 1)) >= 2,
   dim_k Ext^1_E(T(2, 0, 1), T(0, 1, 1)) >= 1
   ```
   (`forming a directed two-cycle in Ext^1_E`).

#### Proof

**(1)** Embed `E(R, E, W^+)` as `E_Gamma <= mod-Gamma` (`Gamma = [R, E; 0, k]`,
`pd_Gamma <= 1` on `E_Gamma`) via
[Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness)
(`Theorem 2(2)`), identifying `Delta^1` with `[0, 1]` via `s(alpha) = alpha_2`. If
`N = 1`, `Z_0 direct-sum Z_1` is rigid and both alternatives hold. Assume `N >= 2`.
Each interior `Z_k` (`1 <= k <= N - 1`) is a `1`-summand interior wall separating
the adjacent chambers `[s(Z_{k-1}), s(Z_k)]` and `[s(Z_k), s(Z_{k+1})]`, so its two
completions are `{Z_{k-1}, Z_{k+1}}`. By `Theorem 1(1)` (`noting a(Z_{k-1}) + a(Z_{k+1}) != 0`,
so `mu_k >= 1`), each wall `Z_k` (`1 <= k <= N - 1`) has one of two orientations:
- **Rightward `(->)`**: `Ext^1_E(Z_{k-1}, Z_{k+1}) = 0` and
  `0 -> Z_{k-1} -> Z_k^(mu_k) -> Z_{k+1} -> 0` in `mod-Gamma` (`so Z_{k+1} in Fac(Z_k)`
  and `Z_{k-1} in Sub(Z_k)`).
- **Leftward `(<-)`**: `Ext^1_E(Z_{k+1}, Z_{k-1}) = 0` and
  `0 -> Z_{k+1} -> Z_k^(mu_k) -> Z_{k-1} -> 0` in `mod-Gamma` (`so Z_{k-1} in Fac(Z_k)`
  and `Z_{k+1} in Sub(Z_k)`).

We first show that **no two consecutive walls `Z_k, Z_{k+1}` (`1 <= k <= N - 2`) can
have opposite orientations**:
- Suppose `Z_k` is `(->)` and `Z_{k+1}` is `(<-)`. Then `Z_{k+1} in Fac(Z_k)` and
  `Z_k in Fac(Z_{k+1})` in `mod-Gamma`: there exist epimorphisms
  `f = (f_1, ..., f_r) : Z_{k+1}^(r) ->> Z_k` and
  `g = (g_1, ..., g_s) : Z_k^(s) ->> Z_{k+1}`, whose composition expresses
  `Z_k = sum_{a=1}^r sum_{b=1}^s (f_a o g_b)(Z_k)`. Because `Z_k` and `Z_{k+1}` are
  nonisomorphic finite-dimensional indecomposable `Gamma`-modules, `End_Gamma(Z_k)`
  is local with nilpotent Jacobson radical `J := rad End_Gamma(Z_k)` (`J^L = 0`),
  and no composite `f_a o g_b : Z_k -> Z_{k+1} -> Z_k` can be an automorphism (`else
  g_b o (f_a o g_b)^(-1)` would be a split monomorphism into the indecomposable
  module `Z_{k+1}`, forcing `Z_k ~= Z_{k+1}`). Thus `f_a o g_b in J` for all `a, b`,
  giving `Z_k = J . Z_k = J^2 . Z_k = ... = J^L . Z_k = 0`, impossible!
- Suppose `Z_k` is `(<-)` and `Z_{k+1}` is `(->)`. Passing to the dual Grassmannian
  system `D_E : E(R, E, W^+)^op ->~ E(R', E', W'^+)` (`which preserves slopes s(Z_i)
  and reverses Ext^1_E`) reduces this case immediately to the previous one (`or
  directly, D(Z_{k+1}) in Fac(D(Z_k)) and D(Z_k) in Fac(D(Z_{k+1})) in mod-Gamma^op`).

Therefore either **every** wall `Z_1, ..., Z_{N-1}` is `(->)`, or **every** wall is
`(<-)`.
- Assume every wall `Z_1, ..., Z_{N-1}` is `(->)`. Because `pd_Gamma(Z_0) <= 1`, the
  functor `Ext^1_Gamma(Z_0, -)` is right exact on `mod-Gamma`. Starting from
  `Ext^1_E(Z_0, Z_1) = 0` (`[s(Z_0), s(Z_1)]` is a chamber) and applying
  `Hom_Gamma(Z_0, -)` inductively to `0 -> Z_{k-1} -> Z_k^(mu_k) -> Z_{k+1} -> 0` for
  `k = 1, ..., N - 1` gives `Ext^1_E(Z_0, Z_{k+1}) = 0` for all `k`, and in
  particular `Ext^1_E(Z_0, Z_N) = 0`. Since `Ext^1_E(Z_N, Z_N) = 0` as well, the
  convex subset `P_left(Z_N) <= [0, 1]` (`Theorem 2(1)`) contains both endpoints
  `0 = s(Z_0)` and `1 = s(Z_N)`, so `P_left(Z_N) = [0, 1]`, meaning
  `Ext^1_E(Z_i, Z_N) = 0` for every `0 <= i <= N`. Consequently, for each fixed
  `0 <= i <= N`, the convex subset `P_right(Z_i) <= [0, 1]` (`Theorem 2(1)`) contains
  both `s(Z_i)` (`since Ext^1_E(Z_i, Z_i) = 0`) and `1 = s(Z_N)`, so
  `[s(Z_i), 1] <= P_right(Z_i)`, proving `Ext^1_E(Z_i, Z_j) = 0` for all
  `0 <= i <= j <= N`! Moreover, whenever `j >= i + 2`, `s(Z_j) > s(Z_{i+1})` lies
  outside `Star(s(Z_i)) = P_left(Z_i) intersect P_right(Z_i)` (`Theorem 2(2)`), so
  `Ext^1_E(Z_j, Z_i) != 0`.
- If instead every wall `Z_1, ..., Z_{N-1}` is `(<-)`, applying the `(->)` conclusion
  to `D_E` gives `Ext^1_E(Z_j, Z_i) = 0` for all `0 <= i <= j <= N` and
  `Ext^1_E(Z_i, Z_j) != 0` whenever `j >= i + 2`.

Finally, in any `E`-finite Grassmannian system `(R, E, W^+)` of rank `m >= 2`,
restricting `R`, `E`, and `W^+` to the idempotent corner `(f_{r_1} + f_{r_2}) R (f_{r_1} + f_{r_2})`
of a two-vertex coordinate face `{r_1, r_2}` yields an `E`-finite Grassmannian
system of rank `2` embedding fully, faithfully, and `Ext^1`-preservingly into
`E(R, E, W^+)` (`for a, b supported on {r_1, r_2}, R_{b, a} and W^+(b), W^-(a) depend
only on the {r_1, r_2}-corner`), so global slope triangularity on `{r_1, r_2}` rules
out any directed `Ext^1_E`-cycle supported on `{r_1, r_2}`.

**(2)** Let us verify every claim of `Theorem 3(2)` over **every** algebraically
closed field `k` of arbitrary characteristic.
First, direct matrix multiplication in `Mat_6(Z)` shows that the `10` integer
matrices
```text
f_1 = E_{0,0},  f_2 = E_{1,1} + E_{2,2},  f_3 = E_{3,3} + E_{4,4} + E_{5,5},
alpha = E_{1,2},  beta = E_{3,4},  gamma = E_{0,4} + E_{0,5},  delta = E_{2,3} + E_{2,5},
alpha delta = E_{1,3} + E_{1,5},  delta beta = E_{2,4},  alpha delta beta = E_{1,4}
```
are closed under multiplication (`gamma beta = 0`, `alpha^2 = beta^2 = 0`, and all
other products vanish) and span a saturated rank-`10` `Z`-summand of `Mat_6(Z)`
(`their nonzero support entries are disjoint or triangular: E_{0,0}; E_{1,1}+E_{2,2};
E_{3,3}+E_{4,4}+E_{5,5}; E_{1,2}; E_{3,4}; E_{0,4}+E_{0,5}; E_{2,3}+E_{2,5};
E_{1,3}+E_{1,5}; E_{2,4}; E_{1,4}`). Hence for every field `k`, their `k`-span `R`
is a `10`-dimensional basic associative algebra with `f_r W^+ <= W^+` (`so W^+ is an
R-submodule of E = k^6`, with `E / W^+ ~= W^-`).

Assign to the `13` integer vectors `a in Z_{>=0}^3` in the statement the explicit
`{0, 1}`-matrices `eps_a in Mat_{d^+(a) x d^-(a)}(Z)` (`d^+(a) = a_1 + 2 a_2`,
`d^-(a) = 3 a_3`):
```text
a=(0,0,1): 0x3,   a=(0,1,0): 2x0,   a=(1,0,0): 1x0,
a=(0,1,1): [[1,0,0],[1,0,0]],       a=(1,0,1): [[1,1,1]],
a=(0,1,2): [[0,1,1,0,0,0],[1,1,1,0,1,1]],
a=(1,1,1): [[1,1,1],[1,1,0],[0,0,1]],
a=(2,0,1): [[1,1,1],[0,0,1]],
a=(1,1,2): [[0,0,0,1,0,0],[0,0,0,1,0,0],[1,0,0,1,1,0]],
a=(2,1,1): [[0,1,0],[1,0,1],[0,1,1],[0,1,1]],
a=(2,1,2): [[0,1,0,1,0,1],[1,1,0,0,0,1],[0,1,1,0,1,1],[0,0,1,1,0,1]],
a=(3,1,2): [[0,0,0,1,1,1],[1,1,0,0,1,1],[0,0,1,0,1,0],[1,0,0,1,1,0],[0,0,1,1,0,1]],
a=(4,1,2): [[1,0,0,1,1,1],[1,1,0,1,0,0],[1,1,0,1,0,1],[0,0,1,1,0,1],[0,1,1,0,1,1],[0,1,0,0,0,1]].
```
Consider the `17` triples `(u, v, w)` among these `13` vectors:
```text
((0,0,1),(1,0,1),(0,1,2)), ((0,1,0),(1,0,0),(2,1,1)), ((0,1,0),(0,1,1),(1,1,1)),
((0,1,0),(1,1,1),(2,1,1)), ((1,0,0),(2,0,1),(4,1,2)), ((1,0,0),(2,1,1),(4,1,2)),
((0,1,1),(0,1,2),(1,1,2)), ((0,1,1),(1,1,1),(2,1,2)), ((0,1,1),(1,1,2),(2,1,2)),
((1,0,1),(0,1,2),(1,1,2)), ((1,0,1),(2,0,1),(2,1,2)), ((1,0,1),(1,1,2),(2,1,2)),
((1,1,1),(2,1,1),(4,1,2)), ((1,1,1),(2,1,2),(3,1,2)), ((1,1,1),(3,1,2),(4,1,2)),
((2,0,1),(2,1,2),(3,1,2)), ((2,0,1),(3,1,2),(4,1,2)).
```
Over `Z`, for every `a` among the `13` vectors and every ordered pair `(a, b)`
lying in one of the `17` triples, the integer matrix of
`Psi_{eps_a, eps_b} : R_{b, a} -> Hom_Z(W^-(a), W^+(b))` has full row rank `d^+(b) d^-(a)`
with **Smith normal form invariant factors all equal to `1`**! Therefore, after
base-changing `- tensor_Z k` to **any** algebraically closed field `k` of **any**
characteristic, every `Z(a) := (a, eps_a)` is rigid and every chamber sum
`Z(u) direct-sum Z(v) direct-sum Z(w)` is rigid! Each of the `17` triples has
`|det(u, v, w)| = 1`, their normalized simplices in `Delta^2` have pairwise
disjoint interiors, and the sum of their normalized barycentric areas
`sum_{(u,v,w)} 1 / (|u|_1 |v|_1 |w|_1)` equals
```text
1/6 + 1/4 + 1/6 + 1/12 + 1/21 + 1/28 + 1/24 + 1/30 + 1/40
+ 1/24 + 1/30 + 1/40 + 1/84 + 1/90 + 1/126 + 1/90 + 1/126 = 1!
```
Thus `Delta^2` (and hence `Z_{>=0}^3`) is covered by the `17` unimodular chambers:
every `z in Z_{>=0}^3` writes as `c_1 u + c_2 v + c_3 w` (`c_i in Z_{>=0}`) on one
of the `17` chambers, so `Z(u)^(c_1) direct-sum Z(v)^(c_2) direct-sum Z(w)^(c_3)` is
rigid of class `z`, proving `(R, E, W^+)` is **`E`-finite**! By `Lemma 1.1(2)` and
Krull--Schmidt, every `Z(a)` (`a` among the `13` extreme rays) is indecomposable
(`if Z(a) = X_1 direct-sum X_2` were decomposable, `X_1, X_2` would lie in a
unimodular chamber `C(a, v, w)` with `a(X_1) + a(X_2) = a`, forcing `X_1 = 0` or
`X_2 = 0`), and no other indecomposable rigid class exists!

Finally, we verify the `2`-cycle between `T(0, 1, 1)` and `T(2, 0, 1)` by hand over
every field `k`:
- For `a = (0, 1, 1)` and `b = (2, 0, 1)`: `d^-(a) = 3` and `d^+(b) = 2`, so
  `dim_k Hom_k(W^-(a), W^+(b)) = 6`, whereas `dim_k R_{b, a} = 2 dim_k(f_1 R f_2)
  + 2 dim_k(f_1 R f_3) + dim_k(f_3 R f_2) + dim_k(f_3 R f_3) = 0 + 2(1) + 0 + 2 = 4`.
  Hence `dim_k Ext^1_E(T(0, 1, 1), T(2, 0, 1)) >= 6 - 4 = 2`!
- For `a' = (2, 0, 1)` and `b' = (0, 1, 1)`: `d^-(a') = 3` and `d^+(b') = 2` (`target
  dim 6`), and `R_{b', a'} = f_2 R f_3 direct-sum f_3 R f_3` (`dim 4 + 2 = 6`, since
  `f_2 R f_1 = f_3 R f_1 = 0`). Consider the nonzero vector
  `v_0 := w_3 - w_5 in W^-(a') = W^-`. All four basis operators `delta, alpha delta,
  delta beta, alpha delta beta` of `f_2 R f_3` AND `beta = E_{3,4} in f_3 R f_3`
  annihilate `v_0` (`columns 3 and 5 agree in each of them, and E_{3,4}(w_3) = E_{3,4}(w_5) = 0`)!
  Moreover, for `X in f_2 R f_3`, `X` has zero `W^+_2 <- W^+_3` and `W^-_2 <- W^-_3`
  blocks (`since b_{+,3} = 0 = c_{-,2}`), so `Psi_{eps_{a'}, eps_{b'}}(X)(v_0) = X(v_0) = 0`;
  for `beta`, `Psi(beta)(v_0) = -eps_{b'}(beta(v_0)) = 0`. Only `f_3` acts nonzeroly
  on `v_0`, sending `v_0 |-> -eps_{b'}(v_0)` into a **at most `1`-dimensional**
  subspace of `W^+(b') ~= k^2`! Thus `ev_{v_0} : Hom_k(W^-(a'), W^+(b')) ->> W^+(b')`
  maps `im(Psi_{eps_{a'}, eps_{b'}})` onto a subspace of dimension `<= 1 < 2`,
  proving `dim_k Ext^1_E(T(2, 0, 1), T(0, 1, 1)) >= 1`! `QED`

---

## 4. Orthant-by-orthant split bipartite reduction for general `E`-finite algebras

### Theorem 4 (Exact orthant equivalence with split bipartite derivation systems)

Let `A` be a basic finite-dimensional `E`-finite algebra of rank `n >= 2` over
`k = k-bar` (`left A-modules`, `P_i = A e_i`), and let
`{1, ..., n} = I_- union.disjoint I_+` be any nontrivial bipartition
(`I_- != empty`, `I_+ != empty`). Put `e_- := sum_{i in I_-} e_i`,
`e_+ := sum_{j in I_+} e_j`, define the rank-`n` basic product algebra
```text
R := (e_- A e_-) x (e_+ A e_+),
```
and equip `M := e_- A e_+` with the `R`-bimodule structure
`(u, v) . m := u m` and `m . (u', v') := m v'` (`for u, u' in e_- A e_-`,
`v, v' in e_+ A e_+`, `m in e_- A e_+`). Then:

1. The split (`omega = 0`) twisted-derivation system `(R, M, 0)` is **`E`-finite**.
2. For every `a = (c, b) in Z_{>=0}^{I_-} x Z_{>=0}^{I_+}`, put
   `Q^(-1)(c) := direct-sum_{i in I_-} P_i^(c_i)` and
   `Q^0(b) := direct-sum_{j in I_+} P_j^(b_j)`. Under the canonical identification
   `V_a(M) = Hom_R(P_a, P_a tensor_R M) ~= Hom_A(Q^(-1)(c), Q^0(b))`, a two-term
   complex `C_d = (Q^(-1)(c) --d--> Q^0(b)) in K^{[-1,0]}(A-proj)` is rigid in
   `K^b(A-proj)` if and only if `(a, d)` is rigid in `E(R, M, 0)`, and then `C_d`
   is indecomposable in `K^b(A-proj)` if and only if `(a, d)` is indecomposable in
   `E(R, M, 0)`.
3. Consequently, `[C_d] = sum_{j in I_+} b_j [P_j] - sum_{i in I_-} c_i [P_i]`
   gives an exact bijection between all nonisomorphic indecomposable rigid objects
   of `E(R, M, 0)` and all nonisomorphic indecomposable `X in 2-psilt(A)` whose
   `g`-vector `[X]` lies in the closed orthant
   `O_{I_-, I_+} = {sum_{j in I_+} x_j [P_j] - sum_{i in I_-} y_i [P_i] : x_j, y_i >= 0}`.
   In particular, `A` is brick-finite if and only if, for each of the `2^n - 2`
   nontrivial bipartitions `I_- union.disjoint I_+`, `E((e_- A e_-) x (e_+ A e_+), e_- A e_+, 0)`
   has finitely many indecomposable rigid objects; in rank `n = 3`, every minimal
   Demonet counterexample reduces to a single split bipartite system
   `((e_{12} A e_{12}) x (e_3 A e_3), e_{12} A e_3, 0)` (or its dual) with
   `e_{12} A e_{12}` brick-finite of rank `2` and `e_3 A e_3` local of rank `1`.

#### Proof

**(1) & (2)** Fix `a = (c, b) in Z_{>=0}^{I_-} x Z_{>=0}^{I_+}`. Because `R` is the
direct product `(e_- A e_-) x (e_+ A e_+)` and `M = e_- A e_+` satisfies
`e_+ R . M = 0` and `M . e_- R = 0`, we have canonical identifications
```text
R_a = End_R(P_a) ~= End_A(Q^(-1)(c))^op x End_A(Q^0(b))^op,
V_a(M) = Hom_R(P_a, P_a tensor_R M) ~= Hom_A(Q^(-1)(c), Q^0(b)),
```
under which right-multiplication `f_- in End_A(Q^(-1)(c))` corresponds to `u in
Mat_c(e_- A e_-)`, `f_+ in End_A(Q^0(b))` corresponds to `v in Mat_b(e_+ A e_+)`,
`d in Hom_A(Q^(-1)(c), Q^0(b))` corresponds to `eps in V_a(M)`, and
```text
Psi_eps(u, v) = u eps - eps v  <==>  d o f_- - f_+ o d  in Hom_A(Q^(-1)(c), Q^0(b)).
```
For the two-term complex `C_d = (Q^(-1)(c) --d--> Q^0(b))` concentrated in cochain
degrees `-1` and `0`:
- Every degree-`0` cochain map `C_d -> C_d[1]` is a morphism `Q^(-1)(c) -> Q^0(b)`,
  and its null-homotopies are precisely `d o f_- - f_+ o d` for
  `(f_-, f_+) in End_A(Q^(-1)(c)) x End_A(Q^0(b))`! Hence
  ```text
  Hom_{K^b(A-proj)}(C_d, C_d[1]) ~= coker(Psi_eps) = Ext^1_E((a, eps), (a, eps))!
  ```
  Thus `C_d` is rigid in `K^b(A-proj)` if and only if `Psi_eps` is surjective, i.e.,
  `(a, eps)` is rigid in `E(R, M, 0)`. Since `A` is `E`-finite, for every `(c, b)`
  the `g`-vector `b - c` is realized by some rigid two-term complex in `K^b(A-proj)`;
  because `I_- intersect I_+ = empty`, a minimal projective presentation `Q^(-1) -> Q^0`
  of `g`-vector `b - c` cannot cancel any common projective summands (`a radical
  rigid complex in 2-psilt(A) is sign-coherent, so Q^(-1) = Q^(-1)(c) and
  Q^0 = Q^0(b)`!). Hence `Psi_eps` achieves surjectivity for every
  `a = (c, b) in Z_{>=0}^n`, proving `(R, M, 0)` is `E`-finite!
- Next compare endomorphism rings so as to match indecomposability! By definition,
  `ker(Psi_eps) = End_E((a, eps))^op` is the cochain endomorphism algebra
  `S_d := {(f_-, f_+) in End_A(Q^(-1)(c)) x End_A(Q^0(b)) : f_+ o d = d o f_-}`,
  while `End_{K^b(A-proj)}(C_d) = S_d / H_d`, where
  ```text
  H_d := {(h o d, d o h) : h in Hom_A(Q^0(b), Q^(-1)(c))}
  ```
  is the two-sided ideal of null-homotopic cochain endomorphisms! We claim **`H_d`
  is a nilpotent two-sided ideal of `S_d`** whenever `I_- intersect I_+ = empty`!
  Indeed, because `I_-` and `I_+` are disjoint sets of primitive idempotents of the
  basic algebra `A`, for **any** `h in Hom_A(Q^0(b), Q^(-1)(c))` and **any**
  `d in Hom_A(Q^(-1)(c), Q^0(b))`, every matrix entry of `h` lies in `e_j A e_i`
  (`j in I_+`, `i in I_-`, so `j != i`, hence **`e_j A e_i <= rad A`**!) and every
  matrix entry of `d` lies in `e_{i'} A e_{j'}` (`i' != j'`, hence
  **`e_{i'} A e_{j'} <= rad A`**!). Therefore `h o d in rad End_A(Q^(-1)(c))` and
  `d o h in rad End_A(Q^0(b))` (`entries in (rad A)^2`), so `H_d^N = 0` where
  `(rad A)^N = 0`! Quotienting a finite-dimensional `k`-algebra `S_d` by a nilpotent
  two-sided ideal `H_d <= rad(S_d)` reflects and preserves localness (`idempotents
  lift modulo nilpotent ideals, and a nonzero idempotent cannot lie in a nilpotent
  ideal`). Thus `End_{K^b(A-proj)}(C_d) = S_d / H_d` is local if and only if `S_d`
  is local, proving `(2)`.

**(3)** By sign-coherence of minimal two-term presilting complexes
(Adachi--Iyama--Reiten, `arXiv:1210.1036v4`, Thm. 3.2), every
indecomposable `X in 2-psilt(A)` with `[X] in O_{I_-, I_+}` has minimal presentation
`Q^(-1)(c) -> Q^0(b)` for unique `(c, b) in Z_{>=0}^{I_-} x Z_{>=0}^{I_+} \ {0}`,
giving the bijection via `(2)` and uniqueness of rigid isomorphism classes in both
categories. In rank `n = 3`, for any `(rank A, dim_k A)`-minimal Demonet
counterexample `A`,
[Claim 47](../CLAIMS.md#47-rank-two-twisted-derivation-systems-are-rigid-finite-and-two-sided-socle-cuts-finitely-cover-coordinate-half-spaces)
(`Theorem 3`) proves `L(I_2)` and `R(I_2)` are disjoint nonempty subsets of
`{1, 2, 3}`, so `Omega(I_2)` meets only **one** (if `|L(I_2)| + |R(I_2)| = 3`) or
**two** (if `|L(I_2)| = |R(I_2)| = 1`) open octants of `K_0(A-proj)_R`, each of type
`(2, 1)` or `(1, 2)`. Up to `k`-duality `A <-> A^op`, this leaves `I_- = {1, 2}`,
`I_+ = {3}`, where `e_{12} A e_{12}` is `E`-finite of rank `2` ([Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation)),
hence brick-finite ([Claim 1](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples)),
and `e_3 A e_3` is local of rank `1`. (Note also that for `n = 2`, combining `(3)`
on the two mixed quadrants with [Claim 47](../CLAIMS.md#47-rank-two-twisted-derivation-systems-are-rigid-finite-and-two-sided-socle-cuts-finitely-cover-coordinate-half-spaces),
`Theorem 1(2)`, independently recovers rank-two Demonet; and whenever `e_+ A e_+ = k`
with `|I_+| = 1`, `M = (e_- A e_+) tensor_k D(S_+)` is already a single split
Grassmannian system `(R, (e_- A e_+) direct-sum S_+, e_- A e_+)`.) `QED`
