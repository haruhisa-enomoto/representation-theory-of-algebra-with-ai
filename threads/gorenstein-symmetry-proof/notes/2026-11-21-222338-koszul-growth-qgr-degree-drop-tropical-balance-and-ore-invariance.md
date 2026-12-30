# Koszul growth, qgr(Gamma) degree-drop, tropical shift-balance, Ore invariance, and matrix idealizers

Date: 2026-11-21T22:23:38+09:00
Agent: Antigravity (synthesizing and independently verifying DeepInvestigator run)
Status: proved/agent, without independent audit or owner check.

This note develops the Koszul / graded-algebra framework of
[claim 91](2026-11-21-194547-ext-dg-algebra-koszul-duality-and-connected-graded-symmetry.md)
for multi-vertex (`s >= 2`) finite-dimensional Koszul algebras
`A = bigoplus_{i=0}^d A_i` (`A_0 = S = k^s`, `A_d != 0`) with Koszul dual
`Gamma = A^! = Ext^*_{right-A}(S_A, S_A)` (`gr.gl.dim Gamma = d`), Hilbert
matrix `H_A(t) = sum_{i=0}^d M_i t^i` where `(M_i)_{wv} = dim_k(e_w A_i e_v)`,
and characteristic polynomial `p(t) = det H_A(-t)`. Note that
`H_Gamma(t) = (H_A(-t)^T)^{-1}` has entries `(H_Gamma(t))_{vw} = sum_{r >= 0} dim_k(e_v Gamma_r e_w) t^r`.

## 1. Growth and right-Noetherian cyclotomic forcing

**Proposition 1 (Growth lower bound and cyclotomic forcing).** *Let `A` be a
split basic finite-dimensional Koszul algebra over a field `k` with Koszul dual
`Gamma = A^!`, `id(_A A) < infinity`, and `id(A_A) = infinity`. Then:*

1. *`dim_k Gamma_r -> infinity` as `r -> infinity`, and `GKdim(Gamma) >= 2`.*
2. *If `Gamma` is right Noetherian, then `p(t) = det H_A(-t)` is a product of
   cyclotomic polynomials (in particular all its complex roots lie on the unit
   circle `|t| = 1`), `p(t)` is palindromic up to sign, `(1 - t)^2` divides
   `p(t)`, and `2 <= GKdim(Gamma) <= ord_{t=1} p(t)`.*

*Proof.* (1) By
[claim 80](2026-11-18-084145-the-third-socle-layer-and-regular-ext.md) (after
extending scalars if needed via Claim 39), `id(_A A) < infinity` and
`id(A_A) = infinity` force `dim_k Ext^p_{right-A}(S_A, S_A) = dim_k Gamma_p`
to be unbounded as `p -> infinity`. Since `sum_{v,w} (H_Gamma(t))_{vw}` is a
nonnegative rational power series (`H_Gamma(t) = (H_A(-t)^T)^{-1}`), its
coefficients are unbounded if and only if either its radius of convergence is
`< 1` (exponential growth) or its maximal pole order on `|t| = 1` is `>= 2`;
in either case `GKdim(Gamma) >= 2` (independently confirmed by Bergman's Gap
Theorem).

(2) Since `Gamma` is right Noetherian and locally finite with `Gamma_0 = k^s`,
the connected graded subalgebra `R = k + Gamma_{>=1}` is right Noetherian
(being a finite-codimension subalgebra of `Gamma` sharing `Gamma_{>=1}`). By
Stephenson-Zhang (1997, *Proc. AMS* 125(6), 1593-1605), a right-Noetherian
locally finite `N`-graded algebra has no free subalgebra of rank 2 and
subexponential growth, so `H_Gamma(t) = (H_A(-t)^T)^{-1}` has radius of
convergence `>= 1`. Hence every complex root `alpha` of `p(t) = det H_A(-t)`
satisfies `|alpha| >= 1`. On the other hand, under `id(_A A) < infinity`, the
graded Euler matrix `E_R(t) = (H_A(t)^T)^{-1} H_A(t^{-1})` is a Laurent
polynomial matrix (recording the finite graded projective resolution of
`DA_A`), so `det E_R(t) = p(-t^{-1}) / p(-t)` is a nonzero Laurent polynomial.
Since every root of `p(-t)` has modulus `>= 1` and every root of `p(-t^{-1})`
has modulus `<= 1`, cancellation of the denominator forces every complex root
of `p(t)` to lie on the unit circle `|alpha| = 1`. Because `p(t) in Z[t]` has
constant term `1` and integer coefficients (and its reciprocal has integer
coefficients as well, forcing leading coefficient `+-1`), Kronecker's theorem
implies every root of `p(t)` is a root of unity, so `p(t)` is a product of
cyclotomic polynomials (palindromic up to sign). Finally, by Pringsheim's
theorem applied to the nonnegative rational series `sum_{v,w} (H_Gamma(t))_{vw}`,
the maximal pole order on `|t| = 1` is attained at `t = 1`, giving
`2 <= GKdim(Gamma) <= ord_{t=1} p(t)`, so `(1 - t)^2 | p(t)`. QED.

