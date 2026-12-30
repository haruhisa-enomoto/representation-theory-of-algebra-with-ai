# Hereditary exact realization, Grassmannian elimination, and the rank-one tensor reduction for Demonet's conjecture

Date: 2026-11-11T12:43:11+09:00
Agent: Antigravity (`session 5296954f`)
Status: `proved/agent; not independently audited or owner-checked`

## Summary

Across any two-sided ideal `I <= I_2 = {x in rad A : (rad A)x = 0 = x(rad A)}`
of an `E`-finite basic algebra `A` with quotient `C = A/I`,
[Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation)
shows that rigidity and direct-summand decomposition of minimal lifts of
`W^(a) = direct-sum_{r=1}^m W_r^(a_r)` (`W = direct-sum_{r=1}^m W_r` basic
presilting in `K^b(proj C)`) are governed by an affine twisted derivation system
`(R, M, omega)` where `R = End_{K^b(proj C)}(W)`, `M = Hom_{A/J}(top Q_W^(-1),
I tensor_{A/J} top Q_W^0)`, and `omega in Z^1(R, M)`.

This note proves three main structural theorems for arbitrary finite-dimensional
twisted-derivation systems `(R, M, omega)`:

1. **Hereditary exact realization (`Theorem 1`)**: Over any field `k`, the
   objects `(a, eps)` embed as a full, extension-closed, direct-summand-closed
   Krull--Schmidt exact subcategory `E(R, M, omega) <= mod-Lambda(R, M, omega)`
   over the rank-`2m` triangular matrix algebra `Lambda(R, M, omega) = [R, D(U_omega);
   0, R]`, with `Hom_Lambda(N(a, eps), N(b, eps')) ~= ker(Psi_{eps, eps'})`,
   `Ext^1_Lambda(N(a, eps), N(b, eps')) ~= coker(Psi_{eps, eps'})`, and
   `Ext^i_Lambda = 0` for all `i >= 2`. When `Psi_eps` achieves full rank for
   all `a in Z_{>=0}^m` (`k = k-bar`), the Euler quadratic form satisfies
   `Q(x) >= c |x|^2` on `R_{>=0}^m` (`c > 0`), pairwise `Ext^1`-orthogonal sets
   of nonisomorphic indecomposable rigid objects have `R`-linearly independent
   class vectors (hence size `<= m`), and one-sided `Ext^1`-orthogonal bisection
   ([Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite))
   holds verbatim inside `E(R, M, omega)`.
2. **Quotient-bimodule descent, Dynkin top quiver, and global rank-one tensor
   reduction (`Theorem 2`)**: Open-orbit existence descends to every quotient
   `R`-bimodule `M/M'`, forcing the radical-quotient split part of `M` to be a
   disjoint union of Dynkin quivers (`A_n, D_n, E_6, E_7, E_8`), settling
   `dim_k M <= 1` and semisimple-action split systems unconditionally,
   and reducing finiteness for arbitrary `(R, M, omega)` (by cone-by-cone fiber
   induction) and unrestricted Demonet's conjecture over `k = k-bar` (directly
   via a `1`-dimensional sub-ideal `I_1 = k gamma_0 <= e_{i_0} I_2 e_{j_0}`) to
   systems with a single rank-one tensor bimodule `M = Hom_k(W^-, W^+)`.
3. **Grassmannian elimination of `omega` and one-point extension brick-wall
   embedding (`Theorem 3`)**: For `M = Hom_k(W^-, W^+)`, the cocycle `omega`
   defines a left `R`-module extension `0 -> W^+ -> E -q-> W^- -> 0` identifying
   `V_a(M)` `G_a`-equivariantly with the open Schubert cell `U_{W^+}(a) <=
   Gr(d^-(a), P_a tensor_R E)`, eliminating `omega`. Over the `(m+1)`-vertex
   one-point extension `Gamma = [R, E; 0, k]`, each `L_eps in U_{W^+}(a)` defines
   `M_Gamma(a, L_eps) in mod-Gamma` of `pd_Gamma <= 1` and `g`-vector
   `(a_1, ..., a_m, -d^-(a))` preserving `Hom` and `Ext^1` identically,
   orthogonal to the colocal brick `B = (D(W^-), k, phi_B)` (`B in W_{M_Gamma}`),
   with `(alpha, -d^-(alpha)) in Theta^circ_Gamma(B)` for every `alpha in R_{>0}^m`.

---

## 1. Twisted-derivation systems and hereditary exact realization

Let `k` be an arbitrary field, `R` a basic finite-dimensional `k`-algebra with
complete primitive orthogonal idempotents `f_1, ..., f_m`, `M` a
finite-dimensional `R`-bimodule, and `omega in Z^1(R, M)` a Hochschild
`1`-cocycle (`omega(x y) = x omega(y) + omega(x) y`) normalized by
`omega(f_r) = 0` for `1 <= r <= m`.

For `a = (a_1, ..., a_m) in Z_{>=0}^m` and `b in Z_{>=0}^m`, put
```text
P_a := direct-sum_{r=1}^m direct-sum_{u=1}^{a_r} e_{r,u} R in proj-R   (e_{r,u} R = f_r R),
R_{b,a} := Hom_{Mod-R}(P_a, P_b) ~= direct-sum_{r,s=1}^m M_{b_s x a_r}(f_s R f_r),
R_a := R_{a,a},   G_a := R_a^x,
V_{b,a}(M) := Hom_{Mod-R}(P_a, P_b tensor_R M) ~= direct-sum_{r,s=1}^m M_{b_s x a_r}(f_s M f_r),
V_a(M) := V_{a,a}(M).
```
Here an element `X in R_{b,a}` acts by `X(e_{r,u}) = sum_{s,v} e_{s,v} X_{(s,v),(r,u)}`
(`X_{(s,v),(r,u)} in f_s R f_r`), `eps in V_a(M)` sends `e_{r,u}` to
`sum_{s,v} e_{s,v} tensor eps_{(s,v),(r,u)}` (`eps_{(s,v),(r,u)} in f_s M f_r`),
and `omega_{b,a} : R_{b,a} -> V_{b,a}(M)` applies `omega` entrywise. For
`eps in V_a(M)` and `eps' in V_b(M)`, define
```text
Psi_{eps, eps'} : R_{b,a} -> V_{b,a}(M),
Psi_{eps, eps'}(X) := omega_{b,a}(X) + X . eps - eps' . X,
```
writing `Psi_eps := Psi_{eps, eps}`.

