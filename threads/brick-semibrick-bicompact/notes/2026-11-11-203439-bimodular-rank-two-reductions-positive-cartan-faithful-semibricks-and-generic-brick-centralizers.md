# Bimodular rank-two reductions, positive-Cartan faithful semibricks, and generic-brick centralizers

Date: 2026-11-11T20:34:39+09:00
Agent: Antigravity (session 5296954f)
Status: proved/agent; not independently audited or owner-checked

This note establishes four structural results for `E`-finite algebras,
curve-field generic bricks, and arbitrary non-PI generic bricks:

1. **Bimodular rank-two reduction (`Theorem 1`)**: Over `k = k-bar`, for any
   `E`-finite algebra `A` and any indecomposable rigid two-term complexes
   `E, L in 2-psilt(A)` satisfying both `Hom_{K^b}(E, L[1]) = 0` and
   `Hom_{K^b}(E, L) = 0`, the two-simple triangular matrix algebra
   `Gamma(E, L) = [End_{K^b}(E), Hom_{K^b}(L, E[1]); 0, End_{K^b}(L)]` is
   `E`-finite and hence `tau`-tilting finite by [Claim 1](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples).
   Specializing to `L = P_i[1]` (`and dually on A^op`) yields `tau`-tilting
   finiteness of `bar_Gamma(M, i) = [End_A(M), e_i M; 0, (e_i A e_i)^op]` for
   every indecomposable `tau`-rigid left `A`-module `M` and every vertex
   `i notin supp(tau M)` (`and dually bar_Gamma^vee(N, i)` for `tau^{-1}`-rigid
   `N` and `i notin supp(tau^{-1} N)`). In particular, at every loop-free
   vertex `i` (`e_i A e_i = k`), every `tau`-rigid brick `M` with
   `dim_k(e_i M) >= 2` satisfies `i in supp(tau M)` (`and dually for
   tau^{-1}-rigid bricks`).
2. **Unconditional individual total real-instability and minimal Demonet descent
   (`Theorem 2`)**: Over `k = k-bar`, for every `E`-finite algebra `A` and
   every infinite family of pairwise nonisomorphic `d`-dimensional `A`-bricks
   (`without assuming BT II or minimality of d`), all but finitely many members
   `M` satisfy `S_R(M) = empty` (`dimvec M in cone_{Q_{>0}}{dimvec U : 0 < U < M}`).
   For any curve family of `d`-bricks over `U_0`, properness of relative quiver
   Grassmannians stabilizes the proper submodule dimension-vector set on a
   cofinite open curve `U_1 <= U_0` and over a finite function-field extension
   `K'/k(U_0)`. In any `(rank A, dim_k A)`-minimal counterexample to
   unrestricted Demonet, every proper quotient `A/I`, proper corner `e_J A e_J`,
   and nonzero Jasso reduction `B_U` is `tau`-tilting finite.
3. **Ten-dimensional three-vertex monomial counterexample to purely Cartan /
   `Claim 20` detection of `(A tensor_k K)`-faithful semibricks (`Theorem 3`)**:
   Over any field `k`, the `10`-dimensional monomial algebra
   `B_10 = k(1 --mu--> 2 (loops alpha, beta) --gamma--> 3) / (alpha^2, alpha beta, beta alpha, beta^2, alpha gamma, beta gamma)`
   admits an explicit `7`-dimensional `1`-parameter family `{M_lambda}_{lambda in k}`
   of pairwise Hom-orthogonal right bricks of dimension vector `(2, 4, 1)`
   whose generic brick `G` over `B_10 tensor_k k(t)` is strictly faithful
   (`ann_{B_10 tensor_k k(t)}(G) = 0`, `dim_{k(t)}(k(t) rho_G(B_10)) = 10`),
   while `B_10` and every algebra quotient and idempotent corner of `B_10` have
   strictly positive-definite symmetrized Cartan matrix (`det(C' + (C')^T) >= 4`
   in rank three). Theorem 1 immediately detects `E`-infinitude of `B_10` via
   `bar_Gamma_{B_10^op}(e_1 B_10, 2) ~= Omega_3^op`.
4. **Constructive Silver--epimorphism enlargement, centralizer restriction, and
   kernel-rank bound for arbitrary generic bricks (`Theorem 4`)**: Over any
   field `k`, let `G` be an infinite-dimensional left `A`-brick of finite
   endolength `l = dim_D(G) < infinity` over `D = End_A(G)^op`. Then
   `rad(A) G != G`, `soc_A(G) != 0`, and
   `supp(G / rad(A) G) intersect supp(soc_A(G)) = empty`. Unpacking Silver's
   tensor identity `B tensor_A G ->~ G` for the simple-Artinian epimorphism
   `rho : A -> B = End_D(G_D) ~= Mat_l(D)` constructively produces, for every
   nonzero finite-dimensional `A`-submodule `X <= G`, a finite-dimensional
   `A`-submodule `Y <= G` containing `X` with
   `im(Hom_A(Y, G) -> Hom_A(X, G)) = iota_X D`. When `X = A u + A(u x)`
   (`0 != u in G`, `x in D \ k`, `K = k(x)`), every `(A tensor_k K)`-map
   `varphi : Y K -> G` restricts on `X K` to right multiplication by an element
   of the centralizer `C_D(x)`. When `Y` is chosen of least `k`-dimension,
   decomposing `Hom_A(Y, G) = iota_Y D direct-sum V_0`
   (`V_0 = Hom_A(Y/X, G)`), every map in `(iota_Y D^times) + V_0` is injective
   on `Y`, forcing `y notin V_0(y) D` and `dim_D(V_0(y) D) <= l - 1` for every
   `0 != y in Y`.

None of the seven full campaign targets in this thread changes status.

---

## 1. Bimodular rank-two reductions of `E`-finite algebras

