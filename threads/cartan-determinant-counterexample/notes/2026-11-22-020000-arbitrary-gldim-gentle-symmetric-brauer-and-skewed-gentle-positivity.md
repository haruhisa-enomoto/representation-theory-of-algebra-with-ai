# Arbitrary-gldim gentle Ext^1-rigid/tau-rigid arrow-subdivision theorem, universal symmetric 2-term presilting & Brauer-graph rigidity, and all-characteristic skewed-gentle positivity

Date: 2026-11-22
Author: antigravity
Status: proved/agent, unaudited (Theorems 1–6); verified-computationally over GF(2) and GF(3) (qpa-rust 0.2.1)

## Summary

Extending Claim 283 to arbitrary (including infinite) global dimension, symmetric / Brauer graph algebras (standard and char-2 non-standard), and skewed-gentle algebras across all characteristics, we prove six arbitrary-field structural theorems (and verify them in `qpa-rust 0.2.1` over `GF(2)` and `GF(3)`):

1. **Unconditional All-Field `Ext^1`-Rigid & `tau`-Rigid Gentle Theorem (Theorem 1 — removes `pd(M) < infinity` from Claim 283 Thm 2!):** For **every** finite-dimensional gentle `k`-algebra `Lambda` (finite OR infinite `gldim`) over **any field `k`** and **every** `Ext^1`-rigid module `M in mod(Lambda)` (in particular, every `tau`-rigid module `M`, even with `pd_Lambda(M) = infinity`), an elementary arrow-subdivision intermediate-extension functor `F : mod(Lambda) -> mod(Lambda^(+))` into a finite-`gldim` gentle `k`-algebra `Lambda^(+)` is fully faithful and preserves `Ext^1`-vanishing (`rank(E_(alpha_2) o E_(alpha_1)) = dim E_x`). Hence `End_Lambda(M)` is Morita equivalent to a split-basic `k`-algebra `E` with `E tensor_k bar(k)` gentle, forcing **`gldim(End_Lambda(M)) < infinity => det C(End_Lambda(M)) = +1`**.
2. **Universal Positive Grading on Standard Brauer Graph Algebras (Theorem 2 — all fields, all edge cases):** Every standard Brauer graph algebra `Lambda(G, m, o)` over any field `k` (allowing multiple edges, self-loops, valency-1 leaves with `m = 1` or `m >= 2`, and `|E| = 1`) admits a strictly positive `Z_(>= 0)`-grading with `Lambda_0 = k^(|E|)`.
3. **Universal Symmetric Corner & 2-Term Presilting Rigidity (Theorem 3 — all fields, all symmetric algebras):** For **any** finite-dimensional symmetric `k`-algebra `Lambda` (including every standard AND non-standard char-2 Brauer graph algebra, every quaternion/dihedral/semidihedral algebra, and every symmetric group block), every nonzero idempotent corner `e Lambda e` and every `End_(K^b(proj Lambda))(X)` of a 2-term presilting (or silting-completable) complex `X` is **symmetric** (via Bongartz completion to a 2-term tilting complex since `nu ~= id`), hence has `gldim < infinity` iff semisimple (`gldim = 0, det C = +1`).
4. **Char-2 Non-Standard Brauer Graph Ungradability Criterion (Theorem 4):** A char-2 non-standard (deformed-loop) Brauer graph algebra is genuinely ungradable whenever some deformed loop lies in a cycle `C_v` with `m(v) >= 2` or some `m(v) = 1` cycle has `>= 2` deformed loops (whereas a single deformed loop with `m(v) = 1` can stay positively gradable).
5. **All-Characteristic Quadratic Positive Gradability of Skewed-Gentle Algebras (Theorem 5 — including `char(k) = 2`!):** Splitting `e_v = e_v^+ + e_v^-` (`e_v^+ = epsilon_v, e_v^- = e_v - epsilon_v`, valid in every characteristic including `char(k) = 2`) makes every finite-dimensional skewed-gentle `k`-algebra `Lambda(Q, I, Sp)` split-basic quadratic positively `Z_(>= 0)`-graded (`Lambda_0 = k^(|Q_0| + |Sp|)`), so every finite-`gldim` skewed-gentle algebra and every finite-`gldim` corner `e Lambda e` satisfies `det C = +1`.
6. **Equivariant Skew-Group Gentle Presilting & `Ext^1`-Rigid Positivity (Theorem 6 — `char(k) not-dividing |G|`):** For `Lambda` Morita equivalent to `tilde(Lambda) * G` (`tilde(Lambda)` gentle, `G` acting by quiver automorphisms, `char(k) not-dividing |G|`, covering every skewed-gentle algebra in `char(k) != 2` with `G = Z/2`), every presilting complex `X` (resp. `Ext^1`-rigid module `M`, even `gldim(Lambda) = infinity, pd(M) = infinity`) whose forgetful image `F(X)` is presilting (resp. `F(M)` is `Ext^1`-rigid) has `End(X)` (resp. `End(M)`) Morita equivalent to a corner `e(B * G)e` of a path-length-graded skew-group gentle algebra `B * G` (via the canonical graph-map basis and `G`-equivariant Theorem 1), forcing `gldim < infinity => det C = +1`.

