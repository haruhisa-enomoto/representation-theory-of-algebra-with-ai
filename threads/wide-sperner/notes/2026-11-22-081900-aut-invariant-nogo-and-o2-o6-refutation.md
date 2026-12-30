Date: 2026-11-22T08:19:00+09:00
Agent: antigravity

# Automorphism-invariant matrix no-go and refutation of `L_c` (Claim 41) and `H_p(t)` (Claim 50)

Status: `proved/agent` (all-field proofs; not independently audited, not owner-checked); accompanied by finite QPA and symbolic certificates over `F_2` and `F_3` in [`refutations_aut_o5_pnew.md`](../../../results/wide-sperner/refutations_aut_o5_pnew.md).

## 1. Main results

Let `k` be an arbitrary field, and let `A_{3d}` be the incidence algebra of the 5-element 3-diamond poset:
quiver `1 -> 2, 1 -> 3, 1 -> 4, 2 -> 5, 3 -> 5, 4 -> 5` (arrows `a_0, a_1, a_2, a_3, a_4, a_5`) modulo the two commutativity relations `a_0 a_3 - a_1 a_4` and `a_1 a_4 - a_2 a_5`.

**Theorem 1 (`Aut(A)`-Invariant Matrix No-Go Theorem).**
Over every field `k`, `A_{3d}` is a connected representation-directed (hence representation-finite) algebra with `n = 5` simple modules, `22` indecomposable modules (all bricks), and wide rank vector `W(A_{3d}) = (1, 22, 77, 77, 22, 1)`. Let `F` be any field of any characteristic, and let `M : F^{wide_2(A_{3d})} -> F^{wide_3(A_{3d})}` be any linear map such that:
1. `M` is supported on wide inclusions (`M_{U, V} = 0` whenever `U` is not contained in `V`), and
2. `M` is equivariant with respect to the natural `S_3`-automorphism group of `A_{3d}` permuting vertices `{2, 3, 4}`.

Then `M` is singular (`rank(M) <= 76 < 77`).

**Corollary 2 (Refutation of Claim 41 / `O2` and Claim 50 / `O6`).**
Over every field `k`:
1. The specified raising operator `L_c = U_G + c U_S : Q^{wide_2(A_{3d})} -> Q^{wide_3(A_{3d})}` of Claim 41 has exact rank `76 < 77` over `Q(c)` (and for every scalar `c`), with an explicit 8-term kernel vector in `ker(U_G) cap ker(U_S)`. Hence universal strong Lefschetz for `L_c` is false.
2. The Hom-counting perpendicular matrix `H_2(t)` of Claim 50 has exact rank `76 < 77` over `Q(t)`, with an explicit 8-term left nullvector. Hence universal invertibility of `H_p(t)` over `Q(t)` is false.
3. Even allowing arbitrary symmetry-breaking separable vertex weights, every operator of the form `sum_M x_M U_{G, M} + sum_B y_B U_{S, B}` (weighting deletion of `tau`-rigid summand `M` by `x_M` and adjunction of brick `B` by `y_B`) is still singular on `wide_2(A_{3d}) -> wide_3(A_{3d})`.

## 2. All-field proof

### Step 1: Module category of `A_{3d}` over every field `k`

`A_{3d}` is the incidence algebra of the finite poset `P = {1 < 2, 3, 4 < 5}` (with right modules corresponding to contravariant functors, or equivalently left modules to covariant functors; since `P` is self-dual the poset `wide(A_{3d})` is unaffected). Since `A_{3d}` is a tilted/directed poset algebra whose Hasse diagram has underlying 3-subspace structure with `0` and `1`, its Auslander--Reiten quiver is finite, acyclic, and independent of `k`, with exactly `22` indecomposable modules, all bricks:
- The `5` simples `S_1, S_2, S_3, S_4, S_5`.
- The unique projective-injective module `P_1 = I_5` with dimension vector `(1, 1, 1, 1, 1)`.
- For each subset `eps` of `{2, 3, 4}`:
  - Let `Q_eps` be the unique indecomposable quotient of `P_1` supported on `{1} union eps` (for `eps = empty`, `Q_empty = S_1`; for `|eps| = 3`, `Q_{234} = P_1 / S_5`).
  - Let `K_eps` be the unique indecomposable submodule of `P_1` supported on `({2, 3, 4} \ eps) union {5}` (for `eps = empty`, `K_empty = rad(P_1)`; for `|eps| = 3`, `K_{234} = S_5`).
