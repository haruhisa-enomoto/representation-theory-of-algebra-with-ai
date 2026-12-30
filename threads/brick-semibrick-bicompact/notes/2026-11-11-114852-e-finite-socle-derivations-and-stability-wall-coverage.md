# E-finite descent, two-sided-socle rigidity derivations, and stability-wall coverage

Date: 2026-11-11T11:48:52+09:00
Agent: Antigravity
Status: proved/agent; not independently audited or owner-checked

## Summary

This note proves two structural results for the `g`-fan and two-term silting
complexes of an `E`-finite finite-dimensional algebra `A`:

1. **Arbitrary-field descent of `E`-finiteness and exact two-sided-socle
   rigidity derivations (Theorem 1).** Over any field `k`, `E`-finiteness
   descends to every Jasso reduction `B_U`, every idempotent corner `e A e`,
   and every quotient algebra `A/I`, without assuming `k` algebraically closed.
   For any two-sided ideal `I <= rad A` with `C = A/I`, reduction `- tensor_A C`
   sends minimal rigid two-term complexes in `K^b(proj A)` to minimal rigid
   two-term complexes in `K^b(proj C)` with identical `g`-vectors, and when `A`
   is `E`-finite every minimal rigid `W_0 in K^b(proj C)` lifts without
   projective-summand cancellation (`X tensor_A C ~= W_0`). When `I = I_2 =
   {x in A : J x = 0 = x J} <= J = rad A` is the two-sided socle, a lift
   `X_eps = (Q^(-1) --(delta_tilde + eps)--> Q^0)` with `eps in Hom_A(Q^(-1),
   I_2 Q^0)` is rigid in `K^b(proj A)` if and only if a canonical affine
   twisted derivation
   `Psi_eps : End_{K^b(proj C)}(W_0) -> Hom_{A/J}(top Q^(-1), I_2 tensor_{A/J} top Q^0)`
   is surjective. In the rigid case, `End_{K^b(proj A)}(X_eps) ->
   End_{K^b(proj C)}(W_0)` has square-zero kernel and image `ker(Psi_eps)`, so
   summand counts and indecomposability of `X_eps` are governed by the unital
   subalgebra `ker(Psi_eps)`, and `dim_k End_{K^b(proj C)}(W_0) - dim_k
   ker(Psi_eps) = sum_{i,j} c_i b_j dim_k(e_i I_2 e_j)`. Over `k = k-bar`, this
   gives a simultaneous `(rank A, dim_k A)`-minimal counterexample reduction
   for `BT2 ==> Demonet`.
2. **Stability-wall coverage and rank-three wall inclusion (Theorem 2).** Over
   any field `k`, if `A` is `E`-finite and `B in brick A` has nonempty strict
   real stability cone `S^circ(B)`, every `V in 2-psilt A` with `C^+(V)
   intersect S^circ(B) != empty` has Bongartz completion `T` whose positive
   semibrick is `{B} union S'_T` for a finite semibrick `S'_T <= B^perp
   intersect ^perp B`. Whenever `B^perp intersect ^perp B` contains only
   finitely many bricks, only finitely many `V in 2-psilt A` meet `S^circ(B)`
   and the entire semistability wall `Theta_B = cl(S^circ(B))` lies in
   `Sigma(A)`. Over `k = k-bar` in rank three under `U(A)` (in particular under
   `P(A)`), `Wall(A) <= Sigma(A)`, so every missing direction `theta in S^2 \
   Sigma(A)` satisfies `W_theta = 0` (`T-bar_theta = T_theta` and
   `F-bar_theta = F_theta`).

Conventions: all modules are finite-dimensional left modules unless stated
otherwise. Let `A` be a basic finite-dimensional `k`-algebra with complete
primitive orthogonal idempotents `e_1, ..., e_n`, `P_i = A e_i`, `S_i = top P_i`,
and `J = rad A`. For `X = (X^(-1) -> X^0) in K^b(proj A)`, write `[X] = [X^0] -
[X^(-1)] in K_0(proj A)` and `Sigma(A) = union_{T in 2-silt A} C_A(T)`. An
algebra `A` is `E`-finite if `K_0(proj A) <= Sigma(A)` (hence `K_0(proj A)_Q <=
Sigma(A)` by positive scaling).

---

## 1. Arbitrary-field descent of E-finiteness and two-sided-socle derivations

**Theorem 1.** *Let `A` be a basic finite-dimensional algebra over an arbitrary
field `k`.*