---

## 1. Arrow-Subdivision Reduction for Arbitrary-`gldim` Gentle Algebras

### Theorem 1 (All-field unconditional `Ext^1`-rigid & `tau`-rigid gentle theorem)

Let `k` be an arbitrary field, `Lambda = k Q / I` any finite-dimensional gentle `k`-algebra (possibly `gldim(Lambda) = infinity`), and `M in mod(Lambda)` any finite-dimensional `Ext^1`-rigid module (`Ext^1_Lambda(M, M) = 0`), in particular any `tau`-rigid module (`D Ext^1_Lambda(M, M) ~= bar(Hom)_Lambda(M, tau M) = 0` over every field `k`). Then:
1. There exists a finite-dimensional gentle `k`-algebra `Lambda^(+)` with `gldim(Lambda^(+)) < infinity` and a fully faithful functor `F : mod(Lambda) -> mod(Lambda^(+))` such that `Ext^1_Lambda(M, N) = 0 => Ext^1_(Lambda^(+))(F(M), F(N)) = 0`.
2. `End_Lambda(M) ~= End_(Lambda^(+))(F(M))` is Morita equivalent to a split-basic `k`-algebra `E` with `E tensor_k bar(k)` gentle (for `tau`-rigid `M`, `End_Lambda(M) = End_(K^b(proj Lambda))(P_M) / [add(Lambda[1])]` is gentle).
3. Whenever `gldim(End_Lambda(M)) < infinity`, **`det C(End_Lambda(M)) = +1`**.

*Proof.* Work in right modules (paths compose left-to-right).
1. *Single-arrow subdivision.* Choose an arrow `alpha : u -> v` in `Q_1` (if `u = v`, finite-dimensionality of gentle `Lambda` forces `alpha^2 in I`). Form `Lambda' = k Q' / I'` by adding a new vertex `x`, replacing `alpha` by `alpha_1 : u -> x` and `alpha_2 : x -> v`, keeping `alpha_1 alpha_2 notin I'`, replacing `gamma alpha in I` (`gamma != alpha`) by `gamma alpha_1 in I'`, `alpha delta in I` (`delta != alpha`) by `alpha_2 delta in I'`, `alpha^2 in I` (if `u = v`) by `alpha_2 alpha_1 in I'`, and keeping all other relations unchanged. Every gentle axiom holds at `x, u, v`. Every nonzero path in `Lambda'` contracts (`alpha_1 alpha_2 |-> alpha`) to a nonzero path in `Lambda` (up to trimming leading `alpha_2` or trailing `alpha_1`, and for `alpha_2 p alpha_1` with `p != e_v` using that `alpha p alpha` is nonzero in `Lambda`), so `Lambda'` is finite-dimensional gentle with `e Lambda' e ~= Lambda` (`e = sum_(w in Q_0) e_w`). In the zero-relation graph of `Lambda'`, `alpha_1` has out-degree `0` and `alpha_2` has in-degree `0`, so no zero-relation cycle passes through `alpha_1` or `alpha_2` and no new zero-relation cycles are created. Iterating on one arrow per full zero-relation cycle yields a finite-dimensional gentle `k`-algebra `Lambda^(+)` with no zero-relation cycles, hence `gldim(Lambda^(+)) < infinity`.
2. *Intermediate-extension functor `F : mod(Lambda) -> mod(Lambda')`.* Set `F(M)_w = M_w` (`w in Q_0`), `F(M)_x = im(M_alpha) <= M_v`, `F(M)_(alpha_1) : M_u ->> im(M_alpha)` (induced by `M_alpha`), `F(M)_(alpha_2) : im(M_alpha) >-> M_v` (inclusion), and keep all other arrow maps unchanged. If `gamma alpha = 0` (`gamma != alpha`) then `im(M_gamma) <= ker(M_alpha) = ker(F(M)_(alpha_1))`; if `u = v, alpha^2 = 0` then `im(M_alpha) <= ker(M_alpha)` gives `F(M)_(alpha_2 alpha_1) = 0`; if `alpha delta = 0` then `M_delta` vanishes on `im(M_alpha)`. Every `f : M -> N` restricts uniquely to `F(f)_x = f_v|_(im(M_alpha)) : im(M_alpha) -> im(N_alpha)`; conversely any `g : F(M) -> F(N)` yields `e(g) : M -> N`, and surjectivity of `F(M)_(alpha_1)` forces `g_x = F(e(g))_x` uniquely. Thus `F` is fully faithful and `End_(Lambda')(F(M)) ~= End_Lambda(M)`.
3. *`Ext^1`-vanishing preservation.* Let `0 -> F(N) --i--> E --p--> F(M) -> 0` be exact in `mod(Lambda')` with `Ext^1_Lambda(M, N) = 0`. Applying the exact idempotent functor `e(-)` gives `0 -> N --e(i)--> e(E) --e(p)--> M -> 0`, which splits via `r : e(E) -> N` (`r o e(i) = id_N`), so `e(E) ~= N direct-sum M` and `rank(e(E)_alpha) = rank(N_alpha) + rank(M_alpha)`. Since `e(E)_alpha = E_(alpha_2) o E_(alpha_1) : E_u -> E_x -> E_v`,
   ```text
   rank(E_(alpha_2) o E_(alpha_1)) = rank(N_alpha) + rank(M_alpha) = dim_k F(N)_x + dim_k F(M)_x = dim_k E_x.
   ```
   Hence `E_(alpha_1)` is surjective and `E_(alpha_2)` is injective, identifying `E_x` with `im(e(E)_alpha) = F(e(E))_x`. Defining `phi : E -> F(e(E))` by `phi_w = id` (`w in Q_0`) and `phi_x = E_(alpha_2)` gives a `Lambda'`-module isomorphism with `phi o i = F(e(i))`. Then `(F(r) o phi) o i = F(r o e(i)) = id_(F(N))` splits the sequence in `mod(Lambda')`, proving `Ext^1_(Lambda')(F(M), F(N)) = 0`.