*Caveat on (1):* The step `dim_k Gamma_r` unbounded relies on Claim 80
(`proved/agent`, unaudited); Stephenson-Zhang (1997) was verified from
published bibliographic summaries rather than a locally archived PDF.

## 2. General multi-vertex degree-drop and exact tropical shift-balance in qgr(Gamma)

Assume `A = bigoplus_{i=0}^d A_i` is split basic Koszul (`A_0 = k^s`, `A_d != 0`)
with right-Noetherian Koszul dual `Gamma = A^!`, `id(_A A) < infinity` (so
`chi_r` holds by Claim 91), and `id(A_A) = infinity` (so `pi(Z) != 0` in
`D^b(qgr(Gamma))`, where `Z = RHom_{left-Gamma}(_Gamma S, _Gamma Gamma) in perf(grmod-Gamma)`).

For each `w in {1,...,s}` and `m in Z`, define

    R_w(m) = RHom_{D^b(qgr(Gamma))}(pi(Z), pi(e_w Gamma(m))) in D^b(k).

**Lemma 2 (Finiteness and nontrivial upper threshold).** *For every `w` and
`m in Z`, `R_w(m)` has finite-dimensional total cohomology `sum_k dim_k H^k(R_w(m)) < infinity`.
Moreover, `R_w(m) = 0` for all `m > max(0, b_Y + d)` (where `Y = RHom_{right-Gamma}(S_Gamma, Gamma_Gamma)`
vanishes in internal degrees `> b_Y`), while `R_w(m) != 0` for at least one
pair `(w, m)`.*

*Proof.* From the local cohomology triangle
`R Gamma_tors(e_w Gamma(m)) -> e_w Gamma(m) -> R omega(pi(e_w Gamma(m))) -> +1`,
`pd(S_Gamma) = d` forces `H^q(R Gamma_tors(e_w Gamma)) = 0` for `q > d`, so
`R omega(pi(e_w Gamma(m)))` has cohomology only in `[0, d-1]`. For each fixed
internal degree `n`, `Ext^q_{right-Gamma}(S_Gamma(-t), e_w Gamma)_n = Ext^q_{right-Gamma}(S_Gamma, e_w Gamma)_{n+t} = 0`
for all `t > b_Y - n`, so the directed system `Ext^q(Gamma/Gamma_{>=t}, e_w Gamma)_n`
stabilizes at finite `t` and is therefore finite-dimensional over `k`. Since
`Z` is a bounded complex of finite sums of `e_u Gamma(j)` (`0 <= j <= d`),
`R_w(m) = RHom_{D(GrMod-Gamma)}(Z, R omega(pi(e_w Gamma(m))))` is bounded with
finite-dimensional cohomology. Vanishing for `m > max(0, b_Y + d)` is Claim 91
Proposition 5. Finally, since `Gamma` is right Noetherian of finite graded
global dimension `d`, `D^b(qgr(Gamma)) = thick{ pi(e_w Gamma(m)) : w, m }`; if
`R_w(m) = 0` for all `w, m`, then `RHom(pi(Z), pi(Z)) = 0`, contradicting
`pi(Z) != 0`. QED.

For each vertex `v in {1,...,s}`, the minimal graded projective resolution
`0 -> P_{L_v, v}^R -> ... -> P_{0, v}^R -> S_v^op(Gamma) -> 0` of the right
`Gamma`-simple `S_v^op(Gamma) = e_v Gamma / e_v Gamma_{>=1}` has
`P_{i, v}^R = bigoplus_{w=1}^s (e_w Gamma(-i))^{(M_i)_{wv}}` and length
`L_v = pd(S_v^op(Gamma)) = max{ i : A_i e_v != 0 }`. Applying the exact
localization `pi` kills the torsion module `S_v^op(Gamma)(m)`, giving an exact
sequence in `qgr(Gamma)` for every `v in {1,...,s}` and every `m in Z`:

    0 -> pi(P_{L_v, v}^R(m)) -> ... -> pi(P_{1, v}^R(m)) -> pi(P_{0, v}^R(m)) -> 0.    (*)