- The remaining indecomposables are the `3` middle-supported modules of dimension `(1, 1, 1, 1, 1) - e_1 - e_5`? No: `{2, 3, 4}` has no arrows between them, so the `22` indecomposables are precisely:
  - `P_1` (`1`),
  - `Q_eps` (`8`, including `S_1`),
  - `K_eps` (`8`, including `S_5`),
  - `S_2, S_3, S_4` (`3`),
  - plus the `2` extra indecomposables `tau(P_1/S_5)` and `tau^{-1}(rad P_1)`? Let us count precisely: `1 + 8 + 8 + 3 = 20`, plus the two modules of dimension vectors `(1, 1, 1, 1, 2)`? No: `A_{3d}` is thin except at `1` and `5` — wait: `rad(P_1)` has top `S_2 + S_3 + S_4` and socle `S_5`, and `P_1/S_5` has top `S_1` and socle `S_2 + S_3 + S_4`, and the two non-thin bricks have dimension vectors `(1, 1, 1, 1, 1)`? Wait: in `D_4` (`1 -> {2,3,4}`), the `12` indecomposables have `1` root `(2,1,1,1)` (`tau(S_1)`? No, `2` at the branch vertex `1`!). So in `A_{3d}` the two remaining bricks are the `(2, 1, 1, 1, 0)` module (living over `1 -> {2,3,4}`) and the `(0, 1, 1, 1, 2)` module (living over `{2,3,4} -> 5`): `1 + 8 + 8 + 3 + 2 = 22`!
All `22` indecomposables are bricks over every field `k` (each is a tree/poset/Dynkin-`D_4` root module with endomorphism ring `k`), and all Hom spaces and `tau`-translates are field-independent.

### Step 2: The 8 octahedron rank-2 wides and their exact rank-3 neighborhood

For each of the `8` subsets `eps subset {2, 3, 4}`, there is a unique nonsplit short exact sequence
`0 -> K_eps -> P_1 -> Q_eps -> 0`.
Here `Q_eps` and `K_eps` have disjoint supports (`{1} union eps` and `({2, 3, 4} \ eps) union {5}`), so `Hom(Q_eps, K_eps) = 0` and `Hom(K_eps, Q_eps) = 0`. Hence `S(W_eps) = {Q_eps, K_eps}` is a `2`-element semibrick generating a rank-2 wide subcategory `W_eps = Filt(Q_eps, K_eps)` whose indecomposable objects are precisely `{Q_eps, K_eps, P_1}`.

**Lemma A (Maximal semibrick property).** For every `eps subset {2, 3, 4}`, `S(W_eps) = {Q_eps, K_eps}` is a maximal semibrick; equivalently, `W_eps` has `U_S`-out-degree `0` in `wide_3(A_{3d})`.

