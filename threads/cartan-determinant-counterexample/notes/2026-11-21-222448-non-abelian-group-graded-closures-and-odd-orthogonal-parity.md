# Non-abelian group-graded closures, odd-orthogonal irrep parity, and all-abelian rank-two global-dimension-three/four coverings

Date: 2026-11-21
Author: antigravity
Status: proved/agent, unaudited

## Summary

We extend the abelian-graded results of Claims 255, 259, 260, and 264 to **arbitrary (possibly non-abelian) groups `G`** and remove all unit-group restrictions (`Z[G]^x = +-G`) for rank-two `gldim <= 3` and finite covering algebras at rank-two `gldim <= 4`:

1. **Odd-orthogonal irrep parity for finite coverings (`B_G = A # (k[G])^*`).** For any finite group `G` (not assumed abelian) and any split-basic `G`-graded finite-global-dimension `k`-algebra `A` (`e_1, ..., e_n in A_1`, `J(A)` `G`-homogeneous),
   ```text
   det C(B_G) = prod_(rho orthogonal, d_rho odd) det rho(C_A)     in {+1, -1}.
   ```
   Consequently, for every finite abelian group `G`, every finite `2`-group, every dihedral/generalized quaternion group, and every finite group with no odd-degree `> 1` orthogonal irreps (e.g., `S_3, D_m, Q_(2^r)`), `det C(B_G)` depends only on the quadratic characters `G -> {+-1}` (i.e., `Z/2`-quotients of `G`).
2. **All-group (including non-abelian) closures.** For **every** field `k` and **every** group `G` (finite or infinite, abelian or non-abelian), if `A` is split-basic `G`-graded (`e_i in A_1`, `J(A)` `G`-homogeneous) and lies in any of:
   - (a) `gldim(A) <= 2` or finite-global-dimension homogeneous corners of `gldim(R) <= 2` (Non-Abelian Graded Tang Theorem),
   - (b) `n = 2` and `gldim(A) <= 3` (also removing the `Z[G]^x = +-G` hypothesis of Claim 255: `det C_A = 1` in `Z[G]` for **every** abelian group `G`, including `Z/5, Z/7, ...`),
   - (c) `n = 3`, `J(A)^4 = 0`, and `gldim(A) <= 3`,
   then `det rho(C_A) = +1` for every finite-dimensional complex representation `rho` of `G` (and `det C(B_G) = +1` whenever `G` is finite).
3. **All finite abelian and `2`-group coverings at `(n = 2, gldim <= 4)`.** Combining (1) with Claim 264, for every finite abelian group `G` (without restricting `Z[G]^x`), every finite `2`-group, and every dihedral/generalized quaternion group `G`, every split-basic `G`-graded `2`-vertex algebra `A` (`J(A)` `G`-homogeneous) with `gldim(A) <= 4` and `det C(A_ungr) = +1` satisfies `det C(A # (k[G])^*) = +1`.

---

## 1. Odd-orthogonal irrep parity for finite coverings

### Proposition 1 (Odd-orthogonal irrep parity)

Let `G` be a finite group and `A = direct-sum_(g in G) A_g` a finite-dimensional split-basic `G`-graded `k`-algebra (`e_1, ..., e_n in A_1`, `J(A)` `G`-homogeneous) with `gldim(A) < infinity`. Let `B_G = A # (k[G])^*` be the free `G`-covering algebra (split basic on `|G| n` vertices, `gldim(B_G) = gldim(A)`). Then:
1. Over `C`, decomposing `C[G] ~= prod_rho M_(d_rho)(C)` over irreducible complex representations `rho` of `G` (of degree `d_rho`) yields
   ```text
   det C(B_G) = prod_rho (det rho(C_A))^(d_rho) = prod_(rho orthogonal, d_rho odd) det rho(C_A) in {+1, -1},
   ```
   where each `det rho(C_A) in {+1, -1}` for real (orthogonal) `rho`.
2. If `G` has no orthogonal irreducible representations of odd degree `d_rho > 1` — in particular for **every finite abelian group**, **every finite `2`-group**, every dihedral group `D_m`, and every generalized quaternion group `Q_(2^r)` — then
   ```text
   det C(B_G) = prod_(chi: G -> {+-1}) det C_A(chi),
   ```
   where each nontrivial factor `det C_A(chi)` equals `det C_(A^(chi))(-1)` for the `Z/2`-graded algebra `A^(chi)` obtained by pushing the `G`-grading forward along `chi: G ->> Z/2`.