**Theorem A (General Multi-Vertex Degree-Drop Theorem, arbitrary `s >= 2, d >= 2`).**
*Under the standing hypotheses (`Gamma = A^!` right Noetherian, `id(_A A) < infinity`,
`id(A_A) = infinity`), let `m_* = max{ m in Z : exists w, R_w(m) != 0 } < infinity`
and `W_0 = { w : R_w(m_*) != 0 } != empty`. Then:*

1. *`e_w A_{L_v} e_v = 0` (i.e. `(M_{L_v})_{wv} = 0`) for every `w in W_0` and
   every `v in {1,...,s}`. In particular, `W_0` contains no vertex occurring in
   the top degree `A_{L_v} e_v` of any projective `A e_v`, and
   `deg p(t) <= sum_{v=1}^s L_v - |W_0|`.*
2. *The `s x s` leading-coefficient matrix `T(W_0)` with `(v, w)` entry
   `+(M_{L_v})_{wv}` for `w not in W_0` and `-(M_{L_v - 1})_{wv}` for `w in W_0`
   has a nonzero nonnegative kernel vector with strictly positive `W_0`-entries;
   hence `det T(W_0) = 0`.*
3. *Consequently, `[t^{sum L_v - |W_0|}] p(t) = (-1)^{sum L_v} det T(W_0) = 0`,
   so the degree of `p(t) = det H_A(-t)` strictly drops:*

       deg p(t) <= sum_{v=1}^s L_v - |W_0| - 1 <= sum_{v=1}^s L_v - 2.

*Proof.* Apply `RHom_{D^b(qgr(Gamma))}(pi(Z), -)` to `(*)` at `m = m_* + L_v`.
Every term `i < L_v` involves shifts `m - i > m_*` and vanishes identically,
leaving `bigoplus_w R_w(m_*)^{(M_{L_v})_{wv}} = 0`. Since `R_w(m_*) != 0` for
`w in W_0`, `(M_{L_v})_{wv} = 0` for all `w in W_0` and all `v`, proving (1).

Next apply `RHom(pi(Z), -)` to `(*)` at `m = m_* + L_v - 1`. All terms
`i <= L_v - 2` have shifts `>= m_* + 1 > m_*` and vanish; at `i = L_v`, all
`w in W_0` have `(M_{L_v})_{wv} = 0`; at `i = L_v - 1`, all `w not in W_0` have
`R_w(m_*) = 0`. Thus `(*)` collapses to an isomorphism in `D^b(k)` between the
only two surviving terms (`i = L_v` and `i = L_v - 1`):

    bigoplus_{w not in W_0} R_w(m_* - 1)^{(M_{L_v})_{wv}} ~= bigoplus_{w in W_0} R_w(m_*)^{(M_{L_v - 1})_{wv}}.

Setting `x_w = sum_k dim_k H^k(R_w(m_* - 1))` for `w not in W_0` and
`x_w = sum_k dim_k H^k(R_w(m_*))` for `w in W_0` (all finite by Lemma 2, with
`x_w > 0` for `w in W_0`) yields `T(W_0) x = 0`, so `det T(W_0) = 0`.
Expanding `det(H_A(-t)^T)` by columns: column `v` has degree `L_v` in rows
`w not in W_0` (leading term `(-1)^{L_v} (M_{L_v})_{wv} t^{L_v}`) and degree
`<= L_v - 1` in rows `w in W_0` (coefficient of `t^{L_v - 1}` is
`(-1)^{L_v - 1} (M_{L_v - 1})_{wv}`). Hence the coefficient of
`t^{sum L_v - |W_0|}` in `p(t)` is `(-1)^{sum L_v} det T(W_0) = 0`, proving (3). QED.

**Theorem B (Exact Tropical Shift-Balance Theorem, arbitrary `d >= 2`).**
*Under the same hypotheses, define for each `w in {1,...,s}` the individual
threshold `m_w = sup{ m in Z : R_w(m) != 0 } in {-infinity} union Z`, and let
`L_{wv} = max{ i >= 0 : e_w A_i e_v != 0 }` (`-infinity` if `e_w A e_v = 0`)
with leading coefficient `ell_{wv} = dim_k(e_w A_{L_{wv}} e_v)`. Then:*