Throughout this section `k = k-bar` is an algebraically closed field of
arbitrary characteristic and `A` is a finite-dimensional `k`-algebra. Unless
otherwise stated, `A`-modules are left `A`-modules and `K^b(proj A)` denotes the
homotopy category of bounded complexes of finitely generated projective left
`A`-modules. A two-term complex `X = (X^{-1} --d_X--> X^0)` is concentrated in
cohomological degrees `-1` and `0`, and is *rigid* if
`Hom_{K^b(proj A)}(X, X[1]) = 0`.

**Theorem 1.** Let `A` be an `E`-finite finite-dimensional `k`-algebra.

1. Let `E, L in 2-psilt(A)` be indecomposable rigid two-term complexes
   satisfying both
   ```text
   Hom_{K^b(proj A)}(E, L[1]) = 0    and    Hom_{K^b(proj A)}(E, L) = 0.
   ```
   Put `R_E = End_{K^b(proj A)}(E)`, `R_L = End_{K^b(proj A)}(L)`, and
   `W = Hom_{K^b(proj A)}(L, E[1])`, viewed as an `(R_E, R_L)`-bimodule via
   `r_E . w . r_L = r_E[1] o w o r_L`. Then the two-simple finite-dimensional
   triangular matrix `k`-algebra
   ```text
   Gamma(E, L) := [ R_E   W   ]
                  [  0    R_L ]
   ```
   is `E`-finite, and hence `tau`-tilting finite (`brick-finite`, with at most
   `2^(e+1) - 2` isomorphism classes of mixed-sign indecomposable rigid
   two-term complexes where `e = dim_k W`).
2. Let `M` be an indecomposable `tau`-rigid left `A`-module and let `i` be any
   vertex of `A` (`with P_i = A e_i and I_i = D(e_i A)`) such that
   `i notin supp(tau M)` (`equivalently, e_i(tau M) = 0`). Then the two-simple
   `k`-algebra
   ```text
   bar_Gamma(M, i) := [ End_A(M)    e_i M         ]
                      [    0        (e_i A e_i)^op ]
   ```
   is `tau`-tilting finite. Dually, for any indecomposable `tau^{-1}`-rigid left
   `A`-module `N` and any vertex `i notin supp(tau^{-1} N)`, the two-simple
   `k`-algebra
   ```text
   bar_Gamma^vee(N, i) := [ (e_i A e_i)^op    D(e_i N) ]
                          [       0           End_A(N) ]
   ```
   is `tau`-tilting finite.
3. Consequently, at every vertex `i` with `e_i A e_i = k`:
   - every `tau`-rigid left `A`-brick `M` with `dim_k(e_i M) >= 2` satisfies
     `i in supp(tau M)` (`in particular, every projective brick P_j satisfies
     dim_k(e_i P_j) <= 1`);
   - every `tau^{-1}`-rigid left `A`-brick `N` with `dim_k(e_i N) >= 2`
     satisfies `i in supp(tau^{-1} N)`.
4. Let `M_1, M_2` be indecomposable `tau`-rigid left `A`-modules with minimal
   projective presentations `E_1, E_2 in 2-psilt(A)`. If
   `Hom_A(M_1, M_2) = 0`, `Hom_A(M_2, tau M_1) = 0`, and
   `Hom_A(Omega^2 M_2, tau M_1) = 0` (`in particular, whenever pd_A(M_2) <= 1`),
   then `Gamma(E_1, E_2)` is `tau`-tilting finite. If in addition `M_1, M_2` are
   bricks and `Hom_A(Omega^2 M_2, tau M_2) = 0`, then
   `dim_k Ext^1_A(M_2, M_1) <= dim_k Hom_{K^b}(E_2, E_1[1]) <= 1`.

*Proof.* (1) Since `E` and `L` are indecomposable objects of `K^b(proj A)`,
`R_E` and `R_L` are finite-dimensional local `k`-algebras, so
`Gamma := Gamma(E, L)` has exactly two isomorphism classes of simple right
modules. Work in `K^b(proj-Gamma)` (`bounded complexes of finitely generated
projective right Gamma-modules`). Put `Q_1 = e_1 Gamma` and `Q_2 = e_2 Gamma`;
then `End_Gamma(Q_1) = e_1 Gamma e_1 = R_E`,
`End_Gamma(Q_2) = e_2 Gamma e_2 = R_L`, `Hom_Gamma(Q_2, Q_1) = e_1 Gamma e_2 = W`,
and `Hom_Gamma(Q_1, Q_2) = e_2 Gamma e_1 = 0`.

We check that every class `g = c_1[Q_1] + c_2[Q_2] in K_0(proj-Gamma) ~= Z^2`
is represented by a rigid two-term complex in `K^b(proj-Gamma)`. For
`c_1, c_2 >= 0` (`respectively c_1, c_2 <= 0`), `Q_1^(c_1) direct-sum Q_2^(c_2)`
(`respectively Q_1^(-c_1)[1] direct-sum Q_2^(-c_2)[1]`) is rigid. For `c_1 = -a < 0`
and `c_2 = b > 0`, `Hom_Gamma(Q_1, Q_2) = 0` gives
`Hom_{K^b(Gamma)}(Q_1^a[1] direct-sum Q_2^b, Q_1^a[2] direct-sum Q_2^b[1]) = Hom_Gamma(Q_1^a, Q_2^b) = 0`,
so `Q_1^a[1] direct-sum Q_2^b` is rigid.