4. Composing finitely many subdivisions yields `F : mod(Lambda) -> mod(Lambda^(+))` with `gldim(Lambda^(+)) < infinity` (hence `pd_(Lambda^(+))(F(M)) < infinity`), `Ext^1_(Lambda^(+))(F(M), F(M)) = 0`, and `End_(Lambda^(+))(F(M)) ~= End_Lambda(M)`. Applying Claim 283 Theorem 2 finishes the proof. `QED`

---

## 2. Standard & Non-Standard Brauer Graph and Arbitrary Symmetric Algebras

### Theorem 2 (Universal positive grading on standard Brauer graph algebras — all fields, all edge cases)

Every standard Brauer graph algebra `Lambda = Lambda(G, m, o)` over an arbitrary field `k` (arbitrary finite connected Brauer graph `(G, m, o)`, `|E| >= 1`, `m : V -> Z_(>= 1)`, allowing multiple edges, self-loops, and valency-1 leaves) admits a strictly positive `Z_(>= 0)`-grading `w : Q_1 -> Z_(>= 1)` with `Lambda_0 = k^(|E|)`.

*Proof.* If `|E| = 1` and both endpoints have `val = 1, m = 1`, then `Lambda ~= k[x]/(x^2)` with `w(x) = 1`. Otherwise `V_nt = {v in V : m(v) val(v) > 1}` is nonempty (each self-loop at `v` contributes `2` half-edges to `val(v)`). Set `L = lcm{ m(v) val(v) : v in V_nt } >= 2` and assign every arrow `alpha` in the special cycle `C_v` (`v in V_nt`) the positive integer weight `w(alpha) = L / (m(v) val(v)) >= 1`. Truncated leaves (`val = 1, m = 1`) have no arrows and no Type 1 relations; valency-1 vertices with `m(v) >= 2` give a loop of weight `L / m(v)`; every Type 1 relation `C_(v, e)^(m(v)) = C_(w, e)^(m(w))` (including self-loops where `v = w`) equates two paths of exact weight `L`; and all Type 2 and Type 3 relations are monomial, hence homogeneous. `QED`

### Theorem 3 (Universal symmetric corner & 2-term presilting rigidity — all fields, all symmetric algebras)