1. *For arbitrary `s >= 2`, the active set `S_act = { w : m_w > -infinity }`
   satisfies `|S_act| >= 2`. For every `v in {1,...,s}` such that
   `exists w in S_act` with `e_w A e_v != 0`, the maximum
   `M_v = max_{w in S_act} (m_w + L_{wv})` is attained by at least two distinct
   vertices `w in S_act`.*
2. *When `s = 2` (labeling `Sigma_0 = {1}`, `Sigma_+ = {2}`), both `m_1` and
   `m_2` are finite integers, `W_0 = {2}`, `Delta := m_2 - m_1 >= 1`, all four
   blocks `e_w A e_v` are nonzero, and*

       L_{11} - L_{21} = L_{12} - L_{22} = Delta >= 1,     ell_{11} ell_{22} = ell_{12} ell_{21}.

   *In particular, `L_{11} + L_{22} = L_{12} + L_{21} =: D_top` and
   `deg p(t) <= D_top - 1`.*
3. *At `s = 2, d = 3`, only four degree patterns `(L_{11}, L_{12}, L_{21}, L_{22})`
   survive: `(3,3,1,1)` (`Delta=2, deg p <= 3`), `(3,2,2,1)` (`Delta=1, deg p <= 3`),
   `(2,3,1,2)` (`Delta=1, deg p <= 3`), and `(3,3,2,2)` (`Delta=1, deg p <= 4`).
   Combined with Proposition 1(2) and Claim 90 Corollary 4 (`a_1, d_1 >= 1`),
   necessarily `2 <= a_1 + d_1 <= 4`, and `p(t) in { (1-t)^2, (1-t)^3 }` in the
   first three patterns (`deg p <= 3`).*

*Proof.* (1) If `M_v = max_{w in S_act}(m_w + L_{wv})` were attained by a
unique `w_0 in S_act`, then applying `RHom(pi(Z), -)` to `(*)` at `m = M_v`
would kill every term except `(w_0, i = L_{w_0 v})`, leaving
`R_{w_0}(m_{w_0})^{ell_{w_0 v}} = 0`, contradicting `R_{w_0}(m_{w_0}) != 0`.
In particular `|S_act| >= 2` (taking `v = w_0 in S_act`, since `e_{w_0} in e_{w_0} A_0 e_{w_0}`).

(2) At `s = 2`, `|S_act| >= 2` makes `m_1, m_2` both finite. For each
`v in {1, 2}`, `e_v in e_v A_0 e_v != 0`, so (1) forces BOTH `w = 1` and `w = 2`
to attain `M_v`, giving `e_w A e_v != 0` and `m_1 + L_{1v} = m_2 + L_{2v}` for
both `v = 1, 2`; thus `L_{11} - L_{21} = L_{12} - L_{22} = m_2 - m_1 =: Delta`.
If `Delta = 0`, then `L_{1v} = L_{2v} = L_v` and `(*)` at `m = M_v` leaves
`R_1(m_1)^{ell_{1v}} (+) R_2(m_2)^{ell_{2v}} = 0`, impossible. If `Delta < 0`
(`m_1 > m_2`, so `1 in W_0`), then Theorem A(1) gives `e_1 A_{L_v} e_v = 0`,
forcing `0 != e_2 A_{L_v} e_v subseteq soc(_A A e_v)` and contradicting
`2 in Sigma_+`. Hence `W_0 = {2}` and `Delta = m_2 - m_1 >= 1`.

Now apply `RHom(pi(Z), -)` to `(*)` at `m = M_v = m_1 + L_{1v} = m_2 + L_{2v}`.
Since `L_{1v} > L_{2v}`, only the two terms `i = L_{1v}` (giving
`R_1(m_1)^{ell_{1v}}`) and `i = L_{2v}` (giving `R_2(m_2)^{ell_{2v}}`) survive
at distance `Delta = L_{1v} - L_{2v}` in the exact sequence `(*)`. Splitting
`(*)` into short exact sequences yields exact shifted isomorphisms
`R_2(m_2)^{ell_{2v}} ~= R_1(m_1)^{ell_{1v}}[Delta - 1]` for both `v = 1, 2`.
Comparing the finite positive total cohomology dimensions
`x_w = sum_k dim_k H^k(R_w(m_w)) > 0` gives
`ell_{11}/ell_{21} = x_2/x_1 = ell_{12}/ell_{22}`, hence
`ell_{11} ell_{22} = ell_{12} ell_{21}`, which cancels the coefficient of
`t^{D_top}` in `p(t) = det H_A(-t)`.