### Lemma 1.1 (Affine `G_a`-action and derivation stabilizer)

1. For `X in R_{b,a}`, `Y in R_{c,b}`, and `eps in V_a(M)`, `eps' in V_b(M)`,
   `eps'' in V_c(M)`, one has the Leibniz identity
   `Psi_{eps, eps''}(Y X) = Y . Psi_{eps, eps'}(X) + Psi_{eps', eps''}(Y) . X`.
   In particular, `ker(Psi_eps)` is a unital `k`-subalgebra of `R_a` closed
   under inverses in `R_a`.
2. `G_a` acts affine-linearly on `V_a(M)` via
   `g * eps := (g . eps + omega_a(g)) . g^(-1)`, with stabilizer
   `Stab_{G_a}(eps) = G_a intersect ker(Psi_eps) = ker(Psi_eps)^x` (smooth of
   dimension `dim_k ker(Psi_eps)`) and orbit differential `X |-> Psi_eps(X)` at
   `1 in G_a`. Over `k = k-bar`, `Psi_eps` is surjective at some `eps in V_a(M)`
   if and only if `G_a` has a Zariski-open (hence unique dense) orbit in `V_a(M)`,
   and then `{eps in V_a(M) : Psi_eps surjective}` equals that open orbit.

### Proof of Lemma 1.1

Part (1) follows directly from `omega_{c,a}(Y X) = Y . omega_{b,a}(X) +
omega_{c,b}(Y) . X` and `Y X . eps - eps'' . Y X = Y . (X . eps - eps' . X) +
(Y . eps' - eps'' . Y) . X`, with `Psi_eps(1) = omega_a(1) = 0` because
`omega(f_r) = 0`. If `g in G_a intersect ker(Psi_eps)`, then `0 = Psi_eps(1) =
g . Psi_eps(g^(-1)) + Psi_eps(g) . g^(-1) = g . Psi_eps(g^(-1))`, so
`g^(-1) in ker(Psi_eps)`.

For Part (2), `(h g) * eps = (h g . eps + h . omega_a(g) + omega_a(h) . g)(h g)^(-1)
= h * (g * eps)`, `g * eps = eps <=> g . eps + omega_a(g) = eps . g <=>
Psi_eps(g) = 0`, and `(1 + t X) * eps = eps + t Psi_eps(X)` modulo `t^2`. Over
`k = k-bar`, `G_a` is connected smooth algebraic of dimension `dim_k R_a` and
each stabilizer `ker(Psi_eps)^x` is open in the linear space `ker(Psi_eps)`,
 hence smooth of dimension `dim_k ker(Psi_eps)`. Therefore the orbit map
`G_a -> G_a * eps` is separable and `dim(G_a * eps) = dim_k R_a - dim_k ker(Psi_eps)
= rank(Psi_eps)`, which equals `dim_k V_a(M)` if and only if `G_a * eps` is
open (and irreducible `V_a(M)` can contain at most one open orbit). QED.

---

### Theorem 1 (Hereditary exact category embedding)

Let `(R, M, omega)` be as above over any field `k`, `D = Hom_k(-, k)`, and let
`0 -> M -j-> U_omega -p-> R -> 0` be the `R`-bimodule extension on `U_omega =
R direct-sum M` with `z |> (r, m) <| x := (z r x, z m x + z r omega(x))`,
`j(m) = (0, m)`, and `p(r, m) = r`. Dualize to `0 -> D(R) -p*-> D(U_omega) -j*->
D(M) -> 0` and form the finite-dimensional triangular matrix algebra
```text
Lambda = Lambda(R, M, omega) := [ R    D(U_omega) ]
                                [ 0        R      ]
```
of rank `2m`, whose right modules are triples `(X_1, X_2, mu)` with `X_1, X_2 in
mod-R` and `mu : X_1 tensor_R D(U_omega) -> X_2` right `R`-linear. For `P in
proj-R`, let `P^v = Hom_{Mod-R}(P, R) in R-proj` and `nu(P) = D(P^v) in inj-R`.

1. For any finite-dimensional `R`-bimodule `U` and `P, P' in proj-R`, the map
   `Theta_{P, P', U} : Hom_R(P, P' tensor_R U) -> Hom_R(P tensor_R D(U), nu(P'))`,
   `Theta(t)(v tensor lambda)(xi') := lambda((xi' tensor id_U)(t(v)))`, is a
   `k`-linear isomorphism satisfying
   `nu(X) compose Theta_{P, P, U}(s) - Theta_{P', P', U}(s') compose (X tensor id_{D(U)})
   = Theta_{P, P', U}((X tensor id_U) compose s - s' compose X)`.
2. For `a in Z_{>=0}^m` and `eps in V_a(M)`, let `s_eps : P_a -> P_a tensor_R
   U_omega` send `e_{r,u} |-> e_{r,u} tensor (f_r, 0) - (id_{P_a} tensor j)(eps(e_{r,u}))`,
   and put `mu_eps := Theta_{P_a, P_a, U_omega}(s_eps)` and `N(a, eps) :=
   (P_a, nu(P_a), mu_eps) in mod-Lambda`. Then `mu_eps` restricts along
   `id_{P_a} tensor p*` to the canonical isomorphism `eta_{P_a} : P_a tensor_R
   D(R) ->~ nu(P_a)`, `mu_eps` is surjective with `ker(mu_eps) ->~ P_a tensor_R
   D(M)`, and every `Lambda`-morphism `(f_1, f_2) : N(a, eps) -> N(b, eps')`
   satisfies `f_2 = nu(f_1)`.
