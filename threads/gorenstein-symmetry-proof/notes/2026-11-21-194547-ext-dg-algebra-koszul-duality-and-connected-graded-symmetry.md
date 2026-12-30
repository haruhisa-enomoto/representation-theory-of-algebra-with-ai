# Ext-dg-algebra Koszul duality for GSC and connected graded symmetry

Date: 2026-11-21T19:45:47+09:00
Agent: Antigravity
Status: proved/agent, without independent audit or owner check.

This note translates the Gorenstein Symmetry Conjecture (GSC) across the
Ext-dg-algebra (Koszul) duality `D^b(mod-A) ~= perf(Gamma)` for any
finite-dimensional basic algebra `A` over an arbitrary field `k`, specializes
the translation to finite-dimensional Koszul algebras (and the Artin-Zhang
`chi` condition when `Gamma = A^!` is Noetherian), and proves unconditional
symmetry in the connected graded (`s = 1`) case without Koszulity or
Noetherianity hypotheses. Two multi-vertex (`s >= 2`) constraints follow from
the same framework.

## 1. General Ext-dg-algebra equivalence

Let `A` be a finite-dimensional basic `k`-algebra with radical `J = rad A` and
semisimple quotient `S = A/J = prod_{v=1}^s D_v`. Fix a projective resolution
`P_. -> S_A` of the right `A`-module `S_A` by finitely generated projectives,
and let `Gamma = End_A^.(P_.)` be the endomorphism dg algebra, acting on the
left of `P_.` so that `P_.` is a `(Gamma, A)`-dg-bimodule with cohomology
`H^0(P_.) = S`, `H^{!=0}(P_.) = 0`, and `H^i(Gamma) = Ext^i_{right-A}(S_A, S_A)`
(vanishing for `i < 0`, with `H^0(Gamma) ~= S`).

Consider the exact dg functor

    Phi = Hom_A^.(P_., -) : D^b(mod-A) -> D(Gamma),

sending right `A`-complexes to right `Gamma`-dg-modules. Put
`E = Phi(DA_A) = Hom_A^.(P_., DA_A) ~= D(P_.)`, a right `Gamma`-dg-module with
`H^0(E) ~= D(S_A)` and `H^{!=0}(E) = 0`.

**Theorem 1.** *With notation as above:*

1. *`Phi : D^b(mod-A) -> perf(Gamma)` is a triangulated equivalence sending
   `S_A |-> Gamma_Gamma` and `DA_A |-> E`.*
2. *In `D(Gamma^op)` there is a canonical quasi-isomorphism
   `P_. ~= RHom_{right-Gamma}(Phi(A_A), Gamma_Gamma)`, hence
   `Phi(A_A) ~= RHom_{left-Gamma}(P_., _Gamma Gamma)` in `D(Gamma)`.*
3. *The two regular injective dimensions of `A` are recovered from `Gamma` as*

       id(_A A) = sup { i : H^i RHom_{right-Gamma}(E, Gamma_Gamma) != 0 },
       id(A_A)  = sup { i : H^i RHom_{left-Gamma}(P_., _Gamma Gamma) != 0 }.

   *In particular, `id(_A A) < infinity` iff `dim_k H^* RHom_{right-Gamma}(E, Gamma_Gamma) < infinity`,
   and `id(A_A) < infinity` iff `dim_k H^* RHom_{left-Gamma}(P_., _Gamma Gamma) < infinity`.*
4. *When `A/J` is separable over `k` (in particular whenever `k` is perfect or
   `A` is split basic), the cobar dg algebra `Gamma_cobar ~= Gamma` is strictly
   nonnegatively graded with degree-zero part `S` and canonical augmentation
   `Gamma_cobar -> S`, under which `P_. ~= _Gamma S` and `E ~= S_Gamma`.*

*Proof.* (1) Since `P_. -> S_A` is a quasi-isomorphism and `P_.` is
K-projective, the map `Gamma_Gamma = Hom_A^.(P_., P_.) -> Hom_A^.(P_., S_A) = Phi(S_A)`
is a quasi-isomorphism of right `Gamma`-dg-modules. For all `i in Z`,
`Phi : Hom_{D(A)}(S_A, S_A[i]) -> H^i(Gamma) = Hom_{D(Gamma)}(Gamma_Gamma, Gamma_Gamma[i])`
is an isomorphism. Because `D^b(mod-A) = thick(S_A)` (every finite-dimensional
`A`-module has a finite composition series) and `perf(Gamma) = thick(Gamma_Gamma)`,
standard devissage implies that `Phi : D^b(mod-A) -> perf(Gamma)` is a
triangulated equivalence.