(3) At `d = 3`, `max(L_{11}, L_{12}) = 3` (since `L_{1v} > L_{2v}`), and
`L_{11}, L_{22} >= 1` (by Claim 90 Corollary 4, both corners are non-semisimple),
`L_{12}, L_{21} >= 1` (strongly connected). Checking all `Delta >= 1` gives
precisely the four listed patterns (`Delta = 2` forces `L_{11} = L_{12} = 3`,
`L_{21} = L_{22} = 1`; `Delta = 1` with `max(L_{11}, L_{12}) = 3` gives the
other three). By Proposition 1(2), `(1 - t)^2 | p(t)` and `p(t)` is a product
of cyclotomic polynomials of degree `<= 4` (or `<= 3` in the first three
patterns) with `-[t^1] p(t) = a_1 + d_1 >= 2`. Checking all cyclotomic products
of degree `<= 4` divisible by `(1 - t)^2` (noting `(1-t)^2(1+t) = 1 - t - t^2 + t^3`
has `-[t^1] = 1 < 2`, excluded) leaves `p(t) in {(1-t)^2, (1-t)^3}` for
`deg p <= 3` and `a_1 + d_1 <= 4` in all four patterns (maximum `4` at
`p(t) = (1-t)^4`). QED.

## 3. Graded Ore-extension invariance

**Proposition 3 (Graded Ore extensions preserve finite Ext on each side).**
*Let `Lambda = bigoplus_{r >= 0} Lambda_r` be a locally finite `N`-graded
`k`-algebra (`Lambda_0 = S`) such that `S_Lambda` and `_Lambda S` have finite
resolutions by finitely generated graded projectives. Let
`Gamma = Lambda[t; sigma, delta]` be a graded Ore extension with `deg(t) = k_0 >= 1`,
`sigma` a graded automorphism of `Lambda`, and `delta` a `(sigma, 1)`-derivation
of degree `k_0` (`t a = sigma(a) t + delta(a)`). Then:*

    dim_k Ext^*_{right-Gamma}(S_Gamma, Gamma_Gamma) < infinity  <=>  dim_k Ext^*_{right-Lambda}(S_Lambda, Lambda_Lambda) < infinity,
    dim_k Ext^*_{left-Gamma}(_Gamma S, _Gamma Gamma) < infinity  <=>  dim_k Ext^*_{left-Lambda}(_Lambda S, _Lambda Lambda) < infinity.

*In particular, graded Ore extensions cannot produce a Koszul GSC counterexample
from a symmetric base `Lambda`.*

*Proof.* By symmetry of left and right Ore extensions (using `sigma^{-1}`), it
suffices to prove the right equivalence. Consider the exact sequence of graded
`(Gamma, Gamma)`-bimodules

    0 -> Gamma_sigma tensor_Lambda Gamma(-k_0) -alpha-> Gamma tensor_Lambda Gamma -mu-> Gamma -> 0,

where `Gamma_sigma` has right `Lambda`-action `x ._sigma a = x sigma(a)` and
`alpha(1 tensor 1) = t tensor 1 - 1 tensor t` (well-defined because
`alpha(1 ._sigma a tensor 1) = sigma(a) t tensor 1 - sigma(a) tensor t = (t a - delta(a)) tensor 1 - sigma(a) tensor t = t tensor a - 1 tensor (sigma(a) t + delta(a)) = alpha(1 tensor a)`).
Let `P_. -> S_Lambda` be a finite graded projective resolution of `S_Lambda`,
and tensor the bimodule sequence on the left with `S_Lambda` (equivalently
resolve `S_Gamma` by the mapping cone of a chain map
`Phi : P_. tensor_Lambda ({}_{sigma^{-1}} Gamma)(-k_0) -> P_. tensor_Lambda Gamma`
lifting `s tensor 1 |-> -s tensor t`, which exists with
`Phi(p tensor 1) = -alpha_i(p) tensor t + beta_i(p) tensor 1` where
`alpha_i : P_i -> P_i` is the `sigma`-semilinear lift of `sigma` on `S` and
`beta_i` absorbs `delta`). Applying `Hom_{right-Gamma}(-, Gamma_Gamma)` gives a
long exact sequence with connecting map

    Ext^i_{right-Lambda}(S_Lambda, Lambda_Lambda) tensor_Lambda Gamma  -->  Ext^i_{right-Lambda}(S_Lambda, Lambda_Lambda) tensor_Lambda Gamma(k_0)