3. The essential image `E(R, M, omega) <= mod-Lambda` of `{N(a, eps)}` is closed
   under extensions and direct summands in `mod-Lambda`, and for all `(a, eps)`
   and `(b, eps')`:
   ```text
   Hom_Lambda(N(a, eps), N(b, eps')) ~= ker(Psi_{eps, eps'}),
   Ext^1_Lambda(N(a, eps), N(b, eps')) ~= coker(Psi_{eps, eps'}),
   Ext^i_Lambda(N(a, eps), N(b, eps')) = 0   for all i >= 2.
   ```
   In particular, `E(R, M, omega)` is a hereditary Krull--Schmidt `k`-linear
   exact category with Euler bilinear form `<a, b>_E := dim_k R_{b,a} -
   dim_k V_{b,a}(M) = dim_k Hom_Lambda(N(a, eps), N(b, eps')) -
   dim_k Ext^1_Lambda(N(a, eps), N(b, eps'))`.
4. Suppose `k = k-bar` and `Psi_eps` achieves surjectivity for every `a in
   Z_{>=0}^m` (`E`-finiteness of `(R, M, omega)`). Then:
   - Every `a in Z_{>=0}^m` admits a unique rigid object `T(a) in E(R, M, omega)`
     up to isomorphism (`Ext^1_Lambda(T(a), T(a)) = 0`).
   - There exists `c > 0` such that `Q(x) := <x, x>_E >= c |x|^2` for all
     `x in R_{>=0}^m`.
   - Every set `{Y_1, ..., Y_s}` of pairwise nonisomorphic indecomposable rigid
     objects in `E(R, M, omega)` with `Ext^1_Lambda(Y_t, Y_u) = 0` for all
     `t != u` has `R`-linearly independent class vectors `a(Y_1), ..., a(Y_s)`
     (hence `s <= m`), and `T(sum_{t=1}^s k_t a(Y_t)) ~= direct-sum_{t=1}^s Y_t^(k_t)`
     for all `k_1, ..., k_s in Z_{>=0}`.
   - For any rigid `E_0, L_0 in E(R, M, omega)` with `Ext^1_Lambda(E_0, L_0) = 0`
     and any `p, q >= 1`, `T(p a(E_0) + q a(L_0))` satisfies the exact bisection
     recurrence of [Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite).

### Proof of Theorem 1

**Part (1).** For `r, x in R`, `(r . lambda)(u) = lambda(u r)` and `(lambda . x)(u)
= lambda(x u)`, so `Theta(t)` respects `tensor_R` and right `R`-action via
`(x . xi')(v) = x xi'(v)`. If `Theta(t) = 0`, then `(xi' tensor id_U)(t(v)) = 0`
for all `v in P` and `xi' in P'^v`, forcing `t = 0` via the coordinate
projections of `P'`. Since `Hom_R(f_r D(U), D(R f_s)) ~= D(f_r D(U) f_s) =
D(D(f_s U f_r)) ~= f_s U f_r`, domain and target of `Theta_{P, P', U}` have
equal finite `k`-dimension `sum_{r,s} a_r b_s dim_k(f_s U f_r)`, so `Theta` is
an isomorphism. The naturality identity is immediate from `(nu(X)(psi))(xi') =
psi(xi' compose X)`.

**Part (2).** Because `(f_r, 0) <| f_r = (f_r, f_r omega(f_r)) = (f_r, 0)`,
`s_eps` is right `R`-linear with `(id_{P_a} tensor p) compose s_eps = id_{P_a}`.
Functoriality in `U` gives `mu_eps compose (id_{P_a} tensor p*) =
Theta_{P_a, P_a, R}(id_{P_a}) = eta_{P_a}`, which is an isomorphism onto
`nu(P_a)`. Thus `mu_eps` is surjective, and the snake lemma on `0 -> P_a tensor_R
D(R) -> P_a tensor_R D(U_omega) -> P_a tensor_R D(M) -> 0` identifies `K'_eps :=
ker(mu_eps)` with `P_a tensor_R D(M)` via `id_{P_a} tensor j*`. Any `Lambda`-map
`(f_1, f_2) : N(a, eps) -> N(b, eps')` restricts along `id_{P_a} tensor p*` to
`f_2 compose eta_{P_a} = eta_{P_b} compose (f_1 tensor id_{D(R)}) = nu(f_1)
compose eta_{P_a}`, forcing `f_2 = nu(f_1)`. Moreover, a direct computation on
`e_{r,u}` gives
```text
(f_1 tensor id_{U_omega}) compose s_eps - s_{eps'} compose f_1
  = -(id_{P_b} tensor j) compose Psi_{eps, eps'}(f_1),
```
so `(f_1, nu(f_1))` is `Lambda`-linear if and only if `Psi_{eps, eps'}(f_1) = 0`.

**Part (3).** If `0 -> N(a, eps) -> (Y_1, Y_2, mu_Y) -> N(b, eps') -> 0` is
exact in `mod-Lambda`, projectivity of `P_b` and injectivity of `nu(P_a)` split
both `Y_1 ~= P_{a+b}` and `Y_2`, and the five lemma shows `mu_Y compose (id_{Y_1}
tensor p*) : Y_1 tensor_R D(R) ->~ Y_2` is an isomorphism; identifying `Y_2`
with `nu(P_{a+b})` yields `(Y_1, Y_2, mu_Y) ~= N(a+b, eps'')`. Similarly, any
idempotent `(e_1, nu(e_1))` of `N(a, eps)` splits `P_a` into projective summands
and `eta_{P_a}` into component isomorphisms, keeping direct summands inside
`E(R, M, omega)`.