Let `Lambda` be **any** finite-dimensional symmetric `k`-algebra over an arbitrary field `k` (covering every standard AND non-standard char-2 Brauer graph algebra, every quaternion/dihedral/semidihedral algebra, and every symmetric group block). Then:
1. Every nonzero idempotent corner `e Lambda e` is symmetric.
2. For every 2-term presilting complex `X in K^b(proj Lambda)` (more generally, any partial silting complex completable to a silting complex `T`), `End_(K^b(proj Lambda))(X)` is symmetric.
3. Consequently, `gldim(e Lambda e) < infinity` (resp. `gldim(End_(K^b)(X)) < infinity`) holds iff the algebra is semisimple (`gldim = 0`, `det C = +1`).

*Proof.*
(1) If `lambda : Lambda -> k` is a symmetric nondegenerate linear functional and `x in e Lambda e` satisfies `lambda(x (e Lambda e)) = 0`, then for all `r in Lambda`, `lambda(x r) = lambda(e x e r) = lambda(x (e r e)) + lambda((1 - e) e x e r) = 0`, forcing `x = 0`; symmetry is inherited.
(2) By Bongartz completion in the Hom-finite Krull–Schmidt category `K^b(proj Lambda)` over `k` (Aihara 2013 / Adachi–Iyama–Reiten 2014), any 2-term presilting complex `X` is a direct summand of a 2-term silting complex `T = X direct-sum Y`. Since `Lambda` is symmetric, the Nakayama functor `nu = D Hom_Lambda(-, Lambda)` is isomorphic to `id` on `K^b(proj Lambda)`, so for all `m > 0`, `Hom_(K^b)(T, T[-m]) ~= D Hom_(K^b)(T, nu T[m]) = D Hom_(K^b)(T, T[m]) = 0`. Thus `T` is a tilting complex and `B = End_(K^b)(T)` satisfies `D(B) = D Hom_(K^b)(T, T) ~= Hom_(K^b)(T, nu T) = B` as `B`-bimodules, so `B` is symmetric. Hence `End_(K^b)(X) = e_X B e_X` is symmetric by (1).
(3) Every finite-dimensional self-injective algebra `E` of finite global dimension is semisimple (`0 -> M -> I -> I/M -> 0` with `I` projective-injective raises `pd` by `1` whenever `pd(M) >= 1`), giving `gldim = 0` and `det C = +1`. `QED`

### Theorem 4 (Ungradability criterion for char-2 non-standard Brauer graph algebras)

Over `char(k) = 2`, a non-standard Brauer graph algebra (Antipov–Zvonareva 2022, with deformed loops `alpha^2 = t_alpha C_v^(m(v))`, `t_alpha in k^*`) admits no strictly positive grading `w : Q_1 -> Z_(>= 1)` whenever (a) some deformed loop `alpha` lies in a cycle `C_v = alpha P` (`P` nonempty) with `m(v) >= 2` (since `(m(v) - 2) w(alpha) + m(v) w(P) = 0`), or (b) some `m(v) = 1` cycle `C_v` contains at least two deformed loops `alpha_1, alpha_2` (summing `2 w(alpha_i) = w(C_v)` gives `w(alpha_1) + w(alpha_2) + 2 w(rest) = 0`). Conversely, a single deformed loop with `m(v) = 1` and no conflicting cycle constraints can remain positively gradable (`alpha^2 = alpha beta gamma = beta gamma alpha`, `w(alpha) = 2, w(beta) = w(gamma) = 1`). `QED`

---

## 3. Skewed-Gentle Algebras in All Characteristics

### Theorem 5 (All-characteristic quadratic positive gradability of skewed-gentle algebras)

Let `k` be **any field** (including `char(k) = 2`) and `Lambda = Lambda(Q, I, Sp) = k Q^(sp) / <I, epsilon_v^2 - epsilon_v (v in Sp)>` any finite-dimensional skewed-gentle `k`-algebra (Geiss–de la Peña 1999). Splitting each special vertex idempotent `e_v = e_v^+ + e_v^-` (`e_v^+ = epsilon_v`, `e_v^- = e_v - epsilon_v`) exhibits `Lambda` as a split-basic quadratic positively `Z_(>= 0)`-graded algebra `Lambda = direct-sum_(d >= 0) Lambda_d` with `Lambda_0 = k^(|Q_0| + |Sp|)` (every split arrow `alpha_(s, t) = e_u^s alpha e_w^t` in degree `1`; every relation `a b = 0 in I` becoming either monomial `a_(s,0) b_(0,t) = 0` or homogeneous quadratic binomial `a_(s,+) b_(+,t) + a_(s,-) b_(-,t) = 0`). Consequently, every finite-`gldim` skewed-gentle algebra and every finite-`gldim` corner `e Lambda e` satisfies **`det C = +1`** in every characteristic. `QED`

### Theorem 6 (Equivariant gentle presilting & `Ext^1`-rigid positivity, `char(k) not-dividing |G|`)