1. *(Descent to Jasso reductions, corners, and quotients.) If `A` is `E`-finite,
   then so are:*
   - *every Jasso reduction `B_U` for `U in 2-psilt A`;*
   - *every idempotent corner `e A e` for an idempotent `e in A`;*
   - *every quotient algebra `A/I` for a two-sided ideal `I <= A`.*
2. *(Zero-cancellation lifting modulo radical ideals.) Let `I <= J = rad A` be
   a two-sided ideal and `C = A/I`, identifying `K_0(proj A) = K_0(proj C)` via
   `[A e_i] |-> [C e-bar_i]`. Base change `- tensor_A C : K^b(proj A) ->
   K^b(proj C)` sends minimal rigid two-term complexes to minimal rigid
   two-term complexes with the same `g`-vector, so for each `T in 2-silt A`
   there is a unique `W_T in 2-silt C` with `C_A(T) <= C_C(W_T)`. When `A` is
   `E`-finite, for every minimal rigid two-term complex `W_0 in K^b(proj C)`
   the unique minimal rigid `X in K^b(proj A)` with `[X] = [W_0]` satisfies
   `X tensor_A C ~= W_0` as minimal chain complexes.*
3. *(Exact twisted-derivation criterion across the two-sided socle.) Let
   `I_2 = {x in A : J x = 0 = x J}` and assume `I_2 <= J` (which holds whenever
   `A` has no semisimple algebra direct summand). Put `C = A/I_2`. Fix a
   minimal rigid two-term complex `W_0 = (Q-bar^(-1) --delta_0--> Q-bar^0)` in
   `K^b(proj C)` and a minimal projective lift `W-tilde_0 = (Q^(-1)
   --delta-tilde_0--> Q^0)` over `A`. Put*
   ```text
   V(W_0) = Hom_A(Q^(-1), I_2 Q^0) ~= Hom_{A/J}(top Q^(-1), I_2 tensor_{A/J} top Q^0).
   ```
   *Then:*
   - *(a) Every homotopy class `[f-bar] = [alpha-bar, beta-bar] in
     End_{K^b(proj C)}(W_0)` induces well-defined `A/J`-linear endomorphisms
     `alpha-bar_top in End_{A/J}(top Q^(-1))` and `beta-bar_top in
     End_{A/J}(top Q^0)`, giving a unital algebra homomorphism `rho_top`, and a
     well-defined `k`-linear map `omega : End_{K^b(proj C)}(W_0) -> V(W_0)`,
     `omega([alpha-bar, beta-bar]) = beta delta-tilde_0 - delta-tilde_0 alpha`
     for any `A`-projective lifts `(alpha, beta)` of `(alpha-bar, beta-bar)`.*
   - *(b) For `eps in V(W_0)`, the perturbed complex `X_eps = (Q^(-1)
     --(delta-tilde_0 + eps)--> Q^0)` is rigid in `K^b(proj A)` if and only if
     the affine twisted derivation*
     ```text
     Psi_eps : End_{K^b(proj C)}(W_0) -> V(W_0),
     Psi_eps([alpha-bar, beta-bar]) = omega([alpha-bar, beta-bar]) + beta-bar_top eps - eps alpha-bar_top
     ```
     *is surjective.*
   - *(c) Whenever `X_eps` is rigid, `ker(Psi_eps)` is a unital subalgebra of
     `End_{K^b(proj C)}(W_0)`, and the reduction homomorphism `pi_A :
     End_{K^b(proj A)}(X_eps) -> End_{K^b(proj C)}(W_0)` has image
     `ker(Psi_eps)` and two-sided kernel satisfying `(ker pi_A)^2 = 0`. In
     particular, idempotents lift uniquely modulo `ker pi_A` up to conjugacy,
     `X_eps` is indecomposable in `K^b(proj A)` if and only if `ker(Psi_eps)`
     is local, and writing `Q^0 = direct-sum_j P_j^(b_j)` and `Q^(-1) =
     direct-sum_i P_i^(c_i)` (`min(b_i, c_i) = 0`),*
     ```text
     dim_k End_{K^b(proj C)}(W_0) - dim_k ker(Psi_eps) = sum_{i,j=1}^n c_i b_j dim_k(e_i I_2 e_j).
     ```
     *When `W_0 != 0` and `A` is `E`-finite, `1 in ker(Psi_eps)` gives*
     ```text
     dim_k End_{K^b(proj C)}(W_0) - 1 >= sum_{i,j=1}^n c_i b_j dim_k(e_i I_2 e_j).
     ```