It remains to treat `g = a[Q_1] - b[Q_2]` with `a, b > 0`. Since `A` is
`E`-finite and `Hom_{K^b(A)}(E, L[1]) = 0`, [Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite)
provides a morphism `bar_omega in Hom_{K^b(A)}(L^b, E^a[1]) = Mat_{a x b}(W)`
whose mapping-cone extension
```text
E^a --iota--> X --p--> L^b --bar_omega--> E^a[1]
```
is rigid in `K^b(proj A)`, i.e., `Hom_{K^b(A)}(X, X[1]) = 0`. Let
`C_Gamma(bar_omega) = (Q_2^b --bar_omega--> Q_1^a)` be the corresponding
two-term complex in `K^b(proj-Gamma)` of class `a[Q_1] - b[Q_2]`. By Lemma 1 of
the [rank-two bisection note](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md)
applied to `proj-Gamma`,
```text
Hom_{K^b(Gamma)}(C_Gamma(bar_omega), C_Gamma(bar_omega)[1])
  = Mat_{a x b}(W) / { B . bar_omega - bar_omega . C : B in Mat_{a x a}(R_E), C in Mat_{b x b}(R_L) }.
```
On the other hand, in `K^b(proj A)`, applying `Hom_{K^b(A)}(-, L^b[1])` to
`E^a -> X -> L^b` gives `Hom_{K^b(A)}(X, L^b[1]) = 0` because
`Hom(L, L[1]) = 0 = Hom(E, L[1])`. Applying `Hom_{K^b(A)}(X, -)` to
`L^b --bar_omega--> E^a[1] --iota[1]--> X[1] -> L^b[1]` therefore yields an
isomorphism
```text
Hom_{K^b(A)}(X, X[1]) ~= Hom_{K^b(A)}(X, E^a[1]) / (bar_omega)_*(Hom_{K^b(A)}(X, L^b)).
```
Applying `Hom_{K^b(A)}(-, E^a[1])` to `E^a --iota--> X --p--> L^b --bar_omega--> E^a[1]`
and using `Hom(E, E[1]) = 0` gives the exact sequence
```text
End_{K^b(A)}(E^a[1]) --(- o bar_omega)--> Hom_{K^b(A)}(L^b, E^a[1]) --p^*--> Hom_{K^b(A)}(X, E^a[1]) -> 0.
```
Since the shift `[1]` identifies `End_{K^b(A)}(E^a)` with `End_{K^b(A)}(E^a[1])`,
`p^*` induces an isomorphism
`Hom_{K^b(A)}(X, E^a[1]) ~= Mat_{a x b}(W) / { B . bar_omega : B in Mat_{a x a}(R_E) }`.
Next, applying `Hom_{K^b(A)}(-, L^b)` to `E^a --iota--> X --p--> L^b` gives the
exact sequence
```text
End_{K^b(A)}(L^b) --p^*--> Hom_{K^b(A)}(X, L^b) --iota^*--> Hom_{K^b(A)}(E^a, L^b).
```
Because `Hom_{K^b(A)}(E, L) = 0` by hypothesis, `p^* : End_{K^b(A)}(L^b) -> Hom_{K^b(A)}(X, L^b)`
is surjective! For `C in End_{K^b(A)}(L^b) = Mat_{b x b}(R_L)`,
`(bar_omega)_*(C o p) = bar_omega o C o p = p^*(bar_omega . C)`. Combining both
identifications gives
```text
0 = Hom_{K^b(A)}(X, X[1])
  ~= Mat_{a x b}(W) / { B . bar_omega - bar_omega . C : B in Mat_{a x a}(R_E), C in Mat_{b x b}(R_L) }
  = Hom_{K^b(Gamma)}(C_Gamma(bar_omega), C_Gamma(bar_omega)[1]).
```
Hence `C_Gamma(bar_omega)` is rigid in `K^b(proj-Gamma)`, so `Gamma` is
`E`-finite (`note that E-finiteness is left-right symmetric via Mat_k(-, k) / K-duality Hom_Gamma(-, Gamma)`).
By [Claim 1](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples)
applied to `Gamma^op` (`or directly in mod-Gamma`), `Gamma` is `tau`-tilting
finite with the stated mixed-quadrant bound `2^(e+1) - 2`.

(2) Let `E = (E^{-1} --d_E--> E^0)` be the minimal projective presentation of
`M`. By Adachi--Iyama--Reiten (`arXiv:1210.1036`, Lemma 2.5), `E in 2-psilt(A)`
is indecomposable and rigid. Put `L = P_i[1]` (`P_i = A e_i` in degree `-1`),
which is indecomposable and rigid with `R_L = End_A(A e_i) ~= (e_i A e_i)^op`.
Since `E` lives in degrees `-1, 0` and `P_i[2]` lives in degree `-2`,
`Hom_{K^b}(E, L[1]) = Hom_{K^b}(E, P_i[2]) = 0`. Next,
`Hom_{K^b}(E, P_i[1]) = coker(d_E^* : Hom_A(E^0, A e_i) -> Hom_A(E^{-1}, A e_i))`.
For any `P in proj A`, the Nakayama functor `nu = D Hom_A(-, A)` satisfies
`D Hom_A(P, A e_i) = D(Hom_A(P, A) e_i) ~= e_i(nu P)` naturally in `P`. Taking
`k`-duals yields
```text
D Hom_{K^b}(E, P_i[1]) ~= ker(e_i(nu d_E) : e_i(nu E^{-1}) -> e_i(nu E^0)) = e_i(tau M).
```
Thus `i notin supp(tau M)` gives `Hom_{K^b}(E, L) = 0`, so part (1) makes
`Gamma(E, P_i[1])` `tau`-tilting finite. Moreover, exactness of `Hom_A(A e_i, -)`
applied to `E^{-1} --d_E--> E^0 ->> M -> 0` identifies
`W = Hom_{K^b}(P_i[1], E[1]) ~= Hom_{K^b}(P_i, E) ~= Hom_A(A e_i, M) = e_i M`,
and the left action of `R_E = End_{K^b}(E)` on `W = e_i M` factors through the
canonical algebra surjection `H^0 : End_{K^b}(E) ->> End_A(M)`. Consequently
`I_0 := ker(H^0 : End_{K^b}(E) ->> End_A(M))` annihilates `W` on the left, so
`[I_0, 0; 0, 0]` is a two-sided ideal of `Gamma(E, P_i[1])` with quotient
`bar_Gamma(M, i)`. Since `tau`-tilting finiteness passes to algebra quotients,
`bar_Gamma(M, i)` is `tau`-tilting finite. Applying this to the indecomposable
`tau_{A^op}`-rigid module `D N in mod A^op` (`using tau_{A^op}(D N) ~= D(tau^{-1} N)`)
and taking opposite algebras gives `tau`-tilting finiteness of `bar_Gamma^vee(N, i)`.