Let `P_Lambda(P_a) := (P_a, P_a tensor_R D(U_omega), id) in proj-Lambda` (left
adjoint to `(X_1, X_2, mu) |-> X_1`). We have the exact sequence in `mod-Lambda`:
```text
0 -> (0, K'_eps, 0) --(0, iota_eps)--> P_Lambda(P_a) --(id, mu_eps)--> N(a, eps) -> 0.
```
Since `Z |-> (0, Z, 0)` is exact and carries `proj-R` into `proj-Lambda` (left
adjoint to `(X_1, X_2, mu) |-> X_2`), `Ext^t_Lambda((0, K'_eps, 0), N(b, eps'))
~= Ext^t_R(K'_eps, nu(P_b)) = 0` for all `t >= 1` because `nu(P_b) in inj-R`.
Applying `Hom_Lambda(-, N(b, eps'))` therefore gives `Ext^i_Lambda(N(a, eps),
N(b, eps')) = 0` for all `i >= 2` and an exact sequence
`0 -> Hom_Lambda(N(a, eps), N(b, eps')) -> R_{b,a} -partial-> Hom_R(K'_eps,
nu(P_b)) -> Ext^1_Lambda(N(a, eps), N(b, eps')) -> 0` whose connecting map
`partial` identifies under `K'_eps ~= P_a tensor_R D(M)` and `Theta_{P_a, P_b, M}`
with `Psi_{eps, eps'}`.

**Part (4).** Uniqueness of `T(a)` up to isomorphism follows from Lemma 1.1(2),
since rigid `N(a, eps)` correspond to `eps` in the unique open `G_a`-orbit, and
`g * eps` gives an isomorphic object via `(g, nu(g))`.

For positivity of `Q(x) = <x, x>_E`: for every `a in Z_{>=0}^m \ {0}`, existence
of `T(a) != 0` gives `Q(a) = dim_k End_Lambda(T(a)) >= 1`, hence `Q(q) > 0` for
all `q in Q_{>=0}^m \ {0}`. Suppose `Q(x) <= 0` for some `x in R_{>=0}^m \ {0}`;
since `Q >= 0` on `R_{>=0}^m` by continuity from `Q_{>=0}^m`, `Q(x) = 0` is a
global minimum of `Q` on `R_{>=0}^m`. Let `F = {r : x_r > 0}` and `Q_F = Q|_{R^F}`.
Because `x` lies in the open quadrant `R_{>0}^F` where `Q_F >= 0` attains `0` at
`x`, the gradient `nabla Q_F(x) = 0`, so `x in ker(B_F)` where `B_F` is the
symmetric rational matrix of `Q_F`. Since `B_F` has rational entries and `ker(B_F)`
meets the open cone `R_{>0}^F`, `ker(B_F) intersect Q^F` is dense in `ker(B_F)`
and therefore meets `R_{>0}^F` in a nonzero rational vector `q in Q_{>0}^F`,
giving `Q(q) = 0`, a contradiction. By compactness of `{x in R_{>=0}^m : |x| = 1}`,
`c := min_{|x|=1, x >= 0} Q(x) > 0`.

If `{Y_1, ..., Y_s}` are pairwise nonisomorphic indecomposable rigid objects in
`E(R, M, omega)` with `Ext^1_Lambda(Y_t, Y_u) = 0` for all `t != u`, then for
every `k in Z_{>=0}^s`, `Y^(k) := direct-sum_{t=1}^s Y_t^(k_t)` is rigid in
`E(R, M, omega)`, hence `T(sum_t k_t a(Y_t)) ~= Y^(k)` by uniqueness of rigid
objects in each class. Suppose `a(Y_1), ..., a(Y_s) in Z^m` are `Q`-linearly
dependent; choose a nonzero integral relation `m in Z^s \ {0}` and separate
positive and negative parts `d := sum_{t in I_+} p_t a(Y_t) = sum_{u in I_-} q_u
a(Y_u)` (`p_t, q_u in Z_{>0}`, `I_+ intersect I_- = empty`). Since `Q > 0` on
`Z_{>=0}^m \ {0}`, both `I_+` and `I_-` are nonempty, and uniqueness of `T(d)`
gives `direct-sum_{t in I_+} Y_t^(p_t) ~= T(d) ~= direct-sum_{u in I_-} Y_u^(q_u)`,
contradicting Krull--Schmidt uniqueness in `mod-Lambda` because `{Y_t}` are
pairwise nonisomorphic indecomposables. Thus `a(Y_1), ..., a(Y_s)` are
`R`-linearly independent (`s <= m`).

Finally, Proposition B of [rank-two bisection](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md)
uses only an extension- and summand-closed Krull--Schmidt category inside a
module category with `Ext^2 = 0` on the subcategory (specifically `Ext^2(X, Y) = 0`
in the exact sequences of extensions between rigid objects) and existence/uniqueness
of a rigid object in every nonnegative integral combination of `a(E_0)` and
`a(L_0)`. Both hold identically in `E(R, M, omega)` by Parts (3)--(4). QED.

---

## 2. Quotient descent, Dynkin top quiver, and global reduction to rank-one tensor bimodules

We call a `k`-algebra `R` + bimodule `M` a **rank-one tensor bimodule** over `k`
if `M ~= Hom_k(W^-, W^+)` (`(r_1 . phi . r_2)(w) = r_1 phi(r_2 w)`) for
finite-dimensional left `R`-modules `W^+, W^-`. Over `k = k-bar`, every simple
`R`-bimodule `S_{s_0, r_0} = (R / rad R) f_{s_0} tensor_k f_{r_0} (R / rad R)`
is a `1`-dimensional rank-one tensor bimodule, so every finite-dimensional
`R`-bimodule admits a finite filtration of length `<= dim_k M` with rank-one
tensor subquotients.

### Theorem 2 (Descent, elementary cases, and reduction to rank-one tensor bimodules)

Assume `k = k-bar`.

1. **Action-kernel invariance and quotient-bimodule descent**:
   - Let `K_act := {x in rad R : x M = 0 = M x}` and `I_omega := {x in K_act :
     omega(y x z) = 0 for all y, z in R}`, a nilpotent two-sided ideal of `R`
     containing `(K_act)^2`. For `R-bar = R / I_omega`, `(I_omega)_a <= ker(Psi_eps)`
     is nilpotent for every `(a, eps)`, so `(R, M, omega)` is `E`-finite if and
     only if `(R-bar, M, omega-bar)` is, with identical rigid classes and
     localness of `ker(Psi_eps)`.
   - For any `R`-sub-bimodule `M' <= M` with `M-bar = M/M'` and projected cocycle
     `omega-bar in Z^1(R, M-bar)`, the natural projection `V_a(M) ->> V_a(M-bar)`
     intertwines the affine `G_a`-actions, so `E`-finiteness of `(R, M, omega)`
     descends to `(R, M-bar, omega-bar)`.