4. *(Minimal counterexample reduction for `BT2 ==> Demonet`.) Over `k = k-bar`
   of arbitrary characteristic, assume the second brick Brauer--Thrall
   conjecture holds for all finite-dimensional `k`-algebras. If Demonet's
   conjecture fails over `k`, a counterexample `A` chosen lexicographically
   minimal for `(rank A, dim_k A)` is basic, connected, and nonsemisimple with
   `rank A >= 3`, fails brick-discreteness, has only finitely many unfaithful
   bricks, and has every proper Jasso reduction `B_U` (`U != 0`), every proper
   idempotent corner `e A e`, and every nonzero proper quotient `A/I`
   brick-finite.*

*Proof.*
**Part (2) and quotient/corner/Jasso descent in Part (1).**
First let `I <= J` and `C = A/I`. For a minimal two-term complex `Y = (P^(-1)
--d--> P^0)` in `K^b(proj A)`, we have `im(d) <= J P^0`, so `Y-bar = Y tensor_A
C = (P-bar^(-1) --d-bar--> P-bar^0)` satisfies `im(d-bar) <= (J/I) P-bar^0 =
(rad C) P-bar^0` and is minimal in `K^b(proj C)` with `[Y-bar] = [Y]`. Assume
`Y` is rigid in `K^b(proj A)`. Given any `C`-linear map `phi-bar : P-bar^(-1) ->
P-bar^0` (a chain map `Y-bar -> Y-bar[1]`), projectivity of `P^(-1)` over `A`
and surjectivity of `P^0 ->> P^0 / I P^0 = P-bar^0` give an `A`-linear lift
`phi : P^(-1) -> P^0`. Rigidity of `Y` provides `alpha in End_A(P^(-1))` and
`beta in End_A(P^0)` with `phi = beta d + d alpha`; reducing modulo `I` gives
`phi-bar = beta-bar d-bar + d-bar alpha-bar`, proving `Hom_{K^b(proj C)}(Y-bar,
Y-bar[1]) = 0`. Thus `E`-finiteness of `A` immediately implies `E`-finiteness
of `C`.

For `T = direct-sum_{k=1}^n T_k in 2-silt A`, `T-bar = T tensor_A C` is rigid in
`K^b(proj C)` and the `g`-vectors `[T_1], ..., [T_n]` span `K_0(proj C)_R`.
Decomposing `T-bar` into indecomposables in `K^b(proj C)` gives a basic rigid
object `W_T` whose indecomposable summands have `R`-span containing `[T_1],
..., [T_n]`, hence of rank `n`; by Adachi--Iyama--Reiten
Theorem 3.2 / Proposition 3.3 (`|W_T| <= n` with equality iff `W_T in 2-silt C`),
`W_T in 2-silt C` and each `[T_k] = [T-bar_k]` is a nonnegative integral linear
combination of the rays of `C_C(W_T)`. Thus `C_A(T) <= C_C(W_T)`, and `W_T` is
unique because `int C_A(T)` meets `int C_C(W_T)` and chambers of `2-silt C` are
disjoint (Asai, arXiv:1905.02180v2,
Theorem 3.11 / `Thm_chamber_cone`, valid over any field `k`).

Now assume `A` is `E`-finite and let `W_0 in K^b(proj C)` be minimal rigid. Let
`X in K^b(proj A)` be the minimal rigid two-term complex with `[X] = [W_0]`.
Then `X tensor_A C` is minimal rigid in `K^b(proj C)` with `[X tensor_A C] =
[X] = [W_0]`. Since minimal rigid two-term complexes in `K^b(proj C)` are
determined up to homotopy equivalence by their `g`-vectors (AIR Theorem 5.5,
over any field `k`), and homotopy equivalences between minimal bounded
projective complexes are chain isomorphisms, `X tensor_A C ~= W_0` as chain
complexes. This proves Part (2).

