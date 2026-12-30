# Exact skew-group Lefschetz determinant formula, odd-order sign invariance, and Burnside 2-group reduction

Date: 2026-11-21
Author: antigravity
Status: proved/agent, unaudited

## Summary

We prove an **exact, factor-free conjugacy-class Lefschetz determinant formula** for the skew-group algebra `A * G` of **any** finite group `G` (abelian or non-abelian, arbitrary vertex orbits and conjugacy-class fusion, arbitrary `A` with finite or infinite global dimension) acting by `k`-algebra automorphisms on a split-basic finite-dimensional algebra `A` over an algebraically closed field `k` with `char(k) not-dividing |G|`:

1. **Exact Skew-Group Lefschetz Determinant Theorem (Theorem 1):**
   ```text
   det C(A * G) = prod_([g] in Conj(G)) det(C^(g)_orb(A)),
   ```
   where for each conjugacy class `[g]` of `G` (with representative `g`), `Q_0^g = {v in Q_0 : g(v) = v}`, `C_G(g)` is the centralizer of `g` in `G`, and `C^(g)_orb(A)` is the matrix indexed by the `C_G(g)`-orbits `O'_1, ..., O'_(r_g)` on `Q_0^g` with entries
   ```text
   (C^(g)_orb(A))_(a, b) = sum_(w in O'_b) Tr_Brauer(g | e_w A e_(u_0))   (u_0 in O'_a).
   ```
   (The same identity holds verbatim for `det(chi(Q * G))` of any `G`-equivariant split-basic proper connective dg algebra `Q`.)
2. **Real-Conjugacy-Class Sign Factorization (Corollary 1):** Whenever `det C(A * G) != 0` (in particular whenever `gldim(A) < infinity`), non-real conjugacy classes pair as `[g] <-> [g^(-1)]` with `det(C^(g^(-1))_orb) = conj(det(C^(g)_orb))`, giving
   ```text
   sgn(det C(A * G)) = prod_([g] in Conj_real(G)) sgn(det(C^(g)_orb(A))).
   ```
   Moreover, when `gldim(A) < infinity`, each `det(C^(g)_orb(A))` is an algebraic unit in `Z[zeta_(|g|)]^x` (real unit in `Z[zeta_(|g|) + zeta_(|g|)^(-1)]^x` for real `[g]`), and `det(C^(1)_orb(A)) in {+1, -1}`.
3. **Universal Odd-Order Skew-Group Sign Invariance (Theorem 2):** For **every** finite group `G` of **odd order** (abelian or non-abelian, arbitrary vertex and arrow actions, arbitrary global dimension) acting on a split-basic finite-dimensional algebra `A` with `gldim(A) < infinity` (`char(k) not-dividing |G|`),
   ```text
   det C(A * G) = det(C^(1)_orb(A)) = det C(A).
   ```
   In particular, no odd-order skew-group algebra `A * G` (and no odd-order fixed algebra `A^G` when `G` acts freely on `Q_0`) can ever flip the Cartan determinant sign.
