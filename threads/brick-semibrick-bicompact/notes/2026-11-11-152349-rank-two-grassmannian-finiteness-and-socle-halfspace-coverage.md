# Rank-two Grassmannian orbit finiteness, subquotient descent, and two-sided-socle half-space coverage

Date: 2026-11-11T15:23:49+09:00
Agent: Antigravity (`session 5296954f`)
Status: `proved/agent; not independently audited or owner-checked`

## Summary

Continuing the hereditary exact and Grassmannian reduction program of
[Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation),
[Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness),
and [Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems),
we prove three main theorems over an algebraically closed field `k` of arbitrary
characteristic:

1. **Unconditional versality and complete rank-`m <= 2` twisted-derivation /
   Grassmannian finiteness (`Theorem 1`)**:
   - In **any** `E`-finite twisted-derivation system `(R, M, omega)` of arbitrary
     rank `m >= 1`, for any rigid objects `Z_+, Z_- in E(R, M, omega)` with
     `Ext^1_E(Z_+, Z_-) = 0`, a generic extension `0 -> Z_+ -> E_gen -> Z_- -> 0`
     in `E(R, M, omega)` satisfies `E_gen ~= T(a(Z_+) + a(Z_-))`.
   - Every `E`-finite Grassmannian system `(R, E, W^+)` of rank `m <= 2` — and
     consequently, by cone-by-cone fiber induction ([Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness)),
     **every** `E`-finite twisted-derivation system `(R, M, omega)` of rank
     `m <= 2` for an arbitrary finite-dimensional `R`-bimodule `M` and arbitrary
     cocycle `omega in Z^1(R, M)` — has only **finitely many** nonisomorphic
     indecomposable rigid objects in `E(R, M, omega)`.