2. **Dynkin top quiver and closed elementary regimes**:
   - Let `J_R = rad R`, `M_0 = M / (J_R M + M J_R)`, and `M_{00} = M_0 /
     direct-sum_{r,s=1}^m omega_0(f_s J_R f_r)` (an `R`-bimodule quotient of `M`
     because `J_R M_0 = 0 = M_0 J_R`). If `(R, M, omega)` is `E`-finite, then
     `f_r M_{00} f_r = 0` for all `r` and the quiver on `{1, ..., m}` with
     `dim_k(f_s M_{00} f_r)` arrows `r -> s` is a disjoint union of simply-laced
     Dynkin quivers (`A_n, D_n, E_6, E_7, E_8`).
   - If `(R, M, omega)` is `E`-finite and either `dim_k M <= 1`, or `J_R M = 0 =
     M J_R` and `omega = 0` (semisimple-action split systems), then `E(R, M, omega)`
     has only finitely many indecomposable rigid objects up to isomorphism.
3. **Cone-by-cone fiber induction and reduction of Demonet's conjecture**:
   - Suppose every `E`-finite system `(R', Hom_k(W^-, W^+), omega')` over `k = k-bar`
     with a single rank-one tensor bimodule has only finitely many indecomposable
     rigid objects in `E(R', Hom_k(W^-, W^+), omega')`. Then **every** `E`-finite
     system `(R, M, omega)` over `k = k-bar` has only finitely many indecomposable
     rigid objects in `E(R, M, omega)`.
   - Directly at the algebra level: let `A` be a `(rank A, dim_k A)`-minimal
     counterexample to Demonet's conjecture over `k = k-bar` (if one exists).
     Choose any nonzero element `gamma_0 in e_{i_0} I_2 e_{j_0}` of `I_2 =
     {x in rad A : (rad A)x = 0 = x(rad A)}` and put `I_1 := k gamma_0`. Then
     `I_1` is a `1`-dimensional two-sided ideal with `(rad A) I_1 = 0 = I_1 (rad A)`,
     `C_1 := A / I_1` is brick-finite (`2-silt C_1` finite), and there exists
     `W in 2-silt C_1` whose induced system `(End_{K^b(proj C_1)}(W), V_{I_1}(W),
     omega_W)` is an `E`-finite **rank-one tensor** system (`V_{I_1}(W) ~=
     Hom_k(e_{i_0} top Q_W^(-1), e_{j_0} top Q_W^0)`) with infinitely many
     indecomposable rigid objects. Consequently, settling finiteness of
     indecomposable rigid objects for `E`-finite rank-one tensor systems settles
     Demonet's conjecture (and hence stable second brick Brauer--Thrall) at full
     unrestricted scope over `k = k-bar`.

### Proof of Theorem 2

**Part (1).** We already verified `(K_act)^2 <= I_omega`; for `x in I_omega` and
`y, z in R`, `omega(u (y x z) v) = omega((u y) x (z v)) = 0`, so `I_omega` is a
two-sided ideal contained in `rad R` (hence nilpotent). For any `X in (I_omega)_a`
and `eps in V_a(M)`, `omega_a(X) = 0` and `X . eps = 0 = eps . X`, so
`(I_omega)_a <= ker(Psi_eps)`. Thus `Psi_eps` factors through `(R/I_omega)_a`
with identical image, and `ker(Psi_eps)` is local if and only if
`ker(Psi_eps)/(I_omega)_a` is local because `(I_omega)_a` is a nilpotent ideal.
For `M' <= M`, `pi_a : V_a(M) ->> V_a(M-bar)` is linear surjective and satisfies
`pi_a(g * eps) = g * pi_a(eps)`, so the image of an open `G_a`-orbit in `V_a(M)`
is open in `V_a(M-bar)`.

**Part (2).** By Part (1), `(R, M_{00}, omega_{00})` is `E`-finite. Let `J = J_R`.
For `x in J`, write `x = sum_{r,s} f_s x f_r`. Since `J M_{00} = 0 = M_{00} J`,
`omega_{00}(f_s x f_r) in im(omega_0(f_s J f_r)) = 0` in `M_{00}`, so `omega_{00} = 0`
identically (`omega_{00}(f_r) = 0` and `R = (direct-sum_r k f_r) direct-sum J`).
Also `J_a` acts trivially on `V_a(M_{00})`, so `G_a` acts on `V_a(M_{00})` solely
through `G_a / (1 + J_a) ~= prod_{r=1}^m GL_{a_r}(k)`, which is the standard
base-change action on representations of the quiver `Q(M_{00})` with
`dim_k(f_s M_{00} f_r)` arrows `r -> s`! Open orbits for all dimension vectors
`a in Z_{>=0}^m` force the Tits quadratic form of `Q(M_{00})` to satisfy `q(a) >= 1`
for all `a != 0` (Theorem 1(4)), so `Q(M_{00})` has no loops (`f_r M_{00} f_r = 0`)
and is a disjoint union of `A, D, E` Dynkin quivers by Gabriel's theorem.

- When `J_R M = 0 = M J_R` and `omega = 0`, `J_a <= ker(Psi_eps)` is a nilpotent
  ideal for every `(a, eps)`, so `ker(Psi_eps)` is local iff `ker(Psi_eps)/J_a =
  End_{k Q(M)}(rep(eps))` is local, and `Q(M)` is a Dynkin quiver (`A, D, E`),
  giving only finitely many indecomposable rigid classes by Gabriel's theorem.
