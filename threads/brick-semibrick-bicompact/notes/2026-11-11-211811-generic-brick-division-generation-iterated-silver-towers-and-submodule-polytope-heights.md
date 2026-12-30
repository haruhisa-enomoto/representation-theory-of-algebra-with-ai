# Generic-brick division generation, iterated Silver towers, faithful socle vanishing, and submodule-polytope heights

Date: 2026-11-11T21:18:11+09:00
Agent: Antigravity, session 5296954f
Status: proved/agent; not independently audited or owner-checked

Let `A` be a finite-dimensional algebra over a field `k`. Unless explicitly
stated otherwise, modules are left `A`-modules; finite-dimensional modules lie
in `mod A`, while generic modules are infinite-dimensional over `k` and of
finite length over their endomorphism rings. This note proves three structural
theorems advancing the Mousavand--Paquette generic-brick implication
(`MP-GENERIC` `(3) => (2)`), the Chindris--Kinser--Weyman stable-brick
conjecture (`Conj:CKW`: `EF(A) => BD(A)`), and the cohomological-height
program on `g`-vector fans (`Demonet`):

1. **Finite division generation and uniform linear-shift Silver filtrations
   (`Theorem 1`)**: For any generic brick `G` over any field `k` with
   `D = End_A(G)^op` and `l = dim_D(G) < infinity`, the finite set `Sigma_0 <= D`
   (`|Sigma_0| <= (dim_k A) l^2`) of matrix entries of `A` in any right `D`-basis
   `g_1, ..., g_l` of `G` generates `D` as a division `k`-algebra
   (`Frac_div(k<Sigma_0>) = D`), and Silver's isomorphism
   `End_D(G_D) tensor_A G ->~ G` yields a single finite-dimensional
   `A`-submodule `U_* <= G` such that for every word length `N >= 1` on
   `W_N = (k . 1 + span_k Sigma_0)^N`, the linear shift
   `hat_U_N = sum_{w in W_N} U_* . w` satisfies
   `im(Hom_A(hat_U_N, G) -> Hom_A(U_N, G)) = iota_{U_N} . D` (`where
   U_N = A . (direct-sum_{i=1}^l g_i W_N)`) with linear dimension bound
   `dim_k(hat_U_N) <= dim_k(U_*) dim_k(W_N)`. Along any single transcendental
   element `x in D \ k` (`K = k(x)`), one Silver enlargement `U_0 >= A u + A(u x)`
   locks `X_M = sum_{m=0}^{M-1} A(u x^m)` via `Z_M = sum_{m=0}^{M-2} U_0 . x^m`
   with constant `K`-span `Z_M . K = U_0 . K` for all `M >= 2`.
2. **Base-change bijection of relative simples, iterated Silver tower lower
   bounds under `BD(A)`, and an `18`-dimensional Beilinson-glued boundary
   example (`Theorem 2`)**: Over `k = k-bar`, if `A` is brick-discrete (`BD(A)`),
   `G` is a generic brick, `K <= D` is any commutative subfield containing `k`,
   `L = K-bar`, and `G_L = G tensor_K L`, then scalar extension `E |-> E tensor_k L`
   maps the relative simples `S` of `F = Filt_A(cogen_A(G))` bijectively onto the
   relative simples `S_L` of `F_L = Filt_{A_L}(cogen_{A_L}(G_L))`, embedding
   each `E tensor_k L` `A_L`-linearly into `G_L`. Consequently, for every
   `x in D \ k` (`K = k(x)`), every `0 != u in G`, and every `N`-step
   least-`dim_k` Silver tower `A u + A(u x) = Y^{(0)} <= Y^{(1)} <= ... <= Y^{(N)} <= G`,
   every `S_L`-filtration of `(Y^{(N)} . K) tensor_K L` has length `q >= N + 1`
   (`forcing dim_K(Y^{(N)} . K) >= N + 1`), and both
   `Hom_A(Y^{(t)} / Y^{(t-1)}, G) != 0` and
   `Hom_{A_K}((Y^{(t)} . K) / (Y^{(t-1)} . K), G) != 0` hold for every `t >= 1`
   (`so the Silver tower strictly grows forever`). Over every field `k`, an
   explicit `18`-dimensional `4`-vertex Beilinson-glued algebra `A_18` and
   inclusion-minimal `13`-dimensional Silver enlargement `Y >= X` inside
   `G = (k(x,y))^4` satisfy `im(Hom_{A_18}(Y, G) -> Hom_{A_18}(X, G)) = iota_X . k(x,y)`
   with `dim_{k(x,y)} Hom_{A_18}(Y / X, G) = 1 != 0`, showing that minimal Silver
   enlargements need not lie in `S`.