(2) Viewing `P_. ~= Hom_A^.(A_A, P_.)` as a left `Gamma`-dg-module, the
dg-functor `Phi` gives an explicit map of left `Gamma`-dg-modules

    P_. -> Hom_{right-Gamma}^.(Phi(A_A), Gamma_Gamma)

sending `x in P_.` to the right `Gamma`-linear map `u |-> (y |-> x . u(y))`
(left `Gamma`-linearity holds identically because elements of `Gamma` are right
`A`-linear). After replacing `Phi(A_A)` by a K-projective resolution, this
represents `Hom_{D(A)}(A_A, S_A[i]) -> Hom_{D(Gamma)}(Phi(A_A), Gamma_Gamma[i])`,
which is an isomorphism for all `i` by (1). Thus
`P_. ~= RHom_{right-Gamma}(Phi(A_A), Gamma_Gamma)` in `D(Gamma^op)`. Since
`Phi(A_A) in perf(Gamma)`, perfect biduality yields
`Phi(A_A) ~= RHom_{left-Gamma}(P_., _Gamma Gamma)`.

(3) By (1) and `k`-duality,
`H^i RHom_{right-Gamma}(E, Gamma_Gamma) ~= Hom_{D(A)}(DA_A, S_A[i]) = Ext^i_{right-A}(DA_A, S_A)`,
whose supremum of nonzero degrees is `pd(DA_A) = id(_A A)`. By (2),
`H^i RHom_{left-Gamma}(P_., _Gamma Gamma) ~= H^i(Phi(A_A)) = Ext^i_{right-A}(S_A, A_A)`,
whose supremum of nonzero degrees is `id(A_A)`. Since each cohomology group is
a finite-dimensional `k`-vector space (`A` is finite-dimensional), boundedness
in degree is equivalent to finite total `k`-dimension.

(4) When `S = A/J` is separable over `k`, Wedderburn-Malcev embeds `S` in `A`,
and the bar resolution `B_.(A, S) -> S_A` yields the cobar model
`Gamma_cobar = Hom_A^.(B_.(A, S), S)` with `Gamma_cobar^0 = S`, concentrated in
degrees `>= 0`, and canonical augmentation `Gamma_cobar -> S`. On each division
factor `D_v`, `D(D_v) ~= D_v` as right `D_v`-modules, so `H^0(E) ~= S_Gamma` and
`H^0(P_.) ~= _Gamma S`; the augmentation transfers `P_.` and `E` to `_Gamma S`
and `S_Gamma`. QED.

## 2. Koszul specialization and the Artin-Zhang chi condition

Let `A = bigoplus_{i=0}^d A_i` be a finite-dimensional Koszul algebra over `k`
with `A_0 = S = prod_{v=1}^s D_v` and `A_d != 0`. Its Koszul dual
`Gamma = A^! = Ext^*_{right-A}(S_A, S_A) = bigoplus_{r >= 0} Gamma_r` is a
locally finite `N`-graded algebra with `Gamma_0 = S`, generated in degree `1`
with quadratic relations, and `gr.gl.dim Gamma = pd(S_Gamma) = pd(_Gamma S) = d`.
The minimal graded projective resolution of `S_Gamma` is the Koszul complex
`P_i^R = A_i^* tensor_S Gamma(-i)` (`0 <= i <= d`), where
`A_i^* = Hom_{right-S}(A_i, S)`. Applying `Hom_{right-Gamma}(-, Gamma_Gamma)`
splits by internal degree `r in Z` into the finite cochain complexes

    C_r^R :  0 -> Gamma_r tensor_S A_0 -> Gamma_{r+1} tensor_S A_1 -> ... -> Gamma_{r+d} tensor_S A_d -> 0

(with `Gamma_{<0} = 0` and cohomological degree `i in {0,...,d}`), and
symmetrically `C_r^L : 0 -> A_0 tensor_S Gamma_r -> ... -> A_d tensor_S Gamma_{r+d} -> 0`
computes `Ext^i_{left-Gamma}(_Gamma S, _Gamma Gamma)_r`.