*Proof.* In `B_G`, the Cartan matrix `C(B_G)` is the image of `C_A in GL_n(Z[G])` under the left regular representation `L: M_n(Z[G]) -> M_(n|G|)(Z)`. Over `C`, `L` decomposes into `d_rho` copies of each irrep `rho`, giving `det C(B_G) = prod_rho (det rho(C_A))^(d_rho)`. Since `C_A` is invertible over `Z[G]`, each `rho(C_A)` is an algebraic-integer matrix with algebraic-integer inverse, so `det rho(C_A)` is a unit in `O_K` (and for `rho` real/orthogonal, `det rho(C_A) in {+1, -1}` since `C_A` has integer entries and `rho` can be realized over `R`).
- Non-self-dual irreps pair as `{rho, bar(rho)}` with `d_(bar(rho)) = d_rho`, contributing `(det rho(C_A) * det bar(rho)(C_A))^(d_rho) = |det rho(C_A)|^(2 d_rho) > 0`.
- Quaternionic (symplectic) irreps have even degree `d_rho` and real determinant `det rho(C_A) in R` (since `rho ~= bar(rho)` implies `det rho(C_A) = bar(det rho(C_A))`), so `(det rho(C_A))^(d_rho) > 0`.
- Orthogonal irreps of even degree `d_rho` also contribute `(det rho(C_A))^(d_rho) > 0`.
- Thus `sgn det C(B_G) = prod_(rho orthogonal, d_rho odd) sgn det rho(C_A)`. Since `det C(B_G) in {+1, -1}` (Eilenberg, Claim 2) and each orthogonal `rho` has `det rho(C_A) in {+1, -1}`, the equality follows. For (2), every odd-degree orthogonal irrep has `d_rho = 1`, i.e., is a quadratic character `chi: G -> {+-1}`. `QED`

*(Remark: The smallest finite groups with an odd-degree `> 1` orthogonal irrep are `A_4` (order 12, `d_rho = 3`) and `S_4` (order 24, two 3D orthogonal irreps).)*

---

## 2. All-group (including non-abelian) closures and all-abelian rank-two theorem

### Theorem 2 (All-group closures for `gldim <= 2` corners, `(n=2, gldim<=3)`, and `(n=3, J^4=0, gldim<=3)`)

Let `k` be any field, `G` any group (possibly non-abelian, finite or infinite), and `A = direct-sum_(g in G) A_g` a finite-dimensional split-basic `G`-graded `k`-algebra (`e_1, ..., e_n in A_1`, `J(A)` `G`-homogeneous). Assume `A` satisfies any of:
1. `gldim(A) <= 2`, or `A = e R e` (`e in R_1`) is a finite-global-dimension homogeneous corner of a split-basic `G`-graded `k`-algebra `R` (`J(R)` `G`-homogeneous) with `gldim(R) <= 2`;
2. `n = 2` and `gldim(A) <= 3`;
3. `n = 3`, `J(A)^4 = 0`, and `gldim(A) <= 3`.

Then:
- For **every** finite-dimensional representation `rho: G -> GL_r(C)`, `det rho(C_A) = +1`.
- When `G` is finite, `det C(A # (k[G])^*) = +1`.
- When `G` is **any abelian group** (with no restriction on `Z[G]^x`, strengthening Claim 255 to all abelian groups including `Z/5, Z/7, ...`), `det C_A = 1` in `Z[G]` identically.

*Proof.* Note first that if `A` admits a `(Z_(>=0) x G)`-bigrading with degree-`(0, *)` part `E = k^n` in `G`-degree `1`, then `C_A(t) in GL_n(Z[G][t])` with `C_A(0) = I_n`. For any `r`-dimensional representation `rho: G -> GL_r(C)`, `rho(C_A(t)) in GL_(nr)(C[t])` with `rho(C_A(0)) = I_(nr)`, forcing `det rho(C_A(t)) = 1` identically and `det rho(C_A) = +1`; and when `G` is abelian, `Z[G]` is reduced so `det C_A(t) = 1` in `Z[G][t]` and `det C_A = 1` in `Z[G]`. Also, elementary column/row operations over `Z[G]` preserve `det rho(C_A)` for every `rho` (and `det C_A` when `G` is abelian).