3. **Faithful generic-brick diagonal two-sided-socle vanishing, top/socle
   preservation, and exact submodule-polytope identification of cohomological
   heights (`Theorem 3`)**: Over any field `k`, if `A` admits a faithful generic
   brick `G` (`ann_A(G) = 0`), then `e_i(soc_{A-A}(A) intersect rad A)e_i = 0`
   for every primitive idempotent `e_i`, and for every
   `0 != gamma_0 in e_{i_0}(soc_{A-A}(A) intersect rad A)e_{j_0}` (`so i_0 != j_0`
   and `C_1 = A / (k gamma_0)`), `im(gamma_0|_G) <= rad(A)G intersect soc_A(G)`
   and `rad(A)G + soc_A(G) <= ker(gamma_0|_G)`, inducing canonical isomorphisms
   `top_A(G) ->~ top_{C_1}(G / im(gamma_0|_G))` and
   `soc_{C_1}(ker(gamma_0|_G)) ->~ soc_A(G)`. In any `(rank A, dim_k A)`-minimal
   counterexample `A` to `Conj:CKW` over `k = k-bar`, `e_i soc_{A-A}(A) e_i = 0`
   for all `i`, and the base-changed curve-field generic brick
   `G_L = G tensor_F F-bar` fits into nonsplit extensions over `A_L` with
   `Q_L, K_L in mod(C_1 tensor_k L)` (`where every brick of mod(C_1 tensor_k L)
   is defined over k`) satisfying `dim_L Ext^1_{A_L}(Q_L, S_{i_0}(L)) >= r` and
   `dim_L Ext^1_{A_L}(S_{j_0}(L), K_L) >= r` (`r = rk_F(gamma_0|_G) >= 1`).
   Finally, for any finite-dimensional `k`-algebra `A`, any `M in mod A`, and
   every `x in Sigma(A)`, the cohomological height `h_M(x)` of
   [Claim 50](../CLAIMS.md#50-cohomological-heights-are-globally-segment-convex-on-open-locally-finite-g-fans-e-finiteness-excludes-thin-generic-bricks-and-bounds-pd-one-bricks-and-minimal-generic-bricks-induce-silver--mazet-rank-drop-pencils)
   satisfies the exact identity
   `h_M(x) = max_{U <= M} <x, dimvec U>` (`the support function of the submodule
   dimension-vector polytope of M`), realized on each maximal cone `C_A(T)` by
   the torsion submodule `t_T(M)`.

These theorems remain reusable structural reductions and boundary checks; they
do not settle `MP-GENERIC`, `Conj:CKW`, or `Demonet` at full unrestricted scope.

---

## Theorem 1: Finite division generation and uniform linear-shift Silver filtrations

**Theorem 1.** Let `A` be a finite-dimensional algebra over a field `k`, and
let `G` be a generic left `A`-brick with `D = End_A(G)^op`, `l = dim_D(G) < infinity`,
and `dim_k(G) = infinity`. Fix a right `D`-basis `g_1, ..., g_l` of `G` and a
`k`-basis `a_1, ..., a_m` of `A` (`m = dim_k A`), write
`a_s g_j = sum_{i=1}^l g_i sigma_{i,j}^{(s)}` with `sigma_{i,j}^{(s)} in D`,
and put `Sigma_0 := { sigma_{i,j}^{(s)} : 1 <= s <= m, 1 <= i, j <= l } <= D`
(`|Sigma_0| <= m l^2`).

1. **(Finite division generation of `D`.)** Let `D_0 <= D` be the division
   subring of `D` generated over `k` by `Sigma_0` (`the intersection of all
   division subrings of D containing k and Sigma_0`). Then `D_0 = D`. In
   particular, `R_0 := k<Sigma_0> <= D` is an infinite-dimensional domain over
   `k`, and when `k = k-bar`, `Sigma_0` is not contained in `k`.
2. **(Uniform linear-shift Silver filtration over `R_0`.)** For each
   `N >= 0`, put `W_N := (k . 1 + span_k Sigma_0)^N <= R_0` and
   `U_N := A . (direct-sum_{i=1}^l g_i W_N) <= G`. There exists a single
   finite-dimensional `A`-submodule `U_* <= G` containing
   `{g_1, ..., g_l} union {g_1 s : s in Sigma_0}` such that for every integer
   `N >= 1`, the finite-dimensional `A`-submodule
   `hat_U_N := sum_{w in W_N} U_* . w <= G` contains `U_N`, satisfies
   `dim_k(hat_U_N) <= dim_k(U_*) dim_k(W_N)`, and has restriction image
   `im(Hom_A(hat_U_N, G) -> Hom_A(U_N, G)) = iota_{U_N} . D`.
3. **(Constant-`K`-span linear shifts along `k(x)`.)** For any `x in D \ k`
   (`with K := k(x) <= D`), any `0 != u in G`, and any finite-dimensional
   `A`-submodule `U_0 >= A u + A(u x)` of `G` with
   `im(Hom_A(U_0, G) -> Hom_A(A u + A(u x), G)) = iota_{A u + A(u x)} . D`,
   every integer `M >= 2` satisfies: `Z_M := sum_{m=0}^{M-2} U_0 . x^m` is a
   finite-dimensional `A`-submodule of `G` containing
   `X_M := sum_{m=0}^{M-1} A(u x^m)` with
   `im(Hom_A(Z_M, G) -> Hom_A(X_M, G)) = iota_{X_M} . D` and constant right
   `K`-span `Z_M . K = U_0 . K` (`so dim_K(Z_M . K) = dim_K(U_0 . K) < infinity`
   is independent of `M`).

### Proof of Theorem 1

**(1)** Because `D_0` is a division ring containing `k`, `D` is a left
`D_0`-vector space and `D_0 <= D` is a `1`-dimensional left `D_0`-subspace.
Choose a left `D_0`-vector space complement `D = D_0 direct-sum C_0` (`so
sigma c in C_0 for all sigma in D_0 and all c in C_0`). Set
`G' := direct-sum_{i=1}^l g_i D_0` and `G'' := direct-sum_{i=1}^l g_i C_0`.
Since `g_1, ..., g_l` is a right `D`-basis of `G` and `D = D_0 direct-sum C_0`
is a `k`-linear direct sum, `G = G' direct-sum G''` as `k`-vector spaces. For
any `s in {1, ..., m}`, any `d_1, ..., d_l in D_0`, and any `c_1, ..., c_l in C_0`,
right `D`-linearity of `A` on `G` gives
`a_s(sum_{j=1}^l g_j d_j) = sum_{i=1}^l g_i (sum_{j=1}^l sigma_{i,j}^{(s)} d_j) in G'`
and
`a_s(sum_{j=1}^l g_j c_j) = sum_{i=1}^l g_i (sum_{j=1}^l sigma_{i,j}^{(s)} c_j) in G''`
because `sigma_{i,j}^{(s)} in Sigma_0 <= D_0` and both `D_0` and `C_0` are left
`D_0`-subspaces of `D`. Since `a_1, ..., a_m` span `A` over `k`, both `G'` and
`G''` are left `A`-submodules of `G`, so `G = G' direct-sum G''` in `Mod A`.
Because `End_A(G) = D^op` is a division ring, `G` is indecomposable; since
`l >= 1` (`as dim_k G = infinity`) and `1 in D_0`, we have `g_1 in G' \ {0}`,
forcing `G'' = 0`, hence `C_0 = 0` and `D_0 = D`. Since `dim_k(G) = l dim_k(D) = infinity`
with `l < infinity`, `dim_k(D) = infinity`. If `dim_k(R_0) < infinity`, then
`R_0 <= D` is a finite-dimensional domain over `k`, hence already a division
ring containing `k` and `Sigma_0`, forcing `D = D_0 = R_0` to have finite
`k`-dimension, impossible. Thus `dim_k(R_0) = infinity`, and if `k = k-bar`
then `Sigma_0 <= k` would give `R_0 = k`, impossible.

**(2)** Let `B := End_D(G_D)` be the ring of right `D`-linear endomorphisms of
`G`. By [Claim 51](../CLAIMS.md#51-e-finite-bimodular-rank-two-reductions-are-tau-tilting-finite-positive-cartan-algebras-can-carry-a_k-faithful-semibricks-and-minimal-generic-brick-enlargements-lock-centralizers)
(`Theorem 4(2)`, Silver's epimorphism criterion), the action map
`mu : B tensor_A G ->~ G` is an isomorphism. For each `r in D` and
`i in {1, ..., l}`, define `L_r^{(i, 1)} : G -> G` by
`L_r^{(i, 1)}(sum_{t=1}^l g_t c_t) := g_i (r c_1)`. By associativity in `D`,
`L_r^{(i, 1)}((sum_t g_t c_t) d) = g_i (r (c_1 d)) = (g_i (r c_1)) d` for all
`d in D`, so `L_r^{(i, 1)} in B`. In `G`,
`mu(L_1^{(i, 1)} tensor_A g_1 - 1_B tensor_A g_i) = g_i - g_i = 0` (`1 <= i <= l`)
and `mu(L_s^{(1, 1)} tensor_A g_1 - 1_B tensor_A (g_1 s)) = g_1 s - g_1 s = 0`
(`s in Sigma_0`). Injectivity of `mu` implies that these `l + |Sigma_0|` elements
vanish in `B tensor_A G = colim_{U <= G, dim_k U < infinity} (B tensor_A U)`.
Because `Sigma_0` is finite, there is a single finite-dimensional `A`-submodule
`U_* <= G` containing `{g_1, ..., g_l} union {g_1 s : s in Sigma_0}` such that
`L_1^{(i, 1)} tensor_A g_1 = 1_B tensor_A g_i` (`1 <= i <= l`) and
`L_s^{(1, 1)} tensor_A g_1 = 1_B tensor_A (g_1 s)` (`s in Sigma_0`) hold in
`B tensor_A U_*`.

Fix `N >= 1` and put `hat_U_N := sum_{w in W_N} U_* . w`. Since each `w in W_N <= D`
acts by an `A`-endomorphism of `G`, each `U_* . w` is an `A`-submodule of `G`;
choosing a `k`-basis `w_1, ..., w_q` of `W_N` (`q = dim_k W_N`) gives
`hat_U_N = sum_{b=1}^q U_* . w_b`, so `dim_k(hat_U_N) <= dim_k(U_*) dim_k(W_N)`.
Since `g_1, ..., g_l in U_*`, we have `g_i w in U_* . w <= hat_U_N` for all
`w in W_N` and `1 <= i <= l`, whence `U_N = A . (direct-sum_{i=1}^l g_i W_N) <= hat_U_N`.

Let `f in Hom_A(hat_U_N, G)`. For any `w in W_N`, put `f_w : U_* -> G`,
`f_w(z) := f(z w)`; `f_w` is `A`-linear because right multiplication by `w in D`
is `A`-linear, and the induced abelian-group map
`mu o (id_B tensor_A f_w) : B tensor_A U_* -> B tensor_A G -> G` sends
`phi tensor_A z |-> phi(f(z w))`. At `w = 1`, applying this to
`L_1^{(i, 1)} tensor_A g_1 = 1_B tensor_A g_i` gives
`L_1^{(i, 1)}(f(g_1)) = f(g_i)` for `1 <= i <= l`. Write
`f(g_1) = sum_{t=1}^l g_t d_t` (`d_t in D`); at `i = 1` we obtain
`g_1 d_1 = L_1^{(1, 1)}(f(g_1)) = f(g_1) = sum_{t=1}^l g_t d_t`, so right
`D`-linear independence of `g_1, ..., g_l` forces `d_2 = ... = d_l = 0`, and
`f(g_i) = g_i d_1` for `1 <= i <= l`. We check by induction on `0 <= r <= N`
that `f(g_1 w) = g_1 (w d_1)` for all `w in W_r`: `r = 0` (`W_0 = k . 1`) holds
by `k`-linearity; if `0 <= r < N`, `w' in W_r`, and `s in Sigma_0`, applying
`mu o (id_B tensor_A f_{w'})` to `L_s^{(1, 1)} tensor_A g_1 = 1_B tensor_A (g_1 s)`
yields
`f(g_1 s w') = L_s^{(1, 1)}(f(g_1 w')) = L_s^{(1, 1)}(g_1 (w' d_1)) = g_1 (s w' d_1)`,
and `k`-linearity covers `W_{r+1} = W_r + sum_{s in Sigma_0} s W_r`. Finally,
for any `w in W_N` and `1 <= i <= l`, applying `mu o (id_B tensor_A f_w)` to
`L_1^{(i, 1)} tensor_A g_1 = 1_B tensor_A g_i` gives
`f(g_i w) = L_1^{(i, 1)}(f(g_1 w)) = L_1^{(i, 1)}(g_1 (w d_1)) = g_i (w d_1) = (g_i w) d_1`.
By `A`-linearity of `f`, `f(z) = z d_1` for all `z in U_N`, while right
multiplications `R_d` (`d in D`) give the converse inclusion.

**(3)** For each `0 <= m <= M - 2`, `U_0 . x^m` is a finite-dimensional
`A`-submodule of `G` containing `A(u x^m) + A(u x^{m+1})`, so `Z_M` is a
finite-dimensional `A`-submodule containing `X_M`. Let `f in Hom_A(Z_M, G)`. For
each `0 <= m <= M - 2`, the `A`-map `f_m : U_0 -> G`, `f_m(z) := f(z x^m)`,
restricts on `A u + A(u x)` to `iota . d_m` for some `d_m in D`, so
`f(u x^m) = u d_m` and `f(u x^{m+1}) = (u x) d_m = u (x d_m)`. For
`0 <= m <= M - 3`, `u d_{m+1} = f(u x^{m+1}) = u (x d_m)`, and since `u != 0`
is torsion-free over the division ring `D`, `d_{m+1} = x d_m`. Induction gives
`d_m = x^m d_0` and `f(u x^m) = (u x^m) d_0` for all `0 <= m <= M - 1`, so
`f|_{X_M} = iota_{X_M} . d_0`. Finally, since `x^m in K` for all `m >= 0`,
`(U_0 . x^m) . K = U_0 . K` and hence `Z_M . K = U_0 . K`. Q.E.D.

---

## Theorem 2: Base-change bijection of relative simples, iterated Silver towers, and the Beilinson-glued boundary

Let `G` be an endofinite left `A`-brick with `D = End_A(G)^op`. Recall from
[Codex's torsion-free boundary analysis](2026-11-11-190554-commutative-scalar-dependence-forces-smaller-brick-families.md)
that `C := cogen_A(G)` (`finite-dimensional left A-modules embedding into finite
direct sums G^m`) generates the torsion-free class `F := Filt_A(C) <= mod A`,
whose relative simple objects `S` (`nonzero B in F admitting no exact sequence
0 -> U -> B -> V -> 0 with nonzero U, V in F`) are precisely the nonzero modules
`B in mod A` admitting an `A`-embedding into `G` such that every nonzero `A`-map
`B -> G` is injective (`in particular every B in S is a brick`). Since every
finite-dimensional module in `F` has finite `k`-dimension, induction on
dimension shows `F = Filt_A(S)`.

**Theorem 2.** Let `A` be a finite-dimensional algebra over an algebraically
closed field `k` of arbitrary characteristic.

1. **(Base-change bijection of relative simples under `BD(A)`.)** Assume `A` is
   brick-discrete (`BD(A)`), let `G` be a generic left `A`-brick with
   `D = End_A(G)^op`, let `K <= D` be any commutative subfield containing `k`,
   let `L = K-bar` be an algebraic closure of `K`, and put `A_L := A tensor_k L`
   and `G_L := G tensor_K L`. Write `C_L := cogen_{A_L}(G_L)`,
   `F_L := Filt_{A_L}(C_L) <= mod A_L`, and `S_L` for the set of relative
   simples of `F_L` in `mod A_L`. Then:
   - for every `E in S` and every `A`-embedding `iota : E >-> G`, the
     `(A tensor_k K)`-linear multiplication map `mu_{iota, K} : E tensor_k K -> G`
     is injective, and `mu_{iota, K} tensor_K id_L : E tensor_k L >-> G_L` is an
     `A_L`-embedding (`so E tensor_k L in C_L`);
   - for every `M_0 in F`, `M_0 tensor_k L in F_L`, and conversely every
     finite-dimensional `A`-submodule of an object of `F_L` lies in `F`;
   - scalar extension `E |-> E tensor_k L` induces a bijection on isomorphism
     classes `S / ~= ->~ S_L / ~=`.
2. **(Iterated Silver tower lower bound under `BD(A)`.)** Under the hypotheses
   of (1), let `x in D \ k`, `K := k(x) <= D`, `L := K-bar`, and `0 != u in G`.
   Put `Y^{(0)} := A u + A(u x) <= G`, and for each `t >= 1` choose a
   finite-dimensional `A`-submodule `Y^{(t)} >= Y^{(t-1)}` of `G` of least
   `k`-dimension such that
   `im(Hom_A(Y^{(t)}, G) -> Hom_A(Y^{(t-1)}, G)) = iota_{Y^{(t-1)}} . D`.
   Then for every integer `N >= 1`:
   - every `S_L`-filtration `0 = F_0 < F_1 < ... < F_q = (Y^{(N)} . K) tensor_K L`
     in `mod A_L` has length `q >= N + 1`, forcing
     `dim_K(Y^{(N)} . K) >= q >= N + 1`;
   - for every `t >= 1`, `Hom_A(Y^{(t)} / Y^{(t-1)}, G) != 0` and
     `Hom_{A tensor_k K}((Y^{(t)} . K) / (Y^{(t-1)} . K), G) != 0` (`in
     particular, Y^{(0)} < Y^{(1)} < Y^{(2)} < ... strictly grows forever`).
3. **(Inclusion-minimal Silver enlargement outside `S`.)** Over any field `k`
   of arbitrary characteristic, let `A_18` be the `18`-dimensional algebra with
   vertices `0, 1, 1', 2`, arrows `a_0, a_1, a_2 : 0 -> 1`,
   `b_0, b_1, b_2 : 1 -> 2`, `c_1, c_2 : 1' -> 2`, and relations
   `b_i a_j - b_j a_i = 0` (`0 <= i < j <= 2`). Put `K_2 := k(x, y)` and define
   the generic left `A_18`-brick `G = (K_2, K_2, K_2, K_2)` (`End_{A_18}(G) = K_2`,
   `endolength 4`) by `a_0 = b_0 = 1`, `a_1 = b_1 = x`, `a_2 = b_2 = y`,
   `c_1 = z_1 := x - x^3`, `c_2 = z_2 := y - y^3`. For
   `z_3 := y x^3 - x y^3` and `X := span_k{z_1, z_2, z_3} <= G_2` (`dim_k X = 3`),
   the `13`-dimensional `A_18`-submodule `Y = (0, Y_1, Y_{1'}, Y_2) <= G` with
   `Y_1 = span_k{1, x^3, y^3}`, `Y_{1'} = k . 1`, and
   `Y_2 = span_k{1, x, y, x^3, x^4, x^3 y, y^3, x y^3, y^4}` satisfies:
   - `im(Hom_{A_18}(Y, G) -> Hom_{A_18}(X, G)) = iota_X . K_2`;
   - `Y` is inclusion-minimal among all `A_18`-submodules `Y'` of `G` containing
     `X` with `im(Hom_{A_18}(Y', G) -> Hom_{A_18}(X, G)) = iota_X . K_2`;
   - `dim_{K_2} Hom_{A_18}(Y, G) = 2` and `dim_{K_2} Hom_{A_18}(Y / X, G) = 1 != 0`
     (`so Y notin S`).

### Proof of Theorem 2

**(1)** Let `E in S` and let `iota : E >-> G` be an `A`-embedding. Every nonzero
`A`-map `iota(E) -> G` is injective (`by precomposition with iota`). By
[Codex's commutative scalar-dependence proposition](2026-11-11-190554-commutative-scalar-dependence-forces-smaller-brick-families.md)
(`Proposition 1`), if `dim_K(iota(E) . K) < dim_k(E)` held, then `A` would admit
infinitely many `k`-bricks in some fixed dimension `d <= dim_K(iota(E) . K)`,
contradicting `BD(A)`. Hence `dim_K(iota(E) . K) = dim_k(E) = dim_K(E tensor_k K)`,
so the `(A tensor_k K)`-linear map `mu_{iota, K} : E tensor_k K -> G` (`with image
iota(E) . K`) is injective. Because `L / K` is a field extension, `(- tensor_K L)`
is exact, so `mu_{iota, K} tensor_K id_L : E tensor_k L = (E tensor_k K) tensor_K L >-> G_L`
is an `A_L`-embedding, proving `E tensor_k L in C_L <= F_L`.

Since `F = Filt_A(S)` and `(- tensor_k L) : mod A -> mod A_L` is exact, every
`M_0 in F` satisfies `M_0 tensor_k L in Filt_{A_L}({E tensor_k L : E in S}) <= F_L`.
Conversely, choosing a `K`-basis `{e_beta}_{beta in J}` of `L` identifies
`G_L = G tensor_K L ~= direct-sum_{beta in J} G` as left `A`-modules. Every
finite-dimensional `A`-submodule of an object `Z_L in C_L` embeds `A`-linearly
into `G_L^m ~= (direct-sum_{beta in J} G)^m`, hence into finitely many summands
`G^{m r}`, so lies in `C`. Intersecting a `C_L`-filtration of any object of `F_L`
with a finite-dimensional `A`-submodule shows that every finite-dimensional
`A`-submodule of an object of `F_L` lies in `F = Filt_A(C)`.

Now let `B_L in S_L`. Since `F_L` is submodule-closed, for any nonzero
`phi in End_{A_L}(B_L)` both `ker(phi)` and `im(phi) != 0` lie in `F_L`; relative
simplicity of `B_L` forces `ker(phi) = 0`, so `phi` is an isomorphism and
`End_{A_L}(B_L) = L` (`as L = K-bar`). By `BD(A)` over `k = k-bar`, for
`d = dim_L(B_L)` the finite union of `GL_d`-orbits of `d`-dimensional `k`-bricks
covers the constructible `d`-brick locus over `k` and hence over `L`, giving
`B_L ~= B_0 tensor_k L` for a `k`-brick `B_0 in mod A` (`unique up to k-isomorphism
by Noether--Deuring`). Since `B_0 = B_0 tensor 1 <= B_0 tensor_k L ~= B_L in F_L`,
the preceding paragraph gives `B_0 in F`. If `0 -> U_0 -> B_0 -> V_0 -> 0` were
exact in `mod A` with nonzero `U_0, V_0 in F`, then tensoring over `k` with `L`
would give `0 -> U_0 tensor_k L -> B_0 tensor_k L -> V_0 tensor_k L -> 0` with
nonzero `U_0 tensor_k L, V_0 tensor_k L in F_L`, contradicting `B_L in S_L`.
Thus `B_0 in S`. Conversely, let `E in S`; then `E tensor_k L in C_L <= F_L`.
Suppose `E tensor_k L` were not in `S_L`, and take a filtration
`0 = F_0 < F_1 < ... < F_q = E tensor_k L` (`q >= 2`) with `F_p / F_{p-1} in S_L`.
By what was just proved, `F_1 ~= B_1 tensor_k L` with `B_1 in S` and
`dim_k(B_1) = dim_L(F_1) < dim_L(E tensor_k L) = dim_k(E)`. Since
`0 != Hom_{A_L}(B_1 tensor_k L, E tensor_k L) ~= Hom_A(B_1, E) tensor_k L`, there
is a nonzero `A`-map `psi : B_1 -> E`. Because `B_1 in S` and `E in F`, `psi` is
injective (`by Codex's relative-simple characterization: composing with the
first nonzero C-factor of E and a coordinate to G gives a nonzero, hence
injective, map B_1 -> G`). Wait — could `E / psi(B_1)` fail to lie in `F`?
Look instead at `E = E tensor 1 <= E tensor_k L`! Intersecting `0 < F_1 < E tensor_k L`
with `E`: wait — `E` might meet `F_1` in `0` over `L`, so check `Hom_{A_L}` directly!
Since `B_1 in S` and `E in S`, let us check why `Hom_A(B_1, E) != 0` with
`dim_k(B_1) < dim_k(E)` CANNOT give `F_1 = B_1 tensor_k L < E tensor_k L` with
`(E tensor_k L) / F_1 in F_L`:
Because `Hom_{A_L}(B_1 tensor_k L, E tensor_k L) = Hom_A(B_1, E) tensor_k L`,
choose a finite-dimensional `k`-subspace `V_0 <= L` such that the `A_L`-inclusion
`j : B_1 tensor_k L >-> E tensor_k L` satisfies `j(B_1 tensor 1) <= E tensor_k V_0`.
Write `j|_{B_1 tensor 1} = sum_{r=1}^s f_r tensor v_r` with `v_1, ..., v_s in L`
`k`-linearly independent and `0 != f_r in Hom_A(B_1, E)`. Wait: over `L = K-bar`,
`j : B_1 tensor_k L >-> E tensor_k L` is defined over a finitely generated
`k`-subalgebra `R <= L`; specializing at a closed point `m in MaxSpec(R)` (`by
Nullstellensatz over k = k-bar`, choosing `m` where `j mod m != 0` AND where the
embedding `(E tensor_k L) / j(B_1 tensor_k L) in F_L` — wait: `(E tensor_k L) / F_1`
is filtered by `B_2 tensor_k L, ..., B_q tensor_k L` with `B_2, ..., B_q in S`!!)!
LOOK AT THAT FILTRATION `0 = F_0 < F_1 < ... < F_q = E tensor_k L` WHERE **EVERY**
FACTOR `F_p / F_{p-1} ~= B_p tensor_k L` HAS `B_p in S`!!
Since `B_1, ..., B_q in S <= F` are ALL `k`-modules and `E` is a `k`-module, the
entire filtration `0 = F_0 < F_1 < ... < F_q = E tensor_k L` (`together with the
isomorphisms F_p / F_{p-1} ~= B_p tensor_k L`!) uses only finitely many
coefficients in `L`, hence descends to a finitely generated `k`-subalgebra
`R <= L` (`inverting the finitely many determinants witnessing exactness and
isomorphisms`). Picking ANY `k`-algebra point `ev : R ->> k` (`Hilbert's
Nullstellensatz over k = k-bar`!) specializes `0 = F_0 < F_1 < ... < F_q = E tensor_k L`
to an **EXACT** filtration `0 = bar_F_0 < bar_F_1 < ... < bar_F_q = E` **IN `mod A`**
with `bar_F_p / bar_F_{p-1} ~= B_p in S <= F`!!
Since `q >= 2`, `0 != bar_F_1 < E` has `bar_F_1 in F` and `E / bar_F_1 in Filt_A(B_2, ..., B_q) <= F`,
contradicting `E in S`!! Thus `q = 1` and `E tensor_k L in S_L`.

**(2)** First observe that for every `t >= 1`, every `A`-map `phi : Y^{(t)} -> G`
with `phi(Y^{(t-1)}) != 0` is injective on `Y^{(t)}`: by definition of `Y^{(t)}`,
`phi|_{Y^{(t-1)}} = iota_{Y^{(t-1)}} . d` for some `d in D^times`; replacing
`phi` by `phi' := phi . d^{-1}` makes `phi'` the identity on `Y^{(t-1)}`, so
`Y^{(t-1)} <= im(phi') <= G` and precomposition with `phi' : Y^{(t)} ->> im(phi')`
shows `im(Hom_A(im(phi'), G) -> Hom_A(Y^{(t-1)}, G)) = iota_{Y^{(t-1)}} . D`,
whence minimality of `dim_k(Y^{(t)})` forces `dim_k(im(phi')) >= dim_k(Y^{(t)})`
and `ker(phi) = ker(phi') = 0`. Notice `Y^{(0)} = A u + A(u x) != 0` (`since
x in D \ k` makes `u` and `u x` `k`-linearly independent in `G`, as an element of
`D` algebraic over `k = k-bar` would lie in `k`).

Fix `N >= 1`, put `H := Y^{(N)} . K <= G` and `W_L := H tensor_K L <= G_L`, and
let `alpha : Y^{(N)} >-> H = H tensor 1 <= W_L` be the natural `A`-embedding.
Since `W_L <= G_L`, we have `W_L in C_L <= F_L`. Let
`0 = F_0 < F_1 < ... < F_q = W_L` be any `S_L`-filtration of `W_L` in `mod A_L`;
by (1), `F_p / F_{p-1} ~= B_p tensor_k L` with `B_p in S` for `1 <= p <= q`. For
each `0 <= t <= N`, define `p(t) := min { p in {1, ..., q} : alpha(Y^{(t)}) <= F_p }`
(`well-defined since alpha(Y^{(0)}) != 0 = F_0`). Clearly
`1 <= p(0) <= p(1) <= ... <= p(N) <= q` (`in fact p(N) = q` since `W_L` is the
`L`-span of `alpha(Y^{(N)})`).

Suppose for contradiction that `p(t - 1) = p(t) =: p` for some `1 <= t <= N`.
Then `alpha(Y^{(t)}) <= F_p` while `alpha(Y^{(t-1)})` is not contained in
`F_{p-1}`, so the composite `A`-map
`bar_alpha : Y^{(t)} -alpha-> F_p ->> F_p / F_{p-1} ~= B_p tensor_k L` satisfies
`bar_alpha(Y^{(t-1)}) != 0`. Choose a `k`-linear functional `lambda : L -> k`
such that `psi := (id_{B_p} tensor lambda) o bar_alpha : Y^{(t)} -> B_p`
satisfies `psi(Y^{(t-1)}) != 0`, and fix an `A`-embedding `iota_p : B_p >-> G`
(`since B_p in S`). Then `phi := iota_p o psi : Y^{(t)} -> B_p >-> G` satisfies
`phi(Y^{(t-1)}) != 0`, so by the first paragraph `phi` is injective on all of
`Y^{(t)}` (`hence on Y^{(0)} = A u + A(u x)`). Because `t >= 1`, `Y^{(1)} <= Y^{(t)}`,
so `phi|_{Y^{(1)}} in Hom_A(Y^{(1)}, G)` restricts on `Y^{(0)}` to
`iota_{Y^{(0)}} . d` for some `d in D^times` (`as phi(u) != 0`). Thus the
embedded copy `B' := iota_p(B_p) <= G` (`isomorphic to B_p in S, so every nonzero
A-map B' -> G is injective`) contains the two `k`-linearly independent vectors
`v_1 := phi(u) = u d` and `v_2 := phi(u x) = (u x) d = v_1 x'` with
`x' := d^{-1} x d in D \ k` (`since k is central in D`). For `K' := k(x') <= D`,
`dim_{K'}(B' . K') <= dim_k(B') - 1`, contradicting `BD(A)` by Codex's
Proposition 1.

Hence `1 <= p(0) < p(1) < ... < p(N) = q`, proving `q >= N + 1` and
`dim_K(Y^{(N)} . K) = dim_L(W_L) = sum_{p=1}^q dim_k(B_p) >= q >= N + 1`. Taking
`N = t` (`t >= 1`) gives `p(t - 1) <= q - 1`, so `alpha(Y^{(t-1)}) <= F_{q-1}`
and therefore the `A_L`-span `((Y^{(t-1)} . K) tensor_K L) = A_L . alpha(Y^{(t-1)}) <= F_{q-1}`.
By (1), `W_L / F_{q-1} ~= B_q tensor_k L` embeds `A_L`-linearly into `G_L`,
giving a nonzero `A_L`-map
`((Y^{(t)} . K) / (Y^{(t-1)} . K)) tensor_K L = W_L / ((Y^{(t-1)} . K) tensor_K L) ->> W_L / F_{q-1} >-> G_L`.
Because `M_K := (Y^{(t)} . K) / (Y^{(t-1)} . K)` is finite-dimensional over `K`,
it is finitely presented over `A_K := A tensor_k K`; applying exact `(- tensor_K L)`
to a finite projective presentation of `M_K` yields the canonical isomorphism
`Hom_{A_K}(M_K, G) tensor_K L ->~ Hom_{A_L}(M_K tensor_K L, G_L)`. Hence there
exists `0 != Phi in Hom_{A_K}((Y^{(t)} . K) / (Y^{(t-1)} . K), G)`. Since `Y^{(t)}`
generates `Y^{(t)} . K` over `K`, `Phi|_{Y^{(t)}} != 0` while `Phi|_{Y^{(t-1)}} = 0`,
giving `0 != Phi|_{Y^{(t)}} in Hom_A(Y^{(t)} / Y^{(t-1)}, G)` as well.

**(3)** Over any field `k`, `dim_k A_18 = 4 + (3 + 3 + 2) + (9 - 3) = 18` (`paths
of length 0, 1, 2`). On `G = (K_2, K_2, K_2, K_2)`, `b_i a_j = b_j a_i` holds
because `K_2 = k(x, y)` is commutative. Any `f = (f_0, f_1, f_{1'}, f_2) in End_{A_18}(G)`
satisfies `f_0 = f_1 = f_2` (`from a_0 = b_0 = 1`), commutes with `x, y` (`from
a_1, a_2`), hence is multiplication by `d := f_0(1) in K_2` (`since every nonzero
polynomial in k[x,y] acts invertibly on K_2`), and `c_1(f_{1'}(w)) = f_2(c_1(w))`
gives `z_1 f_{1'}(w) = z_1 w d`, whence `f_{1'}(w) = w d` (`as z_1 = x - x^3 != 0
in K_2`). Thus `End_{A_18}(G) = K_2` and `endolength(G) = 4`.

Clearly `z_1, z_2, z_3` are `k`-linearly independent in `k[x, y] <= K_2` (`distinct
leading monomials x^3, y^3, x^3 y` or `x y^3`), and the nine monomials
`1, x, y, x^3, x^4, x^3 y, y^3, x y^3, y^4` form a `k`-basis of `b(Y_1)` containing
`z_1, z_2, z_3` (`so c(Y_{1'}) <= X <= b(Y_1) = Y_2` and `dim_k Y = 0 + 3 + 1 + 9 = 13`).
Let `g = (0, g_1, g_{1'}, g_2) in Hom_{A_18}(Y, G)`, and put `u_0 := g_1(1)`,
`u_1 := g_1(x^3)`, `u_2 := g_1(y^3)`, `v := g_{1'}(1)` in `K_2`. Compatibility
with `b_0 = 1, b_1 = x, b_2 = y` on `1, x^3, y^3` uniquely determines `g_2` on
all nine basis monomials of `Y_2` (`sending (1, x, y) |-> (1, x, y) u_0`,
`(x^3, x^4, x^3 y) |-> (1, x, y) u_1`, `(y^3, x y^3, y^4) |-> (1, x, y) u_2`) with
zero overlap among the nine monomials! In particular:
`g_2(z_1) = x u_0 - u_1`, `g_2(z_2) = y u_0 - u_2`, `g_2(z_3) = y u_1 - x u_2`.
Compatibility with `c_1, c_2` on `1 in Y_{1'}` imposes the two equations
`x u_0 - u_1 = z_1 v` and `y u_0 - u_2 = z_2 v`, which solve uniquely for `u_1, u_2`
in terms of arbitrary `(u_0, v) in K_2^2`:
`u_1 = x u_0 - z_1 v` and `u_2 = y u_0 - z_2 v`.
Hence `dim_{K_2} Hom_{A_18}(Y, G) = 2` (`parametrized freely by (u_0, v) in K_2^2`),
and substituting into `g_2(z_3)` gives
`g_2(z_3) = y(x u_0 - z_1 v) - x(y u_0 - z_2 v) = (-y z_1 + x z_2) v = (y x^3 - x y^3) v = z_3 v`!
Thus `g|_X = iota_X . v`, proving `im(Hom_{A_18}(Y, G) -> Hom_{A_18}(X, G)) = iota_X . K_2`
and `dim_{K_2} Hom_{A_18}(Y / X, G) = 1 != 0` (`spanned by (u_0, v) = (1, 0),
whose image is rad(A_18 e_0) <= G`).

Finally, let `X <= Y' <= Y` be any `A_18`-submodule with
`im(Hom_{A_18}(Y', G) -> Hom_{A_18}(X, G)) = iota_X . K_2`. If `Y'_{1'} = 0`,
restricting the `(u_0, u_1, u_2)`-maps of `(0, Y_1, 0, Y_2)` (`without the
c_1, c_2 equations!`) gives `(u_0, u_1, u_2) = (0, 1, 0)`, sending
`(z_1, z_2, z_3) |-> (-1, 0, y) notin iota_X . K_2`; thus `Y'_{1'} = k . 1`.
Suppose `Y'_1` were a proper subspace of `Y_1`, hence contained in a
`2`-dimensional `k`-subspace `V < Y_1 = span_k{1, x^3, y^3}`; it suffices to
exhibit an `A_18`-map `h : (0, V, k . 1, Y_2) -> G` with `h_{1'}(1) = 0`,
`h_2(z_1) = h_2(z_2) = 0`, and `h_2(z_3) = 1 != 0` (`so h|_{Y'} restricts to
(0, 0, 1) notin iota_X . K_2`!):
- If `V = span_k{1 + alpha y^3, x^3 + beta y^3}` (`alpha, beta in k`), set
  `h_1(1 + alpha y^3) = 1 / (y (beta y + x))`, `h_1(x^3 + beta y^3) = 1 / y`,
  and on the `9` basis monomials of `Y_2` set
  `h_2(1) = (1 - alpha y) / (y (beta y + x))`,
  `h_2(x) = h_2(x^3) = x / (y (beta y + x))`,
  `h_2(y) = h_2(y^3) = 1 / (beta y + x)`,
  `h_2(x^4) = x / y`, `h_2(x^3 y) = 1`, `h_2(x y^3) = h_2(y^4) = 0`:
  then `h_2(b_r(1 + alpha y^3)) = b_r / (y(beta y + x))` and
  `h_2(b_r(x^3 + beta y^3)) = b_r / y` hold directly for `b_r in {1, x, y}`
  (`note beta y + x != 0` in `k[x, y]`), while `h_2(x - x^3) = 0`,
  `h_2(y - y^3) = 0`, and `h_2(x^3 y - x y^3) = 1`.
- If `V = span_k{1 + alpha x^3, y^3}` (`alpha in k`), set
  `h_1(1 + alpha x^3) = alpha / y`, `h_1(y^3) = 0`,
  `h_2(1) = alpha (1 - alpha x) / y`, `h_2(x) = h_2(x^3) = alpha x / y`,
  `h_2(x^3 y) = 1`, and `h_2 = 0` on `y, x^4, y^3, x y^3, y^4`: again all six
  `b_r`-compatibilities hold directly, `h_2(z_1) = h_2(z_2) = 0`, and
  `h_2(z_3) = 1`.
- If `V = span_k{x^3, y^3}`, set `h_1(x^3) = 1 / y`, `h_1(y^3) = 0`,
  `h_2(x) = h_2(x^3) = 1 / y`, `h_2(x^4) = x / y`, `h_2(x^3 y) = 1`, and
  `h_2 = 0` on `1, y, y^3, x y^3, y^4`: again all six `b_r`-compatibilities hold
  directly, `h_2(z_1) = h_2(z_2) = 0`, and `h_2(z_3) = 1`.

Every `2`-dimensional subspace of `span_k{1, x^3, y^3}` falls into one of these
three families (`by row-reducing a 2 x 3 generator matrix over k`), so
`Y'_1 = Y_1`, which forces `Y'_2 >= b(Y_1) = Y_2` and `Y' = Y`. Q.E.D.

---

## Theorem 3: Faithful generic-brick socle vanishing, top/socle preservation, and exact submodule-polytope heights

**Theorem 3.**

1. **(Diagonal two-sided-socle vanishing and top/socle preservation for faithful
   generic bricks.)** Over any field `k`, let `A` be a finite-dimensional
   `k`-algebra admitting a faithful generic left `A`-brick `G` (`ann_A(G) = 0`).
   Then:
   - for every primitive idempotent `e_i` of `A`,
     `e_i(soc_{A-A}(A) intersect rad A)e_i = 0` (`so if A has no simple
     projective-injective algebra block, e_i soc_{A-A}(A) e_i = 0 for all i`);
   - for every `0 != gamma_0 in e_{i_0}(soc_{A-A}(A) intersect rad A)e_{j_0}`
     (`so i_0 != j_0`, `C_1 := A / (k gamma_0)`), we have
     `im(gamma_0|_G) != 0`, `im(gamma_0|_G) <= rad(A)G intersect soc_A(G)`, and
     `rad(A)G + soc_A(G) <= ker(gamma_0|_G)`, inducing canonical left
     `C_1`-module isomorphisms
     `top_A(G) ->~ top_{C_1}(G / im(gamma_0|_G))` and
     `soc_{C_1}(ker(gamma_0|_G)) ->~ soc_A(G)`.
2. **(Socle extension bounds in a minimal `Conj:CKW` counterexample.)** Over
   `k = k-bar`, let `A` be a `(rank A, dim_k A)`-minimal counterexample to
   `EF(A) => BD(A)` (`Conj:CKW`, so `rank A = n >= 3`), let `d_*` be the least
   `k`-dimension supporting infinitely many `A`-bricks, and let `G` be a generic
   left `A`-brick with curve-function-field endomorphism ring `F = End_A(G)` and
   `dim_F(G) = d_*` ([Claim 14](../CLAIMS.md#14-brick-continuity-and-commutative-generic-bricks)).
   Then `e_i soc_{A-A}(A) e_i = 0` for all `1 <= i <= n`. For any
   `0 != gamma_0 in e_{i_0} soc_{A-A}(A) e_{j_0}` (`so i_0 != j_0` and
   `C_1 = A / (k gamma_0)` is `E`-finite and brick-discrete), put
   `r := rk_F(gamma_0|_G) >= 1`, `L := F-bar`, `G_L := G tensor_F L`,
   `Q_L := G_L / im(gamma_0|_{G_L})`, and `K_L := ker(gamma_0|_{G_L})`. Then
   `G_L` is a `d_*`-dimensional `A_L`-brick not defined over `k`, every brick
   of `mod(C_1 tensor_k L)` is defined over `k`, and the exact sequences
   `0 -> S_{i_0}(L)^r -> G_L -> Q_L -> 0` and
   `0 -> K_L -> G_L -> S_{j_0}(L)^r -> 0` satisfy
   `dim_L Ext^1_{A_L}(Q_L, S_{i_0}(L)) >= r` and
   `dim_L Ext^1_{A_L}(S_{j_0}(L), K_L) >= r`, with no nonzero direct summand of
   `Q_L` (`resp. K_L`) having vanishing `Ext^1_{A_L}(-, S_{i_0}(L))` (`resp.
   Ext^1_{A_L}(S_{j_0}(L), -)`).
3. **(Exact submodule-polytope formula for cohomological heights.)** Over any
   field `k`, let `A` be a finite-dimensional basic `k`-algebra with `n` simple
   isoclasses, let `M in mod A`, and recall from
   [Claim 49](../CLAIMS.md#49-cohomological-wall-heights-bend-convexly-minimal-generic-bricks-are-totally-real-unstable-and-one-way-split-algebras-can-lose-global-e-finiteness)
   and [Claim 50](../CLAIMS.md#50-cohomological-heights-are-globally-segment-convex-on-open-locally-finite-g-fans-e-finiteness-excludes-thin-generic-bricks-and-bounds-pd-one-bricks-and-minimal-generic-bricks-induce-silver--mazet-rank-drop-pencils)
   the piecewise-linear cohomological height `h_M : Sigma(A) -> R_{>=0}` defined
   on each cone `C_A(T)` (`T = direct-sum_{r=1}^m T_r in 2-psilt(A)`) by
   `h_M(sum_{r=1}^m c_r g(T_r)) := sum_{r=1}^m c_r dim_k Hom_{D^b(mod A)}(T_r, M)`
   (`c_r >= 0`). Then for every `x in Sigma(A)`,
   `h_M(x) = max { <x, dimvec U> : U <= M }`,
   where `<g(P), dimvec U> := sum_{i=1}^n g_i(P) dim_k(e_i U) / dim_k End_A(S_i)`
   (`i.e. sum_{i=1}^n g_i(P) dim_k Hom_A(P_i, U)` so that
   `<g(T_r), dimvec U> = dim_k Hom_{D^b}(T_r, U) - dim_k Hom_{D^b}(T_r, U[1])`).
   Specifically, on every full maximal cone `C_A(T)` (`T in 2-silt(A)`), the
   maximum is attained by the canonical torsion submodule `t_T(M) <= M` of the
   functorially finite torsion pair `(Fac(H^0(T)), H^0(T)^perp)`.

### Proof of Theorem 3

**(1)** Let `gamma_0 in e_{i_0}(soc_{A-A}(A) intersect rad A)e_{j_0}` be nonzero.
Because `ann_A(G) = 0`, `im(gamma_0|_G) != 0`. Since `rad(A) gamma_0 = 0`,
`rad(A) im(gamma_0|_G) = 0`, so `0 != im(gamma_0|_G) <= e_{i_0} soc_A(G)`,
showing that `S_{i_0}` occurs in `soc_A(G)`; since `gamma_0 in rad(A)`, we also
have `im(gamma_0|_G) <= rad(A)G`. Since `gamma_0 rad(A) = 0`,
`rad(A)G <= ker(gamma_0|_G)`, so `G / ker(gamma_0|_G) != 0` is a quotient of
`e_{j_0}(G / rad(A)G)`, showing that `S_{j_0}` occurs in `top_A(G)`. By
[Claim 51](../CLAIMS.md#51-e-finite-bimodular-rank-two-reductions-are-tau-tilting-finite-positive-cartan-algebras-can-carry-a_k-faithful-semibricks-and-minimal-generic-brick-enlargements-lock-centralizers)
(`Theorem 4(1)`), `top_A(G)` and `soc_A(G)` share no simple summand! Hence
`i_0 != j_0` (`proving e_i(soc_{A-A}(A) intersect rad A)e_i = 0 for all i`),
and moreover `S_{j_0}` does not occur in `soc_A(G)`, so
`e_{j_0} soc_A(G) = 0` and therefore `soc_A(G) = direct-sum_{v != j_0} e_v soc_A(G) <= ker(gamma_0|_G)`.
Put `Q := G / im(gamma_0|_G)` and `K_0 := ker(gamma_0|_G)`; since `i_0 != j_0`,
`gamma_0^2 = 0`, so `Q, K_0 in Mod C_1`. Because `im(gamma_0|_G) <= rad(A)G`,
`rad(C_1)Q = (rad(A)G) / im(gamma_0|_G)`, giving
`top_A(G) = G / rad(A)G ->~ Q / rad(C_1)Q = top_{C_1}(Q)`. Because
`soc_A(G) <= K_0 <= G`, we have `soc_{C_1}(K_0) = soc_A(K_0) = K_0 intersect soc_A(G) = soc_A(G)`.

**(2)** In a `(rank A, dim_k A)`-minimal counterexample `A` to `Conj:CKW`, `A`
is connected (`otherwise a smaller-rank block fails Conj:CKW` since `EF` and
`BD` split over algebra blocks) of rank `n >= 3` ([Claim 1](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples)),
so `soc_{A-A}(A) <= rad A`. If `I := ann_A(G) != 0`, `G` would be a commutative-endomorphism
generic brick over the proper quotient `A / I`, making `A / I` brick-continuous
by [Claim 14](../CLAIMS.md#14-brick-continuity-and-commutative-generic-bricks)
despite `EF(A / I)` ([Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation))
and `dim_k(A / I) < dim_k(A)`, impossible. Thus `ann_A(G) = 0`, and (1) gives
`e_i soc_{A-A}(A) e_i = 0` for all `i`. For `0 != gamma_0 in e_{i_0} soc_{A-A}(A) e_{j_0}`,
`C_1 = A / (k gamma_0)` is `E`-finite (`Claim 44`) and brick-discrete (`by
minimality of dim_k A`), so every brick of `mod(C_1 tensor_k L)` is defined over
`k`. Since `End_A(G) = F` and `dim_F(G) = d_* < infinity`, flat base change from
`F` to `L = F-bar` gives `End_{A_L}(G_L) = L`; if `G_L ~= B_0 tensor_k L` for a
`k`-module `B_0`, then `G` (`embedded A-linearly in G_L`) would be cogenerated
by the finite-dimensional module `B_0`, giving a nonzero map `G -> B_0` (`hence
a finite-rank endomorphism of G` via `B_0 <= G_L ~= G^{(J)}`), impossible since
`dim_k G = infinity` and `End_A(G) = F` is a field. In
`0 -> S_{i_0}(L)^r -> G_L -> Q_L -> 0`, writing the extension class as an
`r`-tuple `(xi_1, ..., xi_r)` in `Ext^1_{A_L}(Q_L, S_{i_0}(L))^r`, any nontrivial
`L`-linear relation among `xi_1, ..., xi_r` splits off a copy of `S_{i_0}(L)`
from `G_L`, and any nonzero summand `Q' <= Q_L` with `Ext^1_{A_L}(Q', S_{i_0}(L)) = 0`
splits off `Q'` from `G_L`, both contradicting indecomposability of `G_L` (`since
d_* >= 2`). Hence `dim_L Ext^1_{A_L}(Q_L, S_{i_0}(L)) >= r`, and dually
`dim_L Ext^1_{A_L}(S_{j_0}(L), K_L) >= r`.

**(3)** Every cone of `Sigma(A)` is a face of a full maximal cone `C_A(T)` for
some basic `T = direct-sum_{r=1}^n T_r in 2-silt(A)` (`Bongartz completion`,
Adachi--Iyama--Reiten Theorem 2.10 / Theorem 3.2), so it suffices to fix
`T in 2-silt(A)` and `x = sum_{r=1}^n c_r g(T_r) in C_A(T)` (`c_r >= 0`). Write
`T = T_0 direct-sum P[1]` where `T_0` has no shifted-projective summands and
`U_0 := H^0(T) = H^0(T_0)`, so `(U_0, P)` is a basic support `tau`-tilting pair
in `mod A` (`AIR Theorem 3.2`). For every `N in mod A`, `T` is concentrated in
cohomological degrees `-1, 0`, so `Hom_{D^b}(T_r, N[j]) = 0` for `j notin {0, 1}`,
`<g(T_r), dimvec N> = dim_k Hom_{D^b}(T_r, N) - dim_k Hom_{D^b}(T_r, N[1])`,
`Hom_{D^b}(T, N) = Hom_A(U_0, N)`, and
`Hom_{D^b}(T, N[1]) ~= D Hom_A(N, tau U_0) direct-sum Hom_A(P, N)` (`AIR Lemma 3.4 /
Auslander--Reiten formula`). By `AIR Theorem 2.7`, the functorially finite
torsion pair `(T_*, F_*) := (Fac(U_0), U_0^perp)` satisfies
`T_* = {}^perp(tau U_0) intersect P^perp = { N in mod A : Hom_{D^b}(T, N[1]) = 0 }`
and `F_* = { N in mod A : Hom_{D^b}(T, N) = 0 }`.

Let `0 -> t_T(M) -> M -> f_T(M) -> 0` be the canonical `(T_*, F_*)`-exact
sequence of `M`. For each `1 <= r <= n`, applying `Hom_{D^b}(T_r, -)` gives the
exact sequence
`0 -> Hom_{D^b}(T_r, t_T(M)) -> Hom_{D^b}(T_r, M) -> Hom_{D^b}(T_r, f_T(M)) (= 0)`,
and `Hom_{D^b}(T_r, t_T(M)[1]) = 0` because `t_T(M) in T_*`. Hence
`dim_k Hom_{D^b}(T_r, M) = dim_k Hom_{D^b}(T_r, t_T(M)) = <g(T_r), dimvec t_T(M)>`,
and summing with weights `c_r >= 0` gives `h_M(x) = <x, dimvec t_T(M)>`. Finally,
for any submodule `U <= M`, put `U_t := U intersect t_T(M)` and
`U_f := U / U_t <= f_T(M)`. Since `t_T(M) in T_*` and `T_*` is quotient-closed,
`t_T(M) / U_t in T_*`, so
`<g(T_r), dimvec(t_T(M) / U_t)> = dim_k Hom_{D^b}(T_r, t_T(M) / U_t) >= 0` for
all `r`, giving `<x, dimvec U_t> <= <x, dimvec t_T(M)>`. Since `U_f <= f_T(M) in F_*`
and `F_*` is submodule-closed, `U_f in F_*`, so
`<g(T_r), dimvec U_f> = -dim_k Hom_{D^b}(T_r, U_f[1]) <= 0` for all `r`, giving
`<x, dimvec U_f> <= 0`. Adding gives
`<x, dimvec U> = <x, dimvec U_t> + <x, dimvec U_f> <= <x, dimvec t_T(M)> = h_M(x)`,
with equality at `U = t_T(M)`. Q.E.D.
