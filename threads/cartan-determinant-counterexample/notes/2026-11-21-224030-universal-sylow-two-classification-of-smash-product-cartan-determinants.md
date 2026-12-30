# Universal Sylow-2 classification of finite-group smash-product Cartan determinants

Date: 2026-11-21
Author: antigravity
Status: proved/agent, unaudited

## Summary

Let `G` be **any finite group** (abelian or non-abelian), `k` any field, and `A` any split-basic finite-dimensional `G`-graded `k`-algebra (`e_1, ..., e_n in A_1`, `J(A)` `G`-homogeneous) of finite global dimension, with covering algebra `B_G = A # (k[G])^*` (`gldim(B_G) = gldim(A)` and `det C(B_G) = det_reg^G(C_A)`). Let `P <= G` be a Sylow `2`-subgroup of `G`. We prove a complete, universal trichotomy for every invertible matrix `M in GL_n(Z[G])` (and hence for `M = C_A`):

1. **Non-cyclic Sylow `2`-subgroup (`|G|` even, `P` not cyclic):** `det_reg^G(M) = +1` **identically** for every `n >= 1` and every `M in GL_n(Z[G])`. Consequently, **`det C(A # (k[G])^*) = +1` unconditionally** for every `G`-graded finite-global-dimension algebra `A` (arbitrary rank, arbitrary global dimension, arbitrary field, even if `det C(A_ungr) = -1`). This covers `V_4`, `D_(2m)` (`m` even), `Q_(2^r)`, `A_m` and `S_m` (`m >= 4`), and **every finite non-abelian simple group** (by Burnside's transfer theorem).
2. **Odd order (`P = 1`):** `det_reg^G(M) = det(1_G(M))`, hence `det C(A # (k[G])^*) = det C(A_ungr)`.
3. **Nontrivial cyclic Sylow `2`-subgroup (`P ~= C_(2^a)`, `a >= 1`):** By Burnside's normal `2`-complement theorem, `G = N x| P` with `|N|` odd, so `G` has a unique index-`2` subgroup `H = N x| P^2` and unique nontrivial quadratic character `q : G -> {+1, -1}`. Then `det_reg^G(M) = det(1_G(M)) * det(q(M))`, hence **`det C(A # (k[G])^*) = det C(A_(G/H) # (k[Z/2])^*)`**, where `A_(G/H)` is `A` with its grading pushed forward along `G ->> G/H ~= Z/2`.

As immediate corollaries:
- **Complete reduction of finite-group coverings to `Z/2`-gradings:** No finite group `G` (abelian or non-abelian) can ever produce a Cartan determinant sign flip via `B_G = A # (k[G])^*` that is not already produced by a `Z/2`-grading on the same algebra `A`.
- **Unrestricted finite-group `(n = 2, gldim <= 4)` closure:** For **every** finite group `G` (dropping the abelian/`2`-group/`D_m`/`Q_(2^r)` restriction of Claim 265(3)) and every `G`-graded split-basic 2-vertex algebra `A` with `J(A)` `G`-homogeneous, `gldim(A) <= 4`, and `det C(A_ungr) = +1`, we have `det C(A # (k[G])^*) = +1`.

---

## 1. Proof of the Universal Sylow-2 Trichotomy

### Theorem 1 (Universal Sylow-2 Classification of `det_reg^G` on `GL_n(Z[G])`)

Let `G` be a finite group, `P <= G` a Sylow `2`-subgroup, `n >= 1`, and `M in GL_n(Z[G])`. Write `det_reg^G(M) in {+1, -1}` for the determinant of right multiplication by `M` on the free `Z`-module `Z[G]^n` (so `det C(A # (k[G])^*) = det_reg^G(C_A)` by Claim 265).

1. If `P` is **non-cyclic**, then `det_reg^G(M) = +1`.
2. If `P = 1` (`|G|` odd), then `det_reg^G(M) = det(1_G(M))`.
3. If `P ~= C_(2^a)` (`a >= 1`) is nontrivial cyclic, then `G` has a unique index-`2` normal subgroup `H` with quadratic character `q : G ->> {+1, -1}`, and
   ```text
   det_reg^G(M) = det(1_G(M)) * det(q(M)).
   ```

*Proof.*

**Part (1): `P` non-cyclic.**
Choose right coset representatives `g_1, ..., g_m` (`m = [G : P]`) so that `G = disjoint-union_(r=1)^m P g_r`. Then `Z[G]^n = direct-sum_(r=1)^m Z[P] g_r tensor Z^n ~= Z[P]^(mn)` as a free left `Z[P]`-module. Right multiplication by `M in GL_n(Z[G])` commutes with the left `Z[P]`-action, so it defines an invertible matrix `N = Res_P^G(M) in GL_(mn)(Z[P])` inducing the exact same `Z`-linear automorphism of `Z^(n|G|)`. Hence
```text
det_reg^G(M) = det_reg^P(N).
```
Because `P` is a finite `2`-group, every complex irreducible representation of `P` has degree a power of `2`; thus the only odd-degree irreducible representations of `P` are the `1`-dimensional characters `chi : P -> {+1, -1}` (which are orthogonal). By Claim 265(1),
```text
det_reg^P(N) = prod_(chi in Hom(P, {+1,-1})) det(chi(N)).
```
Let `Phi(P)` be the Frattini subgroup of `P`, so `V = P / Phi(P) ~= (Z/2)^r` where `r = d(P)` is the minimal number of generators of `P`. Since `P` is a non-cyclic `2`-group, **`r >= 2`**. Every `chi in Hom(P, {+1, -1})` factors uniquely through `V`. Let `bar(N) in GL_(mn)(Z[V])` be the image of `N` under `Z[P] -> Z[V]`, and set `u = det(bar(N)) in Z[V]^x` (`V` is abelian). Writing `u = sum_(v in V) c_v v` (`c_v in Z`), we have `chi(u) in {+1, -1}` for all `chi in V^* = Hom(V, {+1, -1})`, so Fourier orthogonality gives
```text
sum_(v in V) c_v^2 = (1 / |V|) sum_(chi in V^*) chi(u)^2 = 1.
```
Hence `u = eps * v_0` for a unique `eps in {+1, -1}` and `v_0 in V` (Higman's lemma). Therefore
```text
det_reg^G(M) = prod_(chi in V^*) chi(eps * v_0) = eps^(|V^*|) * prod_(chi in V^*) chi(v_0).
```
Because `r >= 2`, `|V^*| = 2^r` is even (so `eps^(2^r) = +1`), and the number of characters `chi in V^*` with `chi(v_0) = -1` is `0` (if `v_0 = 1`) or `2^(r-1)` (if `v_0 != 1`), which is also **even** since `r >= 2`. Hence `det_reg^G(M) = +1`.

**Part (2): `|G|` odd (`P = 1`).**
By Burnside's theorem on odd-order groups, the only self-dual complex irreducible representation of `G` is the trivial representation `1_G` (if `chi_rho` is real-valued and `g in G \ {1}`, then `g` and `g^(-1)` are not conjugate in an odd-order group since `x g x^(-1) = g^(-1)` would give `x^2 in C_G(g)` forcing `x in C_G(g)` as `|G|` is odd, contradiction; thus the number of real conjugacy classes, hence of self-dual irreps, is `1`). By Claim 265(1), `det_reg^G(M) = det(1_G(M))`.

**Part (3): `P ~= C_(2^a)` (`a >= 1`) cyclic.**
Since `P` is abelian, `P <= C_G(P) <= N_G(P)`, so `[N_G(P) : C_G(P)]` divides `[G : P]` and is odd. On the other hand, `N_G(P) / C_G(P)` embeds into `Aut(C_(2^a))`, which has order `2^(a-1)` (a power of `2`). Thus `N_G(P) = C_G(P)`, so `P <= Z(N_G(P))`. By Burnside's normal `p`-complement theorem, `G` has a normal subgroup `N` of odd order `[G : P]` such that `G = N x| P`. Since `G / N ~= C_(2^a)` has a unique index-`2` subgroup `P^2`, `G` has a unique index-`2` normal subgroup `H = N x| P^2` and unique nontrivial quadratic character `q : G ->> G/H ~= {+1, -1}`.

Let `rho` be any orthogonal (in particular, self-dual) complex irreducible representation of `G` of **odd** degree `d_rho`. By Clifford's theorem applied to `N <| G`, `Res_N^G(rho) ~= e * direct-sum_(i=1)^t theta_i` where `theta_1, ..., theta_t` are the distinct `G`-conjugates of an irrep `theta_1` of `N`. Here `t` divides both `[G : N] = 2^a` and `d_rho` (which is odd), forcing `t = 1`. Thus `Res_N^G(rho) ~= e * theta_1`. Since `rho ~= bar(rho)`, we have `theta_1 ~= bar(theta_1)`. Because `|N|` is odd, Burnside's theorem (as in Part (2)) forces `theta_1 = 1_N`, so `N <= ker(rho)`. Therefore `rho` factors through the cyclic `2`-group `G / N ~= C_(2^a)`, whose only self-dual irreps are `{1_G, q}`. By Claim 265(1),
```text
det_reg^G(M) = det(1_G(M)) * det(q(M)).    QED
```

---

## 2. Corollaries for CDC and Finite-Group Coverings

### Corollary 2.1 (Finite-group smash products reduce completely to `Z/2`-gradings)

Let `k` be any field, `G` any finite group, and `A` a split-basic finite-dimensional `G`-graded `k`-algebra (`e_1, ..., e_n in A_1`, `J(A)` `G`-homogeneous) with `gldim(A) < infinity` and covering algebra `B_G = A # (k[G])^*`.
1. If `G` has a non-cyclic Sylow `2`-subgroup (e.g., `V_4`, `D_(2m)` for even `m`, `Q_(2^r)`, `A_m` and `S_m` for `m >= 4`, or any finite non-abelian simple group — none of which has cyclic Sylow `2`-subgroup by Burnside's transfer theorem), then `det C(B_G) = +1` unconditionally.
2. If `|G|` is odd, then `det C(B_G) = det C(A_ungr)`.
3. If `G` has a nontrivial cyclic Sylow `2`-subgroup, then `det C(B_G) = det C(A_(G/H) # (k[Z/2])^*)` for the unique index-`2` subgroup `H <| G`.

*Proof.* Apply Theorem 1 to `M = C_A in GL_n(Z[G])`, using `det C(B_G) = det_reg^G(C_A)` (Claim 265) and noting that `C_(A_(G/H))` is the pushforward of `C_A` along `G ->> G/H ~= Z/2`, so `det C(A_(G/H) # (k[Z/2])^*) = det(1_G(C_A)) * det(q(C_A))`. `QED`

### Corollary 2.2 (All finite-group `(n = 2, gldim <= 4)` coverings)

For **every** finite group `G`, every field `k`, and every split-basic `G`-graded 2-vertex `k`-algebra `A` (`e_1, e_2 in A_1`, `J(A)` `G`-homogeneous) with `gldim(A) <= 4` and `det C(A_ungr) = +1`, we have `det C(A # (k[G])^*) = +1`.

*Proof.* By Corollary 2.1, `det C(A # (k[G])^*)` is either `+1` (non-cyclic Sylow `2`), `det C(A_ungr) = +1` (odd order), or `det C(A_(G/H) # (k[Z/2])^*)` (cyclic Sylow `2`), which equals `+1` by Claim 264. `QED`

## Verification

- Direct numerical sanity check on `G = A_4` (`P = V_4` non-cyclic, `m = 3`) confirmed exact identity `det_reg^(A_4)(M) = prod_(chi in V_4^*) det(chi(Res_(V_4)^(A_4)(M)))` on five random matrices in `M_1(Z[A_4])`.
