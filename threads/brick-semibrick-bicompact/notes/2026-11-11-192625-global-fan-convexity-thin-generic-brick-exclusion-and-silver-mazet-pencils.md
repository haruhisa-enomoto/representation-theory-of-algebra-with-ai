# Global fan convexity, thin generic-brick exclusion, and Silver--Mazet rank-drop pencils under `E`-finiteness

- **Timestamp:** 2026-11-11T19:26:25+09:00
- **Thread:** `brick-semibrick-bicompact`
- **Status:** `proved/agent; not independently audited or owner-checked`
- **Author:** Antigravity (`session 5296954f`)

## Summary

We establish four general-rank results advancing the unrestricted-rank attacks on
the Chindris--Kinser--Weyman stable-brick conjecture `Conj:CKW` (`EF(A) =>
BD(A)`), universal `BT II => Demonet`, Demonet's conjecture, and the
noncommutative generic-brick equivalence:

1. **Global segment convexity on `Sigma(A)`, arbitrary-codimension Bongartz
   exchange, and coordinate-subspace coverage (`Theorem 1`, arbitrary field, all
   ranks `n >= 1`)**:
   - Across any `2`-term presilting face `U = U_1 direct-sum ... direct-sum U_r
     in 2-psilt(A)` (`0 <= r <= n`, `m = n - r`), minimal left
     `add(U)`-approximations `g_j : T_j -> direct-sum_{u=1}^r U_u^(mu_{j, u})`
     (`mu_{j, u} in Z_{>= 0}`) of the non-`U` summands `T_1, ..., T_m` of the
     Bongartz completion `T_max(U)` fit into exact triangles
     `T_j -> direct-sum_{u=1}^r U_u^(mu_{j, u}) -> T_j^* -> T_j[1]` such that
     `T_min(U) ~= T_1^* direct-sum ... direct-sum T_m^* direct-sum U`,
     `red_U(T_j^*) ~= P_j^{B_U}[1]`, `[T_j] + [T_j^*] = sum_{u=1}^r mu_{j, u}
     [U_u]`, and `h_Q([T_j]) + h_Q([T_j^*]) >= sum_{u=1}^r mu_{j, u} h_Q([U_u])`
     (`dually for h^Q`) for every `Q in D^b(mod A)`.
   - Whenever `Sigma(A) \ {0}` is open and locally finite in `R^n \ {0}` (`which
     holds by Claim 3 whenever every proper Jasso reduction B_U for 0 != U in
     2-psilt(A) is tau-tilting finite, in particular at every minimal-rank
     counterexample to Demonet or BT II => Demonet`), the cohomological wall
     heights `h_Q` and `h^Q` ([Claim 49](../CLAIMS.md#49-cohomological-wall-heights-bend-convexly-minimal-generic-bricks-are-totally-real-unstable-and-one-way-split-algebras-can-lose-global-e-finiteness))
     are **continuous and convex on every line segment `[x, y] <= Sigma(A)`**
     (`and on every convex subset of Sigma(A)`).
   - Whenever an idempotent corner `e_J A e_J` (`emptyset != J <= {1, ..., n}`)
     is `tau`-tilting finite, the fully faithful homotopy induction
     `A e_J tensor_{e_J A e_J} - : K^{[-1,0]}(proj e_J A e_J) -> K^{[-1,0]}(proj A)`
     covers the coordinate subspace `R^J <= R^n` by finitely many `2`-term
     presilting cones of `A`; hence if all proper corners are `tau`-tilting
     finite, every missing direction `theta in S^{n-1} \ Sigma(A)` has **all `n`
     coordinates nonzero**.
2. **Exclusion of thin generic bricks over arbitrary division rings and
   finiteness of `pd <= 1` / `id <= 1` bricks (`Theorem 2`, `k = k-bar`, all
   ranks `n >= 1`)**:
   - Every `E`-finite finite-dimensional `k`-algebra `A` admits **no** generic
     brick `G` (`infinite-dimensional indecomposable endofinite module with
     division ring D = End_A(G)^op`, **without any commutativity or finite-centre
     assumption on `D`**) satisfying `dim_D(e_i G) <= 1` for all `1 <= i <= n`;
     contrapositively, any algebra `A` over `k = k-bar` admitting a `D`-thin
     generic brick is `E`-infinite (`failing the projective presentation
     dimension bound of Claim 20 on a two-vertex or alternating-cycle corner of
     A / ann_A(G)`) and therefore admits an infinite fixed-dimension semibrick
     stable for one common integral weight ([brick-conjectures:5](../../brick-conjectures/CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family)).
     Likewise, for any field extension `L / k`, every finite-dimensional
     `A_L`-brick `M` over an `E`-finite `k`-algebra `A` with `dim_L(e_i M) <= 1`
     for all `i` is isomorphic to `N tensor_k L` for a brick `N in mod A`.
   - Every `E`-finite `k`-algebra `A` (`without assuming brick-discreteness`) has
     **only finitely many bricks of projective dimension at most `1` and only
     finitely many bricks of injective dimension at most `1`**; every such brick
     is ordinarily rigid (`Ext^1_A(B, B) = 0`) and has dimension bounded by
     `max(1 / sqrt(c_A), 1 / sqrt(c_{A^op}))` for the Euler-gap constant of
     [Claim 20](../CLAIMS.md#20-e-finiteness-forces-a-uniform-quadratic-euler-gap).
3. **Simple-Artinian ring epimorphisms, total projective non-invertibility, and
   Silver--Mazet rank-drop pencils (`Theorem 3`, `k = k-bar`, all ranks `n >= 3`)**:
   - Every finite-dimensional `k`-brick `M` (`dim_k M = d`) defines a `k`-algebra
     **ring epimorphism** `varphi_M : A -> End_k(M) ~= Mat_d(k)` into a simple
     Artinian ring, and `M_1 ~= M_2` in `mod A` iff `varphi_{M_1}, varphi_{M_2}`
     are equivalent ring epimorphisms.
   - Let `A` be a `(rank A, dim_k A)`-minimal counterexample over `k = k-bar` to
     `Conj:CKW` (`EF(A) => BD(A)`) or to universal `BT II => Demonet`, with
     least brick-continuous dimension `d >= n + 1 >= 4` (`Theorem 2(1)`) and
     associated curve family `{M_c}_{c in U_0(k)}` specializing a commutative
     generic brick `G` (`End_A(G) = K = k(U_0)`, `trdeg_k K = 1`, `dim_K G = d`).
     Then `varphi_G : A >-> End_K(G) ~= Mat_d(K)` is an **injective** `k`-algebra
     ring epimorphism satisfying **total projective non-invertibility**: a
     morphism `Phi : P_- -> P_+` in `proj(A)` has `Hom_A(Phi, G)` bijective over
     `K` **if and only if** `Phi` is already an isomorphism in `proj(A)`.
   - For every vertex `i_0` (`v_{i_0} = dim_K(e_{i_0} G) >= 1`) and every
     nonconstant `f in K \ k`, Silver--Mazet elimination yields `Q_-, Q_+ in
     proj(A)`, `P_0 : Q_- -> Q_+`, and `r : Q_- -> P_{i_0}`, `c_vec : P_{i_0} ->
     Q_+` (`factoring through a single indecomposable projective P_{i_0}`), an
     integer `R_0 = rank_K Hom_A(P_0, G) >= v_{i_0}`, and a nonempty Zariski-open
     curve `U_2 <= U_0` such that along the affine pencil
     `P(mu) := P_0 - mu (c_vec o r) in Hom_A(Q_-, Q_+)` (`mu in k`), every
     `c in U_2(k)` (`with mu_c := 1 / f(c) in k^*`) satisfies
     `rank_k Hom_A(P(mu_c), M_c) = R_0 - v_{i_0}` while
     `rank_k Hom_A(P(mu), M_c) = R_0` for all `mu != mu_c`. Consequently,
     `{X_{P(mu_c)} : c in U_2(k)}` realizes infinitely many pairwise
     non-homotopy-equivalent non-rigid two-term complexes in `K^{[-1,0]}(proj A)`
     avoiding the open rigid orbit of `Hom_A(Q_-, Q_+)`.
4. **Two-sided-socle support disjointness and cohomological transfer in
   `Conj:CKW` (`Theorem 4`, `k = k-bar`, all ranks `n >= 3`)**:
   - In any `(rank A, dim_k A)`-minimal counterexample `A` to `Conj:CKW` or
     `BT II => Demonet`, every nonzero element `0 != gamma_0 in e_{i_0}(I_2(A)
     intersect rad A)e_{j_0}` satisfies `i_0 != j_0` (`so e_i(I_2(A) intersect
     rad A)e_i = 0 for all i`) and acts on `M_L` (`L = K-bar`) with rank `r :=
     dim_L(gamma_0 M_L) >= 1`, producing exact sequences
     `0 -> S_{i_0, L}^(r) -> M_L -> Q_L -> 0` and
     `0 -> K_L -> M_L -> S_{j_0, L}^(r) -> 0` where `Q_L, K_L` are modules over
     the brick-discrete quotient `(C_1)_L = (A / k gamma_0)_L`.
   - For every minimal `X in K^{[-1,0]}(proj A)` (`with no nonzero contractible
     summand`), `Hom_{D^b(mod A_L)}(X_L, M_L[1]) ~= Hom_{D^b(mod (C_1)_L)}((X
     tensor_A C_1)_L, Q_L[1])` whenever `g_{i_0}(X) >= 0`, and dually
     `Hom_{D^b(mod A_L)}(X_L, M_L) ~= Hom_{D^b(mod (C_1)_L)}((X tensor_A C_1)_L,
     K_L)` whenever `g_{j_0}(X) <= 0`.

---

## Conventions

Modules are finite-dimensional left modules unless explicitly marked as generic
or infinite-dimensional. For a basic finite-dimensional `k`-algebra `A` with
primitive orthogonal idempotents `e_1, ..., e_n` summing to `1_A`, write
`P_i = A e_i`, `S_i = top(P_i)`, `K_0(proj A) ~= Z^n` (`with basis [P_1], ...,
[P_n]`), and `Sigma(A) <= R^n` for the `2`-term silting `g`-fan support. For
`Q in D^b(mod A)`, `h_Q, h^Q : Sigma(A) -> R_{>= 0}` denote the cone-wise linear
positively `1`-homogeneous height functions of
[Claim 49](../CLAIMS.md#49-cohomological-wall-heights-bend-convexly-minimal-generic-bricks-are-totally-real-unstable-and-one-way-split-algebras-can-lose-global-e-finiteness)
(`h_Q(sum b_i [T_i]) = sum b_i dim_k Hom_{D^b}(T_i, Q)` and
`h^Q(sum b_i [T_i]) = sum b_i dim_k Hom_{D^b}(Q, T_i)` for `b_i >= 0` on
`C_A(T)`).

---

## 1. Arbitrary-codimension Bongartz exchange, global segment convexity, and coordinate-subspace coverage

### Theorem 1

Let `k` be **any** field and `A` a basic finite-dimensional `k`-algebra of rank
`n >= 1`.

1. **(Generalized Bongartz--coBongartz exchange across arbitrary codimension)**
   Let `U = U_1 direct-sum ... direct-sum U_r in 2-psilt(A)` be basic (`0 <= r <=
   n`, `m := n - r`), let `T_max(U) = T_1 direct-sum ... direct-sum T_m
   direct-sum U in 2-silt_U(A)` be its Bongartz completion, and let `B_U :=
   End_{K^b(proj A)}(T_max(U)) / [U]` be the Jasso reduction (`with indecomposable
   projectives P_j^{B_U} = red_U(T_j)` for `1 <= j <= m`). For each `1 <= j <= m`,
   let
   ```text
   g_j : T_j -> U^(j) := direct-sum_{u=1}^r U_u^(mu_{j, u})   (mu_{j, u} in Z_{>= 0})
   ```
   be a minimal left `add(U)`-approximation of `T_j` in `K^b(proj A)`, and
   complete `g_j` to an exact triangle
   ```text
   T_j --g_j--> direct-sum_{u=1}^r U_u^(mu_{j, u}) -> T_j^* -> T_j[1].
   ```
   Then:
   - `T_j^* in K^{[-1,0]}(proj A)` is indecomposable (`1 <= j <= m`),
     `red_U(T_j^*) ~= P_j^{B_U}[1]` in `K^{[-1,0]}(proj B_U)`, and
     `T_min(U) ~= T_1^* direct-sum ... direct-sum T_m^* direct-sum U in
     2-silt_U(A)` is the co-Bongartz (`minimum`) completion of `U`;
   - in `K_0(proj A)`,
     ```text
     [T_j] + [T_j^*] = sum_{u=1}^r mu_{j, u} [U_u]   (mu_{j, u} in Z_{>= 0}, 1 <= j <= m);
     ```
   - for **every** `Q in D^b(mod A)` and every `1 <= j <= m`,
     ```text
     h_Q([T_j]) + h_Q([T_j^*]) >= sum_{u=1}^r mu_{j, u} h_Q([U_u])   and   h^Q([T_j]) + h^Q([T_j^*]) >= sum_{u=1}^r mu_{j, u} h^Q([U_u]).
     ```
2. **(Global continuity and convexity of `h_Q, h^Q` on `Sigma(A)`)** Assume
   `Sigma(A) \ {0}` is open and locally finite in `R^n \ {0}` (`which holds over
   any field k whenever every proper Jasso reduction B_U for 0 != U in 2-psilt(A)
   is tau-tilting finite by Claim 3`). Then for **every** `Q in D^b(mod A)`, `h_Q`
   and `h^Q` are continuous on `Sigma(A) \ {0}` (`and continuous at 0 along every
   finite union of cones, and globally continuous on every compact subset of
   Sigma(A)`) and **convex on every line segment `[x, y] <= Sigma(A)`** (`hence
   convex on every convex subset K <= Sigma(A)`).
3. **(Coordinate-subspace coverage from corners)** For any nonempty subset `J <=
   {1, ..., n}` (`e_J := sum_{i in J} e_i`), induction `F_J := A e_J
   tensor_{e_J A e_J} - : K^{[-1,0]}(proj e_J A e_J) -> K^{[-1,0]}(proj A)` is
   fully faithful on objects, morphisms, and `Ext^1` (`Hom_{K^b}(-, -[1])`),
   sending `2-psilt(e_J A e_J)` into `2-psilt(A)` while preserving `g`-vectors
   along the coordinate inclusion `R^J >-> R^n`. In particular, if `e_J A e_J` is
   `tau`-tilting finite, `R^J <= Sigma(A)` is covered by the finitely many cones
   `{C_A(F_J(V)) : V in 2-silt(e_J A e_J)}`; if every proper corner `e_J A e_J`
   (`1 <= |J| <= n - 1`) is `tau`-tilting finite, then `Sigma(A)` contains every
   coordinate hyperplane `{theta_i = 0}` (`1 <= i <= n`), so every missing
   direction `theta in S^{n-1} \ Sigma(A)` satisfies `theta_i != 0` for all
   `1 <= i <= n`.

### Proof of Theorem 1

**(1)** By definition of the Bongartz completion `T_max(U)` (`Brustle--Yang,
Lemma 2.13`; `Jasso, Proposition 3.13`; `Asai, arXiv:1905.02180v2, Proposition
4.3`), a minimal right `add(U)`-approximation `f : U' -> A[1]` (`U' in add(U)`)
fits into an exact triangle in `K^b(proj A)`:
```text
A -> X_0 --h--> U' --f--> A[1],
```
where `T_max(U) = basic(X_0 direct-sum U) = T_1 direct-sum ... direct-sum T_m
direct-sum U` (`so each T_j is an indecomposable direct summand of X_0`). Since
`A in K^{[0,0]}(proj A)` and `U' in K^{[-1,0]}(proj A)`, `X_0 in K^{[-1,0]}(proj
A)`. Applying `Hom_{K^b}(A, -[-1])` to `A -> X_0 --h--> U' -> A[1]` gives an
exact sequence
```text
0 = Hom_{K^b}(A, A[-1]) -> Hom_{K^b}(A, X_0[-1]) --h[-1]_*--> Hom_{K^b}(A, U'[-1]),
```
so `h[-1]_*` is injective. Write `X_0 = direct-sum_{s=1}^N T_{j_s} direct-sum U_0`
(`U_0 in add(U)`). Because `g_j : T_j -> U^(j)` is a left `add(U)`-approximation
(`and id_{U_0} : U_0 -> U_0` is one on `U_0`), `h : X_0 -> U'` factors through
`g_{X_0} := (direct-sum_s g_{j_s}) direct-sum id_{U_0}`. Since `h[-1]_*` is
injective, `(g_{X_0})[-1]_*` is injective, so each `g_j[-1]_* : Hom_{K^b}(A,
T_j[-1]) -> Hom_{K^b}(A, U^(j)[-1])` is injective (`1 <= j <= m`). Now `U^(j) in
K^{[-1,0]}(proj A)` and `T_j[1] in K^{[-2,-1]}(proj A)` imply `T_j^* in
K^{[-2,0]}(proj A)`, and the long exact sequence for `Hom_{K^b}(A, -)` on
`U^(j)[-2] -> T_j^*[-2] -> T_j[-1] --g_j[-1]--> U^(j)[-1]` yields
```text
0 = Hom_{K^b}(A, U^(j)[-2]) -> Hom_{K^b}(A, T_j^*[-2]) -> Hom_{K^b}(A, T_j[-1]) --g_j[-1]_*--> Hom_{K^b}(A, U^(j)[-1]),
```
forcing `Hom_{K^b}(A, T_j^*[-2]) = ker(g_j[-1]_*) = 0`. Hence `T_j^* in
K^{[-1,0]}(proj A)`.

By Aihara--Iyama (`arXiv:1007.1297, Theorem 2.31`), since `U` is presilting
(`Hom_{K^b}(U, U[!= 0]) = 0`), left mutation of the silting object `T_max(U)` at
`add(U)` produces a silting object `T^* := T_1^* direct-sum ... direct-sum T_m^*
direct-sum U` of `K^b(proj A)`, which therefore lies in `2-silt_U(A)`. Under
Jasso's reduction functor `red_U = Hom_{K^b}(T_max(U), -) / [U] : K^{[-1,0]}(proj
A) -> K^{[-1,0]}(proj B_U)` (`Asai, Proposition 4.4 / Iyama--Yang, arXiv:1411.7980,
Theorem 3.7`), `red_U(U^(j)) = 0` and `red_U(T_j) = P_j^{B_U}`, so the exact
triangle `T_j -> U^(j) -> T_j^* -> T_j[1]` maps to an isomorphism `red_U(T_j^*)
~= P_j^{B_U}[1]`. Since `red_U : 2-silt_U(A) -> 2-silt(B_U)` is an
order-preserving bijection (`Asai, Proposition 4.4(1)`) and `B_U[1] =
direct-sum_{j=1}^m P_j^{B_U}[1]` is the unique minimum `2`-term silting object of
`B_U`, each `T_j^*` is indecomposable (`pairwise nonisomorphic and outside
add(U)`) and `T^* ~= T_min(U)`.

Additivity of `[-]` on `T_j -> direct-sum_{u=1}^r U_u^(mu_{j, u}) -> T_j^* ->
T_j[1]` gives `[T_j] + [T_j^*] = sum_{u=1}^r mu_{j, u} [U_u]`. Applying the
cohomological functor `Hom_{D^b}(-, Q)` to `T_j[-1] -> direct-sum_u
U_u^(mu_{j, u})[-1] -> T_j^*[-1] -> T_j` gives the exact sequence
```text
Hom_{D^b}(T_j^*, Q) -> direct-sum_{u=1}^r Hom_{D^b}(U_u, Q)^(mu_{j, u}) -> Hom_{D^b}(T_j, Q),
```
whose `k`-dimension inequality is `sum_{u=1}^r mu_{j, u} h_Q([U_u]) <= h_Q([T_j])
+ h_Q([T_j^*])` (`since [T_j], [T_j^*], [U_u]` are single presilting rays where
`h_Q([Z]) = dim_k Hom_{D^b}(Z, Q)`). Applying `Hom_{D^b}(Q, -)` to `T_j ->
direct-sum_u U_u^(mu_{j, u}) -> T_j^*` gives the dual inequality for `h^Q`.

**(2)** Assume `Sigma(A) \ {0}` is open and locally finite in `R^n \ {0}`. For
any point `p in Sigma(A) \ {0}`, local finiteness supplies a compact neighborhood
`K_p <= Sigma(A) \ {0}` of `p` meeting only finitely many cones `C_A(T_1), ...,
C_A(T_s)` (`T_j in 2-silt(A)`). Since `h_Q` and `h^Q` are linear (`hence
continuous`) on each closed cone `C_A(T_j)` and agree on common faces
([Claim 49](../CLAIMS.md#49-cohomological-wall-heights-bend-convexly-minimal-generic-bricks-are-totally-real-unstable-and-one-way-split-algebras-can-lose-global-e-finiteness),
`Theorem 1(1)`), the pasting lemma for finite closed covers makes `h_Q` and `h^Q`
continuous on `K_p`, hence on `Sigma(A) \ {0}`. Now let `[x, y] <= Sigma(A)` be
any line segment (`x != y`).

- **Case 2a (`0 notin [x, y]`):** Since `[x, y] <= Sigma(A) \ {0}` is compact and
  `Sigma(A) \ {0}` is open and locally finite, there exists `eps > 0` such that
  the compact convex `eps`-neighborhood `K_eps := [x, y] + B_closed(0, eps)` lies
  in `Sigma(A) \ {0}` and meets only finitely many `2`-term silting cones
  `C_A(T_1), ..., C_A(T_M)`. Let `F_{<= n-2}` be the union of all faces `C_A(V)`
  of `T_1, ..., T_M` with `|V| <= n - 2`. Each such `C_A(V)` lies in a linear
  subspace `span_R(V)` of dimension `<= n - 2`. Under the linear quotient map
  `pi : R^n -> R^n / R(y - x) ~= R^{n-1}`, each `pi(span_R(V))` has dimension at
  most `n - 2 < n - 1`, so `pi(F_{<= n-2})` is a finite union of proper linear
  subspaces of `R^{n-1}`, hence closed with empty interior. Choose a sequence of
  vectors `v_k -> 0` in `R^n` (`||v_k||_2 < eps`) such that `pi(x + v_k) notin
  pi(F_{<= n-2})` for all `k`. Then the translated segment `[x_k, y_k] := [x +
  v_k, y + v_k] <= K_eps` is disjoint from `F_{<= n-2}`.

  Consider how `[x_k, y_k]` meets the cones `C_A(T_1), ..., C_A(T_M)`. If
  `[x_k, y_k]` meets the relative interior `C^+(W)` of a codimension-`1` wall
  (`|W| = n - 1`) with `y - x in span_R(W)`, then `[x_k, y_k] <= span_R(W)` and
  cannot exit `C^+(W)` (`since bd_{span_R(W)}(C_A(W)) <= F_{<= n-2}` is disjoint
  from `[x_k, y_k]`), so `[x_k, y_k] <= C_A(W)` and `t |-> h_Q((1-t)x_k + t y_k)`
  is affine-linear (`hence convex`) on `[0, 1]`. Otherwise, `[x_k, y_k]` meets
  every codimension-`1` wall `C^+(W)` (`|W| = n - 1`) transversely at at most one
  point (`since span_R(W) is a hyperplane not containing y - x`). Because `W` is
  a basic `(n-1)`-presilting object, its Jasso reduction `B_W` has rank `1`, so
  `2-silt_W(A) = {T_max(W), T_min(W)}` consists of **two** chambers separated by
  `span_R(W)`. Thus `[x_k, y_k]` decomposes into finitely many subsegments
  `0 = t_0 < t_1 < ... < t_q = 1` lying in `n`-chambers `C_A(T^{(1)}), ...,
  C_A(T^{(q)})`, crossing transversely at each interior breakpoint `p_s = (1 -
  t_s)x_k + t_s y_k in C^+(W^{(s)})` between the two unique chambers sharing
  `W^{(s)}`. By
  [Claim 49](../CLAIMS.md#49-cohomological-wall-heights-bend-convexly-minimal-generic-bricks-are-totally-real-unstable-and-one-way-split-algebras-can-lose-global-e-finiteness)
  (`Theorem 1(1)`), at each `t_s` the affine-linear extension `ell_s` of
  `h_Q|_{C_A(T^{(s)})}` across `span_R(W^{(s)})` satisfies `ell_s <= h_Q` on
  `C_A(T^{(s+1)})`, so the slope of the continuous piecewise-linear function
  `phi_k(t) := h_Q((1 - t)x_k + t y_k)` is nondecreasing across `t_s`. Hence each
  `phi_k` is convex on `[0, 1]`. Since `h_Q` is continuous on `K_eps`,
  `phi_k(t) -> h_Q((1 - t)x + t y)` pointwise on `[0, 1]`, so `t |-> h_Q((1 -
  t)x + t y)` is convex (`and therefore also continuous on [0, 1]`).
- **Case 2b (`0 in [x, y]`):** If `x = 0` or `y = 0`, `[x, y]` lies in a single
  ray `R_{>= 0} z <= C_A(T)`, where `h_Q` is linear (`and continuous`). If `0` is
  an interior point of `[x, y]`, then `y = -lambda x` (`lambda > 0`, `x != 0`),
  `[x, 0]` and `[0, y]` lie in single rays where `h_Q((1 - t)x + t y)` equals
  `c_- ||z(t)||_2` (`c_- >= 0`) for `z(t) in [x, 0]` and `c_+ ||z(t)||_2`
  (`c_+ >= 0`) for `z(t) in [0, y]`; since `h_Q >= 0` and `h_Q(0) = 0`, its left
  slope at `0` is `<= 0` and its right slope at `0` is `>= 0`, so `t |-> h_Q((1 -
  t)x + t y)` is continuous and convex on `[0, 1]`. The exact same proof applies
  to `h^Q`.

**(3)** Put `B := e_J A e_J`. For `i, j in J`, `(A e_J) e_i = A e_i = P_i`, and
right multiplication gives natural isomorphisms
```text
Hom_B(B e_i, B e_j) = e_i B e_j = e_i A e_j = Hom_A(A e_i, A e_j).
```
Hence the additive functor `A e_J tensor_B - : proj B -> proj A` is an
equivalence onto `add(A e_J) <= proj A`. Extending degreewise to two-term chain
complexes `C^{[-1,0]}(proj B) -> C^{[-1,0]}(proj A)`, both `0`-cochains (`maps of
complexes`) and `(-1)`-cochains (`null-homotopies P_0 -> P_{-1}` and shifted maps
`P_{-1} -> P'_0` defining `Hom_{K^b}(-, -[1])`) involve only morphisms in
`add(A e_J)`, so `F_J : K^{[-1,0]}(proj B) -> K^{[-1,0]}(proj A)` is fully
faithful and induces isomorphisms `Hom_{K^b(proj B)}(X, Y[m]) ->~ Hom_{K^b(proj
A)}(F_J(X), F_J(Y)[m])` for **all** `m in Z` (`in particular m = 1`). Thus
`X in 2-psilt(B)` implies `F_J(X) in 2-psilt(A)`, with `[F_J(B e_i)] = [P_i]`
(`i in J`). If `B` is `tau`-tilting finite, `R^J = union_{V in 2-silt(B)} C_B(V)
= union_{V in 2-silt(B)} C_A(F_J(V)) <= Sigma(A)` is covered by finitely many
presilting cones of `A`. Taking `J = {1, ..., n} \ {i}` covers each coordinate
hyperplane `{theta_i = 0}` (`1 <= i <= n`). QED.

---

## 2. Exclusion of thin generic bricks and finiteness of `pd <= 1` / `id <= 1` bricks

### Theorem 2

Let `k = k-bar` be an algebraically closed field of arbitrary characteristic and
`A` a finite-dimensional `k`-algebra of rank `n >= 1`.

1. **(No `D`-thin generic bricks under `E`-finiteness)** Suppose `A` is
   `E`-finite.
   - There does **not** exist any infinite-dimensional `A`-module `G` with
     division endomorphism ring `D := End_A(G)^op` (`arbitrary division ring D,
     not assumed commutative or centrally finite`) satisfying `dim_D(e_i G) <= 1`
     for all `1 <= i <= n`. Contrapositively, if any finite-dimensional
     `k`-algebra `A` admits such an infinite-dimensional `D`-thin brick `G`, then
     `A` is `E`-infinite (`specifically, an idempotent corner of A / ann_A(G)
     satisfies dim_k End(P_+) + dim_k End(P_-) <= dim_k Hom(P_-, P_+)` in
     [Claim 20](../CLAIMS.md#20-e-finiteness-forces-a-uniform-quadratic-euler-gap))
     and therefore admits an infinite fixed-dimension semibrick of `k`-bricks
     stable for one common integral weight
     ([brick-conjectures:5](../../brick-conjectures/CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family)).
   - Likewise, for any field extension `L / k` (`not necessarily algebraically
     closed`) and any finite-dimensional `A_L`-brick `M` (`with End_{A_L}(M) = L`
     or a division `L`-algebra `D` with `dim_D(e_i M) <= 1` for all `i`), if `A`
     is `E`-finite over `k`, then `M ~= N tensor_k D` (`in particular M ~= N
     tensor_k L` when `End_{A_L}(M) = L`) for a finite-dimensional brick `N in
     mod A`. Consequently, in any counterexample to `Conj:CKW` (`EF(A) => BD(A)`)
     of rank `n`, the least brick-continuous dimension satisfies `d >= n + 1`
     (`and d >= 4` since `n >= 3`).
2. **(Finiteness and rigidity of `pd <= 1` and `id <= 1` bricks under
   `E`-finiteness)** Suppose `A` is `E`-finite (`without assuming BD(A)`), and
   let `c_A > 0` and `c_{A^op} > 0` be the uniform quadratic Euler-gap constants
   of [Claim 20](../CLAIMS.md#20-e-finiteness-forces-a-uniform-quadratic-euler-gap).
   Then **every** brick `B in mod A` with `pd_A(B) <= 1` satisfies
   `Ext^1_A(B, B) = 0` and `dim_k B <= 1 / sqrt(c_A)`, and **every** brick
   `B in mod A` with `id_A(B) <= 1` satisfies `Ext^1_A(B, B) = 0` and
   `dim_k B <= 1 / sqrt(c_{A^op})`. In particular, `A` has **only finitely many**
   isomorphism classes of bricks of projective dimension at most `1` and **only
   finitely many** isomorphism classes of bricks of injective dimension at most
   `1`.

### Proof of Theorem 2

**(1)** Assume `A` is `E`-finite over `k = k-bar`, and let `G` be a nonzero left
`A`-module whose endomorphism ring `D := End_A(G)^op` is a division ring
(`containing k centrally`) such that `dim_D(e_i G) <= 1` for every `1 <= i <= n`.
Set `I := ann_A(G)` and `B := A / I`. By
[Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation)
(`Part (1)`), `B` is `E`-finite. Note that for every `i` with `e_i G = 0`, `e_i
in I`; thus the surviving primitive idempotents `{bar(e)_i : i in J}` of `B` are
precisely `J := {i : dim_D(e_i G) = 1}` (`nonempty since G != 0`), and `G` is a
faithful left `B`-module with `dim_D(bar(e)_i G) = 1` for all `i in J`.

Now follow the twisted-incidence analysis of
[`2026-09-23-003700`](../../brick-conjectures/notes/2026-09-23-003700-vertex-conditions-on-generic-bricks.md)
(`lines 162--278`), replacing its module-family conclusions by `E`-finiteness:

- For every `i in J`, every element of `bar(e)_i(rad B)bar(e)_i` is nilpotent in
  `B`, hence acts nilpotently as a right `D`-linear endomorphism of the
  `1`-dimensional right `D`-space `bar(e)_i G`, hence acts as `0` (`since D is a
  division ring`). By faithfulness of `G` over `B`, `bar(e)_i(rad B)bar(e)_i =
  0`, so `bar(e)_i B bar(e)_i = k bar(e)_i` (`dim_k End_B(B bar(e)_i) = 1`) for
  every `i in J`.
- Suppose `dim_k(bar(e)_j B bar(e)_i) >= 2` for some `i != j` in `J`. Taking
  `P_+ = B bar(e)_i` and `P_- = B bar(e)_j` gives
  ```text
  dim_k End_B(P_+) + dim_k End_B(P_-) = 1 + 1 = 2 <= dim_k(bar(e)_j B bar(e)_i) = dim_k Hom_B(P_-, P_+),
  ```
  which by [Claim 20](../CLAIMS.md#20-e-finiteness-forces-a-uniform-quadratic-euler-gap)
  implies `B` is `E`-infinite, contradicting `EF(B)`! Hence `dim_k(bar(e)_j B
  bar(e)_i) <= 1` for all `i, j in J`.
- As proved in [`2026-09-23-003700`](../../brick-conjectures/notes/2026-09-23-003700-vertex-conditions-on-generic-bricks.md)
  (`lines 183--194`), the relation `i <= j` iff `bar(e)_j B bar(e)_i != 0` is a
  partial order on `J` (`compositions of nonzero maps between right D-lines are
  nonzero, and directed cycles would give nonzero nilpotent endomorphisms of a
  D-line`), making `B` a twisted incidence algebra of `(J, <=)`.
- Suppose the comparability graph of `(J, <=)` had an induced cycle `C <= J` of
  length `m >= 4`. As shown in
  [`2026-09-23-003700`](../../brick-conjectures/notes/2026-09-23-003700-vertex-conditions-on-generic-bricks.md)
  (`lines 198--205`), `m = 2 s` (`s >= 2`) is even, `C = C_- union.disjoint C_+`
  bipartitioned into `s` minimal vertices `C_-` and `s` maximal vertices `C_+`,
  and the idempotent corner `B_C := bar(e)_C B bar(e)_C` (`bar(e)_C = sum_{v in C}
  bar(e)_v`) is the path algebra of an alternating `2s`-cycle (`dim_k(bar(e)_v B_C
  bar(e)_v) = 1` for `v in C`, `2 s` edges `(i in C_-, j in C_+)` with
  `dim_k(bar(e)_j B_C bar(e)_i) = 1`, and all other `bar(e)_u B_C bar(e)_v = 0`).
  By [Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation)
  (`Part (1)`), `B_C` is `E`-finite. Yet setting `P_+ := direct-sum_{i in C_-}
  B_C bar(e)_i` and `P_- := direct-sum_{j in C_+} B_C bar(e)_j` in `proj B_C`
  gives
  ```text
  dim_k End_{B_C}(P_+) + dim_k End_{B_C}(P_-) = s + s = 2 s = dim_k Hom_{B_C}(P_-, P_+),
  ```
  which by [Claim 20](../CLAIMS.md#20-e-finiteness-forces-a-uniform-quadratic-euler-gap)
  forces `B_C` to be `E`-infinite, a contradiction!
- Therefore the comparability graph of `(J, <=)` is **chordal**. By the
  simplicial-elimination normalization proved in
  [`2026-09-23-003700`](../../brick-conjectures/notes/2026-09-23-003700-vertex-conditions-on-generic-bricks.md)
  (`lines 240--276`), right `D`-bases of `bar(e)_i G` (`i in J`) can be chosen so
  that every basis element `a_{ji}` of `B` acts by a scalar in `k`, yielding a
  left `A`, right `D` isomorphism `G ~= V tensor_k D` for a finite-dimensional
  `A`-module `V` (`with dim_k(e_i V) <= 1`).
  - If `dim_k G = infinity`, then `dim_k D = infinity`, and any nonzero proper
    `k`-linear projection `f : D -> D` induces a nonzero non-invertible
    `A`-endomorphism `id_V tensor f in End_A(V tensor_k D) ~= End_A(G)`,
    contradicting that `End_A(G)` is a division ring! This proves the first
    assertion (`and its contrapositive follows from [brick-conjectures:5]`).
  - If `M` is as in the second bullet (`G = M` over `D`), then `M ~= V tensor_k D`
    directly; since `End_A(V) tensor_k 1 <= End_{A-D}(V tensor_k D)` and every
    nonzero non-invertible `phi in End_A(V)` (`over k = k-bar`, if `V` were not a
    brick, some `0 != phi in End_A(V)` would be non-invertible with `ker(phi) !=
    0`) induces a nonzero non-invertible `phi tensor id_D` in `End_{A_L}(M)`, `V`
    is a `k`-brick. Finally, in a `(rank A, dim_k A)`-minimal counterexample to
    `Conj:CKW`, `n >= 3` ([Claim 1](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples))
    and `M_L` (`not defined over k`,
    [Claim 49](../CLAIMS.md#49-cohomological-wall-heights-bend-convexly-minimal-generic-bricks-are-totally-real-unstable-and-one-way-split-algebras-can-lose-global-e-finiteness))
    is sincere (`dim_L(e_i M_L) >= 1` for all `1 <= i <= n`) and cannot have all
    `dim_L(e_i M_L) = 1`, so `d = sum_{i=1}^n dim_L(e_i M_L) >= n + 1 >= 4`.

**(2)** Let `B in mod A` be any brick (`dim_k End_A(B) = 1` since `k = k-bar`)
with `pd_A(B) <= 1`. By
[Claim 20](../CLAIMS.md#20-e-finiteness-forces-a-uniform-quadratic-euler-gap),
```text
1 - dim_k Ext^1_A(B, B) = dim_k End_A(B) - dim_k Ext^1_A(B, B) = chi(B, B) >= c_A (dim_k B)^2 > 0.
```
Since `dim_k Ext^1_A(B, B) >= 0` is an integer and `c_A (dim_k B)^2 > 0`, we must
have `dim_k Ext^1_A(B, B) = 0` (`ordinary rigidity`) and `(dim_k B)^2 <= 1 / c_A`,
i.e. `dim_k B <= 1 / sqrt(c_A)`. For each integer `1 <= m <= floor(1 / sqrt(c_A))`,
every `m`-dimensional brick `B` with `Ext^1_A(B, B) = 0` has an open `GL_m(k)`-orbit
in the affine scheme `Mod_m(A)` (`by Voigt's lemma: T_B(Mod_m(A)) / T_B(GL_m . B)
embeds into Ext^1_A(B, B) = 0`, or directly because `Mod_m(A)` has only finitely
many irreducible components, each containing at most one dense `GL_m(k)`-orbit!).
Hence there are only finitely many isomorphism classes of bricks of `pd_A <= 1` in
each dimension `m <= 1 / sqrt(c_A)`, and zero above `1 / sqrt(c_A)`. Applying the
same argument to `D(B) in mod A^op` (`which is a brick with pd_{A^op}(D(B)) =
id_A(B) <= 1` over the `E`-finite opposite algebra `A^op`) proves the dual bound
`dim_k B <= 1 / sqrt(c_{A^op})` and finiteness of bricks of `id_A <= 1`. QED.

---

## 3. Simple-Artinian ring epimorphisms, total projective non-invertibility, and Silver--Mazet rank-drop pencils

### Theorem 3

Let `k = k-bar` be an algebraically closed field of arbitrary characteristic and
`A` a basic finite-dimensional `k`-algebra of rank `n >= 1`.

1. **(Finite-dimensional bricks as simple-Artinian ring epimorphisms)** For
   **every** `d`-dimensional `k`-brick `M in mod A` (`End_A(M) = k`), the
   representation map `varphi_M : A -> End_k(M) ~= Mat_d(k)` is a `k`-algebra
   **ring epimorphism** (`restriction Mod(End_k(M)) -> Mod A is fully faithful`).
   Moreover, two `d`-dimensional `k`-bricks `M_1, M_2 in mod A` are isomorphic in
   `mod A` if and only if `varphi_{M_1}` and `varphi_{M_2}` are equivalent ring
   epimorphisms.
2. **(Injective simple-Artinian epimorphism and total projective
   non-invertibility)** Let `A` be a `(rank A, dim_k A)`-minimal counterexample
   over `k = k-bar` to `Conj:CKW` (`EF(A) => BD(A)`) or to universal `BT II =>
   Demonet`, and let `d >= n + 1 >= 4` be the least brick-continuous dimension of
   `A`. Let `U_0` be an irreducible smooth affine `k`-curve in `Brick_d(A)` whose
   `k`-points `{M_c}_{c in U_0(k)}` lie in pairwise distinct `GL_d(k)`-orbits
   (`Theorem 3(2)` of [Claim 49](../CLAIMS.md#49-cohomological-wall-heights-bend-convexly-minimal-generic-bricks-are-totally-real-unstable-and-one-way-split-algebras-can-lose-global-e-finiteness)),
   with function field `K := k(U_0)` (`trdeg_k K = 1`) and generic fiber `G` (`a
   generic brick with End_A(G) = K` and `dim_K G = d`, after passing to a
   commutative generic brick of endolength `d` via
   [Claim 14](../CLAIMS.md#14-brick-continuity-and-commutative-generic-bricks)).
   Then:
   - `varphi_G : A >-> End_K(G) ~= Mat_d(K)` is an **injective** `k`-algebra ring
     epimorphism (`with v_i := dim_K(e_i G) >= 1` for all `1 <= i <= n` and `v_i >=
     2` for at least one `i`);
   - for **every** morphism `Phi : P_- -> P_+` between finitely generated
     projective `A`-modules, the induced `K`-linear map
     `Hom_A(Phi, G) : Hom_A(P_+, G) -> Hom_A(P_-, G)` is bijective **if and only
     if** `Phi` is already an isomorphism in `proj(A)`. Equivalently, for every
     nonzero minimal morphism `sigma : P_- -> P_+` in `rad(proj A)` with
     `<[P_+] - [P_-], dimvec G> = 0`, `det_K(Hom_A(sigma, G)) = 0`.
3. **(Silver--Mazet rank-drop pencils)** In the setting of Part (2), for every
   vertex `i_0 in {1, ..., n}` (`v_{i_0} = dim_K(e_{i_0} G) >= 1`) and every
   nonconstant rational function `f in K \ k`, there exist finitely generated
   projectives `Q_-, Q_+ in proj(A)`, morphisms `P_0 : Q_- -> Q_+`, `r : Q_- ->
   P_{i_0}`, and `c_vec : P_{i_0} -> Q_+` (`so Delta := c_vec o r : Q_- -> P_{i_0}
   -> Q_+` factors through a single indecomposable projective `P_{i_0}`), an
   integer `R_0 := rank_K Hom_A(P_0, G) >= v_{i_0}`, and a nonempty Zariski-open
   subset `U_2 <= U_0` such that `f` is regular and nowhere vanishing on `U_2` and
   along the affine pencil
   ```text
   P(mu) := P_0 - mu * (c_vec o r) in Hom_A(Q_-, Q_+)   (mu in k),
   ```
   for **every** `c in U_2(k)` (`putting mu_c := 1 / f(c) in k^*`):
   ```text
   rank_k Hom_A(P(mu), M_c) =
     { R_0 - v_{i_0}   if mu = mu_c,
     { R_0             if mu in k \ {mu_c}.
   ```
   Consequently, whenever `c_1, c_2 in U_2(k)` satisfy `f(c_1) != f(c_2)`, the
   two-term complexes `X_{P(mu_{c_1})}` and `X_{P(mu_{c_2})}` are **not**
   isomorphic in `K^{[-1,0]}(proj A)` (`and P(mu_{c_1}), P(mu_{c_2}) lie in
   distinct Aut_A(Q_-) x Aut_A(Q_+)-orbits`), and the entire affine line
   `{P(mu) : mu in k}` lies in the complement `Hom_A(Q_-, Q_+) \ O_U` of the dense
   open rigid orbit `O_U` of `Hom_A(Q_-, Q_+)`.

### Proof of Theorem 3

**(1)** Let `B := End_k(M) ~= Mat_d(k)`. Because `B` is simple Artinian with
unique simple left module `M`, every left `B`-module is isomorphic to a direct sum
`M^{(J)}` for some index set `J`. Since `A` is finite-dimensional over `k` and
`dim_k M = d < infinity`, `M` is **finitely presented** in `Mod A`, so `Hom_A(M,
-)` commutes with arbitrary direct sums! Using `End_A(M) = k = End_B(M)`, for any
index sets `I, J` the restriction map on morphisms is
```text
Hom_B(M^{(I)}, M^{(J)}) = prod_{i in I} bigoplus_{j in J} End_B(M)
  = prod_{i in I} bigoplus_{j in J} End_A(M)
  = prod_{i in I} Hom_A(M, M^{(J)})
  = Hom_A(M^{(I)}, M^{(J)}).
```
Thus restriction `Mod B -> Mod A` is fully faithful, which is equivalent (`Silver,
1967 / Gabriel--de la Pena, 1987`) to `varphi_M : A -> B` being a ring
epimorphism. If `M_1 ~= M_2` via a `k`-linear `A`-isomorphism `psi : M_1 -> M_2`,
conjugation `u |-> psi u psi^{-1}` is a ring isomorphism `End_k(M_1) -> End_k(M_2)`
intertwining `varphi_{M_1}` and `varphi_{M_2}`. Conversely, if `Theta :
End_k(M_1) -> End_k(M_2)` is a ring isomorphism with `Theta o varphi_{M_1} =
varphi_{M_2}`, then for every `lambda in k`, `Theta(lambda id_{M_1}) =
Theta(varphi_{M_1}(lambda 1_A)) = varphi_{M_2}(lambda 1_A) = lambda id_{M_2}`, so
`Theta` is a `k`-algebra isomorphism; by Skolem--Noether, `Theta(u) = psi u
psi^{-1}` for a `k`-linear bijection `psi : M_1 -> M_2`, and `Theta(varphi_{M_1}(a))
= varphi_{M_2}(a)` says `psi(a m) = a psi(m)` for all `a in A`, so `M_1 ~= M_2` in
`mod A`.

**(2)** By [Claim 14](../CLAIMS.md#14-brick-continuity-and-commutative-generic-bricks)
(`see 2026-09-10-210944`), since `d` is the least brick-continuous dimension of
`A`, `A` admits a generic brick `G` of endolength `d` whose endomorphism ring is a
curve function field `K = k(U_0)` over `k` (`and spreading G out over a smooth
affine k-curve U_0 gives pairwise nonisomorphic d-dimensional k-bricks M_c := G_c
for c in U_0(k), since End_A(G) = K spreads to End_A(M_c) = k on a nonempty open
curve and non-definedness over k precludes infinitely many isomorphic fibers`).
Passing to `L = K-bar`, `M_L := G tensor_K L` has `End_{A_L}(M_L) = End_A(G)
tensor_K L = L` (`since G is finitely presented over A_K`), so `M_L` is a
`d`-dimensional `A_L`-brick not defined over `k` (`if M_L ~= N tensor_k L`,
Noether--Deuring over `K` gives `G ~= N tensor_k K`, forcing `End_A(G) = End_A(N)
tensor_k K` and `M_c ~= N` on a cofinite subset of `U_0(k)`, impossible!).

By `Claim 49, Theorem 3(2)(c)`, `ker(varphi_G) = A intersect ann_{A_L}(M_L) = 0`,
so `varphi_G : A >-> End_K(G) ~= Mat_d(K)` is injective. Because `G` is
endofinite (`endolength d < infinity`) with `End_A(G) = K`, restriction `Mod
End_K(G) -> Mod A` is fully faithful (`Krause; proved identically to Part (1) once
one notes Hom_A(G, G^{(J)}) = K^{(J)}, see
[2026-09-24-030655](2026-09-24-030655-generic-bricks-and-simple-artinian-epimorphisms.md)`),
so `varphi_G` is a ring epimorphism. Sincerity (`v_i >= 1`) and `d >= n + 1` follow
from `Claim 49` and `Theorem 2(1)`.

Now let `Phi : P_- -> P_+` be any morphism in `proj(A)`. If `Phi` is an
isomorphism, `Hom_A(Phi, G)` is trivially bijective. Conversely, suppose
`Hom_A(Phi, G) : Hom_A(P_+, G) -> Hom_A(P_-, G)` is bijective over `K`. Note that
applying `varphi_G` to the component matrix of `Phi` (`writing P_- in add(A^q),
P_+ in add(A^p)`) means `Phi` becomes an isomorphism after tensoring with
`End_K(G)` (`since End_K(G) ~= G^d` as left `A`-modules!), so `varphi_G : A ->
End_K(G)` factors uniquely through the universal localization `lambda_{Phi} : A ->
A_{{Phi}}` (`Schofield, 1985, Theorem 4.1`), say `varphi_G = psi o lambda_{Phi}`
with `psi : A_{{Phi}} -> End_K(G)` also a ring epimorphism (`since varphi_G is an
epimorphism`). Because `A` is `E`-finite over `k = k-bar`,
[Claim 18](../CLAIMS.md#18-e-finiteness-makes-every-universal-localization-finite-and-finitely-determined)
(`2026-09-24-074857`) shows that `thick_2(X_{Phi}) = thick_2(U)` for a basic
presilting object `U in 2-psilt(A)` and `A_{{Phi}}` is finite-dimensional and
Morita equivalent to the `E`-finite Jasso reduction `B_U` (`of rank n - |U|`).
Under this Morita equivalence, `psi : A_{{Phi}} -> End_K(G)` transports `G` to a
generic brick `G'` over `B_U` with `End_{B_U}(G') = End_A(G) = K` (`trdeg_k K =
1`). By [Claim 14](../CLAIMS.md#14-brick-continuity-and-commutative-generic-bricks),
`B_U` is **brick-continuous** (`not brick-discrete`)! If `U != 0`, then
`rank(B_U) = n - |U| < n` while `B_U` is `E`-finite and fails `BD(B_U)` (`and if
all proper Jasso reductions of A are brick-finite as in BT II => Demonet, B_U is
already brick-finite`), contradicting `(rank A, dim_k A)`-minimality of `A`!
Hence `U = 0`, so `X_{Phi} in thick_2(0) = {0}` in `K^b(proj A)`, i.e. `X_{Phi}`
is contractible and `Phi : P_- -> P_+` is already an isomorphism in `proj(A)`!

**(3)** Fix `i_0 in {1, ..., n}` and nonconstant `f in K \ k`. Put `S := End_K(G)
~= Mat_d(K)`. Since `varphi_G : A -> S` is a ring epimorphism, `f * varphi_G(e_{i_0})
in S ~= S tensor_A S` satisfies `f varphi_G(e_{i_0}) tensor 1_S = 1_S tensor f
varphi_G(e_{i_0})` in `S tensor_A S`. By Silver--Mazet's equational criterion for
tensor-product equality (`proved explicitly in Lemma 2.1 of
[2026-09-24-060939](2026-09-24-060939-centrally-finite-scalar-actions-force-brick-families.md)`),
there exist integers `p, q >= 1`, matrices `M_0 in Mat_{p x q}(A)`, `r_0 in
Mat_{1 x q}(A)`, `c_0 in Mat_{p x 1}(A)`, and matrices `u_0 in Mat_{1 x p}(S)`,
`y_0 in Mat_{q x 1}(S)` such that
```text
u_0 * varphi_G(M_0) = varphi_G(r_0),
varphi_G(M_0) * y_0 = varphi_G(c_0),
u_0 * varphi_G(c_0) = f * varphi_G(e_{i_0}).
```
Multiply the first equation on the left by `varphi_G(e_{i_0})` and the second on
the right by `varphi_G(e_{i_0})`, replacing `u_0` by `u := varphi_G(e_{i_0}) u_0`,
`y_0` by `y := y_0 varphi_G(e_{i_0})`, `r_0` by `r := e_{i_0} r_0 in Mat_{1 x
q}(e_{i_0} A)`, and `c_0` by `c_vec := c_0 e_{i_0} in Mat_{p x 1}(A e_{i_0})`.
Because `varphi_G(e_{i_0})^2 = varphi_G(e_{i_0})`, we still have:
```text
u * varphi_G(M_0) = varphi_G(r),
varphi_G(M_0) * y = varphi_G(c_vec),
u * varphi_G(c_vec) = varphi_G(e_{i_0}) (f varphi_G(e_{i_0})) varphi_G(e_{i_0}) = f * varphi_G(e_{i_0}).
```
Note that right multiplication (`recall Hom_A(A e_a, A e_b) = e_a A e_b` acting by
right multiplication, so `Hom_A(-, M)` sends `x in e_a A e_b` to left
multiplication `varphi_M(x) : e_b M -> e_a M`!) identifies `M_0` with a morphism
`P_0 : Q_- -> Q_+` (`with Q_- := A^p, Q_+ := A^q in proj A`), `r` with a morphism
`Q_- -> P_{i_0}`? Check variance carefully: for `P_0 : Q_- -> Q_+` in `proj(A)`,
`Hom_A(P_0, M) : Hom_A(Q_+, M) -> Hom_A(Q_-, M)` is represented by left
multiplication by `M_0` when `Q_+ = A^q` (`Hom_A(A^q, M) = M^q` as column vectors)
and `Q_- = A^p` (`Hom_A(A^p, M) = M^p` as column vectors), where `P_0 : A^p ->
A^q` sends a row `w in A^p` to `w M_0 in A^q`! Likewise:
- `r in Mat_{1 x q}(e_{i_0} A) = Hom_A(P_{i_0}, A^q)` is a morphism `r_mor :
  P_{i_0} -> Q_+` (`inducing Hom_A(r_mor, M) = varphi_M(r) : M^q -> e_{i_0} M`),
- `c_vec in Mat_{p x 1}(A e_{i_0}) = Hom_A(A^p, P_{i_0})` is a morphism `c_mor :
  Q_- -> P_{i_0}` (`inducing Hom_A(c_mor, M) = varphi_M(c_vec) : e_{i_0} M ->
  M^p`),
and their composition `c_mor then r_mor : Q_- -> P_{i_0} -> Q_+` (`sending w in
A^p to w c_vec r in A^q`) induces left multiplication by `varphi_M(c_vec)
varphi_M(r) : M^q -> e_{i_0} M -> M^p`!

Now fix an `O(U_0)`-lattice model `O(U_0)^d` of `G` (`shrinking U_0 if necessary
so M_{U_0} is free of rank d over O(U_0) with fibers M_c = k(c)^d`). Since `f in
K \ k` is nonconstant and the matrices `u, y` have finitely many entries in `K =
k(U_0)`, while `c |-> rank_k varphi_c(M_0)` equals `R_0 := rank_K varphi_G(M_0)`
on a nonempty Zariski-open subset of `U_0`, there exists a nonempty Zariski-open
subset `U_2 <= U_0` on which:
1. `f`, `1/f`, and all matrix entries of `u` and `y` are regular (`in O(U_2)`), so
   for every `c in U_2(k)`, `f(c) in k^*` and the specialized matrices `u(c),
   y(c)` satisfy `u(c) varphi_c(M_0) = varphi_c(r)`, `varphi_c(M_0) y(c) =
   varphi_c(c_vec)`, and `u(c) varphi_c(c_vec) = f(c) varphi_c(e_{i_0})`;
2. `rank_k varphi_c(M_0) = R_0` (`and rank_k varphi_c(e_{i_0}) = v_{i_0} >= 1`)
   for every `c in U_2(k)`.

For any `lambda in k^*` (`put mu := 1 / lambda in k^*`) and any `c in U_2(k)`,
consider the block morphism `Sigma(lambda) : Q_- direct-sum P_{i_0} -> Q_+
direct-sum P_{i_0}` represented on `Hom_A(-, M_c) : M_c^q direct-sum e_{i_0} M_c
-> M_c^p direct-sum e_{i_0} M_c` by the block matrix
```text
Phi_c(lambda) := [ varphi_c(M_0)      varphi_c(c_vec)     ]
                 [ varphi_c(r)        lambda id_{e_{i_0} M_c} ].
```
Compute `rank_k Phi_c(lambda)` in **two ways**:
- **Block elimination via `(u(c), y(c))`:** Multiplying on the left by the
  invertible block lower-triangular operator `[[I, 0], [-u(c), I]]` (`using
  u(c) varphi_c(M_0) = varphi_c(r)`) and on the right by the invertible block
  upper-triangular operator `[[I, -y(c)], [0, I]]` (`using varphi_c(M_0) y(c) =
  varphi_c(c_vec)` and `u(c) varphi_c(c_vec) = f(c) id_{e_{i_0} M_c}`) transforms
  `Phi_c(lambda)` into the block-diagonal operator
  `diag(varphi_c(M_0), (lambda - f(c)) id_{e_{i_0} M_c})`. Hence:
  ```text
  rank_k Phi_c(lambda) =
    { R_0             if lambda = f(c),
    { R_0 + v_{i_0}   if lambda != f(c).
  ```
- **Schur-complement pivot elimination via `lambda id_{e_{i_0} M_c}` (`for lambda
  = 1/mu in k^*`):** Multiplying `Phi_c(lambda)` on the left by
  `[[I, -mu varphi_c(c_vec)], [0, I]]` and on the right by
  `[[I, 0], [-mu varphi_c(r), I]]` transforms `Phi_c(lambda)` into
  `diag(varphi_c(M_0 - mu c_vec r), lambda id_{e_{i_0} M_c})`, which has `k`-rank
  `rank_k Hom_A(P(mu), M_c) + v_{i_0}` (`where P(mu) = P_0 - mu (r_mor o c_mor) :
  Q_- -> Q_+`).

Equating the two rank expressions (`and checking mu = 0 directly from rank_k
varphi_c(M_0) = R_0`, which also yields `R_0 >= v_{i_0}` since `R_0 - v_{i_0} =
rank_k Hom_A(P(mu_c), M_c) >= 0`) proves:
```text
rank_k Hom_A(P(mu), M_c) =
  { R_0 - v_{i_0}   if mu = mu_c = 1 / f(c),
  { R_0             if mu in k \ {mu_c}.
```
Finally, for any `X_sigma = (Q_- --sigma--> Q_+) in K^{[-1,0]}(proj A)`,
`ker Hom_A(sigma, M_c) = Hom_{K^b(proj A)}(X_sigma, M_c)`, so
```text
rank_k Hom_A(sigma, M_c) = dim_k Hom_A(Q_+, M_c) - dim_k Hom_{K^b(proj A)}(X_sigma, M_c)
```
depends **only on the homotopy isomorphism class of `X_sigma` in `K^{[-1,0]}(proj
A)`**! If `c_1, c_2 in U_2(k)` satisfy `f(c_1) != f(c_2)`, then `mu_{c_1} !=
mu_{c_2}`, so `rank_k Hom_A(P(mu_{c_1}), M_{c_1}) = R_0 - v_{i_0} != R_0 = rank_k
Hom_A(P(mu_{c_2}), M_{c_1})`, proving `X_{P(mu_{c_1})} !~= X_{P(mu_{c_2})}` in
`K^{[-1,0]}(proj A)`. Since `f : U_2 -> A^1` is nonconstant (`finite fibers`) and
`U_2(k)` is infinite (`k = k-bar`), `{X_{P(mu_c)} : c in U_2(k)}` contains
infinitely many pairwise non-isomorphic objects in `K^{[-1,0]}(proj A)`. Because
`A` is `E`-finite, `Hom_A(Q_-, Q_+)` has a dense Zariski-open `Aut_A(Q_-) x
Aut_A(Q_+)`-orbit `O_U` (`[Claim 20]` / `2026-09-24-074857`); if the affine line
`L = {P(mu) : mu in k}` met `O_U`, then `P(mu) in O_U` for all but finitely many
`mu in k`, forcing infinitely many `P(mu_c)` (`distinct values of mu_c`) into the
single orbit `O_U`, a contradiction! Thus `L <= Hom_A(Q_-, Q_+) \ O_U`. QED.

---

## 4. Two-sided-socle support disjointness and cohomological transfer across `A / (k gamma_0)`

### Theorem 4

Let `k = k-bar` be an algebraically closed field of arbitrary characteristic, let
`A` be a `(rank A, dim_k A)`-minimal counterexample to `Conj:CKW` (`EF(A) =>
BD(A)`) or to universal `BT II => Demonet` (`so rank A = n >= 3`), and let `M_L`
(`L = K-bar`, `dim_L M_L = d`) be the `d`-dimensional `A_L`-brick not defined over
`k` of [Claim 49](../CLAIMS.md#49-cohomological-wall-heights-bend-convexly-minimal-generic-bricks-are-totally-real-unstable-and-one-way-split-algebras-can-lose-global-e-finiteness)
(`Theorem 3(2)`). Put `I_2^rad(A) := soc_{A-A}(A) intersect rad(A) = {z in rad A :
(rad A)z = 0 = z(rad A)} != 0`.

1. **(Disjoint left/right vertex support of `I_2^rad(A)` in `Conj:CKW`)** For
   every nonzero element `0 != gamma_0 in e_{i_0} I_2^rad(A) e_{j_0}`, we have
   `gamma_0 . M_L != 0` (`r := dim_L(gamma_0 M_L) >= 1`) and **`i_0 != j_0`**. In
   particular, `e_i I_2^rad(A) e_i = 0` for all `1 <= i <= n`.
2. **(Socle/top cuts over the brick-discrete quotient `C_1 = A / (k gamma_0)`)**
   Fix `0 != gamma_0 in e_{i_0} I_2^rad(A) e_{j_0}` (`i_0 != j_0`) and set `C_1 :=
   A / (k gamma_0)`. Then `C_1` is `E`-finite and **brick-discrete over `k`**
   (`with every finite-dimensional (C_1)_L-brick defined over k`), and `M_L` fits
   into two canonical short exact sequences in `mod A_L`:
   ```text
   0 -> S_{i_0, L}^(r) -> M_L -> Q_L -> 0,     0 -> K_L -> M_L -> S_{j_0, L}^(r) -> 0,
   ```
   where `S_{i_0, L}^(r) = gamma_0 M_L <= soc(M_L)`, `K_L := {m in M_L : gamma_0 m
   = 0} >= rad(A_L) M_L`, and both `Q_L := M_L / (gamma_0 M_L)` and `K_L` are
   `(C_1)_L`-modules of dimension `d - r < d` filtered by `B_{< d}(A) tensor_k L`.
3. **(Exact cohomological transfer across `k gamma_0`)** Let `X = (P_- --sigma-->
   P_+) in K^{[-1,0]}(proj A)` be minimal (`sigma in rad(proj A)`), and set `bar(X)
   := X tensor_A C_1 in K^{[-1,0]}(proj C_1)`. Then:
   - whenever `g_{i_0}(X) >= 0` (`i.e. P_{i_0} notin add(P_-)`), the quotient map
     `M_L ->> Q_L` induces an `L`-linear isomorphism
     ```text
     Hom_{D^b(mod A_L)}(X_L, M_L[1]) ->~ Hom_{D^b(mod (C_1)_L)}(bar(X)_L, Q_L[1]);
     ```
   - dually, whenever `g_{j_0}(X) <= 0` (`i.e. P_{j_0} notin add(P_+)`), the
     inclusion `K_L >-> M_L` induces an `L`-linear isomorphism
     ```text
     Hom_{D^b(mod (C_1)_L)}(bar(X)_L, K_L) ->~ Hom_{D^b(mod A_L)}(X_L, M_L).
     ```

### Proof of Theorem 4

**(1)** Since `A` is connected of rank `n >= 3`, `rad(A) != 0`; choosing `m >= 1`
maximal with `rad(A)^m != 0` gives `0 != rad(A)^m <= I_2^rad(A)`. Let `0 !=
gamma_0 in e_{i_0} I_2^rad(A) e_{j_0}`. By `Claim 49, Theorem 3(2)(c)`, `A
intersect ann_{A_L}(M_L) = 0`, so `gamma_0 M_L != 0` (`r := dim_L(gamma_0 M_L) >=
1`). Write any element `a in A_L` as `a = sum_{v=1}^n lambda_v e_v + r_a`
(`lambda_v in L`, `r_a in rad(A_L)`). Because `r_a gamma_0 = 0 = gamma_0 r_a`,
for every `m in M_L`:
```text
a(gamma_0 m) = lambda_{i_0} gamma_0 m,     gamma_0(a m) = lambda_{j_0} gamma_0 m.
```
If `i_0 = j_0`, then `a(gamma_0 m) = gamma_0(a m)` for **all** `a in A_L` and `m
in M_L`, meaning left multiplication by `gamma_0` is a nonzero `A_L`-endomorphism
of `M_L` whose square is `0` (`since gamma_0^2 in (rad A) gamma_0 = 0`),
contradicting `End_{A_L}(M_L) = L`! Thus `i_0 != j_0`.

**(2)** Since `k gamma_0` is a `1`-dimensional two-sided ideal of `A` (`a gamma_0
= lambda_{i_0} gamma_0` and `gamma_0 a = lambda_{j_0} gamma_0`), `C_1 = A / (k
gamma_0)` has `dim_k C_1 = dim_k A - 1 < dim_k A` and `rank(C_1) = n` (`since
gamma_0 in rad A`), and is `E`-finite by
[Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation).
By `(rank A, dim_k A)`-minimality of `A`, `C_1` is brick-discrete over `k`, so
every finite-dimensional `(C_1)_L`-brick is defined over `k` (`Claim 49, Theorem
3(1)`). From `a(gamma_0 m) = lambda_{i_0} gamma_0 m`, `gamma_0 M_L` is an
`A_L`-submodule of `M_L` isomorphic to `S_{i_0, L}^(r)`, and `gamma_0(M_L) <=
gamma_0 M_L` makes `Q_L = M_L / (gamma_0 M_L)` annihilated by `gamma_0` (`hence a
(C_1)_L-module`). From `gamma_0(a m) = lambda_{j_0} gamma_0 m`, `K_L = {m in M_L :
gamma_0 m = 0}` is an `A_L`-submodule of `M_L` containing `rad(A_L) M_L +
direct-sum_{v != j_0} e_v M_L` and annihilated by `gamma_0` (`since gamma_0^2 =
0`, so `K_L` is also a `(C_1)_L`-module!), with `M_L / K_L ~= S_{j_0, L}^(r)`.
Since `1 <= r < d` (`M_L` is sincere of rank `n >= 3`), `dim_L Q_L = dim_L K_L =
d - r < d`, so `Claim 49, Theorem 3(2)(a)` places both in `Filt(B_{< d}(A)
tensor_k L)`.

**(3)** For any `Y in mod A_L` (`concentrated in degree 0`) and `X_L = (P_{-, L}
--sigma_L--> P_{+, L})` (`in degrees -1, 0`), computing `RHom_{A_L}(X_L, Y)` via
the projective complex `X_L` gives `Hom_{D^b(mod A_L)}(X_L, Y[2]) = 0` (`since X_L
has zero term in degree -2`), `Hom_{D^b(mod A_L)}(X_L, Y) = ker(Hom_{A_L}(P_{+, L},
Y) -> Hom_{A_L}(P_{-, L}, Y))`, and `Hom_{D^b(mod A_L)}(X_L, Y[1]) =
coker(Hom_{A_L}(P_{+, L}, Y) -> Hom_{A_L}(P_{-, L}, Y))`. Because `sigma in
rad(proj A)`, for `Y = S_{i_0, L}` the map `Hom_{A_L}(P_{+, L}, S_{i_0, L}) ->
Hom_{A_L}(P_{-, L}, S_{i_0, L})` is **`0`**, so:
- if `g_{i_0}(X) >= 0` (`P_{i_0} notin add(P_-)` by minimality of `X`), then
  `Hom_{A_L}(P_{-, L}, S_{i_0, L}) = 0`, whence `Hom_{D^b}(X_L, S_{i_0, L}[1]) =
  0` (`and Hom_{D^b}(X_L, S_{i_0, L}[2]) = 0`). The long exact sequence on
  `0 -> S_{i_0, L}^(r) -> M_L -> Q_L -> 0` therefore gives an isomorphism
  `Hom_{D^b(mod A_L)}(X_L, M_L[1]) ->~ Hom_{D^b(mod A_L)}(X_L, Q_L[1])`. Moreover,
  because `Q_L` is annihilated by `gamma_0`, `Hom_{A_L}(P_{\pm, L}, Q_L) =
  Hom_{(C_1)_L}(bar(P)_{\pm, L}, Q_L)` naturally, so `coker(Hom_{A_L}(sigma_L,
  Q_L)) = Hom_{D^b(mod (C_1)_L)}(bar(X)_L, Q_L[1])`.
- Dually, if `g_{j_0}(X) <= 0` (`P_{j_0} notin add(P_+)`), then `Hom_{A_L}(P_{+,
  L}, S_{j_0, L}) = 0`, whence `Hom_{D^b}(X_L, S_{j_0, L}) = 0` (`and
  Hom_{D^b}(X_L, S_{j_0, L}[-1]) = 0`). The long exact sequence on `0 -> K_L ->
  M_L -> S_{j_0, L}^(r) -> 0` gives `Hom_{D^b(mod A_L)}(X_L, K_L) ->~ Hom_{D^b(mod
  A_L)}(X_L, M_L)`, and since `K_L` is annihilated by `gamma_0`, `ker(Hom_{A_L}(
  sigma_L, K_L)) = Hom_{D^b(mod (C_1)_L)}(bar(X)_L, K_L)`. QED.