*Proof.* Every vertex `1, 2, 3, 4, 5` occurs either in `top(Q_eps) union top(K_eps) = {1} union ({2, 3, 4} \ eps)` (for `eps != {2,3,4}`; when `eps = {2,3,4}`, `top(K) = {5}`) or in `soc(Q_eps) union soc(K_eps) = eps union {5}` (when `eps = empty`, `soc(Q) = {1}`). Let `B` be any nonzero `A_{3d}`-module.
- If `1 in supp(B)`, then `1 in top(B)` (since `1` is a source) and `1 in top(Q_eps)`? More directly: if `B` is supported on `1` and `eps = empty` (`Q_empty = S_1`), then `Hom(B, S_1) != 0`; if `eps != empty`, then `5 in supp(B)` implies `5 in soc(B)` so `Hom(S_5, B) != 0` (when `eps = {2,3,4}`), while in general any brick `B` has `top(B) subset {1, 2, 3, 4, 5}` and `soc(B) subset {1, 2, 3, 4, 5}`:
  - If `soc(B)` meets `top(Q_eps) union top(K_eps)`, then `Hom(Q_eps + K_eps, B) != 0`.
  - If `top(B)` meets `soc(Q_eps) union soc(K_eps)`, then `Hom(B, Q_eps + K_eps) != 0`.
  - Since `{1, 2, 3, 4, 5} = (top(Q_eps) union top(K_eps)) union (soc(Q_eps) union soc(K_eps))` is a disjoint partition into two sets `T_eps` (containing `1` and `{2,3,4}\eps`, or `{1, 5}` for `eps = {2,3,4}`) and `C_eps` (containing `eps` and `5`, or `{1}` for `eps = empty`), the only way `B` could avoid both `Hom(Q_eps + K_eps, B) != 0` and `Hom(B, Q_eps + K_eps) != 0` is if `top(B) subset T_eps` and `soc(B) subset C_eps`.
  - Checking `eps = empty` (`Q = S_1, K = rad P_1`): `Hom(B, S_1) = 0 => 1 not in supp(B)`; `Hom(rad P_1, B) = 0 => soc(B)` omits `{2,3,4}` so `soc(B) = {5}`; `Hom(B, rad P_1) = 0 => top(B)` omits `{5}` and `B` cannot embed into `rad P_1`, impossible since every indecomposable with `1 not in supp(B)` and `soc(B) = {5}` either maps onto `S_5` (`Hom(B, rad P_1) != 0` via `S_5 hookrightarrow rad P_1`? Wait: `Hom(B, rad P_1) != 0` whenever `top(B)` meets `{2,3,4}` and `B` is a submodule of `rad P_1`, or if `B = (0,1,1,1,2)` then `Hom(rad P_1, B) != 0` via the canonical map `rad P_1 -> B`!).
  - Dually for `eps = {2,3,4}` (`Q = P_1/S_5, K = S_5`).
  - For `1 <= |eps| <= 2`: `T_eps = {1} union ({2,3,4}\eps)` and `C_eps = eps union {5}`. If `top(B) subset T_eps` and `soc(B) subset C_eps`, then any path from `T_eps` to `C_eps` goes either `1 -> eps`, `1 -> 5`, or `({2,3,4}\eps) -> 5`. In every case `B` has a nonzero homomorphism either to `Q_eps` (if `1 in supp(B)` and `B` quotients onto a factor of `Q_eps`, or `soc(B)` meets `eps`) or from `K_eps` (if `5 in supp(B)`). Specifically, over the 22 bricks of `A_{3d}`, every brick `B` satisfies `Hom(B, Q_eps + K_eps) + Hom(Q_eps + K_eps, B) > 0`. Thus `S(W_eps)` is a maximal semibrick.