2. **Faithful reduction, subquotient Grassmannian descent, and failure of
   pairwise `g`-convexity (`Theorem 2`)**:
   - Replacing `R` by `R / ann_R(E)` preserves `G_a`-orbits and localness of
     generic stabilizers in `U_{W^+}(a)`, and `G_a` has an open orbit in
     `U_{W^+}(a)` for all `a in Z_{>=0}^m` if and only if `G_a` has an open dense
     orbit in `Gr(d^-(a), E(a))` for all `a in Z_{>=0}^m` AND `U_{W^+}(a)` meets
     that open orbit.
   - For any left `R`-module subquotient `U = S_2 / S_1` (`0 <= S_1 < S_2 <= E`)
     and every `a in Z_{>=0}^m` with `d_{S_1}(a) <= d^+(a) <= d_{S_2}(a)`
     (`d_{S_i}(a) = dim_k(P_a tensor_R S_i)`, `d^+(a) = dim_k W^+(a)`),
     `(R / ann_R(U))_a^x` has an open dense orbit in
     `Gr(d_{S_2}(a) - d^+(a), P_a tensor_R U)`.
   - Over **every** algebraically closed field `k`, the rank-`2` Grassmannian
     system `R = k x k[t]/(t^3)`, `W^+ = S_1`, `W^- = k[t]/(t^3)`, `omega = 0`
     is `E`-finite with `6` indecomposable rigid classes `(1,0), (3,1), (2,1),
     (3,2), (1,1), (0,1)` whose interior exchange multiplicities are
     `(1, 3, 1, 3)` (`mu = 3 > 2`), proving that `E`-finite Grassmannian systems
     need not satisfy pairwise `g`-convexity ([Claim 16](../CLAIMS.md#16-integral-completeness-is-finite-with-finitely-many-nonconvex-wall-directions)).
3. **Two-sided-socle closed half-space coverage and disjoint socle supports in
   general rank `n` (`Theorem 3`)**:
   - Let `A` be a basic finite-dimensional `E`-finite algebra over `k = k-bar`
     (`left A-modules`, `P_i = A e_i`, `I_2 = {x in rad A : (rad A) x = 0 =
     x (rad A)}`), and let `0 != gamma_0 in e_{i_0} I_2 e_{j_0}` (`I_1 = k gamma_0`,
     `C_1 = A / I_1`) with `C_1` brick-finite (`|2-silt(C_1)| < infinity`). Then
     there exist **finite** subsets `S_-(gamma_0), S_+(gamma_0) <= 2-silt(A)` of
     cardinalities `<= |2-silt(C_1)|` such that
     ```text
     {eta in K_0(A-proj)_R : eta(S_{i_0}) >= 0} <= union_{T in S_-(gamma_0)} C_A(T),
     {eta in K_0(A-proj)_R : eta(S_{j_0}) <= 0} <= union_{T in S_+(gamma_0)} C_A(T).
     ```
     Consequently, only finitely many indecomposable `X in 2-psilt(A)` satisfy
     `[X](S_{i_0}) >= 0` or `[X](S_{j_0}) <= 0`.
   - In any `(rank A, dim_k A)`-minimal counterexample `A` to Demonet's
     conjecture over `k = k-bar`, the left and right two-sided-socle supports
     `L(I_2) := {i : e_i I_2 != 0}` and `R(I_2) := {j : I_2 e_j != 0}` are
     **disjoint** (`L(I_2) intersect R(I_2) = empty`), the complement of the open
     cone
     `Omega(I_2) := {eta in K_0(A-proj)_R : eta(S_i) < 0 (forall i in L(I_2)),
     eta(S_j) > 0 (forall j in R(I_2))}`
     is covered by finitely many cones of `2-silt(A)`, every missing weight
     `eta notin Sigma(A)` lies in `Omega(I_2)`, and all but finitely many
     indecomposable `X = (Q^(-1) -> Q^0) in 2-psilt(A)` contain `P_i` in `Q^(-1)`
     for every `i in L(I_2)` and `P_j` in `Q^0` for every `j in R(I_2)`.

---

## 1. Versality and complete rank-`m <= 2` twisted-derivation finiteness

Throughout Section 1, let `k = k-bar` be an algebraically closed field of
arbitrary characteristic. We use the notation of
[Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness)
([note](2026-11-11-124311-hereditary-exact-realization-and-grassmannian-reduction-for-demonet.md))
and [Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems)
([note](2026-11-11-135733-diagonal-socle-fan-invariance-and-jasso-corner-descent.md), Section 3).

### Lemma 1.1 (Unconditional versality of one-sided `Ext^1`-orthogonal extensions)

Let `(R, M, omega)` be an `E`-finite twisted-derivation system of arbitrary rank
`m >= 1` over `k = k-bar`, embedded in `mod-Lambda(R, M, omega)` as `E(R, M, omega)`
([Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness),
`Theorem 1`). Let `Z_+ = N(a_+, eps_+)` and `Z_- = N(a_-, eps_-)` be rigid objects
in `E(R, M, omega)` satisfying `Ext^1_E(Z_+, Z_-) = 0`. Then there exists an
admissible short exact sequence (i.e. a short exact sequence in `mod-Lambda` with
all terms in `E(R, M, omega)`)
```text
0 -> Z_+ -> T(a_+ + a_-) -> Z_- -> 0.
```
In fact, under the canonical surjection `V_{a_+, a_-}(M) ->> coker(Psi_{eps_-, eps_+})
~= Ext^1_Lambda(Z_-, Z_+)`, a nonempty Zariski-open subset of `eta in V_{a_+, a_-}(M)`
has middle term `N(a_+ + a_-, [eps_+, eta; 0, eps_-]) ~= T(a_+ + a_-)`.

### Proof of Lemma 1.1

Identify `P_{a_+ + a_-} = P_{a_+} direct-sum P_{a_-}`, so matrices in `R_{a_+ + a_-}`
and `V_{a_+ + a_-}(M)` decompose into `2 x 2` blocks indexed by `(+, -)`. For any
`eta in V_{a_+, a_-}(M) = Hom_R(P_{a_-}, P_{a_+} tensor_R M)`, form the upper
block-triangular cocycle parameter
```text
eps(eta) := [ eps_+   eta   ] in V_{a_+ + a_-}(M).
            [   0     eps_- ]
```
Directly from `s_{eps(eta)} : P_{a_+} direct-sum P_{a_-} -> (P_{a_+} direct-sum
P_{a_-}) tensor_R U_omega` ([Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness),
`Theorem 1(2)`), `(iota_+, nu(iota_+)) : N(a_+, eps_+) >-> N(a_+ + a_-, eps(eta))`
and `(pi_-, nu(pi_-)) : N(a_+ + a_-, eps(eta)) ->> N(a_-, eps_-)` fit into a short
exact sequence `0 -> Z_+ -> N(a_+ + a_-, eps(eta)) -> Z_- -> 0` in `mod-Lambda`.

Consider the morphism of smooth irreducible `k`-varieties
```text
Phi : G_{a_+ + a_-} x V_{a_+, a_-}(M) -> V_{a_+ + a_-}(M),
      (g, eta) |-> g * eps(eta),
```
where `G_{a_+ + a_-} = R_{a_+ + a_-}^x` acts affine-linearly as in Lemma 1.1(2) of
[hereditary realization](2026-11-11-124311-hereditary-exact-realization-and-grassmannian-reduction-for-demonet.md).
At `(1, 0) in G_{a_+ + a_-} x V_{a_+, a_-}(M)`, the differential `d Phi_{(1, 0)} :
R_{a_+ + a_-} x V_{a_+, a_-}(M) -> V_{a_+ + a_-}(M)` sends
`([X_{++}, X_{+-}; X_{-+}, X_{--}], delta_eta)` to
```text
Psi_{eps(0)}(X) + [ 0   delta_eta ] = [ Psi_{eps_+}(X_{++})          Psi_{eps_-, eps_+}(X_{+-}) + delta_eta ].
                  [ 0       0     ]   [ Psi_{eps_+, eps_-}(X_{-+})   Psi_{eps_-}(X_{--})                    ]
```
Because `Z_+` is rigid (`Psi_{eps_+}` surjective), `Z_-` is rigid (`Psi_{eps_-}`
surjective), and `Ext^1_E(Z_+, Z_-) ~= coker(Psi_{eps_+, eps_-}) = 0`
(`Psi_{eps_+, eps_-}` surjective), while `delta_eta` varies freely over all of
`V_{a_+, a_-}(M)`, the `k`-linear map `d Phi_{(1, 0)}` is **surjective** onto
`V_{a_+ + a_-}(M)`.

Since `G_{a_+ + a_-} x V_{a_+, a_-}(M)` and `V_{a_+ + a_-}(M)` are smooth over `k`,
surjectivity of `d Phi_{(1, 0)}` implies that `Phi` is smooth on a nonempty
Zariski-open neighborhood `U_0` of `(1, 0)` (in arbitrary characteristic, by the
Jacobian criterion for smoothness). Any smooth morphism of schemes locally of
finite presentation is flat and universally open, so `Phi(U_0)` is a nonempty
Zariski-open subset of the irreducible affine space `V_{a_+ + a_-}(M)`. By
`E`-finiteness of `(R, M, omega)`, the rigid locus `O_{rig} := G_{a_+ + a_-} *
eps_{T(a_+ + a_-)}` is also nonempty and Zariski-open in `V_{a_+ + a_-}(M)`
([Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness),
`Lemma 1.1(2)`), so `Phi(U_0) intersect O_{rig} != empty`. Since `O_{rig}` is
`G_{a_+ + a_-}`-invariant, `{eta in V_{a_+, a_-}(M) : eps(eta) in O_{rig}}` is a
nonempty Zariski-open subset of `V_{a_+, a_-}(M)`, and any `eta` in it satisfies
`N(a_+ + a_-, eps(eta)) ~= T(a_+ + a_-)`. QED.

---

### Lemma 1.2 (Dual Grassmannian system)

Let `(R, E, W^+)` be a Grassmannian system of rank `m >= 1` over any field `k`
(`0 -> W^+ -iota-> E -q-> W^- -> 0`, `M = Hom_k(W^-, W^+)`, cocycle `omega in
Z^1(R, M)` with `omega(f_r) = 0`). Put `R' := R^op` (primitive idempotents
`f'_r = f_r^op`), apply `D = Hom_k(-, k)` to obtain the exact sequence of left
`R'`-modules
```text
0 -> D(W^-) --q*--> D(E) --iota*--> D(W^+) -> 0,
```
and set `W'^+ := D(W^-)`, `E' := D(E)`, `W'^- := D(W^+)`, `M' := Hom_k(W'^-, W'^+)`,
and `omega'(x^op) := -omega(x)*` (`omega'(x^op)(phi) = -phi compose omega(x)` for
`phi in D(W^+)`).

1. `omega' in Z^1(R', M')` with `omega'(f'_r) = 0`, realizing `(R', E', W'^+)` as
   a Grassmannian system of rank `m` with `d'^-(a) = dim_k W^+(a)` and `d'^+(a) =
   d^-(a)` for every `a in Z_{>=0}^m`.
2. Under the canonical `k`-algebra anti-isomorphisms `tau_{b,a} : R_{b,a} ->~
   R'_{a,b}` (`X |-> X^op`,identifying `(P_a tensor_R V)*` with `P'_a tensor_{R'}
   D(V)`) and `sigma_{b,a} : V_{b,a}(M) ->~ V_{a,b}(M')` (`eps |-> eps*`), one has
   ```text
   (Psi_{eps_a, eps_b}(X))* = -Psi'_{eps_b*, eps_a*}(X^op)
   ```
   for all `a, b in Z_{>=0}^m`, `eps_a in V_a(M)`, `eps_b in V_b(M)`, and `X in
   R_{b,a}`.
3. Consequently, `(R, E, W^+)` is `E`-finite if and only if `(R', E', W'^+)` is
   `E`-finite, and `eps |-> eps*` induces a class-preserving bijection `Z |-> Z'`
   on isomorphism classes of rigid objects (`a(Z') = a(Z)`, `Z` indecomposable iff
   `Z'` indecomposable) reversing `Hom` and `Ext^1`:
   ```text
   End_E(Z') ~= End_E(Z)^op,    Ext^1_{E'}(Z'_1, Z'_2) ~= Ext^1_E(Z_2, Z_1).
   ```

### Proof of Lemma 1.2

For `x, y in R`, `omega'((x^op)(y^op)) = omega'((y x)^op) = -(y omega(x) +
omega(y) x)* = -omega(x)* . (y^op) - (x^op) . omega(y)* = x^op . omega'(y^op) +
omega'(x^op) . y^op` because `(r . phi)(w^+) = phi(r w^+)` on `D(W^+)` and
`(psi . r)(w^-) = psi(r w^-)` on `D(W^-)`. Under the dual splitting `D(E) =
D(W^-) direct-sum D(W^+)`, `x^op . (psi, phi) = (x^op . psi - phi compose omega(x),
x^op . phi)`, matching `(R', E', W'^+)` up to sign on `W'^+` (`(psi, phi) |->
(-psi, phi)` intertwines `-omega(x)*` with `+omega'(x^op)`). For `X in R_{b,a}`,
`(omega_{b,a}(X) + X . eps_a - eps_b . X)* = -omega'_{a,b}(X^op) + eps_a* . X^op -
X^op . eps_b* = -Psi'_{eps_b*, eps_a*}(X^op)`. Thus `Psi_{eps_a}` is surjective iff
`Psi'_{eps_a*}` is surjective, `ker(Psi'_{eps_a*}) = ker(Psi_{eps_a})^op` is local
iff `ker(Psi_{eps_a})` is local, and `coker(Psi'_{eps_b*, eps_a*}) ~=
coker(Psi_{eps_a, eps_b})`. QED.

---

### Lemma 1.3 (`g`-vector torsion-pair identity for `tau_Gamma`-rigid modules of `pd <= 1`)

Let `Gamma` be any finite-dimensional algebra over a field `k`, and let `M in
mod-Gamma` be `tau_Gamma`-rigid with minimal projective presentation `0 -> P_1 ->
P_0 -> M -> 0` (`pd_Gamma M <= 1`, `g_Gamma(M) = [P_0] - [P_1] in K_0(proj-Gamma)`).
Then:
```text
T-bar_{g_Gamma(M)}(Gamma) = ^perp(tau_Gamma M) = {X in mod-Gamma : Ext^1_Gamma(M, X) = 0},
F-bar_{g_Gamma(M)}(Gamma) = M^perp = {X in mod-Gamma : Hom_Gamma(M, X) = 0}.
```

### Proof of Lemma 1.3

Recall ([1905.02180v2, Section 3, lines 1971--1976 and Prop. 3.15]) that `U :=
(P_1 -> P_0) in 2-psilt(Gamma)` has `[U] = g_Gamma(M)`, `H^0(U) = M`, and
`H^(-1)(nu U) = tau_Gamma M` (`pd_Gamma M <= 1` means `P_1 -> P_0` is injective,
with no projective summand in `ker(nu P_1 -> nu P_0)` because `P_1 -> P_0` is
minimal). By Yurikusa's theorem (`[1905.02180v2, Prop. 3.15]`) applied to
`theta = [U] in C^+_Gamma(U)`, `F-bar_{g_Gamma(M)}(Gamma) = F-bar_U(Gamma) =
H^0(U)^perp = M^perp` and `T-bar_{g_Gamma(M)}(Gamma) = T-bar_U(Gamma) =
^perp H^(-1)(nu U) = ^perp(tau_Gamma M)`. Since `pd_Gamma M <= 1`, Auslander--Reiten
duality gives `D Ext^1_Gamma(M, X) ~= Hom_Gamma(X, tau_Gamma M)`, so `X in
^perp(tau_Gamma M) <=> Ext^1_Gamma(M, X) = 0`. QED.

---

### Theorem 1 (Rank-`m <= 2` Grassmannian and twisted-derivation orbit finiteness)

Let `k = k-bar` be an algebraically closed field of arbitrary characteristic.

1. Every `E`-finite Grassmannian system `(R, E, W^+)` of rank `m <= 2` over `k`
   has only **finitely many** nonisomorphic indecomposable rigid objects in
   `E(R, E, W^+)`.
2. Consequently, for **every** basic finite-dimensional `k`-algebra `R` of rank
   `m <= 2`, **every** finite-dimensional `R`-bimodule `M`, and **every** cocycle
   `omega in Z^1(R, M)` (`omega(f_r) = 0`) such that `(R, M, omega)` is `E`-finite,
   `E(R, M, omega)` has only **finitely many** nonisomorphic indecomposable rigid
   objects up to isomorphism.

### Proof of Theorem 1

Part (2) follows immediately from Part (1) by `m = 1` closure
([Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems),
`Theorem 3(1)`) and the cone-by-cone fiber induction of
[Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness)
(`Theorem 2(3)`), because in that induction every intermediate cone `C_sigma` has
rank `s = |sigma| <= m <= 2`, so every induced rank-one tensor fiber `(R', M'_1,
omega')` again has rank `s <= 2`.

To prove Part (1), `m = 1` is already closed (`C_1 = T(1)` is unique). Assume for
contradiction that `(R, E, W^+)` is an `E`-finite Grassmannian system of rank
`m = 2` with infinitely many nonisomorphic indecomposable rigid objects, realized
inside `mod-Gamma` (`Gamma = [R, E; 0, k]`, rank `3`, colocal brick `B = (D(W^-),
k, phi_B)` of dimension vector `(c^-_1, c^-_2, 1)`) as `E_Gamma`
([Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness),
`Theorem 3`).

**Step 1 (Unimodular ascending chain and exact wall exchange sequences).**
By [Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems)
(`Theorem 3(3)`), there exist an irrational slope `s_* in R_{>0} \ Q` with
`(1, s_*) notin Sigma_E` and an infinite sequence of pairwise nonisomorphic
indecomposable rigid modules `Z_0 = C_1, Z_1, Z_2, ...` in `E_Gamma <= mod-Gamma`
with `a(Z_t) = (x_t, y_t)` (`x_0 = 1, y_0 = 0`; `x_t, y_t in Z_{>0}` for `t >= 1`)
such that:

- `x_t y_{t+1} - y_t x_{t+1} = 1` for all `t >= 0` (so `y_t / x_t` strictly
  increases to `s_*`, and `x_t -> infinity` because `s_* > 0` is irrational);
- for every `t >= 1`, `a(Z_{t-1}) + a(Z_{t+1}) = mu_t a(Z_t)` for an integer
  `mu_t >= 1`, and either `Ext^1_E(Z_{t+1}, Z_{t-1}) = 0` or
  `Ext^1_E(Z_{t-1}, Z_{t+1}) = 0`;
- for every rigid `Y in E_Gamma` with `y(Y) / x(Y) > s_*` and every `t >= 0`,
  both `Ext^1_E(Z_t, Y) != 0` and `Ext^1_E(Y, Z_t) != 0`.

For each `t >= 1`, since `Z_t` is rigid of class `a(Z_t)`, uniqueness of rigid
objects in each class ([Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness),
`Theorem 1(4)`) gives `T(mu_t a(Z_t)) ~= Z_t^(mu_t)`. Applying Lemma 1.1 to the
one-sided `Ext^1_E`-orthogonal pair `{Z_{t-1}, Z_{t+1}}` therefore yields a short
exact sequence in `mod-Gamma` of at least one of the two types:

- **Type `+`** at `t`: `0 -> Z_{t+1} --iota_t--> Z_t^(mu_t) --pi_t--> Z_{t-1} -> 0`
  (when `Ext^1_E(Z_{t+1}, Z_{t-1}) = 0`);
- **Type `-`** at `t`: `0 -> Z_{t-1} --iota'_t--> Z_t^(mu_t) --pi'_t--> Z_{t+1} -> 0`
  (when `Ext^1_E(Z_{t-1}, Z_{t+1}) = 0`).

**Step 2 (Nilpotent Nakayama sign-constancy across all `t >= 1`).**
We claim that **no** `t >= 1` can simultaneously admit both a Type `-` sequence at
`t` and a Type `+` sequence at `t + 1`, nor simultaneously admit both a Type `+`
sequence at `t` and a Type `-` sequence at `t + 1`.

1. Suppose `t` admits Type `-` (`pi'_t : Z_t^(mu_t) ->> Z_{t+1}`) and `t + 1`
   admits Type `+` (`pi_{t+1} : Z_{t+1}^(mu_{t+1}) ->> Z_t`). Composing
   `(pi'_t)^(mu_{t+1}) : Z_t^(mu_t mu_{t+1}) ->> Z_{t+1}^(mu_{t+1})` with `pi_{t+1}`
   produces a surjective `Gamma`-module homomorphism
   ```text
   (psi_1, ..., psi_N) : Z_t^(N) ->> Z_t    (N := mu_t mu_{t+1} >= 1),
   ```
   where each component `psi_j : Z_t -> Z_t` factors through `Z_{t+1}` (`psi_j =
   beta_j compose alpha_j` with `alpha_j : Z_t -> Z_{t+1}` and `beta_j : Z_{t+1}
   -> Z_t`). Because `Z_t` and `Z_{t+1}` are nonisomorphic (`a(Z_t) != a(Z_{t+1})`)
   finite-dimensional indecomposable `Gamma`-modules, `End_Gamma(Z_t)` is local
   with nilpotent maximal ideal `m_t := rad End_Gamma(Z_t)` (`m_t^L = 0` for
   `L := dim_k End_Gamma(Z_t) + 1`). If some `psi_j` were NOT in `m_t`, then
   `psi_j` would be an automorphism of `Z_t`, making `alpha_j : Z_t -> Z_{t+1}` a
   split monomorphism, contradicting indecomposability of `Z_{t+1}` and `Z_t !~=
   Z_{t+1}`. Hence `psi_j in m_t` for every `1 <= j <= N`. Surjectivity of
   `(psi_1, ..., psi_N)` means `Z_t = sum_{j=1}^N psi_j(Z_t) <= m_t . Z_t` (where
   `End_Gamma(Z_t)` acts on `Z_t` on the left). Iterating `L` times yields
   `Z_t <= m_t^L . Z_t = 0`, contradicting `Z_t != 0`.
2. Suppose `t` admits Type `+` (`iota_t : Z_{t+1} >-> Z_t^(mu_t)`) and `t + 1`
   admits Type `-` (`iota'_{t+1} : Z_t >-> Z_{t+1}^(mu_{t+1})`). Applying field
   duality `D = Hom_k(-, k) : (mod-Gamma)^op ->~ Gamma-mod` turns `iota_t` and
   `iota'_{t+1}` into surjections `D(Z_t)^(mu_t) ->> D(Z_{t+1})` and
   `D(Z_{t+1})^(mu_{t+1}) ->> D(Z_t)` between nonisomorphic nonzero indecomposable
   finite-dimensional left `Gamma`-modules, giving the identical nilpotent
   endomorphism contradiction `D(Z_t) = 0`.

It follows by induction on `t >= 1` that **either every `t >= 1` admits a Type `+`
sequence, or every `t >= 1` admits a Type `-` sequence**.

**Step 3 (Descending rigid approximations `Y_k` and heart collapse `W_{theta_*}(Gamma) = Filt(B)`).**
Choose rational vectors `(p'_k, q'_k) in Z_{>0}^2` (`k >= 1`) with `q'_k / p'_k`
strictly decreasing to `s_*`. For each `k >= 1`, decompose the unique rigid object
`T(p'_k, q'_k) = direct-sum_{u=1}^s W_{k,u}^(m_{k,u})` (`s <= 2`, `m_{k,u} >= 1`)
into nonisomorphic indecomposables in `E_Gamma`
([Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness),
`Theorem 1(4)`). Every summand `W_{k,u}` has `slope(a(W_{k,u})) != s_*` (since
`s_* notin Q`), and `T(p'_k, q'_k)` cannot have one summand of slope `< s_*` and
another of slope `> s_*`, because their `2`-dimensional rigid cone would then
contain `(1, s_*)`, contradicting `(1, s_*) notin Sigma_E`. Since `(p'_k, q'_k) =
sum_u m_{k,u} a(W_{k,u})` has slope `q'_k / p'_k > s_*`, all summands have slope
`> s_*`, and at least one summand `Y_k := W_{k, u_0}` (`a(Y_k) = (p_k, q_k) in
Z_{>0}^2`) has `s_* < q_k / p_k <= q'_k / p'_k`. Thus `q_k / p_k -> s_*` from
above (`p_k -> infinity` since `s_* notin Q`), and by Step 1 every `k >= 1`
satisfies `Ext^1_E(Y_k, Z_1) != 0` and `Ext^1_E(Z_1, Y_k) != 0`.

Define the limit stability weight in `K_0(proj-Gamma)_R`:
```text
theta_* := (1, s_*, -(c^-_1 + s_* c^-_2)) = lim_{t -> inf} g_Gamma(Z_t) / x_t
                                          = lim_{k -> inf} g_Gamma(Y_k) / p_k.
```
We claim that the semistable heart `W_{theta_*}(Gamma)` in `mod-Gamma` satisfies
**`W_{theta_*}(Gamma) = Filt(B)`**. Since `mod-Gamma` is finite-length,
`W_{theta_*}(Gamma)` is a length abelian category (`[1905.02180v2, Lem. 2.2]`), so
it suffices to show that every simple object `X` of `W_{theta_*}(Gamma)` is
isomorphic to `B`. Let `X` be simple in `W_{theta_*}(Gamma)`, with dimension
vector `dimvec_Gamma(X) = (u_1, u_2, w) in Z_{>=0}^3 \ {0}`.

1. Because `theta_*(X) = (u_1 - w c^-_1) + s_* (u_2 - w c^-_2) = 0` with `u_1 -
   w c^-_1, u_2 - w c^-_2 in Z` and `s_* notin Q`, we MUST have `u_1 = w c^-_1`
   and `u_2 = w c^-_2`, i.e. `dimvec_Gamma(X) = w . dimvec_Gamma(B)` (`w >= 1`,
   since `X != 0`). In particular, `theta_z(X) = 0` for **every** `z in R^2`
   (`theta_z = (z_1, z_2, -d^-(z))`), so `g_Gamma(Z_t)(X) = 0` for all `t >= 1`.
2. Since `X` is `theta_*`-stable (`[1905.02180v2, Lem. 2.2]`) and `X` has only
   finitely many dimension vectors of proper nonzero submodules `0 != Y < X`,
   `delta_X := min_{0 != Y < X} (-theta_*(Y)) > 0`. Because `g_Gamma(Z_t) / x_t
   -> theta_*`, there exists `t_0 >= 1` such that `(g_Gamma(Z_t) / x_t)(Y) < 0`
   for every proper nonzero submodule `0 != Y < X` and all `t >= t_0`. Combined
   with `g_Gamma(Z_{t_0})(X) = 0`, this means `X` is `g_Gamma(Z_{t_0})`-stable,
   hence a **simple object** of `W_{g_Gamma(Z_{t_0})}(Gamma) = W_{Z_{t_0}}(Gamma)`.
3. By [Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems)
   (`Theorem 3(2)` applied to `F = Z_{t_0}`, `s = 1`, `m = 2`), `W_{Z_{t_0}}(Gamma)
   ~= mod B_{Z_{t_0}}` has rank `m + 1 - s = 2`, so it has **at most two** simple
   objects up to isomorphism: `X_1 = B` and a second simple object `X_2`, with
   Asai's projection `pi_{Z_{t_0}}(theta) = theta(B)[P_1^{B_{Z_{t_0}}}] +
   theta(X_2)[P_2^{B_{Z_{t_0}}}]` mapping `[Z_{t_0 + 1}] = g_Gamma(Z_{t_0 + 1})`
   to `+-[P_2^{B_{Z_{t_0}}}]`. Hence `g_Gamma(Z_{t_0 + 1})(X_2) = +-1 != 0`,
   whereas `g_Gamma(Z_{t_0 + 1})(X) = 0` by (1)! Thus `X !~= X_2`, forcing
   `X ~= B` and `W_{theta_*}(Gamma) = Filt(B)`.

**Step 4 (Homological extinction contradiction).**

- **Case `+` (every `t >= 1` admits a Type `+` sequence `0 -> Z_{t+1} ->
  Z_t^(mu_t) -> Z_{t-1} -> 0`).**
  We prove by induction on `t >= 1` that `Ext^1_Gamma(Z_t, Z_1) = 0` for **all**
  `t >= 1`. For `t = 1`, `Z_1` is rigid (`Ext^1_Gamma(Z_1, Z_1) = 0`); for `t = 2`,
  `Z_1 direct-sum Z_2` is rigid (`det(a(Z_1), a(Z_2)) = 1` comes from the interior
  wall mutation at `Z_1`), so `Ext^1_Gamma(Z_2, Z_1) = 0`. For `t >= 2`, assume
  `Ext^1_Gamma(Z_t, Z_1) = 0`, and apply `Hom_Gamma(-, Z_1)` to `0 -> Z_{t+1} ->
  Z_t^(mu_t) -> Z_{t-1} -> 0`:
  ```text
  Ext^1_Gamma(Z_t, Z_1)^(mu_t) -> Ext^1_Gamma(Z_{t+1}, Z_1) -> Ext^2_Gamma(Z_{t-1}, Z_1).
  ```
  Since `pd_Gamma Z_{t-1} <= 1` ([Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness),
  `Theorem 3(2)`), `Ext^2_Gamma(Z_{t-1}, Z_1) = 0`, and `Ext^1_Gamma(Z_t, Z_1) = 0`
  by the induction hypothesis, forcing `Ext^1_Gamma(Z_{t+1}, Z_1) = 0`!

  By Lemma 1.3, `Ext^1_Gamma(Z_t, Z_1) = 0` means `Z_1 in T-bar_{g_Gamma(Z_t)}(Gamma)`
  for every `t >= 1`, i.e. `(g_Gamma(Z_t) / x_t)(Q) >= 0` for every quotient
  `Z_1 ->> Q` in `mod-Gamma`. Passing to `t -> infinity` gives `theta_*(Q) >= 0`
  for every quotient `Z_1 ->> Q`, i.e. `Z_1 in T-bar_{theta_*}(Gamma)`.

  Suppose `Z_1` had a nonzero quotient `Z_1 ->> Q != 0` with `theta_*(Q) = 0`.
  Because `Q` is a quotient of `Z_1 in T-bar_{theta_*}(Gamma)`, `Q in
  T-bar_{theta_*}(Gamma)`; and for any submodule `K <= Q`, `theta_*(Q/K) >= 0`
  implies `theta_*(K) = theta_*(Q) - theta_*(Q/K) <= 0`, so `Q in
  F-bar_{theta_*}(Gamma)`. Thus `0 != Q in W_{theta_*}(Gamma) = Filt(B)` (Step 3),
  so `Q` admits a nonzero epimorphism `Q ->> B`, giving a nonzero composite
  `Z_1 ->> Q ->> B`, which contradicts `Hom_Gamma(Z_1, B) = 0`
  ([Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness),
  `Theorem 3(3)`)!

  Hence `theta_*(Q) > 0` for **every** nonzero quotient `Z_1 ->> Q != 0` in
  `mod-Gamma`. Because `Z_1` is finite-dimensional, `{dimvec_Gamma(Q) : Z_1 ->>
  Q != 0}` is a **finite** set, so `eps_0 := min_{Z_1 ->> Q != 0} theta_*(Q) > 0`.
  Since `g_Gamma(Y_k) / p_k -> theta_*` as `k -> infinity`, choosing `k` large
  gives `(g_Gamma(Y_k) / p_k)(Q) > 0` for all nonzero quotients `Z_1 ->> Q != 0`,
  so `Z_1 in T_{g_Gamma(Y_k)}(Gamma) <= T-bar_{g_Gamma(Y_k)}(Gamma)`. By Lemma 1.3,
  this means `Ext^1_E(Y_k, Z_1) = Ext^1_Gamma(Y_k, Z_1) = 0`, contradicting Step 3!

- **Case `-` (every `t >= 1` admits a Type `-` sequence `0 -> Z_{t-1} ->
  Z_t^(mu_t) -> Z_{t+1} -> 0`).**
  Pass to the dual `E`-finite Grassmannian system `(R', E', W'^+)` of Lemma 1.2,
  which has `a(Z'_t) = a(Z_t)` and `a(Y'_k) = a(Y_k)`. Because every `t >= 1` had
  `Ext^1_E(Z_{t-1}, Z_{t+1}) = 0` in `(R, E, W^+)`, Lemma 1.2(3) gives
  `Ext^1_{E'}(Z'_{t+1}, Z'_{t-1}) = 0` for **every** `t >= 1` in `(R', E', W'^+)`.
  By Lemma 1.1 applied inside `E(R', E', W'^+)`, every `t >= 1` admits a **Type `+`**
  sequence `0 -> Z'_{t+1} -> (Z'_t)^(mu_t) -> Z'_{t-1} -> 0` in `mod-Gamma'`!
  Applying Case `+` verbatim to `(R', E', W'^+)` yields `Ext^1_{E'}(Y'_k, Z'_1) = 0`
  for sufficiently large `k`, which by Lemma 1.2(3) means `Ext^1_E(Z_1, Y_k) = 0`,
  again contradicting Step 3!

Both cases are impossible, completing the proof of Theorem 1. QED.

---

## 2. Faithful reduction, subquotient Grassmannian descent, and failure of pairwise `g`-convexity

### Theorem 2 (Subquotient descent and explicit `mu = 3` Grassmannian system)

Let `k = k-bar` be an algebraically closed field of arbitrary characteristic, and
let `(R, E, W^+)` be a Grassmannian system of rank `m >= 1` (`0 -> W^+ -> E -> W^-
-> 0`, `d^+(a) = dim_k(P_a tensor_R W^+)`, `d^-(a) = dim_k(P_a tensor_R W^-)`).

1. **Faithful reduction and full-Grassmannian equivalence**:
   - Let `I_E := ann_R(E) = {x in R : x E = 0}`, and let `R-tilde` be the basic
     algebra underlying `R / I_E` (obtained by discarding vertices `r` with
     `f_r E = 0`, each of which contributes a decoupled summand `C_r` with
     `Ext^1_E(C_r, -) = 0 = Ext^1_E(-, C_r)`, and modding out `I_E intersect
     rad R`). On the remaining active vertices, `(R / I_E)_a` acts identically on
     `E(a)` with `(I_E intersect rad R)_a <= ker(Psi_eps)` nilpotent, preserving
     `E`-finiteness and localness of generic stabilizers identically.
   - `(R, E, W^+)` is `E`-finite if and only if for every `a in Z_{>=0}^m`, `G_a`
     has an open dense orbit `O(a) <= Gr(d^-(a), E(a))` AND `O(a) intersect
     U_{W^+}(a) != empty`.
2. **Subquotient Grassmannian descent**: Let `0 <= S_1 < S_2 <= E` be left
   `R`-submodules of `E` with subquotient `U := S_2 / S_1`, and write `d_{S_i}(a)
   := dim_k(P_a tensor_R S_i)` (`i = 1, 2`) and `U(a) := P_a tensor_R U`. If
   `(R, E, W^+)` is `E`-finite, then for **every** `a in Z_{>=0}^m` satisfying
   ```text
   d_{S_1}(a) <= d^+(a) <= d_{S_2}(a),
   ```
   the group `(R / ann_R(U))_a^x` has a Zariski-open dense orbit in
   `Gr(d_{S_2}(a) - d^+(a), U(a))`. In particular, when `(rad R) U = 0` (`u_r :=
   dim_k(f_r U)`), the star quiver `Q_star` with vertices `{1, ..., m, *}` and
   `u_r` arrows `r -> *` has an open dense `(prod_r GL_{a_r}(k) x GL_{r(a)}(k))`-orbit
   at dimension vector `(a_1, ..., a_m, r(a))` (`r(a) := d_{S_2}(a) - d^+(a)`),
   forcing `sum_{r=1}^m a_r^2 + r(a)^2 - r(a) sum_{r=1}^m u_r a_r >= 1` whenever
   `(a, r(a)) != 0`.
3. **Failure of pairwise `g`-convexity (`mu = 3`) over every `k = k-bar`**:
   Let `R := k x k[t]/(t^3)` (`m = 2`, primitive idempotents `f_1 = (1, 0)`,
   `f_2 = (0, 1)`), `W^+ := f_1 R = k` (`b^+ = (1, 0)`), `W^- := k[t]/(t^3)`
   (`c^- = (0, 3)`), and `omega := 0` (`E = W^+ direct-sum W^-`). Then `(R, E, W^+)`
   is `E`-finite over **every** algebraically closed field `k` of arbitrary
   characteristic, has **exactly `6`** nonisomorphic indecomposable rigid objects
   with class vectors `(1,0), (3,1), (2,1), (3,2), (1,1), (0,1)`, and satisfies
   the interior wall exchange relations
   ```text
   (3, 1) + (3, 2) = 3 (2, 1)    and    (3, 2) + (0, 1) = 3 (1, 1)    (mu = 3 > 2),
   ```
   refuting pairwise `g`-convexity (`sum mu_u <= 2`) for `E`-finite Grassmannian
   systems.

### Proof of Theorem 2

**Part (1).** If `f_{r_0} E = 0`, then `f_{r_0} M = 0 = M f_{r_0}` and `omega(f_{r_0}
R) = 0 = omega(R f_{r_0})`, so `C_{r_0} = T(e_{r_0})` splits off orthogonally from
every `T(a)`. Once `f_r E != 0` for all `r`, `I_E <= rad R` is nilpotent (`e_r notin
I_E`), `(I_E)_a` acts as `0` on `E(a)` (hence preserves every `L in Gr(d^-(a), E(a))`
and lies in `ker(Psi_eps)`), and localness of `ker(Psi_eps)` is invariant modulo the
nilpotent ideal `(I_E)_a`. The open-orbit characterization in `Gr(d^-(a), E(a))` is
[Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness),
`Theorem 3(1)`, because `U_{W^+}(a)` is Zariski-open and dense in the irreducible
variety `Gr(d^-(a), E(a))`.

**Part (2).** Since `P_a` is projective in `mod-R`, `0 -> S_1(a) -> S_2(a) -pi->
U(a) -> 0` is exact inside `E(a)` (`S_i(a) = P_a tensor_R S_i`), with `dim_k E(a)
= d^+(a) + d^-(a)`. Assume `d_{S_1}(a) <= d^+(a) <= d_{S_2}(a)` and put `r :=
d_{S_2}(a) - d^+(a)`, so `0 <= r <= min(d^-(a), dim_k U(a))` (`r <= d^-(a)` because
`d_{S_2}(a) <= dim_k E(a) = d^+(a) + d^-(a)`). For any `L in Gr(d^-(a), E(a))`,
`dim_k(L + S_2(a)) <= dim_k E(a)` gives `dim_k(L intersect S_2(a)) >= d^-(a) +
d_{S_2}(a) - (d^+(a) + d^-(a)) = r`, with equality iff `L + S_2(a) = E(a)`. Hence
```text
Omega_U(a) := {L in Gr(d^-(a), E(a)) : L + S_2(a) = E(a) and L intersect S_1(a) = 0}
```
is Zariski-open in `Gr(d^-(a), E(a))`. For any `K-bar in Gr(r, U(a))`, choosing a
subspace `K_0 <= pi^(-1)(K-bar) <= S_2(a)` complementary to `S_1(a)` (`dim_k K_0
= r`) and a subspace `C <= E(a)` complementary to `S_2(a)` (`dim_k C = dim_k E(a)
- d_{S_2}(a) = d^-(a) - r >= 0`) produces `L := K_0 direct-sum C in Omega_U(a)`
with `L intersect S_2(a) = K_0` and `pi(L intersect S_2(a)) = K-bar`. Thus
`Omega_U(a)` is **nonempty**, and on `Omega_U(a)` the tautological rank-`d^-(a)`
subbundle `L_taut <= E(a) tensor O_{Omega_U}` surjects onto `(E(a)/S_2(a)) tensor
O_{Omega_U}`, so its kernel `K_taut` is a rank-`r` locally free subbundle of
`S_2(a) tensor O_{Omega_U}` injecting fiberwise into `U(a) tensor O_{Omega_U}`,
defining a surjective `G_a`-equivariant morphism of `k`-varieties
`Phi_U : Omega_U(a) ->> Gr(r, U(a))`, `L |-> pi(L intersect S_2(a))`.

If `(R, E, W^+)` is `E`-finite, the open dense orbit `O(a) = G_a . L_0` in
`Gr(d^-(a), E(a))` meets `Omega_U(a)` (`L_0 in Omega_U(a)` after `G_a`-translation),
and `G_a . L_0 <= Omega_U(a)` is dense in `Omega_U(a)`. Hence `(R / ann_R(U))_a^x
. Phi_U(L_0) = Phi_U(G_a . L_0)` is a homogeneous orbit (constructible by
Chevalley's theorem) that is dense in `Gr(r, U(a))` by surjectivity of `Phi_U`,
and therefore Zariski-open and dense in `Gr(r, U(a))`! When `(rad R) U = 0`,
`(R / ann_R(U))_a^x` acts through `prod_{r=1}^m GL_{a_r}(k)`, and open orbits in
`Gr(r(a), direct-sum_r (k^(u_r))^(a_r))` correspond identically (passing to
quotient maps `E_r^(a_r) ->> k^(d^-(a) - ...)` or submodules of rank `r(a)`) to
open orbits of `Q_star` at `(a_1, ..., a_m, r(a))` (`dim_k End_{Q_star} >= 1`).

**Part (3).** Give `W^- = k[t]/(t^3)` the `k`-basis `(t^2, t, 1)` so multiplication
by `t` has matrix `N = [0, 1, 0; 0, 0, 1; 0, 0, 0]`. For `a = (x, y)` and `b =
(x', y')`, `R_{b,a} = M_{x' x x}(k) x M_{y' x y}(k[t]/(t^3))`, `V_{b,a}(M) =
M_{x' x 3y}(k)`, `Q(x, y) = x^2 + 3 y^2 - 3 x y`, and `Psi_{eps, eps'}(A, B_0 +
t B_1 + t^2 B_2) = A eps - eps' (B_0 kron I_3 + B_1 kron N + B_2 kron N^2)`. Set
`v_0 = (1,0)`, `v_1 = (3,1)`, `v_2 = (2,1)`, `v_3 = (3,2)`, `v_4 = (1,1)`,
`v_5 = (0,1)`, with parameters `eps_0 = 0_{1x0}`, `eps_1 = I_3`, `eps_2 = [1,0,0;
0,1,0]`, `eps_3 = [1,0,0,0,0,0; 0,1,0,1,0,0; 0,0,0,0,1,0]`, `eps_4 = [1,0,0]`,
and `eps_5 = 0_{0x3}` (`Z_i := N(v_i, eps_i)`).

Over `Z` (hence over every field `k` of arbitrary characteristic), the integer
matrices of `Psi_{eps_i, eps_i}` (`0 <= i <= 5`) and of `Psi_{eps_i, eps_{i+1}}`,
`Psi_{eps_{i+1}, eps_i}` (`0 <= i <= 4`) have Hermite normal form of determinant
`+-1`, so all `Z_0, ..., Z_5` are rigid and each consecutive pair `Z_i direct-sum
Z_{i+1}` (`0 <= i <= 4`) is rigid. Moreover:

- `dim_k End(Z_i) = Q(v_i) = 1` for `i in {0, 2, 4}`, so `End(Z_i) ~= k` is local;
- `End(Z_1) ~= End(Z_5) ~= k[t]/(t^3)` is local;
- `End(Z_3) = ker(Psi_{eps_3})` has `k`-basis `1 = (I_3, I_2)`, `u = (-N, -[0,1;
  0,0] - t [1,0; 0,0] + t^2 [0,0; 1,0])`, and `u^2 = (N^2, -t [0,1; 0,0] + t^2
  [0,0; 1,0])` (`u^3 = 0`), so `End(Z_3) ~= k[u]/(u^3)` is local over every field `k`!

Because `det(v_i, v_{i+1}) = 1` for `0 <= i <= 4`, the five unimodular cones
`Z_{>=0} v_i + Z_{>=0} v_{i+1}` partition `Z_{>=0}^2`: every `(x, y) in Z_{>=0}^2`
writes as `k_i v_i + k_{i+1} v_{i+1}` (`k_i, k_{i+1} in Z_{>=0}`), giving the
rigid object `T(x, y) ~= Z_i^(k_i) direct-sum Z_{i+1}^(k_{i+1})`. By uniqueness
of `T(x, y)` and Krull--Schmidt, `(R, E, W^+)` is `E`-finite over every `k = k-bar`,
`{Z_0, ..., Z_5}` is the complete list of indecomposable rigid objects, and
`v_1 + v_3 = 3 v_2`, `v_3 + v_5 = 3 v_4` have multiplicity `mu = 3`. QED.

---

## 3. Two-sided-socle closed half-space coverage and disjoint socle supports

In Section 3 we use **left `A`-modules** (`A-mod`, `P_i = A e_i`, `S_i = P_i /
J P_i` for `1 <= i <= n`, `J = rad A`) to match Section 2 of
[diagonal-socle note](2026-11-11-135733-diagonal-socle-fan-invariance-and-jasso-corner-descent.md)
and [Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems).

### Theorem 3 (Closed half-space coverage across a brick-finite two-sided-socle cut)

Let `A` be a basic finite-dimensional `E`-finite algebra over `k = k-bar` of
arbitrary characteristic with primitive orthogonal idempotents `e_1, ..., e_n`,
`J = rad A`, and `I_2 = {x in J : J x = 0 = x J}`.

1. **Closed half-space finite cone cover**: Suppose `0 != gamma_0 in e_{i_0} I_2
   e_{j_0}` (`1 <= i_0, j_0 <= n`), put `I_1 := k gamma_0` and `C_1 := A / I_1`,
   and assume `C_1` is brick-finite (`|2-silt(C_1)| < infinity`). Define
   ```text
   S_-(gamma_0) := {T in 2-silt(A) : F_T(A) in torf(C_1)},
   S_+(gamma_0) := {T in 2-silt(A) : T_T(A) in tors(C_1)}.
   ```
   Then `|S_-(gamma_0)| <= |2-silt(C_1)| < infinity`, `|S_+(gamma_0)| <=
   |2-silt(C_1)| < infinity`, and in `K_0(A-proj)_R`:
   ```text
   {eta in K_0(A-proj)_R : eta(S_{i_0}) >= 0} <= union_{T in S_-(gamma_0)} C_A(T) <= Sigma(A),
   {eta in K_0(A-proj)_R : eta(S_{j_0}) <= 0} <= union_{T in S_+(gamma_0)} C_A(T) <= Sigma(A).
   ```
   Consequently, every indecomposable `X in 2-psilt(A)` with `[X](S_{i_0}) >= 0`
   (respectively `[X](S_{j_0}) <= 0`) is an indecomposable direct summand of some
   `T in S_-(gamma_0)` (respectively `T in S_+(gamma_0)`), so there are at most
   `n |2-silt(C_1)|` such indecomposable `X` of each kind.
2. **Disjoint left/right two-sided-socle supports and mixed-sign confinement**:
   Suppose `A` is a `(rank A, dim_k A)`-minimal counterexample to Demonet's
   conjecture over `k = k-bar`, and set
   ```text
   L(I_2) := {i in {1, ..., n} : e_i I_2 != 0},
   R(I_2) := {j in {1, ..., n} : I_2 e_j != 0}.
   ```
   Then `L(I_2) != empty`, `R(I_2) != empty`, **`L(I_2) intersect R(I_2) = empty`**,
   and the closed complement `K_0(A-proj)_R \ Omega(I_2)` of the open cone
   ```text
   Omega(I_2) := {eta in K_0(A-proj)_R : eta(S_i) < 0 (forall i in L(I_2))
                                     and eta(S_j) > 0 (forall j in R(I_2))}
   ```
   is covered by finitely many cones `C_A(T)` (`T in 2-silt(A)`). In particular,
   every missing weight `eta notin Sigma(A)` belongs to `Omega(I_2)`, and all but
   finitely many indecomposable `X = (Q^(-1) -> Q^0) in 2-psilt(A)` (`min(b_t,
   c_t) = 0`) have `c_i >= 1` for every `i in L(I_2)` and `b_j >= 1` for every
   `j in R(I_2)`.

### Proof of Theorem 3

**Part (1).** Because `C_1` is brick-finite (`tau`-tilting finite), Demonet--Iyama--Jasso
(`[DIJ, Thms. 1.2, 3.8]`) gives `|torf(C_1)| = |tors(C_1)| = |2-silt(C_1)| <
infinity`. By Adachi--Iyama--Reiten (`[AIR, Thms. 2.7, 3.2]`; `[1905.02180v2,
Prop. 3.10]`), both maps `T |-> F_T(A)` and `T |-> T_T(A)` are injective on
`2-silt(A)`, whence `|S_-(gamma_0)| <= |torf(C_1)| = |2-silt(C_1)| < infinity` and
`|S_+(gamma_0)| <= |tors(C_1)| = |2-silt(C_1)| < infinity`.

Let `q in K_0(A-proj)_Q` satisfy `q(S_{i_0}) > 0`, and let `M in F_q(A) = {Y in
A-mod : q(Z) < 0 for all 0 != Z <= Y}`. Suppose `gamma_0 M != 0`. Because `J
gamma_0 = 0` and `e_u gamma_0 = delta_{u, i_0} gamma_0`, `Z := gamma_0 M` is a
nonzero `A`-submodule of `M` isomorphic to `S_{i_0}^(d)` (`d = dim_k Z >= 1`),
giving `q(Z) = d . q(S_{i_0}) > 0`, contradicting `M in F_q(A)`! Thus `gamma_0 M =
0` (`I_1 M = 0`) for every `M in F_q(A)`, so `F_q(A) = F_q(C_1) in torf(C_1)`
(using that `C_1-mod <= A-mod` has identical submodules and `q|_{C_1-mod}` agrees
with `q` under `K_0(A-proj)_Q ~= K_0(C_1-proj)_Q`).

Clearing a positive integer denominator `N >= 1` of `q`, `E`-finiteness of `A`
places `N q in K_0(A-proj)` inside `C^+_A(U)` for some `U in 2-psilt(A)`, so `q =
(1/N)(N q) in C^+_A(U)`. By Yurikusa's theorem (`[1905.02180v2, Prop. 3.15]`),
`(T-bar_q(A), F_q(A)) = (T-bar_U(A), F_U(A))`. Let `T = T_{Bong}(U) in 2-silt(A)`
be the Bongartz completion of `U` (`[1905.02180v2, lines 2001--2003]`), which
satisfies `U in add(T)` and `T-bar_T(A) = T-bar_U(A)`, hence
```text
F_T(A) = T-bar_T(A)^perp = T-bar_U(A)^perp = F_U(A) = F_q(A) = F_q(C_1) in torf(C_1).
```
Thus `T in S_-(gamma_0)` and `q in C^+_A(U) <= C_A(T) <= union_{T' in S_-(gamma_0)}
C_A(T')`. Since `S_-(gamma_0)` is **finite** and each `C_A(T')` is closed in
`K_0(A-proj)_R`, the union `union_{T' in S_-(gamma_0)} C_A(T')` is closed and
contains `{q in K_0(A-proj)_Q : q(S_{i_0}) > 0}`, which is dense in
`{eta in K_0(A-proj)_R : eta(S_{i_0}) >= 0}`! Taking closures establishes the
first inclusion.

Dually, let `q in K_0(A-proj)_Q` satisfy `q(S_{j_0}) < 0`, and let `M in T_q(A) =
{Y in A-mod : q(Q) > 0 for all Y ->> Q != 0}`. If `gamma_0 M != 0`, put `N(M) :=
{m in M : gamma_0 m = 0}`. Since `gamma_0 J = 0` and `gamma_0 e_u = delta_{u, j_0}
gamma_0`, `N(M)` is an `A`-submodule of `M` containing `J M + (1 - e_{j_0}) M`, so
`Q := M / N(M) ~= S_{j_0}^(d)` (`d = dim_k(gamma_0 M) >= 1`) is a nonzero quotient
of `M` with `q(Q) = d . q(S_{j_0}) < 0`, contradicting `M in T_q(A)`! Thus `T_q(A)
= T_q(C_1) in tors(C_1)`. Choosing `U in 2-psilt(A)` with `q in C^+_A(U)` and
taking its **co-Bongartz completion** `T' = T_{coB}(U) in 2-silt(A)` (`U in add(T')`
and `T_{T'}(A) = T_U(A) = T_q(A) = T_q(C_1) in tors(C_1)`) puts `T' in S_+(gamma_0)`
and `q in C_A(T')`; taking closures gives `{eta : eta(S_{j_0}) <= 0} <=
union_{T' in S_+(gamma_0)} C_A(T')`.

Finally, if `X in 2-psilt(A)` is indecomposable with `[X](S_{i_0}) >= 0`, then
`[X] in C_A(T)` for some `T in S_-(gamma_0)`, so `[X] in C^+_A(U')` for a direct
summand `U'` of `T`. Since `[X] in C^+_A(X) intersect C^+_A(U')`, uniqueness of
presilting cones (`[DIJ, Thm. 6.5]`; `[1905.02180v2, Prop. 3.9(2)]`) gives
`add(X) = add(U') <= add(T)`, so `X` is isomorphic to one of the `n` indecomposable
direct summands of `T`; the `S_+(gamma_0)` bound is identical.

**Part (2).** Since `A` is nonsemisimple, `I_2 != 0`, so `L(I_2) != empty` and
`R(I_2) != empty`. For every `i in L(I_2)` choose `0 != gamma_i^- in e_i I_2
e_{j(i)}`, and for every `j in R(I_2)` choose `0 != gamma_j^+ in e_{i(j)} I_2 e_j`.
By minimality of `A` ([Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems)),
each quotient `A / (k gamma)` is brick-finite, so Part (1) covers `{eta(S_i) >= 0}`
(`i in L(I_2)`) and `{eta(S_j) <= 0}` (`j in R(I_2)`) by finitely many cones of
`2-silt(A)`. If some `t in L(I_2) intersect R(I_2)` existed, then
`K_0(A-proj)_R = {eta(S_t) >= 0} union {eta(S_t) <= 0}` would be covered by
`S_-(gamma_t^-) union S_+(gamma_t^+)`, a finite subset of `2-silt(A)`, forcing `A`
to be `tau`-tilting finite (`[1905.02180v2, Thm. 4.7]`), contradicting that `A` is
brick-infinite! Taking the union over `i in L(I_2)` and `j in R(I_2)` covers
`K_0(A-proj)_R \ Omega(I_2)` by finitely many cones of `2-silt(A)`, confining all
missing weights and all but finitely many indecomposable `X in 2-psilt(A)` to
`Omega(I_2)`. QED.

---

## Canonical implications

- Refines the closing clause of
  [Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems)
  (recording unconditional interior codimension-`<= 2` face finiteness and
  replacing the now-settled `m = 2` infinitude characterization).
- Adds [Claim 47](../CLAIMS.md#47-rank-two-twisted-derivation-systems-are-rigid-finite-and-two-sided-socle-cuts-finitely-cover-coordinate-half-spaces)
  to `threads/brick-semibrick-bicompact/CLAIMS.md`.
- Updates `LEDGER.md`, `ACTIVE.md`, and `coordination/antigravity-5296954f.md`.