on `bigoplus_{j >= 0} Ext^i_{right-Lambda}(S_Lambda, Lambda_Lambda) t^j` that
maps degree `j` in `t` into `(j + 1) (+) j` with bijective leading shift
`g |-> -sigma^{-1} o g o alpha_i` (from `t^j` to `t^{j+1}`). By upward
filtration in `t`-degree, this map is injective with cokernel isomorphic to
`Ext^i_{right-Lambda}(S_Lambda, Lambda_Lambda)` (the `j = 0` slice). Hence
`Ext^{i+1}_{right-Gamma}(S_Gamma, Gamma_Gamma) ~= Ext^i_{right-Lambda}(S_Lambda, Lambda_Lambda)`
up to shift and twist, proving the equivalence. QED.

## 4. The 2-vertex Koszul matrix-idealizer family Gamma_m

Let `B = k[x_0, ..., x_m]^tau` (`m >= 1`) be the Zhang twist of the polynomial
ring in `m + 1` variables by a diagonal automorphism `tau(x_i) = q_i x_i`
such that the point `p = [1 : ... : 1] in P^m` has an infinite `tau`-orbit,
with right ideal `I_p = sum_{j=1}^m (x_j - x_0) B`. Define the 2-vertex graded
subalgebra of `M_2(B)`:

    Gamma_m = (  B     B x_0    )
              ( I_p   k + I_p   )  subseteq M_2(B).

Since `x_0` is normal in `B` (`B x_0 = x_0 B`) and `I_p` is a right ideal of
`B`, `Gamma_m` is closed under multiplication.

**Proposition 4 (One-sided `chi_1` failure vs right `chi_{m-1}` in `Gamma_m`).**
*For every `m >= 1`:*

1. *In the short exact sequence of graded left `Gamma_m`-modules
   `0 -> Gamma_m e_1 -> M_2(B) e_1 -> Q_L -> 0`, the quotient
   `Q_L = (0, B/I_p)^T` is annihilated by `(Gamma_m)_{>=1}` identically (since
   `I_p B = I_p`), so `Q_L ~= bigoplus_{r >= 0} (_{Gamma_m} S_2)(-r)` is purely
   semisimple torsion. Because `B` is a domain,
   `Hom_{left-Gamma_m}(_{Gamma_m} S_2, M_2(B) e_1) = 0`, so the connecting map
   injects `bigoplus_{r >= 0} k(-r) -> Ext^1_{left-Gamma_m}(_{Gamma_m} S_2, Gamma_m e_1)`.
   Thus `Gamma_m` fails left `chi_1` for every `m >= 1`.*
2. *Verified computationally in QPA (`m = 1` over `Q`, `dim A_1 = 12`,
   `C = [[6,2],[2,2]]`; `m = 2` over `F_{101}`, `dim A_2 = 40`,
   `C = [[20,12],[4,4]]`): the quadratic dual `A_m = Gamma_m^!` is Koszul with
   `H_{A_m}(t) = [[(1+t)^{2m+1} + (1+t)^m - (1+t)^{2m}, (1+t)^{2m} - (1+t)^m], [t(1+t)^m, (1+t)^m]]`
   and `det H_{Gamma_m}(t) = (1 - t)^{-(2m+1)}`, failing right `chi_m` while
   satisfying right `chi_{m-1}` (because `B/I_p` is a right point module of
   codimension `m < gr.gl.dim B = m + 1 < gr.gl.dim Gamma_m = 2m + 1`).*

Thus `Gamma_m` achieves an arbitrarily large gap between left `chi_1` failure
and right `chi_{m-1}` validity, while remaining symmetric (`id = infinity` on
both sides) due to the codimension wall `m < gr.gl.dim Gamma_m`.

## Canonical implications

- Record Proposition 1, Theorems A and B, Proposition 3, and Proposition 4 as
  Claim 92 in `threads/gorenstein-symmetry-proof/CLAIMS.md` at status
  `proved/agent`.
- Update `threads/gorenstein-symmetry-proof/LEDGER.md`.