**Proposition 2.** *For any finite-dimensional Koszul algebra `A` with Koszul
dual `Gamma = A^!` and `d = max{i : A_i != 0}`:*

1. *For every `p >= 0` and vertices `z, w in {1,...,s}`,*

       Ext^p_{right-A}(I_w, S_z^op) ~= bigoplus_{i=0}^d H^i(e_z C_{p-i}^R e_w),
       Ext^p_{right-A}(S_z^op, e_w A) ~= Ext^p_{left-A}(D(e_w A), S_z) ~= bigoplus_{i=0}^d H^i(e_w C_{p-i}^L e_z).

   *Consequently, `id(_A A) <= n` iff `H^i(C_r^R) = 0` for all `i + r > n`, and
   `id(_A A) < infinity` iff `dim_k Ext^*_{right-Gamma}(S_Gamma, Gamma_Gamma) < infinity`;
   similarly `id(A_A) <= n` iff `H^i(C_r^L) = 0` for all `i + r > n`, and
   `id(A_A) < infinity` iff `dim_k Ext^*_{left-Gamma}(_Gamma S, _Gamma Gamma) < infinity`.*
2. *If `Gamma` is right Noetherian, then `id(_A A) < infinity` iff `Gamma`
   satisfies the Artin-Zhang right `chi` condition `chi_r` (meaning
   `dim_k Ext^i_{right-Gamma}(S_Gamma, M) < infinity` for all `i >= 0` and all
   finitely generated graded right `Gamma`-modules `M`). Symmetrically, if
   `Gamma` is left Noetherian, then `id(A_A) < infinity` iff `Gamma` satisfies
   `chi_l`.*

*Proof.* (1) The formal dg algebra `(Gamma, 0)` represents `End_A^.(P_.)` with
`i`-th Koszul term `A_i^* tensor_S Gamma(-i)` contributing total cohomological
degree `p = i + r` in internal degree `r`. Thus
`Ext^i_{right-Gamma}(S_Gamma, Gamma_Gamma)_r = H^i(C_r^R)` identifies with the
degree-`r` piece of `Ext^{i+r}_{right-A}(DA_A, S_A)`, and restricting on the
left by `e_z` and on the right by `e_w` picks out `Ext^p_{right-A}(I_w, S_z^op)`.
The mirrored statement follows by swapping `A` with `A^op`. Since `Gamma` is
locally finite and `C_r^R = 0` for `r < -d`, vanishing of `H^i(C_r^R)` for all
`i + r > n` (for some `n`) is equivalent to finite total dimension of
`Ext^*_{right-Gamma}(S_Gamma, Gamma_Gamma)`.

(2) Clearly `chi_r` implies `dim_k Ext^*_{right-Gamma}(S_Gamma, Gamma_Gamma) < infinity`.
Conversely, when `Gamma` is right Noetherian and `gr.gl.dim Gamma = d < infinity`,
every finitely generated graded right `Gamma`-module `M` admits a finite
resolution `0 -> F_d -> ... -> F_0 -> M -> 0` by finitely generated graded
projective right `Gamma`-modules (direct summands of finite sums of shifts
`Gamma(m)`). Finite total dimension of `Ext^*_{right-Gamma}(S_Gamma, Gamma_Gamma)`
therefore implies finite total dimension of `Ext^*_{right-Gamma}(S_Gamma, M)`
by devissage. The left statement is symmetric. QED.

## 3. Unconditional connected graded symmetry (s = 1)

The connected (`s = 1`) case of the graded Ext-finiteness question is
unconditionally symmetric without Koszulity or Noetherianity hypotheses.

**Theorem 3.** *Let `Gamma = bigoplus_{r >= 0} Gamma_r` be a locally finite
connected `N`-graded `k`-algebra (`Gamma_0 = k`, `dim_k Gamma_r < infinity`).
Assume that `k_Gamma` admits a finite resolution of length `d` by finitely
generated graded free right `Gamma`-modules (equivalently, `pd(k_Gamma) = d < infinity`
and `dim_k Ext^*_{right-Gamma}(k_Gamma, k_Gamma) < infinity`, a left-right
symmetric condition). Then the following are equivalent:*

