# Cohomological wall sublinearity, unconditional rank-three wall coverage, generic-brick instability, and one-way split counterexamples

Date: 2026-11-11T18:08:39+09:00
Agent: Antigravity (session 5296954f)
Status: proved/agent; not independently audited or owner-checked

Let `A` be a basic finite-dimensional algebra over a field `k` with `n` simple
classes, primitive idempotents `e_1, ..., e_n`, projectives `P_i = A e_i`, and
two-term silting `g`-fan `Sigma(A) <= K_0(proj A)_R ~= R^n`. Unless stated
otherwise, conventions follow [LEDGER.md](../LEDGER.md) (`mod A` denotes
finite-dimensional left `A`-modules; `Hom_A(P_i, P_j) ~= e_i A e_j` by right
multiplication).

This note establishes four results:

1. **Theorem 1 (Global wall exchange identification and cohomological
   sublinearity on `Sigma(A)`):** Across every codimension-`1` wall
   `W_0 = U_1 direct-sum ... direct-sum U_{n-1} in 2-psilt(A)` with completions
   `T_+ = X_+ direct-sum W_0 > T_- = X_- direct-sum W_0` in `2-silt(A)`, the
   silting exchange triangle `X_+ -> direct-sum_{u=1}^{n-1} U_u^(mu_u) -> X_- ->
   X_+[1]` (`mu_u in Z_{>=0}`) forces both `nu_Q(X) := dim_k Hom_{D^b(mod A)}(X, Q)`
   and `nu^Q(X) := dim_k Hom_{D^b(mod A)}(Q, X)` (`for any Q in D^b(mod A)`) to
   bend convexly across every wall of `Sigma(A)`, without any pairwise
   `g`-convexity hypothesis. When `k = k-bar` and `A` is `E`-finite, the middle
   term `direct-sum_{u=1}^{n-1} U_u^(mu_u)` is canonically isomorphic to the
   unique rigid generic extension `G_{1,1}(X_+, X_-)` of
   [Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite),
   and the piecewise-linear functions `h_Q, h^Q` restrict to globally continuous,
   convex, positively `1`-homogeneous functions on every bisection sector
   `cone([E], [L])` (`Hom(E, L[1]) = 0`) in all ranks, and on every rational
   subspace `V <= K_0(proj A)_R` of dimension at most `2` containing a nonzero
   nonnegative vector whenever `Sigma(A) \ {0}` is open and locally finite (`in
   particular unconditionally for rank <= 3`).