For Jasso reduction in Part (1), fix `U in 2-psilt A`, let `T = T_1 direct-sum
... direct-sum T_m direct-sum U in 2-silt A` be its Bongartz completion, and put
`B = B_U = End_{K^b(proj A)}(T) / <e_U>` (adjusting module side via `A^op` to
match Asai, arXiv:1905.02180v2, Propositions 3.15--3.16 and Lemmas 3.17--3.18 /
`Lem_N_U_open`, `Lem_p(N_U)`, Theorem 3.19, all over an arbitrary field `k`).
Let `X_1, ..., X_m` be the simple objects of `W_U` corresponding to `T_1, ...,
T_m`, with `d_i = dim_k End_A(X_i)`. Under Asai's linear projection
`pi : K_0(proj A)_R -> K_0(proj B)_R`, `pi(theta) = sum_{i=1}^m (theta(X_i)/d_i)
[P^B_i]`, the duality `([T_j])(X_i) = delta_{ij} d_i` (line 2211 of
`chamber_structure_arXiv2.tex`) gives `pi([T_i]) = [P^B_i]` for `1 <= i <= m`
and `pi([U_r]) = 0` for every summand `U_r` of `U`. Let `eta_U = sum_r [U_r] in
C^+(U) intersect K_0(proj A)` (`eta_U = 0` when `U = 0`). Given any integral
vector `sigma-bar = sum_{i=1}^m c_i [P^B_i] in K_0(proj B)`, set `sigma-tilde =
sum_{i=1}^m c_i [T_i] in K_0(proj A)`. Because `N_U` is an open cone in
`K_0(proj A)_R` containing `C^+(U)` (`Lem_N_U_open`), `eta_U + (1/M) sigma-tilde
in N_U` for an integer `M >= 1` sufficiently large (`M = 1` if `U = 0`, where
`N_0 = K_0(proj A)_R`), hence `sigma_M := sigma-tilde + M eta_U in N_U intersect
K_0(proj A)`. By `E`-finiteness of `A`, `sigma_M in C_A^+(V)` for some `V in
2-psilt A`. Since `sigma_M in N_U intersect C_A^+(V)`, we have `T_U <= T_V <=
T-bar_V <= T-bar_U`, so `U in add V` by `Lem_two_Bongartz_inj(3)`. Asai's
reduction theorem (`Theorem 3.19` / line 2681 of `chamber_structure_arXiv2.tex`)
gives `sigma-bar = pi(sigma_M) in C_B^+(red(V)) <= Sigma(B)`. Thus `B = B_U` is
`E`-finite.

For an idempotent `e = sum_{i in S} e_i`, let `sigma` be any integral vector in
`K_0(proj e A e)`, identified with the coordinate subspace of `K_0(proj A)`
supported on `S`. By `E`-finiteness of `A`, `sigma = [Y]` for a minimal rigid
`Y = (Y^(-1) --d--> Y^0) in K^b(proj A)`. By AIR Proposition 3.3, `add(Y^0)
intersect add(Y^(-1)) = 0`, so `[Y]` being supported on `S` forces `Y^0, Y^(-1)
in add(A e)`. The equivalence `e(-) : add(A e) -> proj(e A e)` is exact on split
triangles and preserves `K^b`-morphisms identically, so `e Y` is rigid in
`K^b(proj e A e)` with `[e Y] = sigma`.

For an arbitrary two-sided ideal `I <= A`, the image `(I + J)/J` in the
semisimple algebra `A/J = product_{i=1}^n (e_i A e_i / e_i J e_i)` is generated
by the central idempotent `e-bar = sum_{i in S} e-bar_i` where `S = {i : e_i in
I + J}`. Since `e_i A e_i` is local, `e_i in I + J` implies `e_i = x_i + r_i`
with `x_i in e_i I e_i` and `r_i in e_i J e_i`; then `x_i = e_i - r_i` is a unit
in `e_i A e_i`, so `e_i in I`. Put `e = sum_{i in S} e_i in I`. Then `A e A <=
I` and `I / A e A <= rad(A / A e A)`. Moreover, `A / A e A ~= B_{A e}` is the
Jasso reduction at `U = A e` (with Bongartz completion `T = A`, since `T-bar_A =
mod A = T-bar_{A e}`), hence is `E`-finite by Jasso descent; then `(A / A e A) /
(I / A e A) ~= A/I` is `E`-finite by the radical-ideal case proved above. This
completes Part (1).

**Part (3).** Assume `I_2 = {x in A : J x = 0 = x J} <= J` and `C = A/I_2`. For
each `j`, `I_2 P_j = I_2 (k e_j + J e_j)`... over an arbitrary field `k`, `P_j =
A e_j` satisfies `I_2 P_j = I_2 A e_j = I_2 e_j` because `I_2` is a two-sided
ideal, and `J (I_2 e_j) = 0`, so `I_2 Q^0` is annihilated on the left by `J`.
Consequently every `A`-linear map `eps : Q^(-1) -> I_2 Q^0` vanishes on
`J Q^(-1)`, identifying `V(W_0) = Hom_A(Q^(-1), I_2 Q^0)` canonically with
`Hom_{A/J}(top Q^(-1), I_2 Q^0) = Hom_{A/J}(top Q^(-1), I_2 tensor_{A/J} top Q^0)`.