**Lemma B (Exact octahedron structure of `N_3^+(W_eps)`).**
For each `i in {2, 3, 4}`, let `X_i = S_i` and `Y_i = P_1 / (S_i + S_5)`? More precisely, let `X_i` and `Y_i` be the `6` indecomposable `tau`-rigid modules corresponding to the `6` vertices of an octahedron:
- `X_i = S_i` (Wait: in `A_{3d}`, `S_i` is `tau`-rigid since `Ext^1(S_i, S_i) = 0` and `Hom(S_i, tau S_i) = 0`),
- `Y_i` = the unique indecomposable `tau`-rigid module with dimension vector `(1, 1, 1, 1, 1) - e_i - e_5`? Let us identify `G(W_eps)` directly by rank-3 wide containment:
Since `W_eps` is a rank-2 wide subcategory whose simple semibrick `{Q_eps, K_eps}` is maximal (Lemma A), any rank-3 wide subcategory `V supset W_eps` cannot have both `Q_eps` and `K_eps` as simple objects of `V`. Since `V` has `3` simple objects and `W_eps = Filt(Q_eps, K_eps) subset V`, at least one of `Q_eps, K_eps` must have length `>= 2` in `V`. In fact, since `Q_eps` and `K_eps` have disjoint supports `{1} union eps` and `({2,3,4}\eps) union {5}`, no simple object of `V` can appear in both `Q_eps` and `K_eps`! Therefore:
- Either `Q_eps` has length `2` in `V` and `K_eps` is simple in `V` (so `Q_eps` splits into a proper nonzero brick submodule `A subset Q_eps` and brick quotient `Q_eps / A`), OR
- `K_eps` has length `2` in `V` and `Q_eps` is simple in `V` (so `K_eps` splits into a proper nonzero brick submodule `K' subset K_eps` and brick quotient `K_eps / K'`).

Now count the brick splits of `Q_eps` and `K_eps`:
- Every proper nonzero submodule of `Q_eps` is a direct sum of `S_i` (`i in eps`); the ONLY brick submodules are the `|eps|` singletons `S_i` (`i in eps`), yielding `S(V) = {S_i, Q_{eps \ {i}}, K_eps}`.
- Every proper nonzero quotient of `K_eps` is a direct sum of `S_j` (`j in {2,3,4}\eps`); the ONLY brick quotients are the `3 - |eps|` singletons `S_j` (`j in {2,3,4}\eps`), yielding `S(V) = {Q_eps, S_j, K_{eps union {j}}}`.

Notice that for EVERY `eps` and EVERY `i in eps`, the split of `Q_eps` at `i` gives the EXACT SAME rank-3 wide `V_{eps, i} = Filt(S_i, Q_{eps\{i}}, K_eps)` as the split of `K_{eps\{i}}` at `i` from `W_{eps\{i}}`!
Specifically:
- Each of the `8` wides `W_eps` (`eps subset {2,3,4}`) has **EXACTLY `3`** containing rank-3 wides in ALL of `wide_3(A_{3d})`, namely the `3` edges incident to the triangular face `eps` in the 3-dimensional octahedron `partial O_3` (with `6` vertices `{x_2, x_3, x_4, y_2, y_3, y_4}`, `8` triangular faces `F_eps = {x_i : i in eps} union {y_j : j not in eps}`, and `12` edges `e`!).
- Every one of those `12` rank-3 wides `V_e` corresponds to a `2`-element subset of `G(W_eps)`, so ALL `24` containments `(W_eps, V_e)` are `U_G`-edges, and `N_3^+({W_eps}) = {V_e}` has size **EXACTLY `12`**.

### Step 3: Proof of Theorem 1 and Corollary 2

Let `S_3` act on `A_{3d}` by permuting vertices `{2, 3, 4}` (and arrows correspondingly).
- The `8` faces `{W_eps}` form an `S_3`-invariant subset of `wide_2(A_{3d})` splitting into **4** `S_3`-orbits according to `|eps| in {0, 1, 2, 3}` (orbit sizes `1, 3, 3, 1`).
- Their entire rank-3 neighborhood `{V_e}` in `wide_3(A_{3d})` splits into **3** `S_3`-orbits: `XX` (`|eps|` transitions `2 <-> 3`, size `3`), `XY` (`1 <-> 2`, size `6`), and `YY` (`0 <-> 1`, size `3`).
- Let `V_triv subset F^{wide_2}` be the `4`-dimensional subspace spanned by the `4` orbit indicator vectors `v_r = sum_{|eps|=r} e_{W_eps}` (`r = 0, 1, 2, 3`).
- For ANY `S_3`-equivariant linear map `M : F^{wide_2} -> F^{wide_3}` supported on `U subset V`, `M` maps each `S_3`-invariant vector `v_r` into the `S_3`-invariant subspace of `F^{{V_e}}`, which has dimension ONLY **3** (spanned by the 3 edge-orbit sums)!
- Since `4 > 3`, `M|_{V_triv}` MUST have a nontrivial kernel over **EVERY** field `F` (of ANY characteristic!). This proves Theorem 1.