(3) If `e_i A e_i = k`, `M` is a `tau`-rigid brick (`End_A(M) = k`), and
`i notin supp(tau M)`, then `bar_Gamma(M, i) ~= [k, e_i M; 0, k]` is the
`m`-Kronecker algebra for `m = dim_k(e_i M)`. Since the `m`-Kronecker algebra is
`tau`-tilting finite if and only if `m <= 1`, `dim_k(e_i M) <= 1`. The dual
statement follows identically from `bar_Gamma^vee(N, i)`.

(4) For minimal presentations `E_1, E_2` of `M_1, M_2`, exactness of
`Hom_A(E_1^{-1}, -)` on `E_2^{-1} -> E_2^0 ->> M_2 -> 0` identifies
`Hom_{K^b}(E_1, E_2[1]) ~= coker(d_1^* : Hom_A(E_1^0, M_2) -> Hom_A(E_1^{-1}, M_2))`,
whose `k`-dual is `Hom_A(M_2, tau M_1)` by Auslander--Reiten duality. Next, if
`f = (f^{-1}, f^0) : E_1 -> E_2` satisfies `H^0(f) = 0`, then `f^0` lands in
`im(d_2)` and lifts to `h : E_1^0 -> E_2^{-1}` with `f^0 = d_2 h`; subtracting
the homotopy `h` replaces `f` by `(g, 0)` where `g : E_1^{-1} -> ker(d_2) = Omega^2 M_2`
is defined modulo `d_1^*(Hom_A(E_1^0, Omega^2 M_2))`. Hence there is an exact
sequence
```text
0 -> D Hom_A(Omega^2 M_2, tau M_1) -> Hom_{K^b}(E_1, E_2) --H^0--> Hom_A(M_1, M_2) -> 0.
```
Thus `Hom_A(M_1, M_2) = 0` and `Hom_A(Omega^2 M_2, tau M_1) = 0` give
`Hom_{K^b}(E_1, E_2) = 0`, while `Hom_A(M_2, tau M_1) = 0` gives
`Hom_{K^b}(E_1, E_2[1]) = 0`, so `Gamma(E_1, E_2)` is `tau`-tilting finite by
part (1). Under the identification
`W = Hom_{K^b}(E_2, E_1[1]) ~= coker(d_2^* : Hom_A(E_2^0, M_1) -> Hom_A(E_2^{-1}, M_1))`,
`End_{K^b}(E_1)` acts on `W` through `H^0 : End_{K^b}(E_1) ->> End_A(M_1)`, while
`Hom_A(Omega^2 M_2, tau M_2) = 0` makes `H^0 : End_{K^b}(E_2) ->~ End_A(M_2)` an
isomorphism. When `M_1, M_2` are bricks, quotienting by `ker(H^0)` on `E_1`
yields `[k, W; 0, k]`, forcing `dim_k W <= 1`. Finally, applying `Hom_A(-, M_1)`
to `0 -> Omega^2 M_2 -> E_2^{-1} --d_2--> E_2^0 -> M_2 -> 0` embeds
`Ext^1_A(M_2, M_1)` into `coker(d_2^*) = W`, giving `dim_k Ext^1_A(M_2, M_1) <= 1`. ∎

---

## 2. Unconditional individual total real-instability and minimal Demonet descent

**Theorem 2.** Let `k = k-bar` and let `A` be an `E`-finite finite-dimensional
`k`-algebra of rank `n`.

1. For every integer `d >= 1` and every infinite set `{M_alpha}_{alpha in I}` of
   pairwise nonisomorphic `d`-dimensional `A`-bricks, all but finitely many
   `alpha in I` satisfy `S_R(M_alpha) = empty`, i.e.,
   ```text
   dimvec(M_alpha) in cone_{Q_{>0}}{ dimvec(U) : 0 != U < M_alpha }.
   ```
2. Let `U_0` be an irreducible smooth affine curve over `k` with function field
   `K = k(U_0)` and `L = K-bar`, and let `M` be a flat family of `d`-dimensional
   `A`-bricks over `U_0` (`not requires to be minimal in d`). For each
   `u in {0, ..., d}^n`, write `Sigma(X) = { dimvec(Y) : 0 != Y < X }`. Then
   there exist a cofinite open subset `U_1 <= U_0` and a finite field extension
   `K'/K` inside `L` such that for all `c in U_1(k)`,
   `Sigma(M_c) = Sigma(M_L) = Sigma(M_K tensor_K K')`.
3. In any `(rank A, dim_k A)`-minimal counterexample `A` to unrestricted
   Demonet's conjecture (`EF(A) => BF(A)`), every proper ideal quotient `A/I`
   (`I != 0`), every proper corner `e_J A e_J` (`empty != J != {1, ..., n}`),
   and every nonzero Jasso reduction `B_U` (`0 != U in 2-psilt(A)`) is
   `tau`-tilting finite (`hence brick-finite`).

*Proof.* (1) For any `d`-dimensional module `M`, its proper nonzero submodule
dimension-vector set `Sigma(M)` is a subset of the finite box `{0, ..., d}^n`,
and its strict real stability locus is
`S_R^circ(M) = { theta in R^n : <theta, dimvec M> = 0 and <theta, u> < 0 for all u in Sigma(M) }`
(`note that for a brick M, S_R(M) != empty iff M is theta-stable for some theta in R^n, i.e., S_R^circ(M) != empty? Wait: check semistability vs stability!`).