For any `A`-linear maps `beta : P_j -> P_k` (right multiplication by `u in
e_j A e_k`) and `alpha : P_l -> P_m` (right multiplication by `v in e_l A e_m`):
- if `u in e_j J e_k` (equivalently `beta_top = 0`), then for every `z in I_2 P_j
  = I_2 e_j`, `beta(z) = z u in I_2 J = 0`; hence `beta|_{I_2 Q^0}` depends only
  on `beta_top in End_{A/J}(top Q^0)`;
- if `v in e_l J e_m` (equivalently `alpha_top = 0`), then `im(alpha) <= J P_m`,
  so for any `eps in V(W_0)`, `eps alpha = 0` because `J (I_2 Q^0) = 0`; hence
  `eps alpha` depends only on `alpha_top in End_{A/J}(top Q^(-1))`.

Now let `[f-bar] = [alpha-bar, beta-bar] in End_{K^b(proj C)}(W_0)`. Because
`im(delta_0) <= (rad C) Q-bar^0`, null-homotopic chain maps `(h-bar delta_0,
delta_0 h-bar)` induce zero on `top Q-bar^(-1)` and `top Q-bar^0`, so
`(alpha-bar_top, beta-bar_top)` is well-defined on `End_{K^b(proj C)}(W_0)` and
defines a unital algebra homomorphism `rho_top`. Choose `A`-linear lifts
`alpha : Q^(-1) -> Q^(-1)` and `beta : Q^0 -> Q^0` of `alpha-bar` and
`beta-bar`. Since `beta-bar delta_0 = delta_0 alpha-bar` in `Hom_C(Q-bar^(-1),
Q-bar^0)`, we have `beta delta-tilde_0 - delta-tilde_0 alpha in Hom_A(Q^(-1),
I_2 Q^0) = V(W_0)`. Changing `(alpha, beta)` by `(alpha_0, beta_0) in
Hom_A(Q^(-1), I_2 Q^(-1)) direct-sum Hom_A(Q^0, I_2 Q^0)` adds `beta_0
delta-tilde_0 - delta-tilde_0 alpha_0`: here `im(delta-tilde_0) <= J Q^0` and
`J(I_2 Q^0) = 0` give `beta_0 delta-tilde_0 = 0`, while `im(alpha_0) <= I_2
Q^(-1)` and `delta-tilde_0(I_2 Q^(-1)) <= I_2 delta-tilde_0(Q^(-1)) <= I_2 J Q^0
= 0` give `delta-tilde_0 alpha_0 = 0`. Changing `(alpha-bar, beta-bar)` by a
null-homotopic map `(h-bar delta_0, delta_0 h-bar)` allows the lift `(h
delta-tilde_0, delta-tilde_0 h)` for a lift `h : Q^0 -> Q^(-1)` of `h-bar`,
which gives `delta-tilde_0 h delta-tilde_0 - delta-tilde_0 h delta-tilde_0 = 0`.
Thus `omega([f-bar]) := beta delta-tilde_0 - delta-tilde_0 alpha in V(W_0)` is
well-defined, proving (a).

For (b), fix `eps in V(W_0)` and set `d_eps = delta-tilde_0 + eps`. Notice that
`im(eps) <= I_2 Q^0 <= J Q^0`, so `d_eps` still lifts `delta_0` and satisfies
`beta_0 d_eps = 0 = d_eps alpha_0` for `(alpha_0, beta_0) in Hom_A(Q^(-1), I_2
Q^(-1)) direct-sum Hom_A(Q^0, I_2 Q^0)`. The complex `X_eps` is rigid in
`K^b(proj A)` if and only if the homotopy map
```text
Phi_eps : End_A(Q^(-1)) direct-sum End_A(Q^0) -> Hom_A(Q^(-1), Q^0),
(alpha, beta) |-> beta d_eps - d_eps alpha
```
is surjective. Projectivity of `Q^(-1)` yields the exact sequence
```text
0 -> V(W_0) -> Hom_A(Q^(-1), Q^0) --pi--> Hom_C(Q-bar^(-1), Q-bar^0) -> 0,
```
and `pi(Phi_eps(alpha, beta)) = beta-bar delta_0 - delta_0 alpha-bar =
Phi-bar(alpha-bar, beta-bar)`. Because `W_0` is rigid over `C` and `(alpha,
beta) |-> (alpha-bar, beta-bar)` is surjective, `pi compose Phi_eps` is already
surjective, with kernel `K := {(alpha, beta) : (alpha-bar, beta-bar) in
End_{C-Ch}(W_0)}`. Hence `Phi_eps` is surjective if and only if `Phi_eps(K) =
V(W_0)`. Every `(alpha, beta) in K` satisfies
```text
Phi_eps(alpha, beta) = (beta delta-tilde_0 - delta-tilde_0 alpha) + (beta eps - eps alpha)
                     = omega([alpha-bar, beta-bar]) + beta-bar_top eps - eps alpha-bar_top
                     = Psi_eps([alpha-bar, beta-bar]),
```
because `Phi_eps` vanishes on `Hom_A(Q^(-1), I_2 Q^(-1)) direct-sum Hom_A(Q^0,
I_2 Q^0)` and on `(h d_eps, d_eps h)`. Thus `Phi_eps(K) = im(Psi_eps)`, so
`X_eps` is rigid if and only if `Psi_eps` is surjective.

