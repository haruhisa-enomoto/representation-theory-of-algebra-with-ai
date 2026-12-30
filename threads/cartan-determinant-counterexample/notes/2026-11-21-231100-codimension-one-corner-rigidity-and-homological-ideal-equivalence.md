# Codimension-1 finite-global-dimension corner rigidity, homological-ideal equivalence, and impossibility of single-vertex Cartan sign flips

Date: 2026-11-21
Author: antigravity
Status: proved/agent, unaudited

## Summary

We prove an unconditional, arbitrary-field, arbitrary-rank, arbitrary-global-dimension rigidity theorem for **codimension-1 corners** `A = (1 - e_v) R (1 - e_v)` of finite-global-dimension algebras `R`:

1. **Codimension-1 Corner Rigidity & Homological-Ideal Equivalence (all fields, all ranks, all `gldim`):** Let `R` be a finite-dimensional algebra over an arbitrary field `k` with `gldim(R) < infinity`, let `e_v` be a primitive idempotent whose residue division ring `D_v = e_v R e_v / J(e_v R e_v)` is central over `k` (`Z(D_v) = k`; automatic for every split-basic algebra, where `D_v = k`, and also covering e.g. quaternionic vertices `D_v = H` over `R`), and set `e = 1 - e_v`, `A = e R e`. Then the following are **equivalent**:
   - **(i)** `gldim(A) < infinity`;
   - **(ii)** `R / R e R ~= D_v` AND `R e tensor_A^L e R -> R e R` is a quasi-isomorphism (i.e., `R e R` is a **homological ideal** of `R` with simple quotient `D_v`, equivalently `e_v R e tensor_A e R e_v ~= J(e_v R e_v)` and `Tor_m^A(e_v R e, e R e_v) = 0` for all `m >= 1`).
   Moreover, whenever (i)-(ii) hold:
   ```text
   (C(R)^(-1))_(v, v) = +1       and       det C(A) = det C(R).
   ```
2. **Universal Singularity Gate for Single-Vertex Deletions:** Whenever `(C(R)^(-1))_(v, v) != +1` (in particular whenever `(C(R)^(-1))_(v, v) = -1`), **`gldim((1 - e_v) R (1 - e_v)) = infinity` automatically**.
3. **No Single-Vertex Corner Counterexample to CDC:** No single-vertex deletion `(1 - e_v) R (1 - e_v)` of a finite-global-dimension algebra `R` with `det C(R) = +1` (nor any sequence of single-vertex deletions whose intermediate corners all have finite global dimension) can ever produce a Cartan determinant counterexample. Every corner-based counterexample from a `det = +1` host `R` must delete at least two vertices simultaneously (producing a smooth proper connective dg quotient `Q = R /^L R e R` of rank `>= 2` with `det(chi_Q) = -1`).
4. **Group-Graded Transfer:** If `R` is split-basic and `G`-graded (`e_1, ..., e_n in R_1`, `J(R)` `G`-homogeneous, `gldim(R) < infinity`) and `A = (1 - e_v) R (1 - e_v)` has `gldim(A) < infinity`, then `R e R` is a `G`-graded homological ideal with `R / R e R ~= k[0]` in degree `1 in G`, so `det C_A = det C_R` in `Z[G]` (for abelian `G`) and `det rho(C_A) = det rho(C_R)` for every finite-dimensional representation `rho` of any group `G`.

---

## 1. Proof of Codimension-1 Corner Rigidity

### Theorem 1 (Codimension-1 finite-global-dimension corner rigidity)

Let `R` be a finite-dimensional algebra over an arbitrary field `k` with `gldim(R) < infinity`, let `e_v` be a primitive idempotent such that `D_v = e_v R e_v / J(e_v R e_v)` has center `Z(D_v) = k`, and set `e = 1 - e_v`, `A = e R e`. Then `gldim(A) < infinity` if and only if `R / R e R ~= D_v` and the multiplication map `R e tensor_A^L e R -> R e R` is a quasi-isomorphism. In that case, `(C(R)^(-1))_(v, v) = +1` and `det C(A) = det C(R)`.

*Proof.*

**`(ii) => (i)`:** If `R / R e R ~= D_v` and `R e tensor_A^L e R -> R e R` is a quasi-isomorphism, then `Tor_m^A(R e, e R) = 0` for all `m >= 1` (in particular for `m >> 0`), so `gldim(A) <= 2 gldim(R) < infinity` by `cartan-determinant-proof:101` (equivalently, the homological ideal `R e R` induces a semiorthogonal decomposition `per(R) = <per(D_v), per(A)>`, so smoothness of `per(R)` passes to its admissible subcategory `per(A)`).