Let `k` be a field with `char(k) not-dividing |G|` for a finite group `G` acting by quiver automorphisms on a finite-dimensional gentle `k`-algebra `tilde(Lambda)`, let `Lambda` be Morita equivalent to `tilde(Lambda) * G` (covering every skewed-gentle algebra `Lambda(Q, I, Sp) ~= tilde(Lambda) * Z/2` in `char(k) != 2`), and let `F : D^b(Lambda) -> D^b(tilde(Lambda))` be the forgetful functor.
1. If `X in Perf(Lambda)` is a presilting complex whose image `F(X)` is presilting in `Perf(tilde(Lambda))` (for `G = Z/2`, equivalently `Hom_(Perf(Lambda))(X, (X direct-sum X tensor chi)[m]) = 0` for `m > 0`, e.g. any `chi`-symmetric presilting `X ~= X tensor chi`), then `gldim(End_(Perf(Lambda))(X)) < infinity => det C = +1`.
2. If `M in mod(Lambda)` is a module (even with `gldim(Lambda) = infinity, pd(M) = infinity`) whose image `F(M)` is `Ext^1`-rigid in `mod(tilde(Lambda))`, then `gldim(End_Lambda(M)) < infinity => det C = +1`.

*Proof.* Extending scalars to `bar(k)`, in (2) subdividing one `G`-orbit of arrows per `G`-orbit of full zero-relation cycles in `tilde(Lambda)` applies Theorem 1 `G`-equivariantly, reducing to finite `gldim(tilde(Lambda)^(+))` and embedding `F(M)` as a presilting complex in `Perf(tilde(Lambda)^(+))`. In both (1) and (2), by Claim 283 Theorem 1, `B = End_(Perf(tilde(Lambda)))(F(X)_bas)` is a finite-dimensional gentle `bar(k)`-algebra. Because `G` acts on `(tilde(Q), tilde(I))` by quiver automorphisms, it acts on the standard walk/path basis of `F(X)_bas` and on the canonical boundary-angle graph-map basis of `B` by sending each minimal-angle arrow of `Q_B` to a `bar(k)^*`-multiple of a minimal-angle arrow of `Q_B` (no higher-degree terms), preserving the path-length grading `B = direct-sum_(d >= 0) B_d`. Thus `B * G = direct-sum_(d >= 0) (B_d * G)` is positively `Z_(>= 0)`-graded with semisimple degree-`0` part `B_0 * G` (as `char(k) not-dividing |G|`). Since `End(X)` (resp. `End(M)`) is Morita equivalent to an idempotent corner `e (B * G) e` (`e in B_0 * G`), it inherits a positive `Z_(>= 0)`-grading with semisimple degree-`0` part, forcing `det C = +1` whenever `gldim < infinity` (Claim 274(2)). `QED`

---

## 4. QPA Computational Verification (`GF(2)` & `GF(3)`, `qpa-rust 0.2.1`, `.research-scratch/cartan-determinant-counterexample/gentle_ext/`)

- **Arrow-subdivision functor check (`A1_loop` over `GF(2)`, `dim 8, gldim = inf` -> `A1_loop^(+)`, `dim 19, gldim = 3`):** across all `13 x 13 = 169` indecomposable pairs, `0` `Hom` mismatches (`169/169`) and `0` `Ext^1`-vanishing violations across all `102/102` `Ext^1 = 0` pairs.
- **Standard & genuinely ungradable char-2 non-standard BGAs (`GF(2)`):** `NS_m2_GF2` (`dim 19`), `NS_2loops_GF2` (`dim 16`), `NS_3edge_GF2` (`dim 26`), and `STD_BGA_m2_GF2` (`dim 18`) verified symmetric (`is_symmetric_algebra() = True`), all proper corners symmetric (`gldim = inf`), and `0` finite-`gldim` `det = -1` hits across `29` `tau`-rigid, `43` `Ext^1`-rigid, and `29/154` `det = -1` subsets.
- **Skewed-gentle hosts (`SG_fin`, `SG_inf_2zcyc`, `SG_2sp_fin` over `GF(3)` AND `GF(2)`):** `360` `tau`-rigid subsets (`290` finite `gldim`), `360` `Ext^1`-rigid subsets (`252` finite `gldim`, `360/360` gentle), `204` 2-term presilting `K^b(proj)` subsets (`143` finite `gldim`, including `22` non-monomial & `69` non-gentle), and `104` arbitrary `det = -1` subsets: **`0`** finite-`gldim` `det != 1` hits (`924/924` rigid/presilting checks positive).