For (c), a pair `(alpha, beta) in End_A(Q^(-1)) direct-sum End_A(Q^0)` belongs
to `End_{A-Ch}(X_eps)` if and only if `(alpha, beta) in K` and `Phi_eps(alpha,
beta) = 0`, i.e. `[alpha-bar, beta-bar] in ker(Psi_eps)`. Hence the image of
`pi_A : End_{K^b(proj A)}(X_eps) -> End_{K^b(proj C)}(W_0)` is precisely
`ker(Psi_eps)` (which is therefore a unital subalgebra; directly, `Psi_eps([f]
[g]) = beta(f)_top Psi_eps([g]) + Psi_eps([f]) alpha(g)_top`). If `[alpha, beta]
in ker(pi_A)`, then `(alpha-bar, beta-bar) = (h-bar delta_0, delta_0 h-bar)` for
some `h-bar : Q-bar^0 -> Q-bar^(-1)`. Lifting `h-bar` to `h : Q^0 -> Q^(-1)`
and subtracting the `A`-null-homotopic chain map `(h d_eps, d_eps h)` represents
`[alpha, beta]` by `(alpha_0, beta_0) in Hom_A(Q^(-1), I_2 Q^(-1)) direct-sum
Hom_A(Q^0, I_2 Q^0)`. For any two such representatives `(alpha_0, beta_0)` and
`(alpha'_0, beta'_0)`, `im(alpha'_0) <= I_2 Q^(-1) <= J Q^(-1)` and `alpha_0`
vanishes on `J Q^(-1)` (since `J (I_2 Q^(-1)) = 0`), so `alpha_0 alpha'_0 = 0`
and similarly `beta_0 beta'_0 = 0`. Thus `(ker pi_A)^2 = 0`. Standard
idempotent lifting modulo a square-zero ideal identifies the primitive
idempotent decompositions of `End_{K^b(proj A)}(X_eps)` and `im(pi_A) =
ker(Psi_eps)`. Finally, for `i, j in {1, ..., n}`, `I_2 P_j = I_2 e_j =
direct-sum_{l=1}^n e_l I_2 e_j` is semisimple, and `Hom_A(P_i, I_2 P_j) ~= e_i
(I_2 P_j) = e_i I_2 e_j`, so `dim_k V(W_0) = sum_{i,j=1}^n c_i b_j dim_k(e_i I_2
e_j)`. Rank-nullity on the surjective linear map `Psi_eps` gives the stated
codimension equality, and `1 != 0` in `ker(Psi_eps)` when `W_0 != 0` gives the
inequality under `E`-finiteness (using Part (2) to realize `[W_0]` by some
rigid `X_eps`).