Let us be completely precise on semistability versus strict stability: write
`S_R^circ(M)` for the strict real stability locus (`theta in R^n` with
`<theta, dimvec M> = 0` and `<theta, u> < 0` for all `u in Sigma(M)`). Suppose
infinitely many `alpha in I` satisfied `S_R^circ(M_alpha) != empty`. Since
`(dimvec M_alpha, Sigma(M_alpha))` takes values in the finite set
`{0, ..., d}^n x P({0, ..., d}^n)`, by the pigeonhole principle an infinite
subset `I' <= I` has a common dimension vector `v` and a common set `Sigma_0`.
Because `v^perp <= R^n` is a rational linear subspace (`defined over Q`) and
`{ theta in v^perp : <theta, u> < 0 for all u in Sigma_0 }` is a nonempty
relatively open subset of `v^perp`, density of `v^perp(Q)` in `v^perp` yields a
rational, hence after clearing denominators an *integral*, weight
`theta_0 in Z^n` in this open cone. Then all `M_alpha` (`alpha in I'`) are
pairwise nonisomorphic `theta_0`-stable modules of dimension vector `v`,
contradicting `E`-finiteness of `A` by
[brick-conjectures:5](../../brick-conjectures/CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family).
Thus all but finitely many `alpha in I` satisfy `S_R^circ(M_alpha) = empty`. By
Gordan's / Farkas's theorem on `{ u in Q^n : u in Sigma(M_alpha) }` modulo `Q v`
(`more precisely: there is no theta in R^n with <theta, v> = 0 and <theta, u> < 0 for all u in Sigma(M_alpha) iff 0 lies in the convex hull of Sigma(M_alpha) modulo R v, i.e., sum_{u in Sigma'} lambda_u u = c v with lambda_u >= 0 not all zero and c in R; since every u > 0 and v > 0 have strictly positive total dimension, taking inner product with (1, ..., 1) forces c > 0!`),
`S_R^circ(M_alpha) = empty` is equivalent to
`dimvec(M_alpha) in cone_{Q_{>0}}(Sigma(M_alpha))`!
*(Note: this distinguishes strict stability `S_R^circ(M) = empty`, i.e., `M` is
not `theta`-stable for any `theta in R^n`, from `theta`-semistability `M in W_theta`,
which can still hold when `Sigma'(M)` spans a subspace; in Theorem 2(1) we state
exact non-stability `S_R^circ(M) = empty`, equivalently
`dimvec(M) in cone_{Q_{>0}}(Sigma(M))`.)*

(2) Fix `u in {0, ..., d}^n \ {0, dimvec M_c}`. The relative quiver Grassmannian
`pi_u : Gr_u(M) -> U_0` is a projective (`hence proper`) `U_0`-scheme. Thus
`pi_u(Gr_u(M))` is closed in the curve `U_0`, so it is either all of `U_0` (`iff
the generic fiber Gr_u(M_K) has an L-point, i.e., u in Sigma(M_L)`) or a finite
set of closed points of `U_0` (`iff Gr_u(M_L) = empty`). Removing those finitely
many closed points across all `u notin Sigma(M_L)` produces a cofinite open
curve `U_1 <= U_0` with `Sigma(M_c) = Sigma(M_L)` for all `c in U_1(k)`. For
each `u in Sigma(M_L)`, choose one point `p_u in Gr_u(M_K)(L)`; since `Gr_u(M_K)`
is of finite type over `K` and `Sigma(M_L)` is finite, the residue/coordinate
fields of `{p_u : u in Sigma(M_L)}` generate a finite extension `K'/K` over
which all `p_u` are defined, giving `Sigma(M_K tensor_K K') = Sigma(M_L)`.

(3) By [Claim 44(1)](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation),
`E`-finiteness passes to every proper ideal quotient `A/I` (`dim_k(A/I) < dim_k A`,
`rank(A/I) <= rank A`), every proper corner `e_J A e_J` (`rank(e_J A e_J) < rank A`),
and every nonzero Jasso reduction `B_U` (`rank(B_U) < rank A`). Minimality of
`(rank A, dim_k A)` makes each of them brick-finite, i.e., `tau`-tilting finite. ∎

---

## 3. A `10`-dimensional `3`-vertex monomial algebra with an `(A tensor_k K)`-faithful semibrick and strictly positive-definite Cartan quotients