- When `dim_k M <= 1`: if `M = 0`, `ker(Psi_eps) = R_a` is local iff `a = e_r`.
  If `dim_k M = 1`, then `J_R M = 0 = M J_R` and `M = f_{s_0} M f_{r_0}` (`k =
  k-bar`). If `omega(f_{s_0} J_R f_{r_0}) != 0`, choosing `z_0 in f_{s_0} J_R
  f_{r_0}` with `omega(z_0) != 0` makes `Psi_0(X) = omega_a(X)` already
  surjective onto `V_a(M)` for every `a in Z_{>=0}^m`, while `ker(Psi_0)`
  contains every diagonal idempotent `e_{(r,u),(r,u)}`, so `N(a, 0) ~=
  direct-sum_{r=1}^m N(e_r, 0)^(a_r)` splits completely (`m` indecomposables).
  If `omega(f_{s_0} J_R f_{r_0}) = 0`, then `omega = 0` identically and the
  semisimple-action split case above gives `m + 1` indecomposables.

**Part (3).** Filter `M` by `0 = M_0 < M_1 < ... < M_l = M` where each `M_nu /
M_{nu-1}` is a rank-one tensor `R`-bimodule (`l <= dim_k M`), and argue by
induction on `l >= 0` (`l = 0` is trivial; `l = 1` is the hypothesis). For `l >= 2`,
put `M-bar = M / M_1`, which has filtration length `l - 1` and is `E`-finite by
Part (1). By the induction hypothesis, `E(R, M-bar, omega-bar)` has only finitely
many indecomposable rigid objects `{Y-bar_1, ..., Y-bar_N}` up to isomorphism.
For every `a in Z_{>=0}^m`, let `T-bar(a) = direct-sum_{t in sigma} Y-bar_t^(k_t)`
(`k_t >= 1`) be the Krull--Schmidt decomposition of the unique rigid object of
class `a` in `E(R, M-bar, omega-bar)`. By Theorem 1(4), each support `sigma <=
{1, ..., N}` occurring for some `T-bar(a)` has `|sigma| <= m` and `a(Y-bar_t)`
(`t in sigma`) `Q`-linearly independent, and conversely for EVERY `k = (k_t)_{t in
sigma} in Z_{>=0}^sigma`, `T-bar(sum_{t in sigma} k_t b^(t)) ~= direct-sum_{t in
sigma} Y-bar_t^(k_t)` where `b^(t) := a(Y-bar_t)`. Thus `Z_{>=0}^m` is covered by
finitely many simplicial monoids `C_sigma := sum_{t=1}^s Z_{>=0} b^(t)` (`s =
|sigma| <= m`).

Fix one such `sigma = {t_1, ..., t_s}`, choose `eps-bar_u in V_{b^(u)}(M-bar)`
representing `Y-bar_{t_u}`, lift `eps-bar_u` to `eps-tilde_u in V_{b^(u)}(M)` for
`1 <= u <= s`, and set `R' := End_{E(R, M-bar, omega-bar)}(direct-sum_{u=1}^s
Y-bar_{t_u}) = ker(Psi_{direct-sum_u eps-bar_u}^{M-bar}) <= R_{sum_u b^(u)}`.
Because `Y-bar_{t_1}, ..., Y-bar_{t_s}` are pairwise nonisomorphic indecomposables
with local endomorphism rings, `R'` is a basic finite-dimensional `k`-algebra of
rank `s <= m` with primitive orthogonal idempotents `f'_1, ..., f'_s` projecting
onto the `s` summands. Write `M_1 = Hom_k(W_1^-, W_1^+)`, and define the left
`R'`-modules `W'^+ := direct-sum_{u=1}^s (P_{b^(u)} tensor_R W_1^+)` and
`W'^- := direct-sum_{u=1}^s (P_{b^(u)} tensor_R W_1^-)`, so `M'_1 :=
Hom_k(W'^-, W'^+)` is a **rank-one tensor** `R'`-bimodule with `V_k(M'_1) =
V_{a(k)}(M_1)` for every `k in Z_{>=0}^s` (`a(k) := sum_{u=1}^s k_u b^(u)`).
Moreover, for `x in R'`, `Psi_{direct-sum_u eps-tilde_u}^M(x)` projects to
`Psi_{direct-sum_u eps-bar_u}^{M-bar}(x) = 0` in `V(M-bar)`, hence lies in
`M'_1` and defines `omega' in Z^1(R', M'_1)` with `omega'(f'_u) = 0` (since
`eps-tilde` is block-diagonal).

For every `k in Z_{>=0}^s`, let `eps_0(k) := direct-sum_{u=1}^s eps-tilde_u^(k_u)
in V_{a(k)}(M)`. Any rigid `N(a(k), eps)` in `E(R, M, omega)` projects to a rigid
object `N(a(k), eps-bar)` in `E(R, M-bar, omega-bar)` (since `V_{a(k)}(M) ->>
V_{a(k)}(M-bar)` preserves surjectivity of `Psi`), so up to `G_{a(k)}`-action we
may assume `eps-bar = direct-sum_u eps-bar_u^(k_u)`, i.e. `eps = eps_0(k) + eta`
with `eta in V_{a(k)}(M_1) = V_k(M'_1)`. Because `Psi_{eps-bar}^{M-bar} : R_{a(k)}
->> V_{a(k)}(M-bar)` is ALREADY surjective with kernel `R'_k`, the map `Psi_eps^M :
R_{a(k)} -> V_{a(k)}(M)` is surjective if and only if its restriction `Psi_eta' :=
Psi_eps^M|_{R'_k} : R'_k -> V_k(M'_1)` is surjective, and `ker(Psi_eps^M) =
ker(Psi_eta')`! Thus `(R', M'_1, omega')` is an `E`-finite rank-one tensor system,
and `a(k)` has an indecomposable rigid object in `E(R, M, omega)` if and only if
`k` has an indecomposable rigid object in `E(R', M'_1, omega')`. By the `l = 1`
hypothesis, each of the finitely many cones `C_sigma` contributes only finitely
many indecomposable rigid classes.