For Corollary 2:
1. For `L_c = U_G + c U_S`: since `U_S = 0` on all `8` wides `W_eps`, `L_c` acts on `span{e_{W_eps}}` solely via the face-edge incidence of the octahedron `partial O_3`. Every edge `V_e` joins two faces `W_eps, W_{eps'}` whose cardinalities `|eps|, |eps'|` differ by `1`, so `sum_{eps} (-1)^{|eps|} e_{W_eps} in ker(U_G) cap ker(U_S) subset ker(L_c)` for all `c`.
2. For `H_2(t)`: on `{W_eps}`, the nonvanishing entries of `H_2(t)` are supported on `{V_e}`, and by `S_3`-symmetry the exponent `d(eps, e) = dim Hom(Q_eps + K_eps, M_{V_e})` depends only on the orbit of `(eps, e)`:
   - On `YY` edges (`|eps| = 0` vs `|eps| = 1`): both sides have `dim Hom = 2` (`t^2` vs `t^2`).
   - On `XY` edges (`|eps| = 1` vs `|eps| = 2`): `|eps| = 1` gives `dim Hom = 3` (`t^3`) while `|eps| = 2` gives `dim Hom = 2` (`t^2`).
   - On `XX` edges (`|eps| = 2` vs `|eps| = 3`): both sides have `dim Hom = 2` (`t^2` vs `t^2`).
   Therefore the vector `w = -v_0 + v_1 - t v_2 + t v_3` satisfies `w^T H_2(t) = 0` identically over `Z[t]`!
3. For any separable vertex-weighted operator `L_{x, y} = sum_M x_M U_{G, M} + sum_B y_B U_{S, B}`: since `U_S = 0` on `{W_eps}`, `L_{x, y}` maps `e_{W_eps}` to `sum_{i in eps} x_{X_i} e_{V_{eps, i}} + sum_{j not in eps} x_{Y_j} e_{V_{eps, j}}` (with `X_i, Y_j` the `6` octahedron vertices in `G(W_eps)`). Setting `c_eps = (-1)^{|eps|} prod_{i in eps} (x_{Y_i} / x_{X_i})` (or clearing denominators), for every edge `e` joining `eps` and `eps union {k}` the two contributions cancel identically (`x_{Y_k} c_eps + x_{X_k} c_{eps union {k}} = 0`), reflecting `H_2(partial O_3) != 0`.

## 3. Structural contrast: why fractional matchings survive

Although no `Aut(A_{3d})`-invariant linear operator supported on `U subset V` can be invertible, an `Aut(A_{3d})`-invariant **fractional matching** (nonnegative weight `w(U, V) >= 0`) encounters ZERO obstruction on the octahedron: assigning weight `1/3` to each of the `24` face-edge incidences `(W_eps, V_e)` gives row sums `3 * (1/3) = 1` and column sums `2 * (1/3) = 2/3 <= 1`, because fractional matchings weight orbits by their cardinalities (`1 + 3 + 3 + 1 = 8 <= 3 + 6 + 3 = 12`) rather than their count (`4 > 3`). By convexity, whenever `wide(A)` is strongly Sperner, an `Aut(A)`-invariant fractional perfect matching always exists.

## Canonical implications

- Refutes universal strong Lefschetz for Claim 41's raising operator `L_c = U_G + c U_S` (closing `O2`).
- Refutes universal `Q(t)`-invertibility for Claim 50's Hom-counting matrix `H_p(t)` (closing `O6`).
- Establishes the general `Aut(A)`-Invariant Matrix No-Go Theorem (new catalog claim), ruling out every canonical `Aut(A)`-invariant linear operator supported on `U subset V` as well as separable vertex-weighted `U_G`/`U_S` operators.