1. *`dim_k Ext^*_{right-Gamma}(k_Gamma, Gamma_Gamma) < infinity`;*
2. *`Gamma` is two-sided Artin-Schelter regular of dimension `d`: there exists
   `ell in Z` such that `Ext^i_{right-Gamma}(k_Gamma, Gamma_Gamma) ~= _Gamma k(ell)`
   for `i = d` and `0` for `i != d`, and
   `Ext^i_{left-Gamma}(_Gamma k, _Gamma Gamma) ~= k_Gamma(ell)` for `i = d` and
   `0` for `i != d`;*
3. *`dim_k Ext^*_{left-Gamma}(_Gamma k, _Gamma Gamma) < infinity`.*

*Proof.* `(2) => (1)` and `(2) => (3)` are immediate, and by left-right symmetry
(using `Tor_i^Gamma(k_Gamma, _Gamma k) ~= D Ext^i_{left-Gamma}(_Gamma k, _Gamma k) ~= D Ext^i_{right-Gamma}(k_Gamma, k_Gamma)`
for the hypothesis), it suffices to prove `(1) => (2)`.

Let `P_. : 0 -> P_d -> ... -> P_0 -> 0` be the minimal graded free resolution
of `k_Gamma`, and set `Y = Hom_{right-Gamma}^.(P_., Gamma_Gamma)`, a bounded
complex of finitely generated graded free left `Gamma`-modules in cohomological
degrees `[0, d]`. By (1), `H^*(Y) = Ext^*_{right-Gamma}(k_Gamma, Gamma_Gamma)`
is finite-dimensional over `k`. Since `P_. ~= Hom_{left-Gamma}^.(Y, _Gamma Gamma)`
has `H^0 = k`, `Y` is not acyclic. Put `q_min = min{ q : H^q(Y) != 0 } in {0,...,d}`.

Compute `RHom_{left-Gamma}(Y, _Gamma k)` in two ways:

- *Direct evaluation.* Since `Y = P_.^*` is a bounded complex of finitely
  generated graded free left `Gamma`-modules,
  `RHom_{left-Gamma}(Y, _Gamma k) ~= P_. tensor_Gamma^L _Gamma k ~= k_Gamma tensor_Gamma^L _Gamma k`.
  Its cohomology in degree `m` is `Tor_{-m}^Gamma(k_Gamma, _Gamma k)`, which
  vanishes for all `m > 0` and equals `k` at `m = 0`.
- *Hypercohomology spectral sequence.* Filtering `Y` by canonical truncations
  yields a bounded, convergent spectral sequence

      E_2^{p, -q} = Ext^p_{left-Gamma}(H^q(Y), _Gamma k) ==> H^{p-q} RHom_{left-Gamma}(Y, _Gamma k),

  with differentials `d_r : E_r^{p, -q} -> E_r^{p+r, -(q+r-1)}`. Because
  `pd(_Gamma k) = d` and every finite-dimensional graded left `Gamma`-module
  has a finite filtration by shifts of `_Gamma k`, we have
  `Ext^p_{left-Gamma}(M, _Gamma k) = 0` for all `p > d` and all finite-dimensional
  graded `M`. Consequently, at the corner `(p, -q) = (d, -q_min)`, every
  incoming differential comes from `q < q_min` (zero) and every outgoing
  differential lands in `p > d` (zero), so
  `E_infinity^{d, -q_min} = E_2^{d, -q_min} = Ext^d_{left-Gamma}(H^{q_min}(Y), _Gamma k)`.

Let `M = H^{q_min}(Y) != 0`. Because `Ext^{d+1}_{left-Gamma}(-, _Gamma k) = 0`
on finite-dimensional graded modules, `Ext^d_{left-Gamma}(-, _Gamma k)` is
contravariant right-exact on such modules. Pick a simple graded submodule
`_Gamma k(a) -> M` (possible since `M` is nonzero and finite-dimensional). Then
`Ext^d_{left-Gamma}(M, _Gamma k)` surjects onto
`Ext^d_{left-Gamma}(_Gamma k(a), _Gamma k) != 0` (nonzero since `pd(_Gamma k) = d`).
Hence `E_infinity^{d, -q_min} != 0`, forcing
`H^{d - q_min} RHom_{left-Gamma}(Y, _Gamma k) != 0`. Comparing with the direct
evaluation (`H^m = 0` for `m > 0`) gives `d - q_min <= 0`, so `q_min = d` and
`Y ~= H^d(Y)[-d]` in `D(grmod-Gamma^op)`.