For Demonet's conjecture: let `A` be `(rank A, dim_k A)`-minimal `E`-finite and
brick-infinite over `k = k-bar`. Since `A` is basic and nonsemisimple, `J =
rad A != 0` has nonzero two-sided socle `I_2`, so some `e_{i_0} I_2 e_{j_0} != 0`.
Pick `0 != gamma_0 in e_{i_0} I_2 e_{j_0}` and put `I_1 = k gamma_0`. Because
`A = (direct-sum_i k e_i) direct-sum J` and `J gamma_0 = 0 = gamma_0 J`, `I_1`
is a `1`-dimensional two-sided ideal of `A` with `J I_1 = 0 = I_1 J`. By
[Claim 44(1)](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation),
`C_1 = A / I_1` is `E`-finite of dimension `dim_k A - 1 < dim_k A`, hence
brick-finite (`|2-silt C_1| < infinity`) by minimality of `A`. Note that the
proof of [Claim 44(3)](2026-11-11-114852-e-finite-socle-derivations-and-stability-wall-coverage.md)
uses only `I <= J` with `J I = 0 = I J`, so it applies verbatim to `I_1`.
Since `A` has infinitely many indecomposable `2`-term presilting objects while
`2-silt C_1` is finite and every `X in 2-psilt A` has `[X] = [X tensor_A C_1]`
lying in some chamber `C_{C_1}(W)` (`W = direct-sum_{r=1}^n W_r in 2-silt C_1`),
pigeonhole gives a fixed `W in 2-silt C_1` with infinitely many `a in Z_{>=0}^n`
admitting an indecomposable rigid lift of `W^(a)` to `K^b(proj A)`. For every
`a in Z_{>=0}^n`, `E`-finiteness of `A` gives a minimal rigid lift of `W^(a)`
([Claim 44(2)](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation)),
so `(R, M, omega) = (End_{K^b(proj C_1)}(W), V_{I_1}(W), omega_W)` is `E`-finite
with infinitely many `a` having `ker(Psi_eps)` local, and `V_{I_1}(W) =
Hom_A(Q_W^(-1), I_1 Q_W^0) ~= Hom_k(e_{i_0} top Q_W^(-1), e_{j_0} top Q_W^0)`
is a single rank-one tensor `R`-bimodule. QED.

---

## 3. Grassmannian elimination of `omega` and one-point extension brick-wall realization

Now let `(R, M, omega)` (over any field `k`) have `M = Hom_k(W^-, W^+)` for
finite-dimensional left `R`-modules `W^+, W^-`, with `c^-_r := dim_k(f_r W^-)`
and `d^-(a) := sum_{r=1}^m c^-_r a_r`.

### Theorem 3 (Grassmannian elimination and `(m+1)`-vertex brick-wall embedding)

1. **Grassmannian elimination of `omega`**: Define the left `R`-module
   `E := W^+ direct-sum W^-` with `x . (w^+, w^-) := (x w^+ + omega(x)(w^-), x w^-)`,
   fitting into `0 -> W^+ -iota-> E -q-> W^- -> 0`. For each `a in Z_{>=0}^m`,
   put `W^+(a) := P_a tensor_R W^+`, `E(a) := P_a tensor_R E`, `W^-(a) := P_a
   tensor_R W^-` (`dim_k W^-(a) = d^-(a)`), and let `U_{W^+}(a) := {L in
   Gr(d^-(a), E(a)) : L intersect W^+(a) = 0}` be the open dense Schubert cell
   transverse to `W^+(a)`. Then `eps |-> L_eps := {(eps(v), v) : v in W^-(a)}`
   is a `G_a`-equivariant isomorphism `V_a(M) ->~ U_{W^+}(a)` (`(g tensor id_E)(L_eps)
   = L_{g * eps}`), with
   ```text
   ker(Psi_{eps, eps'}) = {X in R_{b,a} : (X tensor id_E)(L_eps) <= L_{eps'}}.
   ```
   Over `k = k-bar`, `(R, M, omega)` is `E`-finite if and only if for every
   `a in Z_{>=0}^m`, `G_a` has an open orbit in `Gr(d^-(a), E(a))` AND that open
   orbit meets `U_{W^+}(a)` (equivalently `max_{L in U_{W^+}(a)} dim(G_a . L) =
   d^-(a) dim_k W^+(a)`).
2. **One-point extension realization inside `mod-Gamma`**: Form the basic
   finite-dimensional `(m+1)`-vertex one-point extension algebra
   ```text
   Gamma := [ R   E ]
            [ 0   k ]
   ```
   with primitive idempotents `f_1, ..., f_m, e_inf` (`S_inf = e_inf Gamma =
   (0, k, 0)` simple projective in `mod-Gamma`). For `a in Z_{>=0}^m` and
   `L_eps in U_{W^+}(a)`, define `M_Gamma(a, L_eps) := (P_a, E(a)/L_eps, pi_{L_eps})
   in mod-Gamma`. Then:
   - `M_Gamma(a, L_eps)` has minimal projective resolution `0 -> S_inf^(d^-(a)) ->
     P_R(P_a) -> M_Gamma(a, L_eps) -> 0` in `mod-Gamma` (`pd_Gamma <= 1`,
     `g_Gamma(M_Gamma(a, L_eps)) = (a_1, ..., a_m, -d^-(a))`);
   - `Hom_Gamma(M_Gamma(a, L_eps), M_Gamma(b, L_{eps'})) ~= ker(Psi_{eps, eps'})`,
     `Ext^1_Gamma(M_Gamma(a, L_eps), M_Gamma(b, L_{eps'})) ~= D Hom_Gamma(M_Gamma(b,
     L_{eps'}), tau_Gamma M_Gamma(a, L_eps)) ~= coker(Psi_{eps, eps'})`, and
     `Ext^i_Gamma(M_Gamma(a, L_eps), -) = 0` for all `i >= 2`; in particular,
     `M_Gamma(a, L_eps)` is `tau_Gamma`-rigid in `mod-Gamma` if and only if
     `Psi_eps` is surjective.