**Part (4).** Assume `k = k-bar` and global `BT2`, and let `A` be a
counterexample to Demonet (`EF(A)` holds, `BF(A)` fails) minimizing `(rank A,
dim_k A)` lexicographically. Morita invariance of `EF` and `BF` makes `A` basic;
block decomposition makes `A` connected and nonsemisimple, and [Claim 1](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples)
gives `rank A >= 3`. By global `BT2`, `A` cannot be brick-discrete. Every proper
Jasso reduction `B_U` (`U != 0`) and proper corner `e A e` has strictly smaller
rank, while every nonzero proper quotient `A/I` (`I != 0`) has `rank(A/I) <=
rank A` and `dim_k(A/I) < dim_k A`; by Part (1) all of them are `E`-finite and
strictly smaller in `(rank, dim_k)`, hence brick-finite. Finally, since `A` is
brick-infinite with all proper quotients brick-finite, [Claim 15](../CLAIMS.md#15-stable-families-from-brick-finite-annihilator-quotients)
implies that if `A` had infinitely many unfaithful bricks, it would admit an
infinite fixed-dimension brick family stable for a single integral weight,
contradicting `EF(A)` by [brick-conjectures:5](../../brick-conjectures/CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family).
Hence only finitely many bricks of `A` are unfaithful. QED.

---

## 2. Stability-wall coverage and rank-three wall inclusion

For any finite-dimensional module `M in mod A` over an arbitrary field `k`, put
```text
H_M     = {eta in K_0(proj A)_R : eta(dimvec M) = 0},
Theta_M = {eta in H_M : eta(dimvec L) <= 0 for all submodules L <= M},
S^circ(M) = {eta in H_M : eta(dimvec L) < 0 for all nonzero proper submodules 0 != L < M},
Wall(A) = union_{M in mod A \ {0}} Theta_M.
```

**Theorem 2.** *Let `A` be an `E`-finite finite-dimensional algebra over an
arbitrary field `k`, with `n` simple classes.*

1. *Let `B in brick A` satisfy `S^circ(B) != empty`. Then `S^circ(B)` is a
   nonempty open rational polyhedral cone in the hyperplane `H_B` whose closure
   in `K_0(proj A)_R` is `Theta_B`. For every `V in 2-psilt A` with `C^+(V)
   intersect S^circ(B) != empty`, the Bongartz completion `T in 2-silt A` of `V`
   has corresponding two-term simple-minded collection `X_T` satisfying `B in
   X_T intersect mod A`, so `X_T intersect mod A = {B} disjoint-union S'_T` for
   a finite semibrick `S'_T <= B^perp intersect ^perp B`.*
2. *Consequently, if `S^circ(B) != empty` and `B^perp intersect ^perp B`
   contains only finitely many isomorphism classes of bricks, then `{V in
   2-psilt A : C^+(V) intersect S^circ(B) != empty}` is finite and*
   ```text
   Theta_B = cl(S^circ(B)) <= union_{V : C^+(V) intersect S^circ(B) != empty} C_A(V) <= Sigma(A).
   ```
3. *Assume `k = k-bar`, `n = 3`, and `U(A)` holds (in particular this holds
   whenever `P(A)` holds). Then `Wall(A) <= Sigma(A)`, and every missing
   direction `theta in S^2 \ Sigma(A)` lies in `cl(Wall(A)) \ Wall(A)` and
   satisfies `W_theta = 0`, `T-bar_theta = T_theta`, and `F-bar_theta =
   F_theta`.*

*Proof.*
**(1)** Since `B` has finite length, `{dimvec L : 0 != L < B}` is a finite
subset of `K_0(mod A)`. Thus `S^circ(B)` is cut out inside the rational
hyperplane `H_B` by finitely many strict rational linear inequalities, so when
nonempty it is an open rational polyhedral cone in `H_B`. Clearly `cl(S^circ(B))
<= Theta_B`; conversely, fixing `eta_0 in S^circ(B)`, for every `eta in Theta_B`
and `t in 0, 1)` we have `((1 - t) eta_0 + t eta)(dimvec L) < 0` for all `0 !=
L < B`, so `(1 - t) eta_0 + t eta in S^circ(B)` and letting `t -> 1` gives
`Theta_B = cl(S^circ(B))`.

Now let `V in 2-psilt A` and choose `eta in C^+(V) intersect S^circ(B)`. By
Yurikusa's theorem ([Asai, arXiv:1905.02180v2,
Proposition 3.2 / `Prop_Yurikusa`), `W_V = W_eta`. Since `eta in S^circ(B)`, `B`
belongs to `W_eta` and no nonzero proper `A`-submodule `L < B` satisfies
`eta(dimvec L) = 0`, so `B` has no nonzero proper subobject in the abelian
category `W_eta = W_V`; that is, `B` is simple in `W_V`. Let `T in 2-silt A` be
the Bongartz completion of `V` and `X_T in 2-smc A` the corresponding two-term
simple-minded collection. By `Prop_Jasso_wide` (Asai, arXiv:1905.02180v2,
Proposition 3.15, lines 2460--2465), the simple objects of `W_V` form a subset
of `X_T intersect mod A`. Hence `B in X_T intersect mod A`. Because `S_T := X_T
intersect mod A` is a finite semibrick, `S'_T := S_T \ {B}` is a finite
semibrick contained in `B^perp intersect ^perp B`.