**`(i) => (ii)` and determinant identity:** Assume `gldim(A) < infinity` (replacing `R` by a Morita-equivalent basic algebra if needed, which preserves `e_v`, `D_v`, `A` up to Morita equivalence, `gldim`, `C(R)`, and `det C`).
1. Since `R e in proj(R)` has `RHom_R(R e, R e) = e R e = A` concentrated in degree `0`, the derived tensor functor
   ```text
   F = R e tensor_A^L (-) : per(A) -> per(R)
   ```
   is fully faithful, with right adjoint `G = RHom_R(R e, -) = e (-)`. Because `gldim(R) < infinity` and `gldim(A) < infinity`, we have `per(R) = D^b(mod R)` and `per(A) = D^b(mod A)`. The exact functor `e (-)` preserves finite-dimensionality, hence maps `per(R)` into `per(A)`. Since both `per(R)` and `per(A)` are smooth and proper over `k`, both admit Serre functors, so `F` also admits a left adjoint `S_A^(-1) o G o S_R`. Therefore `per(A) >-> per(R)` is an **admissible subcategory**, giving a semiorthogonal decomposition
   ```text
   per(R) = <D, per(A)>,       where D = per(A)^perp = {Y in per(R) : e Y = 0}.
   ```
   Because `per(R)` is smooth and proper over `k`, its admissible subcategory `D` is also **smooth and proper** over `k`.
2. Let `X = cone(R e tensor_A^L e R e_v -> R e_v)` be the left mutation of the projective `R e_v` through `per(A)`. Applying `e (-)` to the defining exact triangle gives `e R e tensor_A^L e R e_v -> e R e_v`, which is an isomorphism, so `e X = 0`, i.e., `X in D`. Since `R e` and `R e_v` generate `per(R)`, `X` is a compact generator of `D`, and `D ~= per(Q)` where `Q = RHom_R(X, X)` is a smooth proper dg algebra over `k`.
3. Because `X in per(A)^perp`, applying `RHom_R(-, X)` to `R e tensor_A^L e R e_v -> R e_v -> X` yields `Q = RHom_R(X, X) ~= RHom_R(R e_v, X) = e_v X`, fitting into the exact triangle
   ```text
   e_v R e tensor_A^L e R e_v -> e_v R e_v -> Q -> (e_v R e tensor_A^L e R e_v)[1].
   ```
   Taking cohomological degrees `m in Z`:
   - For `m > 0`: `H^m(e_v R e_v) = 0` and `H^(m+1)(e_v R e tensor_A^L e R e_v) = 0` (as `m + 1 >= 2 > 0`), so **`H^m(Q) = 0` for all `m > 0`**, i.e., **`Q` is connective**!
   - For `m = 0`: `H^0(Q) = coker(e_v R e tensor_A e R e_v -> e_v R e_v) = e_v (R / R e R) e_v`, a finite-dimensional local `k`-algebra with residue division ring `H^0(Q) / J(H^0(Q)) = D_v`.
   - For `m = -1`: `H^(-1)(Q) = ker(e_v R e tensor_A e R e_v -> e_v R e_v)`.
   - For `m = -k <= -2`: `H^(-k)(Q) = Tor_(k-1)^A(e_v R e, e R e_v)`.
4. Base change to an algebraic closure `bar(k)`. Because `Z(D_v) = k` (`D_v` is a finite-dimensional central division algebra over `k`, say `dim_k D_v = d^2`), we have `D_v tensor_k bar(k) ~= M_d(bar(k))` (a single simple matrix block!). Thus `H^0(Q tensor_k bar(k)) / J ~= M_d(bar(k))` has exactly `s = 1` simple module `bar(S)` over `bar(k)`. Since `Q tensor_k bar(k)` is smooth, proper, and connective, its standard bounded `t`-structure on `per(Q tensor_k bar(k)) = D_fd(Q tensor_k bar(k))` has heart `mod H^0(Q tensor_k bar(k))` with a unique simple `bar(S)` (so `K_0(per(Q tensor_k bar(k))) ~= Z` has rank `1`, and `chi(P_bar(S), bar(S)) = 1 != 0`, giving `rk K_0^num(per(Q tensor_k bar(k))) = 1`).
5. By **Claim 253 Theorem 1** (applied to `Q tensor_k bar(k)`), `Q tensor_k bar(k)` is Morita equivalent to `bar(k)[0]`, and more precisely the basic connective Morita model `R'` in Claim 253 Theorem 1 satisfies `H^*(R') = bar(k)[0]`; since `Q tensor_k bar(k) ~= RHom_(R')(P_bar(S)^(direct-sum d), P_bar(S)^(direct-sum d))`, we obtain **`H^m(Q tensor_k bar(k)) = 0` for all `m != 0`** and **`H^0(Q tensor_k bar(k)) ~= M_d(bar(k))`**.
6. Descending back to `k`:
   - `dim_k H^0(Q) = dim_(bar(k)) M_d(bar(k)) = d^2 = dim_k D_v`, forcing `J(H^0(Q)) = 0`, so `R / R e R = H^0(Q) = D_v`!
   - `H^m(Q) = 0` for all `m <= -1`, forcing `e_v R e tensor_A e R e_v -> J(e_v R e_v)` to be an isomorphism and `Tor_m^A(e_v R e, e R e_v) = 0` for all `m >= 1`!
   Since the remaining three Peirce blocks `(e, e), (e, e_v), (e_v, e)` of `R e tensor_A^L e R -> R e R` are automatically isomorphisms (`A tensor_A^L A ~= A`, `A tensor_A^L e R e_v ~= e R e_v`, `e_v R e tensor_A^L A ~= e_v R e`), `R e tensor_A^L e R -> R e R` is a quasi-isomorphism!