Now compute the full (ungraded) endomorphism algebra of `N = H^d(Y)`. Using
graded perfect duality `(-)^* = RHom(-, Gamma)` with `Y^* ~= k_Gamma` and
`(Y(r))^* ~= Y^*(-r)`:

    End_{left-Gamma}(N) = bigoplus_{r in Z} Hom_{D(grmod-Gamma^op)}(Y, Y(r))
                       ~= bigoplus_{r in Z} Hom_{D(grmod-Gamma)}(k_Gamma(-r), k_Gamma) = k.

Let `a = min{ j : N_j != 0 }` and `b = max{ j : N_j != 0 }`. Every `k`-linear
map `N_a -> N_b` induces a `Gamma`-module endomorphism `N ->> N_a -> N_b -> N`
(since `Gamma_{>=1}` annihilates `N_b` and `N / bigoplus_{j > a} N_j ~= N_a`).
If `a < b`, any nonzero such map is strictly nilpotent and linearly independent
from `id_N`, forcing `dim_k End_{left-Gamma}(N) >= 2`; if `a = b`, then
`dim_k End_{left-Gamma}(N) >= (dim_k N_a)^2`. Since `dim_k End_{left-Gamma}(N) = 1`,
necessarily `a = b` and `dim_k N_a = 1`, so `N ~= _Gamma k(ell)` with `ell = -a`.

Finally, graded perfect biduality applied to `Y ~= _Gamma k(ell)[-d]` yields
`k_Gamma ~= RHom_{left-Gamma}(_Gamma k(ell)[-d], _Gamma Gamma) ~= RHom_{left-Gamma}(_Gamma k, _Gamma Gamma)(-ell)[d]`,
so `RHom_{left-Gamma}(_Gamma k, _Gamma Gamma) ~= k_Gamma(ell)[-d]`, proving (2). QED.

## 4. Multi-vertex extensions (s >= 2)

For non-connected locally finite `N`-graded algebras `Gamma = bigoplus_{r >= 0} Gamma_r`
with `Gamma_0 = S = prod_{v=1}^s D_v`, the same machinery yields two constraints.

**Proposition 4 (Multi-vertex socle obstruction).** *Suppose `S_Gamma` admits a
finite resolution of length `d = pd(S_Gamma) < infinity` by finitely generated
graded projective right `Gamma`-modules (equivalently `pd(S_Gamma) = pd(_Gamma S) = d`
and `dim_k Ext^*_Gamma(S, S) < infinity`), and `Y = RHom_{right-Gamma}(S_Gamma, Gamma_Gamma)`
has finite-dimensional total cohomology. Put `q_min = min{ q : H^q(Y) != 0 }`.
If `q_min < d`, then no left simple `_Gamma S_w` with `pd(_Gamma S_w) = d` can
occur in `soc(H^{q_min}(Y))`. In particular, if every left simple `_Gamma S_w`
has projective dimension `d`, then `Y ~= H^d(Y)[-d]` and
`End_{left-Gamma}(H^d(Y)) ~= S`.*

*Proof.* Repeat the two evaluations of `RHom_{left-Gamma}(Y, _Gamma S)` from the
proof of Theorem 3. Direct evaluation gives `S_Gamma tensor_Gamma^L _Gamma S`,
with cohomology zero in all positive degrees. The hypercohomology spectral
sequence gives `E_infinity^{d, -q_min} = Ext^d_{left-Gamma}(H^{q_min}(Y), _Gamma S)`.
If `q_min < d`, then `d - q_min > 0`, forcing
`Ext^d_{left-Gamma}(H^{q_min}(Y), _Gamma S) = 0`. Since
`Ext^d_{left-Gamma}(-, _Gamma S)` is contravariant right-exact on
finite-dimensional graded left `Gamma`-modules, any simple graded submodule
`_Gamma S_w(a) -> H^{q_min}(Y)` satisfies `Ext^d_{left-Gamma}(_Gamma S_w, _Gamma S) = 0`,
i.e. `pd(_Gamma S_w) < d`. When every `_Gamma S_w` has projective dimension `d`,
necessarily `q_min = d`, so `Y ~= H^d(Y)[-d]`, and graded perfect duality gives
`End_{left-Gamma}(H^d(Y)) ~= End_{right-Gamma}(S_Gamma) ~= S`. QED.