**(2)** Suppose `B^perp intersect ^perp B` contains only finitely many brick
isomorphism classes. Then there are only finitely many possibilities for the
finite subset `S'_T`, hence only finitely many possibilities for `S_T = {B}
disjoint-union S'_T in fL-sbrick A`. By Asai's bijection `2-silt A -> fL-sbrick
A` (`Prop_smc_sbrick`, line 2175 of `chamber_structure_arXiv2.tex`), there are
only finitely many Bongartz completions `T`, and since each basic `T` has at
most `2^n` basic direct summands `V`, the set `V_B := {V in 2-psilt A : C^+(V)
intersect S^circ(B) != empty}` is finite.

Because `S^circ(B)` is a nonempty open cone in the rational subspace `H_B`,
`S^circ(B) intersect K_0(proj A)_Q` is dense in `cl(S^circ(B)) = Theta_B`. By
`E`-finiteness of `A`, every `q in S^circ(B) intersect K_0(proj A)_Q` belongs to
`Sigma(A) = disjoint-union_{V in 2-psilt A} C^+(V)`, hence to `C^+(V) <= C_A(V)`
for some `V in V_B`. Since `union_{V in V_B} C_A(V)` is a finite union of closed
cones containing `S^circ(B) intersect K_0(proj A)_Q`, it contains `cl(S^circ(B))
= Theta_B`.

**(3)** Assume `k = k-bar`, `n = 3`, and `U(A)`. By [Claim 24](../CLAIMS.md#24-finite-size-semibrick-uniqueness-descends-to-quotients-and-corners)
and [brick-conjectures:5](../../brick-conjectures/CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family),
`A` is brick-discrete, hence `E`-finite. Let `theta in Wall(A)`. If `theta = 0`,
`0 in Sigma(A)`. If `theta != 0`, `theta in Theta_M` for some `M != 0`, so `M in
W_theta != 0`. Because `W_theta` is an abelian length category, `M` has a simple
subquotient `B` in `W_theta`. Every simple object `B` of `W_theta` is a brick in
`mod A`, and if `0 != L < B` had `theta(dimvec L) = 0`, then `L <= B in
F-bar_theta` would give `L in W_theta` and `B/L in W_theta`, contradicting
simplicity of `B` in `W_theta`; hence `theta in S^circ(B) != empty`. In
particular `{B}` is two-sided finite (`T(B)` and `F(B)` are functorially finite
by rational points in `S^circ(B)` and Yurikusa's theorem).
- If `B = S_i` is an ordinary simple, `B^perp intersect ^perp B = mod(A / A e_i A)`
  has rank `2` and satisfies `U(A / A e_i A)` by Claim 24, so it is brick-finite
  by [Claim 1](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples).
- If `B` is nonsimple, `{B}` is a two-sided finite semibrick of size `1 = n - 2`
  containing a nonsimple member, so `B^perp intersect ^perp B` contains only
  finitely many bricks by [Claim 30](../CLAIMS.md#30-left-finite-semibricks-have-hom-perpendicular-models-in-smaller-algebras).

In both cases Part (2) yields `theta in Theta_B <= Sigma(A)`. Thus `Wall(A) <=
Sigma(A)` (note `P(A) ==> U(A)` by [Claim 32](../CLAIMS.md#32-the-all-wide-approximation-property-passes-to-quotients-corners-and-wide-module-categories)).
Since `coprod_{T in 2-silt A} C^+(T) = K_0(proj A)_R \ cl(Wall(A))` (`Thm_chamber_cone`),
every `theta in S^2 \ Sigma(A)` belongs to `cl(Wall(A)) \ Wall(A)` and therefore
satisfies `W_theta = 0`, equivalently `T-bar_theta = T_theta` and `F-bar_theta =
F_theta`. QED.

---

## Canonical implications

1. Upgrade [Claim 4](../CLAIMS.md#4-rational-planes-with-a-nonnegative-direction-are-finitely-covered)
   with the stability-wall coverage criterion (`Theta_B <= Sigma(A)` whenever
   `S^circ(B) != empty` and `B^perp intersect ^perp B` is brick-finite) and the
   rank-three `U(A)` consequence `Wall(A) <= Sigma(A)` (`W_theta = 0` on
   `S^2 \ Sigma(A)`).
2. Add Claim 44 in [CLAIMS.md](../CLAIMS.md) recording arbitrary-field descent
   of `E`-finiteness to Jasso reductions, corners, and quotients,
   zero-cancellation lifting modulo radical ideals, the exact two-sided-socle
   twisted-derivation rigidity criterion `Psi_eps`, and the `(rank A, dim_k A)`-minimal
   counterexample reduction for `BT2 ==> Demonet`.
3. Update [ACTIVE.md](../ACTIVE.md) and [LEDGER.md](../LEDGER.md). All seven
   full-scope conjectures remain open. No computation or `data/` file was
   produced.