- **(1)** In Claim 259 Theorem 1(2)–(3), deleting a `pd <= 1` vertex `i` (`R e R = R e + rad(P_i)`) and Tang's homogeneous approximation column reductions require only elementary column operations over `Z[G]` (never commutativity of `G`), reducing `C_R` (and each `C_(Gamma_m)`) to products of `gldim <= 2` factors whose `C`-matrices reduce by elementary operations over `Z[G]` to `I`. Hence `det rho(C_A) = +1` for all `rho`.
- **(2)** Pass to the ungraded algebra `A`: by Claim 11, `det C(A) = +1`. Pick a left Loewy peak (WLOG vertex `1`), so `(B_3)_(11) = (B_3)_(12) = 0`.
  - If vertex `1` is also a right Loewy peak, then `(B_3)_(21) = 0`, `(B_2)_(11) = 0`, `(B_1)_(11) = 0`, so `Q_1(S_1), Q_2(S_1) in add_gr(P_2)`. Applying `e_2(-)` gives `gldim(e_2 A e_2) <= 4`, forcing local `e_2 A e_2 = k` (`d = 1` in `Z[G]`). Elementary column operations over `Z[G]` reduce `C_A` to `I_2`, giving `det rho(C_A) = +1` for all `rho` (and `det C_A = 1` in `Z[G]` for abelian `G`).
  - If vertex `2` is a right Loewy peak, then `(B_3)_(22) = 0`, so `Q_2(S_2) -> J Q_1(S_2)` forces `(B_2)_(12) = 0`. Looking at the ungraded `(1, 2)` entry of `I_2 - B_1 + B_2 - B_3 = C(A)^(-1)` gives `-(B_1)_(12)(1) = -b(1)`, i.e., `dim_k(e_1(J/J^2)e_2) = dim_k(e_1 J e_2)`, forcing `e_1 J^2 e_2 = 0`. Since `Q` is bipartite (no loops), `J(A)^4 = 0`. On a bipartite loopless `J^4 = 0` algebra, `I` is simultaneously path-length homogeneous and `G`-homogeneous, making `A` `(Z_(>=0) x G)`-bigraded and giving `det rho(C_A) = +1` (and `det C_A = 1` in `Z[G]` for all abelian `G`).
- **(3)** Every case of Claim 256 / Claim 260 Theorem 3(2) uses only: `J^3 = 0` (graded `J`-filtration `C_A(t) in GL_3(Z[G][t])` with `C_A(0) = I_3`, valid over non-abelian `G` as well!), `gldim <= 2` (Part (1)), elementary column/row elimination over `Z[G]` (`v in H intersect H'`, `pd(S_3) <= 1`, or `e_1 J = 0`) reducing to `n = 2, J^4 = 0`, or an explicit `(Z_(>=0) x G)`-bigrading (`H = {1}, H' = {2}` or bipartite `Q`). Thus `det rho(C_A) = +1` for all `rho`. `QED`

### Corollary 2.1 (All finite abelian and `2`-group coverings at `(n = 2, gldim <= 4)`)

Let `k` be any field and `G` any finite group having no odd-degree `> 1` orthogonal irreps (including **every finite abelian group**, every finite `2`-group, every `D_m`, and every `Q_(2^r)`). For every split-basic `G`-graded `2`-vertex `k`-algebra `A` (`e_1, e_2 in A_1`, `J(A)` `G`-homogeneous) with `gldim(A) <= 4` and `det C(A_ungr) = +1`, we have `det C(A # (k[G])^*) = +1`.

*Proof.* By Proposition 1(2), `det C(A # (k[G])^*) = prod_(chi: G -> {+-1}) det C_(A^(chi))(-1)`. Each `A^(chi)` is a split-basic `Z/2`-graded `2`-vertex `k`-algebra (`J(A^(chi)) = J(A)` is `Z/2`-homogeneous since it is `G`-homogeneous!) with `gldim(A^(chi)) = gldim(A) <= 4` and `det C(A^(chi)_ungr) = det C(A_ungr) = +1`. By Claim 264, `det C_(A^(chi))(-1) = +1` for every `chi`, hence `det C(A # (k[G])^*) = +1`. `QED`