3. **Strict brick-wall embedding**: Define `B := (D(W^-), k, phi_B) in mod-Gamma`
   by `phi_B(lambda tensor e) := lambda(q(e))` (`lambda in D(W^-)`, `e in E`).
   Then `End_Gamma(B) ~= k` (`B` is a colocal brick with simple socle `S_inf` of
   multiplicity `1`), every `L_eps in U_{W^+}(a)` satisfies
   ```text
   Hom_Gamma(M_Gamma(a, L_eps), B) = 0 = Ext^1_Gamma(M_Gamma(a, L_eps), B)
                                       = Hom_Gamma(B, tau_Gamma M_Gamma(a, L_eps)),
   ```
   and every real vector `theta_alpha := (alpha_1, ..., alpha_m, -d^-(alpha))`
   with `alpha in R_{>0}^m` lies in the strict stability cone `Theta^circ_Gamma(B)`
   (`B` is strictly `theta_alpha`-stable, hence simple in `W_{theta_alpha}`).

### Proof of Theorem 3

**Part (1).** Associativity of `E` is `omega(x y) = x omega(y) + omega(x) y`, and
`omega(f_r) = 0` gives `f_r E = f_r W^+ direct-sum f_r W^-`. Subspaces `L <=
E(a) = W^+(a) direct-sum W^-(a)` of dimension `d^-(a)` with `L intersect W^+(a)
= 0` are precisely graphs `L_eps = {(eps(v), v) : v in W^-(a)}` of linear maps
`eps : W^-(a) -> W^+(a)`, i.e. elements of `V_a(M)`. For `X in R_{b,a}` and
`v in W^-(a)`, `(X tensor id_E)(eps(v), v) = (X(eps(v)) + omega_{b,a}(X)(v), X(v))`,
which lies in `L_{eps'}` for all `v` if and only if `X(eps(v)) + omega_{b,a}(X)(v)
= eps'(X(v))`, i.e. `Psi_{eps, eps'}(X) = 0`; taking `X = g in G_a` gives
`(g tensor id_E)(L_eps) = L_{g * eps}`. Since `U_{W^+}(a)` is Zariski-open and
dense in `Gr(d^-(a), E(a))`, an orbit in `U_{W^+}(a)` is open in `U_{W^+}(a)` iff
it is open in `Gr(d^-(a), E(a))` and meets `U_{W^+}(a)`.

**Part (2).** For `P_a in proj-R`, `P_R(P_a) = (P_a, E(a), id_{E(a)}) in
proj-Gamma` represents `(X_R, X_inf, phi) |-> Hom_R(P_a, X_R)`, and `(0, L_eps, 0)
~= S_inf^(d^-(a))` lies in `(P_a rad R, E(a)) = P_R(P_a) rad Gamma`, giving the
minimal projective resolution of `M_Gamma(a, L_eps)`. Surjectivity of
`pi_{L_eps} : E(a) ->> E(a)/L_eps` forces every `Gamma`-morphism `(f_R, f_inf) :
M_Gamma(a, L_eps) -> M_Gamma(b, L_{eps'})` to be uniquely determined by `f_R in
R_{b,a}` satisfying `(f_R tensor id_E)(L_eps) <= L_{eps'}`, i.e. `f_R in
ker(Psi_{eps, eps'})`. Applying `Hom_Gamma(-, M_Gamma(b, L_{eps'}))` to the
minimal projective resolution gives `R_{b,a} -> Hom_k(L_eps, E(b)/L_{eps'})`;
under `W^-(a) ->~ L_eps` (`v |-> (eps(v), v)`) and `E(b)/L_{eps'} ->~ W^+(b)`
(`(w^+, w^-) |-> w^+ - eps'(w^-)`), this map is `Psi_{eps, eps'}`. Since
`pd_Gamma M_Gamma <= 1`, Auslander--Reiten duality gives `Ext^1_Gamma(M_Gamma, Y)
~= D Hom_Gamma(Y, tau_Gamma M_Gamma)` with no injective quotient.

**Part (3).** Because `q : E ->> W^-` is left `R`-linear and surjective,
`phi_B` respects `tensor_R` and any `(g_R, mu) in End_Gamma(B)` (`mu in k`)
satisfies `g_R(lambda)(q(e)) = mu lambda(q(e))` for all `e in E`, hence `g_R =
mu id_{D(W^-)}` and `End_Gamma(B) ~= k`. Applying `Hom_Gamma(-, B)` to `0 ->
(0, L_eps, 0) -> P_R(P_a) -> M_Gamma(a, L_eps) -> 0` yields `D(W^-(a)) -> D(L_eps)`
dual to `(id_{P_a} tensor q)|_{L_eps} : L_eps -> W^-(a)`, which is an isomorphism
whenever `L_eps in U_{W^+}(a)` (`L_eps intersect W^+(a) = 0`), giving
`Hom_Gamma(M_Gamma, B) = 0 = Ext^1_Gamma(M_Gamma, B)`. Finally, `dimvec B =
(c^-_1, ..., c^-_m, 1)` satisfies `theta_alpha(B) = 0`. If `Y = (Y_R, Y_inf) <= B`
has `Y_inf = 0`, then `phi_B(Y_R tensor_R E) = 0` forces `Y_R = 0` by
surjectivity of `q`. Thus every proper nonzero submodule `0 != Y < B` has
`Y = (Y_R, k)` with `Y_R < D(W^-)`, so `dim_k(Y_R f_r) <= c^-_r` with strict
inequality for at least one `r`, giving `theta_alpha(Y) = sum_{r=1}^m alpha_r
(dim_k(Y_R f_r) - c^-_r) < 0` for every `alpha in R_{>0}^m`. QED.

---

## Canonical implications

- Adds [Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness)
  to `threads/brick-semibrick-bicompact/CLAIMS.md`, recording the hereditary exact
  realization `E(R, M, omega) <= mod-Lambda(R, M, omega)`, quotient-bimodule
  descent and Dynkin top quiver, global reduction of unrestricted Demonet's
  conjecture to `E`-finite rank-one tensor / Grassmannian orbit systems via a
  `1`-dimensional two-sided-socle ideal `I_1 = k gamma_0`, and the `(m+1)`-vertex
  one-point extension brick-wall realization.
- Updates `LEDGER.md` and `ACTIVE.md` with the new hereditary exact / Grassmannian
  orbit discriminator.