2. **Theorem 2 (Shrinking chamber diameter, unconditional rank-three
   `Wall(A) <= Sigma(A)`, and clopen Grassmannian polytope separation):**
   - Whenever `Sigma(A) \ {0}` is open and locally finite and `S^(n-1) \ Sigma(A)`
     contains no nondegenerate line segment (`unconditional in rank 3 for every
     E-finite algebra over k = k-bar`), every sequence of maximal chambers
     `C_k = C_A(T^(k))` approaching a missing direction `theta_* in S^(n-1) \
     Sigma(A)` satisfies `diam(C_k intersect S^(n-1)) -> 0`.
   - Over `k = k-bar`, **every** `E`-finite algebra `A` of rank `3` satisfies
     `Wall(A) <= Sigma(A)` unconditionally (`removing the U(A) hypothesis from`
     [Claim 4](../CLAIMS.md#4-rational-planes-with-a-nonnegative-direction-are-finitely-covered)):
     for every brick `B` with `S^circ(B) != empty`, `Theta_B = cl(S^circ(B))` is
     covered by finitely many cones of `Sigma(A)`, and every missing direction
     `theta_* in S^2 \ Sigma(A)` lies in `cl(Wall(A)) \ Wall(A)` and satisfies
     `W_{theta_*}(A) = 0`, `T-bar_{theta_*}(A) = T_{theta_*}(A)`, and
     `F-bar_{theta_*}(A) = F_{theta_*}(A)`.
   - Across any two-sided-socle quotient `C_1 = A / (k gamma_0)` (`0 != gamma_0
     in e_{i_0} I_2(A) e_{j_0}`, `i_0 != j_0`) of a `(rank A, dim_k A)`-minimal
     rank-`3` Demonet counterexample `A`, in every active chamber `C_{C_1}(W)`
     (`Grassmannian system E_Gamma <= mod-Gamma` with colocal brick `B`), every
     missing point `alpha_* in K_{miss}^W := Delta^2 \ Sigma_E <= int(Delta^2)`
     satisfies `W_{theta_{alpha_*}^Gamma}(Gamma) = Filt(B)`, and for every rigid
     `Z in E_Gamma` the orthogonal polytopes `P_{left}(Z), P_{right}(Z)` of
     [Claim 48](../CLAIMS.md#48-grassmannian-chambers-are-unimodular-with-convex-orthogonal-polytopes-rank-three-two-cycles-exist-and-orthants-reduce-to-split-bipartite-systems)
     have boundaries disjoint from `K_{miss}^W` and cut out disjoint clopen
     subsets `K_{miss}^W intersect P_{left}(Z)` and `K_{miss}^W intersect
     P_{right}(Z)` of `K_{miss}^W`.
3. **Theorem 3 (Base-change brick discreteness, total real instability,
   smaller-brick filtration, and faithfulness of minimal generic bricks):**
   Over `k = k-bar`, brick-finiteness in a fixed dimension `d` is invariant
   under arbitrary algebraically closed field extensions `L / k`, with every
   `d`-dimensional `B_L`-brick defined over `k`. Consequently, if `A` is a
   `(rank A, dim_k A)`-minimal counterexample over `k = k-bar` to the
   Chindris--Kinser--Weyman stable-brick conjecture `Conj:CKW` (`EF(A) => BD(A)`)
   or to universal `BT II => Demonet` (`rank n >= 3`), `d` is the least
   brick-continuous dimension of `A`, and `M_L` is a `d`-dimensional `A_L`-brick
   not isomorphic to `N tensor_k L` for any `N in mod A`:
   - `B_{< d}(A) := {S in brick(A) : dim_k S < d}` is finite, and every proper
     nonzero submodule and proper nonzero quotient of `M_L` lies in
     `Filt(B_{< d}(A) tensor_k L)`;
   - `M_L notin W_eta(A_L)` for **every** nonzero real weight `eta in R^n \ {0}`
     (`not merely rational weights`), equivalently `dimvec(M_L) in Z_{>0}^n` lies
     in the open `R^n`-interior of `cone_{>=0}{dimvec Y : 0 != Y < M_L}`;
   - `A intersect ann_{A_L}(M_L) = 0` (`so gamma_0 M_L != 0 for every 0 !=
     gamma_0 in A`), and whenever `A` has only finitely many unfaithful bricks
     over `k` (`in particular in any minimal counterexample to BT II => Demonet`),
     `ann_{A_L}(M_L) = 0` (`M_L` is faithful over `A_L`).
4. **Theorem 4 (Sharp `9`-dimensional string-algebra counterexample to global
   `E`-finiteness of one-way split algebras):** Over **every** field `k`, the
   `9`-dimensional special biserial string algebra
   `A = k(0 --c--> 2 --a--> 1, 1 --y--> 1) / (y^2)` is representation-finite
   (`15` indecomposable string modules, `0` bands), hence brick-finite and
   `E`-finite, whereas for `I_- = {2}, I_+ = {0, 1}` its `8`-dimensional one-way
   split algebra `Lambda(I_-, I_+) = [e_- A e_-, e_- A e_+; 0, e_+ A e_+]` fails
   `E`-finiteness at `g = (-1, +1, -1)`. Thus the orthant split bipartite
   equivalence of [Claim 48](../CLAIMS.md#48-grassmannian-chambers-are-unimodular-with-convex-orthogonal-polytopes-rank-three-two-cycles-exist-and-orthants-reduce-to-split-bipartite-systems)
   (`Theorem 4`) cannot be upgraded to global `E`-finiteness of `Lambda(I_-, I_+)`
   outside `O_{I_-, I_+}`.

---

## 1. Global wall exchange identification and cohomological sublinearity

### Theorem 1

Let `A` be a basic finite-dimensional algebra of rank `n >= 2` over a field `k`.

1. Let `W_0 = U_1 direct-sum ... direct-sum U_{n-1} in 2-psilt(A)` be any basic
   `(n - 1)`-summand two-term presilting complex, and let `T_+ = X_+ direct-sum
   W_0` and `T_- = X_- direct-sum W_0` be its two completions in `2-silt(A)`
   ordered by `T_+ > T_-`, i.e. `Hom_{K^b(proj A)}(X_+, X_-[1]) = 0` and
   `Hom_{K^b(proj A)}(X_-, X_+[1]) != 0`. Then `[U_1], ..., [U_{n-1}], [X_+]` and
   `[U_1], ..., [U_{n-1}], [X_-]` are `Z`-bases of `K_0(proj A)` on opposite
   sides of `span_R([U_1], ..., [U_{n-1}])`, there are unique nonnegative
   integers `mu_1, ..., mu_{n-1} in Z_{>=0}` with
   ```text
   [X_+] + [X_-] = sum_{u=1}^{n-1} mu_u [U_u],
   ```
   and there is an exchange triangle in `K^b(proj A)`
   ```text
   X_+ -> direct-sum_{u=1}^{n-1} U_u^(mu_u) -> X_- -> X_+[1].
   ```
   When `k = k-bar` and `A` is `E`-finite, `direct-sum_{u=1}^{n-1} U_u^(mu_u)`
   is isomorphic to the unique rigid generic extension `G_{1,1}(X_+, X_-)` of
   [Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite).
2. For **every** object `Q in D^b(mod A)`, define on `Sigma(A)` the positively
   `1`-homogeneous cone-wise linear functions
   ```text
   h_Q(sum_{i=1}^n b_i [T_i]) := sum_{i=1}^n b_i dim_k Hom_{D^b(mod A)}(T_i, Q),
   h^Q(sum_{i=1}^n b_i [T_i]) := sum_{i=1}^n b_i dim_k Hom_{D^b(mod A)}(Q, T_i)
   ```
   for `T = T_1 direct-sum ... direct-sum T_n in 2-silt(A)` and `b_i >= 0`.
   Across **every** codimension-`1` wall `W_0` of `Sigma(A)`, both `h_Q` and
   `h^Q` bend convexly:
   ```text
   sum_{u=1}^{n-1} mu_u dim_k Hom_{D^b}(U_u, Q) <= dim_k Hom_{D^b}(X_+, Q) + dim_k Hom_{D^b}(X_-, Q),
   sum_{u=1}^{n-1} mu_u dim_k Hom_{D^b}(Q, U_u) <= dim_k Hom_{D^b}(Q, X_+) + dim_k Hom_{D^b}(Q, X_-).
   ```
   In particular, for `M in mod A`, `h_M` vanishes on `C^+(U)` iff
   `M in F-bar_{[U]}(A)`, and `h_{M[1]}` vanishes on `C^+(U)` iff
   `M in T-bar_{[U]}(A)`, with `h_M(x) - h_{M[1]}(x) = <x, dimvec M>` for all
   `x in Sigma(A)`.
3. When `k = k-bar` and `A` is `E`-finite, for every `Q in D^b(mod A)` the
   functions `h_Q` and `h^Q` restrict to globally continuous, convex, positively
   `1`-homogeneous functions on every bisection sector `cone([E], [L])` (`for
   rigid E, L in 2-psilt(A) with Hom_{K^b}(E, L[1]) = 0`), and on every rational
   linear subspace `V <= K_0(proj A)_R` of dimension at most `2` containing a
   nonzero nonnegative vector whenever `Sigma(A) \ {0}` is open and locally
   finite (`in particular unconditionally for n <= 3`).

### Proof of Theorem 1

**(1)** By Adachi--Iyama--Reiten (`[AIR14, Theorems 2.27, 2.30, 2.31]`) and
Aoki--Higashitani--Iyama--Kase--Mizuno (`[arXiv:2203.15213v4, Proposition 4.10]`),
`W_0` has exactly two completions `T_+ > T_-` in `2-silt(A)`, each forming a
`Z`-basis of `K_0(proj A)`, with `Hom_{K^b}(T_+, T_-[1]) = 0` (`since complexes
in K^{[-1,0]}(proj A) automatically satisfy Hom(-, -[i]) = 0 for i >= 2`),
`Hom_{K^b}(X_-, X_+[1]) != 0`, and an exchange triangle `X_+ -> E -> X_- ->
X_+[1]` with `E = direct-sum_{u=1}^{n-1} U_u^(mu_u)` (`mu_u in Z_{>=0}`), giving
`[X_+] + [X_-] = sum_{u=1}^{n-1} mu_u [U_u]`. When `k = k-bar` and `A` is
`E`-finite, [Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite)
gives a unique rigid two-term complex `G_{1,1}(X_+, X_-) in 2-psilt(A)` of
`g`-vector `[X_+] + [X_-] = [E]`; since `E in add(W_0)` is also rigid in
`K^{[-1,0]}(proj A)` with `[E] = [G_{1,1}(X_+, X_-)]`, `g`-vector injectivity on
`2-psilt(A)` (`[DIJ19]`) gives `G_{1,1}(X_+, X_-) ~= direct-sum_{u=1}^{n-1}
U_u^(mu_u)`.

**(2)** Since `Sigma(A)` is a unimodular simplicial fan (`[DIJ19, Theorem 6.5]`),
`h_Q` and `h^Q` are well-defined on shared faces. Applying the cohomological
functors `Hom_{D^b(mod A)}(-, Q)` and `Hom_{D^b(mod A)}(Q, -)` to the exact
triangle `X_+ -> direct-sum_{u=1}^{n-1} U_u^(mu_u) -> X_- -> X_+[1]` yields the
exact sequences
```text
Hom_{D^b}(X_-, Q) -> direct-sum_{u=1}^{n-1} Hom_{D^b}(U_u, Q)^(mu_u) -> Hom_{D^b}(X_+, Q),
Hom_{D^b}(Q, X_+) -> direct-sum_{u=1}^{n-1} Hom_{D^b}(Q, U_u)^(mu_u) -> Hom_{D^b}(Q, X_-),
```
giving both wall inequalities. If `f` is the linear form agreeing with `h_Q` on
`C_A(T_+)`, then `f([X_-]) = sum_u mu_u f([U_u]) - f([X_+]) <= h_Q([X_-])`, so
`h_Q` (`and similarly h^Q`) bends convexly across `C_A(W_0)`.

For `M in mod A` and any minimal `U = (P^{-1} --d--> P^0) in 2-psilt(A)`,
applying `Hom_A(-, M)` gives the four-term exact sequence
```text
0 -> Hom_{D^b}(U, M) -> Hom_A(P^0, M) --d*--> Hom_A(P^{-1}, M) -> Hom_{D^b}(U, M[1]) -> 0.
```
Thus `dim_k Hom_{D^b}(U, M) - dim_k Hom_{D^b}(U, M[1]) = <[U], dimvec M>`, so
linearity on each cone gives `h_M(x) - h_{M[1]}(x) = <x, dimvec M>` on
`Sigma(A)`. Moreover, `Hom_{D^b}(U, M) = Hom_A(H^0(U), M)` vanishes iff `M in
H^0(U)^perp = F-bar_{[U]}(A)`, while `D Hom_{D^b}(U, M[1]) ~= ker(Hom_A(M, nu
P^{-1}) -> Hom_A(M, nu P^0)) = Hom_A(M, H^{-1}(nu U))` vanishes iff `M in ^perp
H^{-1}(nu U) = T-bar_{[U]}(A)` (`[Asai, arXiv:1905.02180v2, Theorem 3.1]`).

**(3)** Assume `k = k-bar` and `A` is `E`-finite. First let `E, L in 2-psilt(A)`
be rigid with `Hom_{K^b}(E, L[1]) = 0` (`with [E], [L] R-linearly independent;
the 1-dimensional case is trivial`). In the finite bisection tree of
[Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite),
we verify by induction on tree depth that whenever `E_0 = E, E_1, ..., E_s = L`
are the ordered rays at a given stage, `Hom_{K^b}(E_i, E_j[1]) = 0` for all `0 <=
i < j <= s`: indeed, inserting `Z = G_{1,1}(E_r, E_{r+1})` via `E_r -> Z ->
E_{r+1} -> E_r[1]` preserves `Hom_{K^b}(E_i, Z[1]) = 0` (`for i < r`, applying
`Hom(E_i, -[1])`), `Hom_{K^b}(Z, E_j[1]) = 0` (`for j > r + 1`, applying
`Hom(-, E_j[1])`), and `Hom_{K^b}(E_r, Z[1]) = 0 = Hom_{K^b}(Z, E_{r+1}[1])`
([Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite)).
At termination, each terminal `2`-cone `cone([E_j], [E_{j+1}])` is unimodular in
the `2`-lattice `span_R([E], [L]) intersect K_0(proj A)` (`hence lies in a single
maximal cone of Sigma(A)`), and across each interior ray `R_{>0}[E_j]` (`1 <= j <=
s - 1`) we have `[E_{j-1}] + [E_{j+1}] = m_j [E_j]` (`m_j in Z_{>=1}`),
`Hom_{K^b}(E_{j-1}, E_{j+1}[1]) = 0`, and `G_{1,1}(E_{j-1}, E_{j+1}) ~=
E_j^(m_j)`, giving an exact triangle `E_{j-1} -> E_j^(m_j) -> E_{j+1} ->
E_{j-1}[1]`. Thus `h_Q` and `h^Q` are continuous and bend convexly across every
interior ray of `cone([E], [L])`, hence are convex on `cone([E], [L])`.

Now let `V <= K_0(proj A)_R` be a rational subspace of dimension `d_V <= 2`
containing a nonzero nonnegative vector, and assume `Sigma(A) \ {0}` is open and
locally finite (`which holds unconditionally for n <= 3` by
[Claim 3](../CLAIMS.md#3-tau-tilting-finite-jasso-reductions-give-closed-interval-coverage-and-open-nonzero-fan-support)).
By [Claim 4](../CLAIMS.md#4-rational-planes-with-a-nonnegative-direction-are-finitely-covered),
`V` is covered by finitely many cones of `Sigma(A)`, so `h_Q|_V` (`and h^Q|_V`)
is continuous, nonnegative, and positively `1`-homogeneous on `V`. For any `x, y
in V`, if `0 in [x, y]` then `y = -t x` (`t >= 0`) and convexity along `[x, y]`
follows from `h_Q >= 0` and `h_Q(0) = 0`. Otherwise `[x, y] <= V \ {0} <=
Sigma(A) \ {0}`; by openness and local finiteness of `Sigma(A) \ {0}`, an open
neighborhood `U` of `[x, y]` in `K_0(proj A)_R \ {0}` lies in `Sigma(A)` and
meets only finitely many faces of `Sigma(A)`. Approximating `[x, y]` by segments
`[x_m, y_m] <= U` avoiding all faces of codimension `>= 2`, each `[x_m, y_m]`
crosses only codimension-`1` walls of `Sigma(A)`, along which `h_Q` (`and h^Q`)
has nondecreasing slope by Part (2); passing to `m -> infinity` gives convexity
along `[x, y]`. QED.

---

## 2. Shrinking chamber diameter, unconditional rank-three `Wall(A) <= Sigma(A)`, and Grassmannian clopen separation

### Theorem 2

Let `k = k-bar` be an algebraically closed field of arbitrary characteristic.

1. **(Shrinking chamber diameter)** Let `A` be a finite-dimensional `k`-algebra
   of rank `n >= 2` such that `Sigma(A) \ {0}` is open and locally finite in
   `K_0(proj A)_R \ {0}` and `K_{miss} := S^(n-1) \ Sigma(A)` contains no
   nondegenerate geodesic arc (`in particular when K_{miss} is totally
   disconnected, which holds unconditionally in rank 3 for every E-finite
   algebra by` [Claim 4](../CLAIMS.md#4-rational-planes-with-a-nonnegative-direction-are-finitely-covered)).
   Then for any `theta_* in K_{miss}` and any sequence of cones `C_k = C_A(T^(k))`
   (`T^(k) in 2-silt(A)`) with `dist(theta_*, C_k intersect S^(n-1)) -> 0`, one
   has `diam(C_k intersect S^(n-1)) -> 0`.
2. **(Unconditional rank-three stability-wall coverage)** Let `A` be **any**
   `E`-finite finite-dimensional `k`-algebra with `3` simple classes (`no U(A),
   P(A), BT II, or proper-quotient assumption`). Then:
   - `Wall(A) <= Sigma(A)`;
   - for every brick `B in brick(A)` with `S^circ(B) != empty`, the closed
     semistability wall `Theta_B = cl(S^circ(B))` is covered by finitely many
     cones of `Sigma(A)`;
   - every missing direction `theta_* in S^2 \ Sigma(A)` lies in
     `cl(Wall(A)) \ Wall(A)` and satisfies `W_{theta_*}(A) = 0`,
     `T-bar_{theta_*}(A) = T_{theta_*}(A)`, and
     `F-bar_{theta_*}(A) = F_{theta_*}(A)`.
3. **(Grassmannian heart collapse and clopen orthogonal polytopes in rank-three
   Demonet)** Let `A` be a `(rank A, dim_k A)`-minimal counterexample of rank `3`
   to Demonet's conjecture (`if one exists`), `0 != gamma_0 in e_{i_0} I_2(A)
   e_{j_0}` (`i_0 != j_0`, [Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems)),
   `C_1 := A / (k gamma_0)`, and `W in 2-silt(C_1)` any chamber with `K_{miss}^W
   := Delta^2 \ Sigma_E != empty` (`where E_Gamma <= mod-Gamma` is the associated
   rank-`3` Grassmannian system with colocal brick `B`,
   [Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness)).
   Then:
   - for **every** `alpha_* in K_{miss}^W`, the limit weight `theta_{alpha_*}^Gamma
     := (alpha_*, -d^-(alpha_*)) in K_0(proj-Gamma)_R` satisfies
     `W_{theta_{alpha_*}^Gamma}(Gamma) = Filt(B)`;
   - for **every** rigid `Z in E_Gamma`, the closed convex rational polytopes
     `P_{left}(Z), P_{right}(Z) <= Delta^2` of
     [Claim 48](../CLAIMS.md#48-grassmannian-chambers-are-unimodular-with-convex-orthogonal-polytopes-rank-three-two-cycles-exist-and-orthants-reduce-to-split-bipartite-systems)
     satisfy `bd_{Delta^2}(P_{left}(Z)) intersect K_{miss}^W = empty =
     bd_{Delta^2}(P_{right}(Z)) intersect K_{miss}^W`, and
     `K_{miss}^W intersect P_{left}(Z)`, `K_{miss}^W intersect P_{right}(Z)` are
     disjoint clopen subsets of `K_{miss}^W`.

### Proof of Theorem 2

**(1)** Suppose for contradiction that along a subsequence, `P_k := C_k intersect
S^(n-1)` satisfies `dist(theta_*, P_k) -> 0` while `diam(P_k) >= delta_0 > 0`.
Because each `C_k` is closed and contained in `Sigma(A)` whereas `theta_* notin
Sigma(A)`, any fixed cone can occur only finitely often; passing to a further
subsequence, the cones `C_k` are pairwise distinct, and by compactness of the
Hausdorff metric space of nonempty compact subsets of `S^(n-1)`, `P_k -> P_*` in
the Hausdorff metric for a nonempty compact subset `P_* <= S^(n-1)` with
`theta_* in P_*` and `diam(P_*) >= delta_0 > 0`. Moreover, each `C_k` lies in a
single coordinate orthant (`sign-coherence`), so passing to a subsequence all
`P_k` lie in one closed hemisphere (`a single closed orthant intersected with
S^(n-1)`), where each `P_k` is geodesically convex; hence `P_*` is geodesically
convex (`if p, q in P_*` are limits of `p_k, q_k in P_k`, the shortest geodesic
arc `[p_k, q_k] <= P_k` converges to `[p, q] <= P_*`) and contains a
nondegenerate geodesic arc `[theta_*, z_*]`. If there existed `p in P_* intersect
Sigma(A)`, then `p in Sigma(A) \ {0}`, so by local finiteness of `Sigma(A) \ {0}`
an open neighborhood `V_p` of `p` meets only finitely many cones of `Sigma(A)`,
contradicting `P_k intersect V_p != empty` for all large `k`. Thus `[theta_*,
z_*] <= P_* <= K_{miss}`, contradicting the hypothesis on `K_{miss}`.

**(2)** Assume `k = k-bar` and `A` is `E`-finite of rank `3`. By
[Claim 3](../CLAIMS.md#3-tau-tilting-finite-jasso-reductions-give-closed-interval-coverage-and-open-nonzero-fan-support),
`Sigma(A) \ {0}` is open and locally finite in `R^3 \ {0}`. Suppose for
contradiction that there exists `theta_0 in Wall(A) \ Sigma(A)`. Since `0 in
Sigma(A)`, `theta_0 != 0` and `W_{theta_0}(A) != 0`. Choose a simple object `B`
of the finite-length abelian category `W_{theta_0}(A)`. Then `B in brick(A)` and
every nonzero proper `A`-submodule `0 != L < B` satisfies `<theta_0, dimvec L> <
0` (`equality would place L in W_{theta_0}(A)`), so `theta_0 in S^circ(B) !=
empty` inside the rational hyperplane `H_B = {eta in R^3 : <eta, dimvec B> = 0}`.
By [Claim 4](../CLAIMS.md#4-rational-planes-with-a-nonnegative-direction-are-finitely-covered),
since `theta_0 in H_B \ Sigma(A)`, `H_B` contains no nonzero nonnegative vector,
so `dimvec B in Z_{>0}^3` (`dim H_B = 2`).

**Step 2a (Monotone `2`-valent ray walk inside `S^circ(B)`).** Because `S^circ(B)`
is a nonempty open rational polyhedral cone in the `2`-plane `H_B` containing
`theta_0` ([2026-11-11-114852](2026-11-11-114852-e-finite-socle-derivations-and-stability-wall-coverage.md),
`Theorem 2(1)`), we may choose two linearly independent rational vectors
`p_-, p_+ in S^circ(B) intersect Q^3` such that `theta_0 in cone^circ(p_-, p_+)
<= cone(p_-, p_+) <= S^circ(B) union {0}`. Let `V in 2-psilt(A)` (`V != 0`) be
basic with `C^+(V) intersect S^circ(B) != empty`, and pick `eta in C^+(V)
intersect S^circ(B)`. Since `0 != B in W_eta(A) = W_V(A)`, `|V| != 3` (`maximal
chambers have W_eta = 0`). If `|V| = 2` (`V = V_1 direct-sum V_2`), then `B in
W_V(A) <= W_{V_u}(A)` (`Asai, Lemma 2.13(3)`), so `[V_1], [V_2] in H_B` and
`C_A(V) = cone([V_1], [V_2]) <= H_B`. If `|V| = 1` (`V = U in ind 2-psilt(A)`
with `[U] in S^circ(B)`), `B` is simple in `W_U(A) ~= mod B_U` (`rank B_U = 2`,
`B_U` `tau`-tilting finite by [Claim 1](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples)).
Putting `S_1^{B_U} := phi_U(B)` and `S_2^{B_U}` for the two simples of `B_U`, a
`2`-term presilting completion `U direct-sum Y in 2-psilt_U(A)` (`Y in ind
2-psilt(A)`) satisfies `[Y] in H_B` iff `S_1^{B_U} in W_{red_U(U direct-sum Y)}(B_U)`,
iff `<[red_U(U direct-sum Y)], dimvec S_1^{B_U}> = 0` (`since S_1^{B_U} is
simple in mod B_U`). In the `[P_1^{B_U}], [P_2^{B_U}]` basis of `K_0(proj B_U)
~= Z^2` (`over k = k-bar`), the primitive `g`-vectors with first coordinate `0`
are uniquely `(0, +1) = [P_2^{B_U}]` and `(0, -1) = [P_2^{B_U}[1]]`. By
[Claim 3](../CLAIMS.md#3-tau-tilting-finite-jasso-reductions-give-closed-interval-coverage-and-open-nonzero-fan-support),
`D^circ(U)` is covered by `{C_A(T) : T in 2-silt_U(A)}`, so `D^circ(U) intersect
S^circ(B)` is covered by the two `2`-cones `cone([U], [Y_-])` and `cone([U],
[Y_+])` corresponding to `P_2^{B_U}[1]` and `P_2^{B_U}`, lying on opposite sides
of `R_{>0}[U]` in `H_B` with `[Y_-] + [Y_+] in Z [U]`.

Starting from the rational ray `R_{>0} p_- <= S^circ(B)` (`which lies in
Sigma(A)` by `E`-finiteness) and stepping across `2`-cones `cone([U_t],
[U_{t+1}]) <= H_B` toward `theta_0`, no cone `cone([U_t], [U_{t+1}])` can contain
`theta_0 notin Sigma(A)`. Thus we obtain an infinite sequence `U_0, U_1, U_2, ...`
in `ind 2-psilt(A)` inside `cone(p_-, theta_0) \ {0} <= S^circ(B)` whose ray
angles strictly increase to a limit unit vector `theta_* in cone(p_-, theta_0)
intersect S^2 <= S^circ(B)`. By local finiteness of `Sigma(A) \ {0}`, `theta_*
notin Sigma(A)`. Choosing rational vectors in `cone^circ(theta_*, p_+) <=
S^circ(B)` converging to `theta_*` and taking summands on the `p_+` side of
`theta_*` yields `Y_k in ind 2-psilt(A)` (`k >= 1`) in `S^circ(B)` with
`[Y_k] / ||[Y_k]||_2 -> theta_*` from the opposite side of `theta_*` in `H_B`.
By [Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite),
since `theta_* in cone([U_t], [Y_k]) \ Sigma(A)`, we have
```text
Hom_{K^b(proj A)}(U_t, Y_k[1]) != 0   and   Hom_{K^b(proj A)}(Y_k, U_t[1]) != 0
```
for all `t >= 0` and all `k >= 1`.

**Step 2b (Heart uniqueness `W_{theta_*}(A) = Filt(B)`).** Let `X` be any simple
object of `W_{theta_*}(A)`. If `dimvec X` were not proportional to `dimvec B`,
then `H_X intersect H_B` would be a `1`-dimensional rational line containing
`theta_*`, forcing `theta_* in Sigma(A)` by `E`-finiteness, impossible. Thus
`H_X = H_B` and `theta_* in S^circ(X)`. Since `S^circ(X)` is open in `H_B` and
`[U_t] / ||[U_t]||_2 -> theta_*`, for large `t` both `[U_t]` and `[U_{t+1}]` lie
in `S^circ(X) intersect S^circ(B)`, making both `X` and `B` simple objects of
`W_{U_t direct-sum U_{t+1}}(A) ~= mod B_{U_t direct-sum U_{t+1}}`. Since `|U_t
direct-sum U_{t+1}| = 2`, `B_{U_t direct-sum U_{t+1}}` has rank `3 - 2 = 1`, hence
a unique simple module up to isomorphism, so `X ~= B` and `W_{theta_*}(A) =
Filt(B)`.

**Step 2c (Orthant split realization, Nilpotent Nakayama sign-constancy, and
homological extinction).** By [Claim 4](../CLAIMS.md#4-rational-planes-with-a-nonnegative-direction-are-finitely-covered),
`theta_* notin Sigma(A)` has all three coordinates nonzero; since `<theta_*,
dimvec B> = 0` with `dimvec B in Z_{>0}^3`, `theta_*` has both positive and
negative coordinates, so `theta_*` lies in a nontrivial open orthant
`O_{I_-, I_+}` (`|I_-|, |I_+| in {1, 2}`). Choose `t_0 >= 1` and `k_0 >= 1` so
that `[U_t] in O_{I_-, I_+}` for all `t >= t_0` and `[Y_k] in O_{I_-, I_+}` for
all `k >= k_0`, and also inside a strictly convex subsector of `S^circ(B)` so
that for every `t >= t_0 + 1`, `[U_{t-1}] + [U_{t+1}] = m_t [U_t]` with `m_t in
Z_{>=1}`. Moreover, under Jasso's poset isomorphism `red_{U_t} : 2-silt_{U_t}(A)
->~ 2-silt(B_{U_t})`, one of `{U_{t-1}, U_{t+1}}` (`call it X_{t,+}`) reduces to
`P_2^{B_{U_t}}` (`a summand of the maximum silting object B_{U_t}`, i.e. of the
Bongartz completion `T_max(U_t)`) and the other (`call it X_{t,-}`) reduces to
`P_2^{B_{U_t}}[1]` (`a summand of the minimum silting object B_{U_t}[1]`, i.e. of
`T_min(U_t)`). Since `T_max(U_t) >= T_min(U_t)` in `2-silt(A)`,
`Hom_{K^b(proj A)}(X_{t,+}, X_{t,-}[1]) = 0`.

By [Claim 48](../CLAIMS.md#48-grassmannian-chambers-are-unimodular-with-convex-orthogonal-polytopes-rank-three-two-cycles-exist-and-orthants-reduce-to-split-bipartite-systems)
(`Theorem 4`) and [Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness)
(`Theorem 1`), complexes in `O_{I_-, I_+}` correspond `g`-vector-compatibly to
objects of the hereditary exact subcategory `E(R, M, 0) <= mod-Lambda` (`R =
(e_- A e_-) x (e_+ A e_+)`, `M = e_- A e_+`, `Lambda = [R, D(M); 0, R]`), with
`Hom_{K^b(proj A)}(X, Y[1]) ~= coker(Psi_{d_X, d_Y}) ~= Ext^1_Lambda(Z(X), Z(Y))`
and `Ext^i_Lambda(Z_1, Z_2) = 0` for all `i >= 2` on `E(R, M, 0)`. Applying
`Lemma 1.1` of [2026-11-11-152349](2026-11-11-152349-rank-two-grassmannian-finiteness-and-socle-halfspace-coverage.md)
at each `t >= t_0 + 1` gives in `mod-Lambda` either:
- **Type `+`**: `0 -> Z(U_{t+1}) -> Z(U_t)^(m_t) -> Z(U_{t-1}) -> 0`, or
- **Type `-`**: `0 -> Z(U_{t-1}) -> Z(U_t)^(m_t) -> Z(U_{t+1}) -> 0`.

By the Nilpotent Nakayama argument (`Step 2` of
[2026-11-11-152349](2026-11-11-152349-rank-two-grassmannian-finiteness-and-socle-halfspace-coverage.md),
lines 285--318, which uses only that `Z(U_t)` are pairwise nonisomorphic
finite-dimensional indecomposable `Lambda`-modules), either every `t >= t_0 + 1`
has Type `+`, or every `t >= t_0 + 1` has Type `-`. Put `U_* := U_{t_0 + 1}`.

- **Case `+` (Type `+` for all `t >= t_0 + 1`):** Since `U_*` and `U_{t_0 + 2}`
  are adjacent (`U_* direct-sum U_{t_0 + 2} in 2-psilt(A)`), `Ext^1_Lambda(Z(U_t),
  Z(U_*)) = 0` holds for `t = t_0 + 1, t_0 + 2`, and by induction on `t` using
  `Ext^1_Lambda(Z(U_t), Z(U_*))^(m_t) -> Ext^1_Lambda(Z(U_{t+1}), Z(U_*)) ->
  Ext^2_Lambda(Z(U_{t-1}), Z(U_*)) = 0`, we obtain `Hom_{K^b(proj A)}(U_t,
  U_*[1]) = Ext^1_Lambda(Z(U_t), Z(U_*)) = 0` for **all** `t >= t_0 + 1`.
  Put `M_* := H^0(U_*) in mod A`. Because `[U_*] in O_{I_-, I_+}` has nonzero
  positive coordinate `b(U_*) != 0` and `U_*` is minimal, `M_* != 0`. In
  `D^b(mod A)`, the canonical truncation triangle `H^{-1}(U_*)[2] -> U_*[1] ->
  M_*[1] -> H^{-1}(U_*)[3]` gives `Hom_{D^b}(X, U_*[1]) ~= Hom_{D^b}(X, M_*[1])`
  for **every** `X in K^{[-1,0]}(proj A)` (`since Hom_{D^b}(X, N[2]) = 0 =
  Hom_{D^b}(X, N[3])`). Hence `Hom_{D^b}(U_t, M_*[1]) = 0`, i.e. `M_* in
  T-bar_{[U_t]}(A)` (Theorem 1(2)), for all `t >= t_0 + 1`. Letting `t ->
  infinity` gives `M_* in T-bar_{theta_*}(A)`. If `M_*` had a nonzero quotient
  `M_* ->> Q != 0` with `<theta_*, dimvec Q> = 0`, then `0 != Q in
  W_{theta_*}(A) = Filt(B)` (Step 2b), yielding a nonzero composite `M_* ->> Q
  ->> B`, impossible since `B in W_{U_*}(A) <= F-bar_{[U_*]}(A)` gives
  `Hom_A(M_*, B) = Hom_{D^b}(U_*, B) = 0`! Thus `<theta_*, dimvec Q> > 0` for all
  `M_* ->> Q != 0` (`a finite set of dimension vectors`), so for `k >= k_0`
  sufficiently large `M_* in T_{[Y_k]}(A) <= T-bar_{[Y_k]}(A)`, giving
  `Hom_{K^b}(Y_k, U_*[1]) ~= Hom_{D^b}(Y_k, M_*[1]) = 0`, contradicting Step 2a!
- **Case `-` (Type `-` for all `t >= t_0 + 1`):** Applying `Hom_Lambda(Z(U_*), -)`
  to `0 -> Z(U_{t-1}) -> Z(U_t)^(m_t) -> Z(U_{t+1}) -> 0` yields the exact
  sequence `Ext^1_Lambda(Z(U_*), Z(U_t))^(m_t) -> Ext^1_Lambda(Z(U_*), Z(U_{t+1}))
  -> Ext^2_Lambda(Z(U_*), Z(U_{t-1})) = 0`, so by induction `Hom_{K^b(proj A)}(U_*,
  U_t[1]) = Ext^1_Lambda(Z(U_*), Z(U_t)) = 0` for all `t >= t_0 + 1`. Passing to
  `A^op` via `(-)^vee := RHom_A(-, A)[1] : K^{[-1,0]}(proj A)^op ->~
  K^{[-1,0]}(proj A^op)` (`which sends [X] |-> -[X]`, `B |-> D(B) in brick(A^op)`,
  `theta_* |-> -theta_* in S^circ_{A^op}(D(B)) \ Sigma(A^op)`, and
  `Hom_{K^b(proj A^op)}(U_t^vee, U_*^vee[1]) ~= Hom_{K^b(proj A)}(U_*, U_t[1]) = 0`)
  reduces Case `-` directly to Case `+` over `A^op`, yielding
  `Hom_{K^b(proj A)}(U_*, Y_k[1]) = 0` for large `k`, again contradicting Step 2a!

Both cases fail, proving `Wall(A) <= Sigma(A)`. For any brick `B` with
`S^circ(B) != empty`, `Theta_B intersect S^2` is compact and contained in
`Wall(A) \ {0} <= Sigma(A) \ {0}`; by openness and local finiteness of
`Sigma(A) \ {0}`, `Theta_B` is covered by finitely many cones of `Sigma(A)`.
Finally, `K_0(proj A)_R \ cl(Wall(A)) = union.disjoint_{T in 2-silt(A)} C^+(T)`
(`Asai, Theorem 3.17`) implies that every `theta_* in S^2 \ Sigma(A)` lies in
`cl(Wall(A)) \ Wall(A)` and satisfies `W_{theta_*}(A) = 0`, `T-bar_{theta_*}(A)
= T_{theta_*}(A)`, and `F-bar_{theta_*}(A) = F_{theta_*}(A)`.

**(3)** In the Grassmannian embedding `E_Gamma <= mod-Gamma` (`rank Gamma = 4`,
colocal brick `B` of dimension vector `(c^-_1, c^-_2, c^-_3, 1)`) of an active
cone `C_{C_1}(W)` of a minimal rank-`3` Demonet counterexample `A`, `K_{miss}^W`
is homeomorphic (`via sum_{r=1}^3 alpha_r [W_r]`) to `(C_{C_1}(W) \ Sigma(A))
intersect S^2`, hence is compact, zero-dimensional, and contained in
`int(Delta^2)` ([Claim 47](../CLAIMS.md#47-rank-two-grassmannian-finiteness-and-socle-halfspace-coverage)).
Let `alpha_* in K_{miss}^W` and suppose `X` is a simple object of
`W_{theta_{alpha_*}^Gamma}(Gamma)` (`dimvec_Gamma X = (u_1, u_2, u_3, w)`). Then
`<alpha_*, u - w c^-> = 0` (`u = (u_1, u_2, u_3) in Z^3`).

- **Subcase `dim_Q span_Q(alpha_1, alpha_2, alpha_3) = 3`:** Here `u - w c^- = 0`,
  so `dimvec_Gamma X = w . dimvec_Gamma B`, hence `<theta_z^Gamma, dimvec_Gamma X>
  = 0` for **all** `z in R^3`! Since `X` is `theta_{alpha_*}^Gamma`-stable,
  `U_X := {z in Delta^2 : X is theta_z^Gamma-stable}` is an open neighborhood of
  `alpha_*` in `Delta^2`. Pick a sequence of chambers `C_k` of `Sigma_E`
  approaching `alpha_*`; by Part (1) (`applied to Sigma(A)`), `diam(C_k) -> 0`,
  so for large `k` an interior wall `F = U_1 direct-sum U_2` (`s = 2`) of `C_k`
  lies inside `U_X intersect int(Delta^2)`. Then both `X` and `B` are simple
  objects of `W_F(Gamma) ~= mod B_F` (`where rank B_F = 4 - 2 = 2`); by
  [Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems)
  (`Theorem 3(2)` with `m = 3, s = 2`), `W_F(Gamma)` has two simples `B` and `X_2`,
  and the two completions `Z_+, Z_-` of `F` in `E_Gamma` map to `+-[P_2^{B_F}]`
  under `pi_F`, hence satisfy `<g_Gamma(Z_+), dimvec_Gamma X_2> != 0`. Since
  `diam(C_k) -> 0`, `bar(a)(Z_+) in U_X` for large `k`, whereas `<g_Gamma(Z_+),
  dimvec_Gamma X> = 0`. Thus `X !~= X_2`, forcing `X ~= B`.
- **Subcase `dim_Q span_Q(alpha_1, alpha_2, alpha_3) = 2`:** Here `u - w c^-` is
  a nonzero integral vector (`if u - w c^- = 0`, the previous subcase already
  gives `X ~= B`), cutting out a `1`-dimensional rational line `L_X := {z in
  Delta^2 : <z, u - w c^-> = 0}` through `alpha_*`. If `X !~= B`, then inside the
  open segment `S_X^circ := {z in L_X : X is theta_z^Gamma-stable}` containing
  `alpha_*`, every rigid ray `U in ind E_Gamma` with `bar(a)(U) in S_X^circ` has
  both `B` and `X` nonisomorphic simple objects in `W_U(Gamma) ~= mod B_U` (`rank
  B_U = 4 - 1 = 3`). By
  [Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems)
  (`Theorem 3(2)` with `s = 1`), the rank-`2` corner `B-bar_U` (`cutting out e_B`)
  is `E`-finite, so cutting out `e_X` as well yields a rank-`1` `E`-finite corner
  `B-bar-bar_U` whose unique two silting objects `[B-bar-bar_U]` and
  `[B-bar-bar_U[1]]` give a `2`-valent monotone rigid chain `Z_0, Z_1, Z_2, ...`
  in `E_Gamma` along `S_X^circ` converging to a missing point `alpha'_* in
  S_X^circ \ Sigma_E`. Because `bar(a)(Z_1) in S_X^circ` places both `B` and `X`
  in `W_{Z_1}(Gamma) <= F-bar_{g_Gamma(Z_1)}(Gamma) = Z_1^perp`, we have
  `Hom_Gamma(Z_1, B) = 0 = Hom_Gamma(Z_1, X)`, and the Nilpotent Nakayama +
  `pd_Gamma <= 1` extinction argument (`Steps 2--4` of
  [2026-11-11-152349](2026-11-11-152349-rank-two-grassmannian-finiteness-and-socle-halfspace-coverage.md))
  yields a contradiction.

Thus `W_{theta_{alpha_*}^Gamma}(Gamma) = Filt(B)` for **every** `alpha_* in
K_{miss}^W`. Now fix any rigid `Z in E_Gamma`. By `Lemma 1.3` of
[2026-11-11-152349](2026-11-11-152349-rank-two-grassmannian-finiteness-and-socle-halfspace-coverage.md)
and [Claim 48](../CLAIMS.md#48-grassmannian-chambers-are-unimodular-with-convex-orthogonal-polytopes-rank-three-two-cycles-exist-and-orthants-reduce-to-split-bipartite-systems)
(`Theorem 2`), `P_{left}(Z) = {z in Delta^2 : Z in T-bar_{theta_z^Gamma}(Gamma)}`
(`i.e. theta_z^Gamma(Q) >= 0 for all nonzero quotients Z ->> Q != 0`). If
`alpha_* in P_{left}(Z) intersect K_{miss}^W`, no nonzero quotient `Z ->> Q != 0`
can satisfy `theta_{alpha_*}^Gamma(Q) = 0` (`else 0 != Q in
W_{theta_{alpha_*}^Gamma}(Gamma) = Filt(B) gives Z ->> Q ->> B, contradicting
Hom_Gamma(Z, B) = 0`!). Thus `theta_{alpha_*}^Gamma(Q) > 0` strictly for all
`Z ->> Q != 0`, so `alpha_* in int_{Delta^2}(P_{left}(Z))`. Hence
`bd_{Delta^2}(P_{left}(Z)) intersect K_{miss}^W = empty`; passing to the dual
Grassmannian system (`Lemma 1.2` of
[2026-11-11-152349](2026-11-11-152349-rank-two-grassmannian-finiteness-and-socle-halfspace-coverage.md))
likewise gives `bd_{Delta^2}(P_{right}(Z)) intersect K_{miss}^W = empty`. Finally,
`P_{left}(Z) intersect P_{right}(Z) = Star(bar(a)(Z)) <= Sigma_E`
([Claim 48](../CLAIMS.md#48-grassmannian-chambers-are-unimodular-with-convex-orthogonal-polytopes-rank-three-two-cycles-exist-and-orthants-reduce-to-split-bipartite-systems)),
so `K_{miss}^W intersect P_{left}(Z)` and `K_{miss}^W intersect P_{right}(Z)` are
disjoint clopen subsets of `K_{miss}^W`. QED.

---

## 3. Base-change brick discreteness, total real instability, and generic-brick faithfulness

### Theorem 3

Let `k = k-bar` be an algebraically closed field of arbitrary characteristic.

1. **(Algebraically closed base-change invariance of fixed-dimension brick
   finiteness)** Let `B` be a finite-dimensional `k`-algebra, `d >= 1` an
   integer, and `L = L-bar` any algebraically closed field extension of `k`. Then
   `B` has only finitely many isomorphism classes of `d`-dimensional bricks over
   `k` if and only if `B_L := B tensor_k L` has only finitely many isomorphism
   classes of `d`-dimensional bricks over `L`; in that case, every
   `d`-dimensional `B_L`-brick is isomorphic to `N tensor_k L` for a unique (`up
   to isomorphism`) `d`-dimensional `B`-brick `N`.
2. **(Total real instability, smaller-brick filtration, and faithfulness)** Let
   `A` be a `(rank A, dim_k A)`-minimal counterexample over `k = k-bar` either to
   `Conj:CKW` (`EF(A) => BD(A)`) or to universal `BT II => Demonet` (`so rank A =
   n >= 3` by [Claim 1](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples)),
   and let `d >= 1` be the least integer such that `A` has infinitely many
   nonisomorphic `d`-dimensional bricks over `k`. Then there exists a
   finitely generated algebraically closed extension `L / k` (`of transcendence
   degree 1`) and a `d`-dimensional `A_L`-brick `M_L` not isomorphic to `N
   tensor_k L` for any `N in mod A`, satisfying:
   - **(a)** `B_{< d}(A) := {S in brick(A) : dim_k S < d}` is **finite**, and
     every proper nonzero `A_L`-submodule and proper nonzero `A_L`-quotient of
     `M_L` lies in `Filt(B_{< d}(A) tensor_k L)`;
   - **(b)** `M_L notin W_eta(A_L)` for **every** nonzero real weight `eta in
     R^n \ {0}`, equivalently `dimvec(M_L) in Z_{>0}^n` lies in the open
     `R^n`-interior of `cone_{>=0}{dimvec Y : 0 != Y < M_L}`;
   - **(c)** `A intersect ann_{A_L}(M_L) = 0` (`so x . M_L != 0 for every 0 != x
     in A`), and if `A` has only finitely many unfaithful bricks over `k` (`which
     holds automatically when all proper quotients of A are brick-finite, in
     particular for any minimal counterexample to BT II => Demonet` by
     [Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation)),
     then `ann_{A_L}(M_L) = 0` (`M_L` is faithful over `A_L`).

### Proof of Theorem 3

**(1)** In the affine variety `Mod_d(B) <= Hom_k(B, M_d(k))` of `d`-dimensional
`B`-module structures on `k^d` (`acted on by GL_d`), because `k = k-bar`, a module
`M` is a brick iff `dim_k End_B(M) = 1` (`Schur's lemma + finite-dimensional
division k-algebras equal k`), which by upper semicontinuity of `M |-> dim
End_B(M)` cuts out a Zariski-open `GL_d`-invariant subscheme `Brick_d(B) <=
Mod_d(B)` whose base change `Brick_d(B)_L` is `Brick_d(B_L)`. If `B_L` has
finitely many `d`-dimensional bricks, then `B` does too because `(N_1 tensor_k L)
~= (N_2 tensor_k L)` implies `N_1 ~= N_2` (`Noether--Deuring`). Conversely,
suppose `Brick_d(B)(k)` is a finite union of `GL_d(k)`-orbits `GL_d(k) . m_1
union ... union GL_d(k) . m_r`. By Chevalley's theorem, the morphism `Phi :
coprod_{j=1}^r GL_d -> Brick_d(B)` (`(g, j) |-> g . m_j`) has constructible image,
so `Z := Brick_d(B) \ im(Phi)` is a constructible `k`-subset of `Brick_d(B)` with
`Z(k) = empty`. By Hilbert's Nullstellensatz (`since k = k-bar`), `Z` is the
empty scheme (`Z = empty`), hence `Phi_L : coprod_{j=1}^r (GL_d)_L -> Brick_d(B_L)`
is also surjective on `L`-points! Thus every `d`-dimensional `B_L`-brick lies in
`GL_d(L) . m_j`, i.e. is isomorphic to `N_j tensor_k L`.

**(2)** Since `Brick_d(A)(k)` has infinitely many `GL_d(k)`-orbits and `dim
Brick_d(A) < infinity`, Rosenlicht's theorem / standard constructible orbit
stratification yields an irreducible `1`-dimensional locally closed curve `C <=
Brick_d(A)` over `k` such that distinct `c != c'` in a cofinite (`nonempty
Zariski-open`) subset `U <= C` lie in distinct `GL_d(k)`-orbits (`if every
irreducible component of Brick_d(A) had an open orbit, induction on dimension
would stratify Brick_d(A) into finitely many orbits`). Let `K = k(U)` (`function
field of C`), `L = K-bar`, and `M_L` the geometric generic fiber `M_eta tensor_K
L` of the tautological `A tensor_k O(U)`-module on `U`. Since `dim_k End_A(M_c)
= 1` on `U(k)`, upper semicontinuity gives `dim_L End_{A_L}(M_L) = 1`, so `M_L`
is a `d`-dimensional `A_L`-brick. If `M_L ~= N tensor_k L` for some `N in mod A`,
then `M_eta` and `N tensor_k K` become isomorphic over a finite extension of `K`,
hence over `O(U')` after an etale/finite dominant base change `U' -> U`, forcing
`M_c ~= N` for cofinite `c in U(k)`, contradicting pairwise nonisomorphism on
`U(k)`.

- **Proof of (a):** By minimality of `d`, `A` has only finitely many
  `d'`-dimensional bricks over `k` for each `1 <= d' < d`, so `B_{< d}(A)` is
  finite. By Part (1), for every `1 <= d' < d`, every `d'`-dimensional
  `A_L`-brick belongs to `B_{< d}(A) tensor_k L`. Every nonzero finite-dimensional
  `A_L`-module `Y` admits a finite brick filtration by induction on `dim_L Y`: if
  `Y` is not a brick, `End_{A_L}(Y)` is not a division ring (`since L = L-bar`),
  so any nonzero non-unit `f in End_{A_L}(Y)` has `0 != ker(f) < Y` and `0 !=
  im(f) < Y`, giving `0 -> ker(f) -> Y -> im(f) -> 0` with `dim_L ker(f), dim_L
  im(f) < dim_L Y`. When `dim_L Y < d`, every brick factor has `L`-dimension
  `< d` and hence belongs to `B_{< d}(A) tensor_k L`.
- **Proof of (b):** First let `theta in Q^n \ {0}` be any nonzero **rational**
  weight. Because `A` is `E`-finite over `k = k-bar`, `theta in C^+_A(U)` for a
  unique nonzero basic `U in 2-psilt(A)`. By
  [Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation)
  (`Part (1)`), `U_L := U tensor_k L in 2-psilt(A_L)` has `[U_L] = [U]` (`so
  theta in C^+_{A_L}(U_L)`), and the Jasso reduction `B_U` has `rank(B_U) = n -
  |U| < n` and is `E`-finite, hence **brick-discrete over `k`** by `(rank A,
  dim_k A)`-minimality of `A` (`in both Conj:CKW and BT II => Demonet`). Moreover,
  Jasso's reduction equivalence `phi_{U_L} : W_theta(A_L) = W_{U_L}(A_L) ->~
  mod-(B_U)_L` commutes with flat field extension `(-) tensor_k L`. If `M_L in
  W_theta(A_L)`, then `phi_{U_L}(M_L)` is a brick in `mod-(B_U)_L`, so Part (1)
  gives `phi_{U_L}(M_L) ~= N_0 tensor_k L` for some `N_0 in brick(B_U)`; setting
  `N := phi_U^{-1}(N_0) in W_U(A)` gives `M_L ~= N tensor_k L`, contradicting that
  `M_L` is not defined over `k`.

  Therefore `M_L notin W_theta(A_L)` for every `theta in Q^n \ {0}`. Since every
  proper corner `e A e` is `E`-finite of strictly smaller rank ([Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation)),
  hence brick-discrete over `k`, Part (1) implies `v_0 := dimvec(M_L) in Z_{>0}^n`
  (`and d >= n >= 3`, so `S := {dimvec Y in Z^n : 0 != Y < M_L}` is nonempty and
  finite). For any real weight `eta in R^n`, `M_L in W_eta(A_L)` iff `<eta, v_0>
  = 0` and `<eta, v> <= 0` for all `v in S`. Because `v_0 in Z^n` and `S <= Z^n`
  is finite, the cone `P := {eta in R^n : <eta, v_0> = 0 and <eta, S> <= 0}` is
  defined over `Q`; if `P != {0}`, Gauss--Jordan / Farkas over `Q` gives `theta
  in P intersect (Q^n \ {0})`, contradicting `M_L notin W_theta(A_L)`. Hence `P =
  {0}`, i.e. `M_L notin W_eta(A_L)` for **every** `eta in R^n \ {0}`. By Farkas's
  lemma, `P = {0}` is equivalent to `pi(cone_{>=0}(S)) = R^n / R v_0` (`where pi :
  R^n ->> R^n / R v_0`). Choosing positive combinations of `pi(S)` summing to `0`
  and spanning `R^n / R v_0` yields `sum_{v in S} c_v v = lambda v_0` (`c_v >= 0`,
  `pi(supp c)` spanning `R^n / R v_0`); evaluating total dimension `<1, -> > 0`
  forces `lambda > 0`, so `v_0 in int(cone_{>=0}(S))`.
- **Proof of (c):** If `0 != I_0 := A intersect ann_{A_L}(M_L)`, then `M_L` is a
  `d`-dimensional brick over `(A / I_0)_L`. Since `I_0 != 0` is a nonzero two-sided
  ideal of `A`, `A / I_0` is `E`-finite ([Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation))
  with `dim_k(A / I_0) < dim_k A` and `rank(A / I_0) <= rank A`, so `A / I_0` is
  brick-discrete over `k` by `(rank A, dim_k A)`-minimality of `A` (`in both
  Conj:CKW and BT II => Demonet`). Part (1) then forces `M_L` to be defined over
  `k`, a contradiction! Thus `A intersect ann_{A_L}(M_L) = 0`. Finally, suppose
  `A` has only finitely many unfaithful `k`-bricks. Shrinking the curve `U` by a
  finite set, every `c in U(k)` satisfies `ann_A(M_c) = 0`, i.e. the action map
  `rho_c : A -> End_k(M_c)` is injective (`rank = dim_k A`). Since rank of a
  linear map over `O(U)` at the generic point equals the maximum rank at closed
  points, `rho_L : A_L -> End_L(M_L)` also has rank `dim_k A = dim_L A_L`, i.e.
  `ann_{A_L}(M_L) = ker(rho_L) = 0`. QED.

---

## 4. Sharp `9`-dimensional counterexample to global `E`-finiteness of `Lambda(I_-, I_+)`

### Theorem 4

Let `k` be **any** field, and let `A := k Q / (y^2)` be the bound quiver algebra
of the `3`-vertex quiver
```text
0 --c--> 2 --a--> 1  (with a loop y : 1 -> 1, relation y^2 = 0).
```
1. `dim_k A = 9` (`basis: e_0, e_1, y, e_2, c, a, a y, c a, c a y`), and `A` is a
   special biserial string algebra (`at each vertex <= 2 incoming and <= 2
   outgoing arrows; for each arrow at most one composable predecessor and
   successor outside (y^2)`). Since the only unoriented cycle in `Q` is the loop
   `y` with `y^2 = 0`, `A` has **zero band modules** and **exactly `15`
   indecomposable string modules** (`up to isomorphism`):
   `0`, `1`, `2`, `c`, `ca`, `cay`, `c a y^(-1)`, `c a y a^(-1)`,
   `c a y^(-1) a^(-1)`, `c a y a^(-1) c^(-1)`, `a^(-1)`, `y`, `y a^(-1)`,
   `y^(-1) a^(-1)`, and `a y a^(-1)`.
   Hence `A` is representation-finite, brick-finite, and `E`-finite over every
   field `k`.
2. For the bipartition `I_- = {2}` and `I_+ = {0, 1}` (`e_- = e_2`, `e_+ = e_0 +
   e_1`), the `8`-dimensional one-way split algebra
   ```text
   Lambda(I_-, I_+) := [ e_- A e_-    e_- A e_+ ]
                       [     0        e_+ A e_+ ]
   ```
   (`obtained by deleting e_+ A e_- = k c while keeping e_0 A e_1 = span_k(ca,
   cay)` and `e_2 A e_1 = span_k(a, ay)`) **fails `E`-finiteness** over every
   field `k` (`and over k = k-bar` has an infinite stable `1`-parameter brick
   family) at the `g`-vector `g = (-1, +1, -1) = [P^0] - [P^{-1}]` (`P^{-1} =
   Lambda e_0 direct-sum Lambda e_2`, `P^0 = Lambda e_1`, which lies **outside**
   `O_{I_-, I_+}`):
   - `End_Lambda(Lambda e_0) = k e_0`, `End_Lambda(Lambda e_2) = k e_2`, and
     `Hom_Lambda(Lambda e_0, Lambda e_2) = 0 = Hom_Lambda(Lambda e_2, Lambda e_0)`,
     so `dim_k End_Lambda(P^{-1}) = 1 + 1 = 2`;
   - `End_Lambda(P^0) = e_1 Lambda e_1 = span_k(e_1, y)` has dimension `2`;
   - `Hom_Lambda(P^{-1}, P^0) = (e_0 Lambda e_1) direct-sum (e_2 Lambda e_1) =
     span_k(ca, cay) direct-sum span_k(a, ay)` has dimension `2 + 2 = 4`;
   - for **every** `d in Hom_Lambda(P^{-1}, P^0)`, the homotopy map `Phi_d :
     End_Lambda(P^{-1}) direct-sum End_Lambda(P^0) -> Hom_Lambda(P^{-1}, P^0)`
     annihilates `(1_{P^{-1}}, 1_{P^0})`, so
     `dim_k im(Phi_d) <= 2 + 2 - 1 = 3 < 4 = dim_k Hom_Lambda(P^{-1}, P^0)`!
   Hence `Hom_{K^b(proj Lambda)}(X_d, X_d[1]) != 0` (`dim >= 1`) for every
   two-term complex `X_d` of `g`-vector `(-1, +1, -1)`. QED.

---

## Canonical implications

1. Upgrade [Claim 4](../CLAIMS.md#4-rational-planes-with-a-nonnegative-direction-are-finitely-covered)
   by removing the `U(A)` hypothesis from its rank-three stability-wall coverage
   statement (`every E-finite algebra of rank 3 over k = k-bar satisfies
   Wall(A) <= Sigma(A) and W_theta = 0 at every missing direction`, dropping
   `Claim 4`'s dependencies on `Claim 24` and `Claim 30`) and adding shrinking
   chamber diameter (`diam(C_k intersect S^(n-1)) -> 0` near missing directions).
2. Add Claim 49 in [CLAIMS.md](../CLAIMS.md) recording global cohomological
   wall sublinearity on `Sigma(A)` (`Theorem 1`), Grassmannian heart collapse and
   clopen orthogonal polytope separation in rank-three Demonet (`Theorem 2(3)`),
   base-change brick discreteness, total real instability `M_L notin W_eta(A_L)`,
   smaller-brick filtration, and faithfulness of minimal generic bricks for
   `Conj:CKW` and `BT II => Demonet` (`Theorem 3`), and the `9`-dimensional
   string-algebra counterexample to global `E`-finiteness of one-way split
   algebras (`Theorem 4`).
3. Update [ACTIVE.md](../ACTIVE.md), [LEDGER.md](../LEDGER.md), and
   antigravity-5296954f.md. All seven
   full-scope conjectures remain open. No `data/` file was produced.