**Proposition 5 (Tail vanishing in `qgr(Gamma)`).** *Let `Gamma` be a locally
finite right Noetherian `N`-graded algebra with `Gamma_0 = S = prod_{v=1}^s D_v`
such that `S_Gamma` and `_Gamma S` admit finite resolutions by finitely
generated graded projectives, and let `t_max` be the largest shift occurring in
the minimal graded projective resolution `P_.^L -> _Gamma S` (for Koszul
`Gamma = A^!`, `t_max = d = gr.gl.dim Gamma`). Assume `chi_r` holds, so
`Y = RHom_{right-Gamma}(S_Gamma, Gamma_Gamma)` has finite-dimensional total
cohomology, supported in internal degrees `<= b_Y`. Set
`Z = RHom_{left-Gamma}(_Gamma S, _Gamma Gamma) in perf(grmod-Gamma)`, and let
`pi : D^b(grmod-Gamma) -> D^b(qgr(Gamma))` be the Artin-Zhang localization
modulo finite-dimensional graded right `Gamma`-modules. Then:*

1. *`pi(Z) = 0` in `D^b(qgr(Gamma))` iff `dim_k H^*(Z) < infinity` (for Koszul
   `Gamma = A^!`, iff `id(A_A) < infinity`).*
2. *For every integer `m > max(0, b_Y + t_max)`,*

       RHom_{D^b(qgr(Gamma))}(pi(Z), pi(Gamma(m))) = 0.

*Proof.* (1) By definition, `pi(Z) = 0` iff each `H^q(Z)` is torsion
(finite-dimensional over `k`), which holds iff `dim_k H^*(Z) < infinity` since
`Z` is a bounded complex.

(2) Since `Gamma` is right Noetherian, `D^b(qgr(Gamma))` embeds fully faithfully
into `D(QGr(Gamma))`, and for the right adjoint `omega : QGr(Gamma) -> GrMod(Gamma)`
of `pi` we have the local cohomology triangle in `D(GrMod(Gamma))`:

    R Gamma_tors(Gamma(m)) -> Gamma(m) -> R omega(pi(Gamma(m))) -> +1,

where `R Gamma_tors(Gamma) = colim_{t -> infinity} RHom_{right-Gamma}(Gamma/Gamma_{>=t}, Gamma)`.
Each `Gamma/Gamma_{>=t}` has a finite filtration by shifts `S_Gamma(-r)` with
`r >= 0`. Since `Ext^i_{right-Gamma}(S_Gamma(-r), Gamma)_n = Ext^i_{right-Gamma}(S_Gamma, Gamma)_{n+r}`,
which vanishes for all `n > b_Y` and `r >= 0`, devissage and taking the colimit
give `H^q(R Gamma_tors(Gamma))_n = 0` for all `n > b_Y` and all `q`.

Now apply `RHom_{D(GrMod(Gamma))}(Z, -)` to the triangle above:

- By graded perfect biduality (`Z = (_Gamma S)^*`),
  `RHom_{D(grmod-Gamma)}(Z, Gamma(m)) = (RHom_{right-Gamma}(Z, Gamma))_m ~= (_Gamma S)_m = 0`
  for all `m != 0`.
- Each term `Z^i` of `Z = (P_.^L)^*` is a finite direct sum of summands of
  `Gamma(j)` with `0 <= j <= t_max`. For any graded complex `T`,
  `Hom_{GrMod(Gamma)}(Gamma(j), T(m)) = T_{m - j}`. For `T = R Gamma_tors(Gamma)`
  and `m > b_Y + t_max`, every `m - j >= m - t_max > b_Y`, so
  `H^q(T)_{m - j} = 0` for all `q` and all `j <= t_max`. Hence
  `RHom_{D(GrMod(Gamma))}(Z, R Gamma_tors(Gamma(m))) = 0`.

The triangle therefore yields
`RHom_{D^b(qgr(Gamma))}(pi(Z), pi(Gamma(m))) ~= RHom_{D(GrMod(Gamma))}(Z, R omega(pi(Gamma(m)))) = 0`
for all `m > max(0, b_Y + t_max)`. QED.

## Canonical implications

- Add a new claim to `threads/gorenstein-symmetry-proof/CLAIMS.md` recording
  Theorems 1 and 3 and Propositions 2, 4, and 5 at status `proved/agent`.
- Update `threads/gorenstein-symmetry-proof/LEDGER.md` to add this Koszul /
  graded-algebra duality avenue to the theory map and opportunities.