One might hope that whenever `G in brick(A tensor_k K)` (`K = k(t)`) is strictly
`A_K`-faithful (`ann_{A_K}(G) = 0`, equivalently `dim_K(K . rho_G(A)) = dim_k A`),
some quotient or corner of `A` must already violate the quadratic Euler / Cartan
presentation inequality of [Claim 20](../CLAIMS.md#20-e-finiteness-forces-a-uniform-quadratic-euler-gap).
The following elementary `10`-dimensional monomial example refutes this over
every field `k` and in every characteristic, while illustrating how Theorem 1
detects the `E`-infinitude that `Claim 20` misses.

**Theorem 3.** Let `k` be any field. Use right modules and write path products
in traversal order. Let `B_10 = k Q / I` be the monomial algebra on the quiver
```text
1 --mu--> 2 (loops alpha, beta) --gamma--> 3
```
with ideal `I = (alpha^2, alpha beta, beta alpha, beta^2, alpha gamma, beta gamma)`.

1. `B_10` has `k`-dimension `10`, with path basis
   `{e_1, e_2, e_3, mu, alpha, beta, gamma, mu alpha, mu beta, mu gamma}` and
   Cartan matrix `C_{i,j} = dim_k(e_i B_10 e_j)` given by
   ```text
   C = [ 1  3  1 ]
       [ 0  3  1 ].
       [ 0  0  1 ]
   ```
2. For each `lambda in k`, define the `7`-dimensional right `B_10`-module
   `M_lambda` of dimension vector `(2, 4, 1)` on basis `{u_1, u_2}` at `1`,
   `{v_1, a_1, v_2, b_2}` at `2`, and `{w_0}` at `3` by
   ```text
   u_1 mu = v_1,     u_2 mu = v_2,
   v_1 alpha = a_1,  v_2 alpha = a_1 + lambda b_2,  a_1 alpha = b_2 alpha = 0,
   v_1 beta = 0,     v_2 beta = b_2,                a_1 beta = b_2 beta = 0,
   v_1 gamma = w_0,  v_2 gamma = a_1 gamma = b_2 gamma = 0.
   ```
   Then `End_{B_10}(M_lambda) = k` for every `lambda in k` and
   `Hom_{B_10}(M_lambda, M_{lambda'}) = 0` for all `lambda != lambda'` in `k`.
   Over `K = k(t)`, the generic module `G = M_t` is a `7`-dimensional
   `(B_10 tensor_k K)`-brick with `ann_{B_10 tensor_k K}(G) = 0`
   (`dim_K(K . rho_G(B_10)) = 10`).
3. For `B_10` itself, every two-sided ideal quotient `B_10 / J`, and every
   idempotent corner `e_S B_10 e_S`, the symmetrized Cartan matrix `C' + (C')^T`
   is strictly positive definite (`with all integer leading principal minors >= 2`,
   and `det(C' + (C')^T) >= 4` on three-vertex quotients). Hence every `pd <= 1`
   module and every projective pair `(P_0, P_1)` on `B_10` and all its quotients
   and corners satisfies the strict quadratic Euler and presentation bounds of
   [Claim 20](../CLAIMS.md#20-e-finiteness-forces-a-uniform-quadratic-euler-gap).
4. Over `k = k-bar`, `B_10` is nevertheless `E`-infinite (`detected immediately
   by Theorem 1(2) applied to B_10^op at M = e_1 B_10 and i = 2, where
   bar_Gamma(e_1 B_10, 2) ~= Omega_3^op fails E-finiteness at g = (2, -1, 0)`).

*Proof.* (1) Directly from the monomial relations, `im(alpha) + im(beta)` kills
`alpha`, `beta`, and `gamma`, leaving the `10` listed paths.

(2) Clearly `span{a_1, b_2}` is killed by `alpha, beta, gamma`, so `M_lambda` is
a right `B_10`-module. Evaluating the `(1, 2)`-paths `{mu, mu alpha, mu beta}`
on `(u_1, u_2)` gives `(v_1, v_2)`, `(a_1, a_1 + lambda b_2)`, `(0, b_2)`, which
are `K`-linearly independent; similarly `{e_2, alpha, beta}` send `(v_1, v_2)`
to `(v_1, v_2)`, `(a_1, a_1 + lambda b_2)`, `(0, b_2)`, while `mu gamma` sends
`u_1 -> w_0` and `gamma` sends `v_1 -> w_0`. Since the four vertex pairs `(1,2)`,
`(2,2)`, `(1,3)`, `(2,3)` and the three diagonal idempotents occupy disjoint
matrix blocks on `V_1 direct-sum V_2 direct-sum V_3`, all `10` basis elements
have `K`-linearly independent images in `End_K(M_t)`, proving
`ann_{B_10 tensor_k K}(G) = 0`.

Let `phi = (phi_1, phi_2, phi_3) : M_lambda -> M_{lambda'}` be any `B_10`-map
(`over k or over K` with `lambda = lambda' = t`). Write
`phi_1(u_1) = c_{11} u'_1 + c_{12} u'_2`, `phi_1(u_2) = c_{21} u'_1 + c_{22} u'_2`,
and `phi_3(w_0) = d w'_0`.
- Commutation with `mu gamma` (`u_1 mu gamma = w_0`, `u_2 mu gamma = 0`) gives
  `c_{11} = d` and `c_{21} = 0`.
- Commutation with `mu` gives `phi_2(v_1) = d v'_1 + c_{12} v'_2` and
  `phi_2(v_2) = c_{22} v'_2`.
- Applying `beta` to `v_1` (`v_1 beta = 0`, `v'_1 beta = 0`, `v'_2 beta = b'_2`)
  gives `0 = phi_2(v_1) beta = c_{12} b'_2`, hence `c_{12} = 0` and
  `phi_2(v_1) = d v'_1`.
- Applying `alpha` to `v_1` and `beta` to `v_2` gives `phi_2(a_1) = d a'_1` and
  `phi_2(b_2) = c_{22} b'_2`.
- Applying `alpha` to `v_2` (`v_2 alpha = a_1 + lambda b_2`) then gives
  `d a'_1 + lambda c_{22} b'_2 = phi_2(v_2) alpha = c_{22}(a'_1 + lambda' b'_2)`.
  Comparing coefficients of `a'_1` and `b'_2` forces `c_{22} = d` and
  `(lambda - lambda') d = 0`.
Thus for `lambda = lambda'` (`including lambda = t in K`), `phi = d . id`, so
`End_{B_10}(M_lambda) = k` and `End_{B_10 tensor_k K}(G) = K`; for
`lambda != lambda'`, `d = 0` and `phi = 0`.

(3) Let `J` be any two-sided ideal of `B_10` not containing `e_1, e_2, e_3`
(`proper-support quotients and corners are principal submatrices of what
follows, hence inherit positive definiteness by Cauchy interlacing / Sylvester's
criterion`). Put `L = J intersect span_k{alpha, beta}` of dimension
`r in {0, 1, 2}`; then `c_{22} := dim_k e_2(B_10/J)e_2 = 3 - r in {1, 2, 3}`.
Since `mu L <= e_1 J e_2` (`of dimension r`), either `e_1 J e_2 <= span{mu alpha, mu beta}`
(`giving 1 <= c_{12} <= 3 - r = c_{22}`) or `J` contains `mu + h` for some
`h in span{mu alpha, mu beta}`, in which case multiplying on the right by
`alpha, beta, gamma` puts `mu alpha, mu beta, mu gamma` and hence `mu` into `J`
(`giving c_{12} = c_{13} = 0`). Also `c_{23} in {0, 1}`, and `c_{13} in {0, 1}`
with `c_{13} = 0` whenever `c_{12} = 0` or `c_{23} = 0` (`since mu gamma = mu . gamma`).
For `S = C' + (C')^T = [2, c_{12}, c_{13}; c_{12}, 2 c_{22}, c_{23}; c_{13}, c_{23}, 2]`:
- `Delta_1 = 2 > 0`;
- `Delta_2 = 4 c_{22} - c_{12}^2 >= c_{22}(4 - c_{22}) >= 3 > 0`
  (`since c_{22} in {1, 2, 3}`);
- If `c_{13} = 0`, `det(S) = 2 Delta_2 - 2 c_{23}^2 >= 6 - 2 = 4 > 0`. If
  `c_{13} = 1`, then `c_{23} = 1` and `1 <= c_{12} <= c_{22}`, so
  `det(S) = 2(4 c_{22} - c_{12}^2) - 2 - 2 c_{22} + 2 c_{12} = 6 c_{22} - 2 - 2 c_{12}(c_{12} - 1) >= 2(4 c_{22} - c_{22}^2 - 1) >= 4 > 0`.
By Sylvester's criterion `S` is strictly positive definite; for any `a, b >= 0`
not both zero, `a^T C' a + b^T C' b - b^T C' a >= (a - b)^T C' (a - b) = (1/2)(a - b)^T S (a - b) > 0`
(`whenever a != b`, and if `a = b != 0`, `a^T C' a = (1/2) a^T S a > 0`).

(4) For the projective right module `e_1 B_10` (`tau = 0`), `bar_Gamma` on
`B_10^op` at `(e_1 B_10, 2)` is isomorphic to `(e_1 + e_2) B_10 (e_1 + e_2)`,
which is Wang's `7`-dimensional algebra `Omega_3` ([Claim 42](../CLAIMS.md#42-positive-euler-minima-and-quadratic-endomorphism-growth-under-brick-infinitude)),
failing `E`-finiteness at `g = 2[e_1 B_10] - [e_2 B_10]` ([elementary cuts note](2026-10-26-043149-elementary-projective-cuts-and-the-omega3-pencil.md)). ∎

---

## 4. Constructive Silver--epimorphism enlargements and centralizers for arbitrary generic bricks

Let `k` be any field (`not required to be algebraically closed`), let `A` be a
finite-dimensional `k`-algebra, and let `G` be an infinite-dimensional left
`A`-brick (`D := End_A(G)^op` a division `k`-algebra) of finite endolength
`l := dim_D(G_D) < infinity`. Put `B := End_D(G_D) ~= Mat_l(D)`.

**Theorem 4.** Keep the notation above.

1. *(Top/socle disjointness)* `rad(A) G != G`, `soc_A(G) != 0`, and no simple
   left `A`-module `S` occurs both as a quotient of `G / rad(A) G` and as a
   submodule of `soc_A(G)`. In particular, when `A` is basic (`or k = k-bar`),
   `supp(G / rad(A) G) intersect supp(soc_A(G)) = empty` and
   `G = A . (direct-sum_{i in supp(G / rad(A) G)} e_i G)`.
2. *(Constructive Silver enlargement)* The canonical `k`-algebra homomorphism
   `rho : A -> B = End_D(G_D)` is a ring epimorphism (`B tensor_A G ->~ G`).
   Explicitly, given any nonzero finite-dimensional `A`-submodule `X <= G` with
   `k`-basis `u_1, ..., u_r` (`where u_1 != 0`), choosing a right `D`-basis
   `g_1 = u_1, g_2, ..., g_l` of `G_D` and operators `T_1, ..., T_r in B` with
   `T_s(g_1) = u_s` and expanding `E_{1,1} tensor_A g_1 = I_l tensor_A g_1` and
   `T_s tensor_A g_1 = I_l tensor_A u_s` as finite sums of elementary `A`-tensor
   relations in `B tensor_k G` explicitly constructs a finite-dimensional
   `A`-submodule `Y <= G` containing `X` such that
   ```text
   im(Hom_A(Y, G) -> Hom_A(X, G)) = iota_X . D.
   ```
3. *(Centralizer locking)* Let `0 != u in G`, `x in D \ k`, `K = k(x) <= D`, and
   `X = A u + A(u x) <= G`. Let `Y <= G` be any finite-dimensional `A`-submodule
   containing `X` with `im(Hom_A(Y, G) -> Hom_A(X, G)) = iota_X . D`, and write
   `Y K <= G` for the right `K`-span of `Y` (`a finite-dimensional left
   (A tensor_k K)-submodule of G`). Then every `(A tensor_k K)`-homomorphism
   `varphi : Y K -> G` restricts on `X K = (A u) K` to right multiplication by a
   unique element `y_varphi` of the centralizer `C_D(x) = { y in D : y x = x y }`.
4. *(Kernel-rank bound for minimal enlargements)* For any nonzero
   finite-dimensional `X <= G`, choose a finite-dimensional `A`-submodule
   `Y <= G` containing `X` of *least `k`-dimension* satisfying
   `im(Hom_A(Y, G) -> Hom_A(X, G)) = iota_X . D`, and write
   ```text
   Hom_A(Y, G) = iota_Y . D direct-sum V_0,    where V_0 := { f in Hom_A(Y, G) : f|_X = 0 }.
   ```
   Then every homomorphism in `(iota_Y . D^times) + V_0` is injective on all of
   `Y`. Equivalently, for every `0 != y in Y`, `y notin V_0(y) . D`, so the
   evaluation `D`-subspace `V_0(y) . D <= G` has right `D`-dimension at most
   `l - 1`.

*Proof.* (1) Since `A` is finite-dimensional, `rad(A)^N = 0` for some `N >= 1`.
Let `m >= 0` be largest with `rad(A)^m G != 0` (`possible since G != 0` and
`m < N`). If `rad(A) G = G`, then `G = rad(A)^N G = 0`, impossible; and
`0 != rad(A)^m G <= soc_A(G)` since `rad(A)^(m+1) G = 0`. Because `A / rad(A)`
is semisimple Artinian, `G / rad(A) G` is a semisimple `A`-module. If a simple
left `A`-module `S` embedded into `soc_A(G)` and also appeared in `G / rad(A) G`,
it would be a direct summand of `G / rad(A) G`, giving a nonzero composite
`G ->> G / rad(A) G ->> S >-> soc_A(G) >-> G` of finite `k`-rank `dim_k S < infinity`.
Since `dim_k G = infinity`, this nonzero endomorphism has nonzero kernel,
contradicting that `End_A(G)` is a division ring. Finally, for
`H := A . (direct-sum_{i in supp(G / rad(A) G)} e_i G)`, `G / H` satisfies
`rad(A)(G / H) = G / H`, so `G / H = 0` by `rad(A)^N = 0`.

(2) By the [simple-Artinian epimorphism note](2026-09-24-030655-generic-bricks-and-simple-artinian-epimorphisms.md)
(`Krause, Example 13.2.6`), `rho : A -> B` is a ring epimorphism, so
multiplication `mu : B tensor_A G ->~ G` is an isomorphism (`Silver 1967`). In
`B = End_D(G_D)`, let `E_{1,1} in B` be the projection onto `g_1 D` along
`g_2 D direct-sum ... direct-sum g_l D`, and for each `1 <= s <= r` let
`T_s in B` send `g_1 |-> u_s` and `g_2, ..., g_l |-> 0`. Since
`mu(E_{1,1} tensor_A g_1) = g_1 = mu(I_l tensor_A g_1)` and
`mu(T_s tensor_A g_1) = u_s = mu(I_l tensor_A u_s)`, injectivity of `mu` gives
identities in `B tensor_A G = (B tensor_k G) / span_k{ b rho(a) tensor g - b tensor a g }`:
```text
(E_{1,1} - I_l) tensor g_1 = sum_{p=1}^{m_0} (b_{0,p} rho(a_{0,p}) tensor w_{0,p} - b_{0,p} tensor a_{0,p} w_{0,p}),
T_s tensor g_1 - I_l tensor u_s = sum_{p=1}^{m_s} (b_{s,p} rho(a_{s,p}) tensor w_{s,p} - b_{s,p} tensor a_{s,p} w_{s,p})
```
in `B tensor_k G` for finitely many elements `w_{s,p} in G`, `b_{s,p} in B`,
`a_{s,p} in A`. Let `Y <= G` be the finite-dimensional `A`-submodule generated
by `X` together with all `w_{s,p}` (`0 <= s <= r`, `1 <= p <= m_s`). For ANY
`A`-homomorphism `f : Y -> G`, define the `k`-bilinear map
`Phi_f : B x Y -> G` by `Phi_f(b, y) := b(f(y))`. Whenever `y in Y` and `a in A`
satisfy `a y in Y` (`which holds for every term w_{s,p} and a_{s,p} above!`),
`A`-linearity of `f` gives
`Phi_f(b rho(a), y) = b(rho(a)(f(y))) = b(f(a y)) = Phi_f(b, a y)`!
Applying the induced `k`-linear functional `tilde_Phi_f : B tensor_k Y -> G` to
the displayed identities kills every right-hand term and yields
```text
E_{1,1}(f(g_1)) = f(g_1)    and    T_s(f(g_1)) = f(u_s)    (1 <= s <= r).
```
The first equation says `f(g_1) = g_1 d` for a unique `d in D`; the second then
gives `f(u_s) = T_s(g_1 d) = T_s(g_1) d = u_s d` (`since T_s in End_D(G_D)` is
right `D`-linear) for all `1 <= s <= r`. Thus `f|_X = iota_X . d`, while right
multiplications on `G` restrict to `Y`, proving `im(Hom_A(Y, G) -> Hom_A(X, G)) = iota_X . D`.

(3) An `(A tensor_k K)`-map `varphi : Y K -> G` is in particular an `A`-map on
`Y <= Y K`, so by hypothesis `varphi|_X = iota_X . y` for a unique `y in D`. In
particular `varphi(u) = u y` and `varphi(u x) = (u x) y = u(x y)`. Because
`varphi` is also right `K`-linear and `x in K`, `varphi(u x) = varphi(u) x = (u y) x = u(y x)`.
Since `u != 0` and `D` is a division ring, `u(x y - y x) = 0` forces `x y = y x`,
i.e., `y in C_D(x)`. Right `K`-linearity and `A`-linearity then give
`varphi(a u c) = a varphi(u) c = a u y c = a u c y` for all `a in A` and `c in K`
(`since c in k(x)` commutes with `y in C_D(x)`), so `varphi|_{X K} = iota_{X K} . y`.

(4) Since `iota_Y|_X = iota_X`, `Hom_A(Y, G)` splits as right `D`-spaces into
`iota_Y . D direct-sum V_0`. Any `g in (iota_Y . D^times) + V_0` has
`g|_X = iota_X . d` with `d in D^times`; then `Y' := (g d^{-1})(Y) <= G` is a
finite-dimensional `A`-submodule containing `X` (`since g d^{-1}` fixes `X`
pointwise), and precomposing with `g d^{-1} : Y ->> Y'` shows that
`im(Hom_A(Y', G) -> Hom_A(X, G)) <= im(Hom_A(Y, G) -> Hom_A(X, G)) = iota_X . D`
(`hence equal to iota_X . D` via `End_A(G)`). Least `k`-dimension of `Y` forces
`dim_k Y' >= dim_k Y`, so `g d^{-1}` (`and hence g`) is injective on `Y`. If
`0 != y in Y` lay in `V_0(y) . D`, say `y = sum_{q=1}^m f_q(y) d_q` (`f_q in V_0`,
`d_q in D`), then `g := iota_Y - sum_{q=1}^m f_q d_q in (iota_Y . 1) + V_0`
would satisfy `g(y) = 0`, contradicting injectivity of `g`. Hence
`y D intersect (V_0(y) . D) = 0` inside `G_D`, giving
`dim_D(V_0(y) . D) <= dim_D(G_D) - 1 = l - 1`. ∎

---

## Canonical implications

- Promote Theorems 1--4 to `Claim 51` in [CLAIMS.md](../CLAIMS.md) (`keeping a
  concise mathematical statement in the catalog and leaving proofs, Sylvester
  minors, and explicit matrices in this note`).
- Update [LEDGER.md](../LEDGER.md) and [ACTIVE.md](../ACTIVE.md) with the
  bimodular rank-two reduction `Gamma(E, L)` / `bar_Gamma(M, i)` (`which forces
  i in supp(tau M) whenever dim_k(e_i M) >= 2 and e_i A e_i = k`), the `B_10`
  positive-Cartan boundary for `A_K`-faithful semibricks, and the generic-brick
  centralizer / kernel-rank controls.