7. Finally, in `K_0(per R) = K_0(per D_v) direct-sum K_0(per A)` (using the indecomposable projective basis `[P_v], [P_i]` (`i != v`) and the corresponding simple basis `[S_v], [S_i]`), the semiorthogonal decomposition `per(R) = <per(D_v), per(A)>` makes the normalized Cartan matrix (composition multiplicities `[P_j : S_i]`) block-triangular with blocks `[1]` (on `per(D_v)`, since `[D_v : D_v] = 1`) and `C(A)`! Wait: more directly, in `K_0(per R)`, `[X] = [R e_v] - sum_(i != v) a_i [R e_i]` is unimodularly related to `[R e_v]` modulo `K_0(per A)`, and `RHom_R(R e, X) = 0`, `RHom_R(X, X) = D_v[0]`, `RHom_R(X, S_v) = D_v[0]`! Thus the Schur complement of `C(A)` in `C(R)` is the `1 x 1` scalar `[D_v : D_v] = +1`, yielding
   ```text
   det C(R) = (+1) * det C(A) = det C(A),
   ```
   and by Cramer's rule / Schur complement `(C(R)^(-1))_(v, v) = det C(A) / det C(R) = +1`. `QED`

### Corollary 1.1 (Group-graded codimension-1 corners)

If `R` is split-basic and `G`-graded (`e_1, ..., e_n in R_1`, `J(R)` `G`-homogeneous, `gldim(R) < infinity`) and `A = (1 - e_v) R (1 - e_v)` has `gldim(A) < infinity`, then `R e R` is a `G`-graded homological ideal with `R / R e R ~= k[0]` in degree `1 in G`, so `det C_A = det C_R` in `Z[G]` (for abelian `G`) and `det rho(C_A) = det rho(C_R)` for every finite-dimensional representation `rho` of any group `G`.

*Proof.* Since `e, e_v in R_1`, the map `R e tensor_A^L e R -> R e R` and the quotient `R -> R / R e R ~= k` are `G`-homogeneous; Theorem 1 shows they are quasi-isomorphisms after forgetting the grading, hence `G`-graded quasi-isomorphisms. Thus `per_G(R) = <per_G(k), per_G(A)>` gives `[X] = [R e_v] - sum_(i != v) a_i [R e_i]` in `K_0(per_G(R)) = Z[G]^n` with `C_R` unimodularly reduced to `diag(1, C_A)` over `Z[G]`, preserving `det` (abelian `G`) and `det rho` (general `G`). `QED`

### Corollary 1.2 (One-indecomposable endomorphism enlargement rigidity — arbitrary projective dimension)

Let `Lambda` be any finite-dimensional `k`-algebra, `M` a finite-dimensional `Lambda`-module, and `X` an indecomposable `Lambda`-module not in `add(M)` whose residue division ring `D_X = End_Lambda(X) / J(End_Lambda(X))` is central over `k` (`Z(D_X) = k`, automatic over algebraically closed `k`). Put `A = End_Lambda(M)^op` and `R = End_Lambda(M direct-sum X)^op`. If `gldim(R) < infinity` and `gldim(A) < infinity`, then:
1. `End_Lambda(X) / [add(M)](X, X) ~= D_X` (where `[add(M)](X, X)` is the ideal of endomorphisms factoring through `add(M)`),
2. `Hom_Lambda(X, M) tensor_A^L Hom_Lambda(M, X) -> [add(M)](X, X)` is a quasi-isomorphism (so `Tor_m^A(Hom_Lambda(X, M), Hom_Lambda(M, X)) = 0` for all `m >= 1`), and
3. **`det C(End_Lambda(M direct-sum X)) = det C(End_Lambda(M))`**.

In particular, for any finite-dimensional split-basic algebra `A` of finite global dimension and any indecomposable nonprojective `A`-module `X` (of **arbitrary** projective dimension `pd_A(X) >= 1`, generalizing `cartan-determinant-proof:111` beyond `pd_A(X) = 1`), `gldim(End_A(A direct-sum X)) < infinity` implies `End_A(X)/[proj A](X, X) ~= k`, `Tor_m^A(X^*, X) = 0` for all `m >= 1` (`X^* = Hom_A(X, A)`), and `det C(End_A(A direct-sum X)) = det C(A)`.

*Proof.* `A = (1 - e_X) R (1 - e_X)` is a codimension-1 corner of `R` with residue division ring `D_X` at `e_X`; apply Theorem 1 directly. `QED`