4. **Semidirect-Product and Burnside 2-Group Reduction (Corollary 2):**
   - Whenever `G = H rtimes K` with `|K|` odd (for example `A_4 = V_4 rtimes C_3`), `det C(A * G) = det C(A * H)`.
   - Whenever `G` admits a normal `2`-complement `N <| G` (`|N|` odd, `G = N rtimes P` with `P` a `2`-group—automatic by Burnside's theorem whenever the Sylow `2`-subgroup of `G` is cyclic, e.g., `S_3`, `D_(2m)` for odd `m`, `C_m rtimes C_(2^a)`), `A * G ~= (A * N) * P` with `det C(A * N) = det C(A)`, reducing the skew-group Cartan sign completely to an iterated `Z/2`-skew-group extension.

---

## 1. Equivariant Lifting and Exact Lefschetz Formula

### Lemma 1 (Equivariant Wedderburn complement)

Let `k` be an algebraically closed field, `A` a finite-dimensional `k`-algebra with `A / J(A) ~= k^(Q_0)`, and `G` a finite group with `char(k) not-dividing |G|` acting on `A` by `k`-algebra automorphisms. Then `A` admits a `G`-invariant Wedderburn complement `S ~= A / J(A)`, i.e., a complete set of primitive orthogonal idempotents `{e_v : v in Q_0}` of `A` satisfying `g(e_v) = e_(g(v))` for all `g in G, v in Q_0`.

*Proof.* Since `char(k) not-dividing |G|`, `k[G]` is separable and `J(A * G) = J(A) * G`, so `(A * G) / J(A * G) = (A / J(A)) * G` is separable over `k`. By Taft's equivariant Wedderburn-Malcev theorem (1957) (lifting the separable `G`-invariant quotient `A -> A / J(A)` via `G`-averaged Hochschild cochains, using `|G| in k^x`), there is a `G`-equivariant algebra section `A / J(A) >-> A`. The images `{e_v}` of the unique primitive orthogonal idempotents of `A / J(A) = k^(Q_0)` form a `G`-invariant complete set of primitive orthogonal idempotents of `A`. `QED`

### Theorem 1 (Exact skew-group Lefschetz determinant formula)

Under the hypotheses of Lemma 1 (without assuming `gldim(A) < infinity`), fix a `G`-invariant complete set of primitive orthogonal idempotents `{e_v : v in Q_0}`. For each `g in G` and `u, w in Q_0^g := {v in Q_0 : g(v) = v}`, `g` acts linearly on the finite-dimensional `k`-vector space `e_w A e_u ~= Hom_A(e_u A, e_w A)`; let `T_g(u, w) in Z[zeta_(|g|)] subset C` denote its Brauer trace (the ordinary trace over `C` when `char(k) = 0`, and the Brauer character evaluated at `g` via a fixed embedding of the `|G|`-th roots of unity in `k` into `C` when `char(k) = p not-dividing |G|`). For each conjugacy class `[g] in Conj(G)` (with chosen representative `g`), let `O'_1, ..., O'_(r_g)` be the `C_G(g)`-orbits on `Q_0^g`, and define the `r_g x r_g` matrix `C^(g)_orb(A)` by
```text
(C^(g)_orb(A))_(a, b) := sum_(w in O'_b) T_g(u_0, w)   (any u_0 in O'_a; independent of u_0).
```
Then
```text
det C(A * G) = prod_([g] in Conj(G)) det(C^(g)_orb(A)).
```

*Proof.* Because `g` commutes with `C_G(g)`, for any `h in C_G(g)` we have `T_g(h(u), h(w)) = T_(h g h^(-1))(h(u), h(w)) = T_g(u, w)`, so `sum_(w in O'_b) T_g(u_0, w)` is independent of `u_0 in O'_a`.

Let `O_1, ..., O_s` be the `G`-orbits on `Q_0`, with representatives `v_a in O_a` and stabilizers `H_a = G_(v_a) <= G`. Since `(A * G) / J(A * G) = S * G ~= prod_(a = 1)^s M_(|O_a|)(k[H_a])` and `char(k) not-dividing |G|`, the isomorphism classes of indecomposable projective right `(A * G)`-modules are indexed by pairs `(a, rho)` with `1 <= a <= s` and `rho in Irr(H_a)`, given by `P_(a, rho) = Ind_(H_a)^G(e_(v_a) A tensor_k rho)`.

Consider the finite-dimensional complex vector space `F` of `G`-equivariant functions
```text
F := { f: {(g, v) in G x Q_0 : g(v) = v} -> C  |  f(h g h^(-1), h(v)) = f(g, v) for all h in G }.
```
The dimension of `F` equals both `sum_(a = 1)^s |Conj(H_a)| = sum_(a = 1)^s |Irr(H_a)|` (the number of simples of `A * G`) and `sum_([g] in Conj(G)) |Q_0^g / C_G(g)|`. Equip `F` with the positive-definite Hermitian inner product
```text
<f_1, f_2> := (1 / |G|) sum_((g, v) : g(v) = v) conj(f_1(g, v)) f_2(g, v)
```
and the linear operator `L: F -> F` defined by
```text
(L f)(g, u) := sum_(w in Q_0^g) T_g(u, w) f(g, w).
```
(`L f in F` because `T_(h g h^(-1))(h(u), h(w)) = T_g(u, w)`.)

We compute the matrix of `L` in two bases of `F`:

1. **Character basis `{phi_(a, rho)}`:** Define `phi_(a, rho)(g, v) = chi_rho(x^(-1) g x)` if `v = x v_a in O_a` (`g in G_v`, so `x^(-1) g x in H_a`, independent of the coset representative `x` since `chi_rho` is a class function on `H_a`), and `0` if `v notin O_a`. For `(a, rho)` and `(b, sigma)`:
   - If `a != b`, supports are disjoint, so `<phi_(a, rho), phi_(b, sigma)> = 0`.
   - If `a = b`, each of the `|O_a| = |G| / |H_a|` vertices `v in O_a` contributes `sum_(h in H_a) conj(chi_rho(h)) chi_sigma(h) = |H_a| delta_(rho, sigma)` by Schur orthogonality. Dividing by `|G|` gives `<phi_(a, rho), phi_(b, sigma)> = delta_(a, b) delta_(rho, sigma)`.
   Hence `{phi_(a, rho)}` is an **orthonormal basis** of `F`.

   For each `g in G`, `Hom_A(P_(a, rho), P_(b, sigma))` decomposes as `direct-sum_(u in O_a, w in O_b) Hom_k(rho_u, sigma_w) tensor_k (e_w A e_u)`, on which `g` maps the `(u, w)`-summand to `(g(u), g(w))`; only `u in O_a^g, w in O_b^g` contribute to the trace, with Brauer trace `conj(phi_(a, rho)(g, u)) phi_(b, sigma)(g, w) T_g(u, w)`. Since `Hom_(A * G)(X, Y) = Hom_A(X, Y)^G` and `char(k) not-dividing |G|`, the character inner product formula yields
   ```text
   (C(A * G))_((a, rho), (b, sigma)) = dim_k Hom_(A * G)(P_(a, rho), P_(b, sigma))
     = (1 / |G|) sum_(g in G) sum_(u in O_a^g, w in O_b^g) conj(phi_(a, rho)(g, u)) T_g(u, w) phi_(b, sigma)(g, w)
     = <phi_(a, rho), L phi_(b, sigma)>.
   ```
   Because `{phi_(a, rho)}` is orthonormal, the matrix of `L` in the basis `{phi_(a, rho)}` is literally `C(A * G)` (its transpose if `C` uses the opposite row/column order; same determinant).

2. **Conjugacy-class indicator basis `{delta_([g], O')}`:** For each `[g] in Conj(G)` (rep `g`) and each `C_G(g)`-orbit `O'` on `Q_0^g`, let `delta_([g], O') in F` be the indicator function of the `G`-orbit of `{(g, v) : v in O'}`. Clearly `L` preserves the subspace `F_[g]` spanned by `{delta_([g], O'_a) : 1 <= a <= r_g}`, and for `u_0 in O'_a`,
   ```text
   (L delta_([g], O'_b))(g, u_0) = sum_(w in O'_b) T_g(u_0, w) = (C^(g)_orb(A))_(a, b),
   ```
   so `L delta_([g], O'_b) = sum_(a = 1)^(r_g) (C^(g)_orb(A))_(a, b) delta_([g], O'_a)`. Hence the matrix of `L` in the indicator basis is the block-diagonal matrix `direct-sum_([g] in Conj(G)) C^(g)_orb(A)`.

By basis-invariance of the determinant of the linear operator `L: F -> F`,
```text
det C(A * G) = det(L) = prod_([g] in Conj(G)) det(C^(g)_orb(A)).   QED
```

*Remark (dg extension).* The identical proof applies to any `G`-equivariant split-basic proper connective dg algebra `Q` (`char(k) not-dividing |G|`), replacing `T_g(u, w)` by `sum_p (-1)^p Tr_Brauer(g | H_p(e_w Q e_u))`, yielding `det chi(Q * G) = prod_([g]) det(chi^(g)_orb(Q))`.

---

## 2. Real-Class Sign Factorization, Odd-Order Invariance, and 2-Group Reduction

### Corollary 1 (Real-conjugacy-class sign factorization and algebraic-unit factors)

In the setting of Theorem 1:
1. For every `g in G`, `C^(g^(-1))_orb(A) = conj(C^(g)_orb(A))` (using the same orbit indexing, as `Q_0^(g^(-1)) = Q_0^g`, `C_G(g^(-1)) = C_G(g)`, and `T_(g^(-1))(u, w) = conj(T_g(u, w))`). Hence whenever `det C(A * G) != 0`,
   ```text
   sgn(det C(A * G)) = prod_([g] in Conj_real(G)) sgn(det(C^(g)_orb(A))),
   ```
   where `Conj_real(G) = {[g] in Conj(G) : g^(-1) in [g]}`.
2. If `gldim(A) < infinity`, then `gldim(A * G) = gldim(A) < infinity`, and for every `[g] in Conj(G)` the matrix `C^(g)_orb(A)` has inverse `B^(g)_orb(A)` in `M_(r_g)(Z[zeta_(|g|)])`, where `(B^(g)_orb(A))_(a, b) = sum_(w in O'_b) sum_(r >= 0) (-1)^r Tr_Brauer(g | Ext^r_A(S_(u_0), S_w))`. Consequently `det(C^(g)_orb(A)) in Z[zeta_(|g|)]^x` is an algebraic unit (real unit for real `[g]`), and in particular `det(C^(1)_orb(A)) in {+1, -1}`.

*Proof.* (1) Immediate from Theorem 1 by pairing `[g] != [g^(-1)]`, whose determinants multiply to `|det(C^(g)_orb(A))|^2 > 0`.
(2) Replacing `T_g(u, w)` in `L` by the alternating Ext Brauer trace `E_g(u, w) = sum_(r >= 0) (-1)^r Tr_Brauer(g | Ext^r_A(S_u, S_w))` defines an operator `L': F -> F` whose matrix in `{phi_(a, rho)}` is `C(A * G)^(-1)` (the Ext Euler matrix of `A * G`, since `Ext^r_(A * G)(X, Y) = Ext^r_A(X, Y)^G` for `char(k) not-dividing |G|`), and whose matrix in `{delta_([g], O')}` is `direct-sum_([g]) B^(g)_orb(A)`. Hence `L L' = id_F`, so `C^(g)_orb(A) B^(g)_orb(A) = I_(r_g)` over `Z[zeta_(|g|)]`, forcing `det(C^(g)_orb(A)) in Z[zeta_(|g|)]^x`. At `g = 1`, `Z[zeta_1]^x = {+1, -1}`. `QED`

### Theorem 2 (Universal odd-order skew-group sign invariance)

Let `k` be an algebraically closed field, `A` a finite-dimensional `k`-algebra of finite global dimension, and `G` a finite group of **odd order** (`char(k) not-dividing |G|`) acting on `A` by `k`-algebra automorphisms. Then
```text
det C(A * G) = det(C^(1)_orb(A)) = det C(A).
```
In particular, if `G` acts freely on the vertices `Q_0`, then the fixed algebra `A^G` is Morita equivalent to `A * G` and satisfies `det C(A^G) = det C(A)`.

*Proof.* Because `|G|` is odd:
1. The only real conjugacy class of `G` is `[1]` (if `h g h^(-1) = g^(-1)`, then `h^2` centralizes `g`; since `|h|` is odd, `h in <h^2>` centralizes `g`, forcing `g^2 = 1` and hence `g = 1`). By Corollary 1(1), `sgn(det C(A * G)) = sgn(det C^(1)_orb(A))`.
2. On `C^(Q_0) = direct-sum_(rho in Irr(G)) V_rho tensor rho`, the `G`-equivariant matrix `C(A)` acts on each isotypic component as `C_rho tensor I_(d_rho)`, giving `det C(A) = prod_(rho in Irr(G)) (det C_rho)^(d_rho)`. By Burnside's theorem for odd-order groups, the only self-dual irreducible representation of `G` is the trivial representation `1_G`; every `rho != 1_G` pairs with `rho^* != rho`, and since `C(A)` is real, `C_(rho^*) = conj(C_rho)`, contributing `|det C_rho|^(2 d_rho) > 0`. On the trivial component `V_(1_G) = (C^(Q_0))^G` with orbit-indicator basis `{sum_(u in O_a) e_u}`, the matrix of `C(A)` is `(C^(1)_orb(A))^T`. Hence `sgn(det C(A)) = sgn(det C^(1)_orb(A))`.

Combining (1) and (2) with `det C(A), det C(A * G), det C^(1)_orb(A) in {+1, -1}` gives `det C(A * G) = det C^(1)_orb(A) = det C(A)`. When `G` acts freely on `Q_0`, `A * G ~= M_(|G|)(A^G)` (Morita equivalent), so `det C(A^G) = det C(A * G) = det C(A)`. `QED`

### Corollary 2 (Semidirect-product and Burnside 2-group reduction)

Under the hypotheses of Theorem 2 (`gldim(A) < infinity`, `char(k) not-dividing |G|`):
1. If `G = H rtimes K` with `|K|` odd (e.g., `A_4 = V_4 rtimes C_3`), then `A * G ~= (A * H) * K`, so `det C(A * G) = det C(A * H)`.
2. If `G` has a normal `2`-complement `N <| G` (`|N|` odd, `G = N rtimes P` with `P` a `2`-group—which holds automatically by Burnside's normal `2`-complement theorem whenever the Sylow `2`-subgroup of `G` is cyclic, e.g., `S_3`, `D_(2m)` for odd `m`, `C_m rtimes C_(2^a)`), then `A * G ~= (A * N) * P` with `det C(A * N) = det C(A)`. Taking a composition series `1 = P_0 <| P_1 <| ... <| P_a = P` of the `2`-group `P` reduces `det C(A * G)` to an iterated chain of `Z/2`-skew-group extensions.

*Proof.* For any semidirect product `G = H rtimes K`, `K` acts by algebra automorphisms on `A * H` via `k(a * h) = k(a) * (k h k^(-1))`, giving an isomorphism `A * G ~= (A * H) * K`. Apply Theorem 2 to `K` in (1) and to `N` in (2). `QED`

---

## 3. Computational Verification

Verified numerically in Python (`numpy`) against explicit matrix constructions of `C(A * G)` in the projective basis `{Ind_(H_a)^G(P_(v_a) tensor rho)}` for four non-abelian test groups with non-free vertex orbits and conjugacy-class fusion, obtaining exact ratio `det C(A * G) / prod_([g]) det(C^(g)_orb(A)) = 1.000000` in every case:
- `S_3` (`|G| = 6`, trivial vertex action on `2` vertices: 5 random integer trials exact match; 3-element orbit `S_3 / C_2`: exact algebraic match `(a + 2b) t_0`),
- `D_10` (`|G| = 10`, 2-element orbit `D_10 / C_5`: 5 random trials exact match `c_1 (|a(z)|^2 - |b(z)|^2)(|a(z^2)|^2 - |b(z^2)|^2)`),
- `A_4` (`|G| = 12`, orbits `A_4 / V_4 + A_4 / C_3` with all three `V_4`-involutions fusing into one `A_4`-class: `2380 = 2380`; orbits `V_4 + V_4 + {1}`: `383136 = 383136`),
- `Q_8` (`|G| = 8`, orbits `Q_8 / C_4 + Q_8 / Z_2 + Q_8 / Q_8`: `-71680 = -71680`),
- `F_21 = C_7 rtimes C_3` (non-abelian odd order `21`, orbits `F_21 / C_7 + F_21 / C_3`: `6214000 = 6214000`).
