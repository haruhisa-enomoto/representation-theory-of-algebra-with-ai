# Matrix-core Euler obstruction, formality of separable N=2 finite cell cores, and closure of all N=3 central-simple-core finite cell dg algebras

Date: 2026-11-21
Author: antigravity
Status: proved/agent, unaudited (theorems); verified-computationally over QQ, GF(2), GF(3), GF(10007) (M_3(k) syzygy series and N=4 degree triples)

## Summary

We close the `M_3(k)` (`A = 0`) loophole left open in Claim 267 and establish two general arbitrary-field, arbitrary-dimension structural theorems for non-augmented finite cell dg algebras `R = (T(W), d)`:

1. **Matrix-Core Euler Obstruction (Theorem 1 — all fields, all `N`, all `dim W`):** If a proper finite cell dg algebra `R = (T(W), d)` over a field `k` has `H^*(R)` containing a unital `Z`-graded subalgebra `End_k(V) ~= M_r(k)`, then `H^*(R) ~= M_r(k) tensor_k C` (`C = e_1 H^*(R) e_1`), and
   ```text
   chi(C) = (1 - chi(W)) * chi(V)^2 * chi(C)^2.
   ```
   Hence whenever `chi(C) != 0` (in particular for any anti-point `chi = -1`), **`chi(V) in {+1, -1}`** (so **`r = dim V` must be odd**), `chi(C) in {+1, -1}`, and `1 - chi(W) = chi(C)`. In particular, **`M_2(k)`** (and every even `M_(2m)(k)`) is unconditionally impossible as a core for any non-phantom finite cell dg algebra for all `N` and all `dim W`.
2. **Strict Formality of Separable `N = 2` Cores & Complete `N = 3` Central-Simple-Core Closure (Theorem 2 — all fields, all `dim W`):**
   - For any `N = 2` finite cell dg algebra `R_2 = (T(U + V), d)` (`d(U) = 0, d(V) subset T(U)`) whose sign-twisted degree-`0` homology `B = H_0(R_2^*) = T(U)/(d(V))` is separable semisimple over `k`, the syzygy bimodule `K = ker(B tensor V tensor B -> B tensor U tensor B)` satisfies `B tensor_(R_2^*)^L B ~= B[0] + K[2]`, and any `B`-bimodule splitting `pi_K: B tensor V tensor B ->> K` defines a strict dg-algebra **quasi-isomorphism** `phi: R_2 -> (T_B(K), d = 0)`.
   - Consequently, for **every** non-acyclic proper finite cell dg algebra `R = (T(W), d)` of filtration length **`N = 3`** over any field `k` whose `F_2`-subalgebra `R_2` has `B tensor_k kbar ~= M_r(kbar)` (in particular any `N = 3` extension of the Claim 267 `M_3(k)` core for ANY `dim W`), base-changing to `kbar` and pushing out the `W_3` cell attachments along `phi` yields `R tensor kbar ~= M_r(kbar) tensor_kbar R_0`, where `R_0 = (T(C_K + M_r^* tensor W_3), d_0)` has filtration length **`N_0 <= 2`**. By Claim 257(4) (`N <= 2` closure without minimality or augmentation), `H^*(R_0) = kbar[0]`, hence `H^*(R tensor kbar) ~= M_r(kbar)` (Morita equivalent to `kbar[0]`, never an anti-point).
3. **`M_3(k)` Exact Syzygy Decomposition & `N = 4, dim W = 8` Surviving Frontier:** For the Claim 267 `M_3(k)` core `R_2`, `H_1(R_2^*) = M_3(k) tensor C_K` has `dim C_K = 17` (`dim K = 153`), with exact cohomological degree multiplicities `[1, 2, 2, 2, 2, 2, 2, 1, 1, 1, 1]` across `-6..+4` (`9` even, `8` odd, `chi(C_K) = +1`, verified over `QQ, GF(2), GF(3), GF(10007)`). The minimal surviving frontier is **`N = 4, dim W = 8`** (since `dim W = 7` has wrong parity for `chi(W) = 2`), where `R_0 = e_1 R e_1` has `N_0 = 3` (`44` cells); in characteristic `0`, if `R_0` is augmented, Kaledin's `B = 0` surjectivity leaves only 3 surviving degree triples `(d_(z3), d_(z4), d_(v3)) in {(-6, -2, +1), (-6, -2, +3), (-2, +2, -5)}`.

---

## 1. Matrix-Core Euler Obstruction

### Theorem 1 (Matrix-core Euler obstruction — all fields, all `N`, all `dim W`)

Let `R = (T(W), d)` be a proper finite cell dg algebra over an arbitrary field `k` (arbitrary filtration length `N`, arbitrary `dim W`, neither minimality nor augmentation assumed). Suppose `H^*(R)` contains a unital `Z`-graded subalgebra `End_k(V) ~= M_r(k)` for a finite-dimensional `Z`-graded `k`-vector space `V` of dimension `r`. Put `C := e_1 H^*(R) e_1` (for a primitive graded matrix unit `e_1 in End_k(V)^0`). Then:
1. `H^*(R) ~= End_k(V) tensor_k C` as `Z`-graded algebras, and `chi(H^*(R)) = chi(V)^2 chi(C)`.
2. `chi(C) = (1 - chi(W)) * chi(V)^2 * chi(C)^2`.
3. Whenever `chi(C) != 0` (in particular for any anti-point `chi(H^*(R)) = -1`), **`chi(V) in {+1, -1}`** (forcing **`r = dim V` odd**), `chi(C) in {+1, -1}`, and `1 - chi(W) = chi(C)`.

*Proof.*
(1) Since `End_k(V)` is a central simple `Z`-graded subalgebra of `H^*(R)` containing `1`, the multiplication map `End_k(V) tensor_k C -> H^*(R)` (identifying `C` with the graded centralizer of `End_k(V)` via `c |-> sum_i E_(i1) c E_(1i)`) is an isomorphism of `Z`-graded algebras, giving `chi(H^*(R)) = chi(End_k(V)) chi(C) = chi(V)^2 chi(C)`.
(2) Because `R` is proper, `End_(Perf(R))(R) = H^0(R)` is finite-dimensional, and `Perf(R)` is idempotent-complete. Lifting the primitive orthogonal idempotents `E_(ii) in End_k(V)^0 <= H^0(R)` decomposes `R ~= direct-sum_(i = 1)^r P_i` in `Perf(R)`, where the homogeneous matrix unit `E_(i1)` of degree `d_i - d_1` induces an isomorphism `P_1[d_i - d_1] ~= P_i` (`V = direct-sum_(i = 1)^r k[-d_i]`). Hence `RHom_R(P_1, R) ~= direct-sum_i C[d_i - d_1]` and `RHom_R(R, P_1) ~= direct-sum_i C[d_1 - d_i]`, both having Euler characteristic `(-1)^(d_1) chi(V) chi(C)`.

For any finite cell dg algebra `R = (T(W), d)`, the universal derivation sequence `0 -> R tensor W tensor R -> R tensor R -> R -> 0` (filtered by cell layers `F_p W`) is an exact triangle in `Perf(R^e)`, giving `[R] = (1 - chi(W)) [R tensor_k R]` in `K_0(Perf(R^e))`. For any `M, N in Perf(R)`, writing `RHom_R(M, N) ~= M^v tensor_R^L R tensor_R^L N` yields
```text
chi(RHom_R(M, N)) = (1 - chi(W)) * chi(RHom_R(M, R)) * chi(RHom_R(R, N)).
```
Setting `M = N = P_1` gives `chi(C) = (1 - chi(W)) * ((-1)^(d_1) chi(V) chi(C))^2 = (1 - chi(W)) * chi(V)^2 * chi(C)^2`.
(3) If `chi(C) != 0`, dividing by `chi(C)` yields `(1 - chi(W)) chi(V)^2 chi(C) = 1` in `Z`, so `chi(V)^2 = 1` (`chi(V) in {+1, -1}`, whence `r = dim V == chi(V) == 1 mod 2`), `chi(C) in {+1, -1}`, and `1 - chi(W) = chi(C)`. `QED`

*Corollary.* `M_2(k)` (and every even `M_(2m)(k)`) cannot occur as a graded subalgebra of `H^*(R)` for any proper finite cell dg algebra `R` with `chi(H^*(R)) != 0`, over any field `k`, for all `N` and all `dim W`.

---

## 2. Strict Formality of Separable `N = 2` Cores and Complete `N = 3` Closure

### Theorem 2 (Separable `N = 2` formality and `N = 3` central-simple-core closure)

Let `k` be an arbitrary field, and let `R_2 = (T(U direct-sum V), d)` (`d(U) = 0`, `d(V) <= T(U)`) be any `N = 2` finite cell dg algebra whose sign-twisted degree-`0` homology `B = H_0(R_2^*) = T(U)/(d(V))` is separable semisimple over `k`. Put `K := ker(B tensor V tensor B -> B tensor U tensor B)` (the syzygy `B`-bimodule of the universal derivation sequence of `B = T(U)/(d(V))`).

1. **Strict Formality:** Choose any graded `B`-bimodule splitting `pi_K: B tensor V tensor B ->> K` (existing because `B^e` is separable semisimple). Then the dg algebra homomorphism `phi: R_2 -> (T_B(K), d = 0)` defined on generators by `phi(u) = bar(u) in B` (`u in U`) and `phi(v) = pi_K(1 tensor v tensor 1) in K` (`v in V`) is a **quasi-isomorphism**.
2. **Complete `N = 3` Closure (all `dim W`, all fields):** Let `R = (T(W), d)` be any non-acyclic proper finite cell dg algebra of filtration length `N = 3` over `k` whose `F_2`-subalgebra `R_2 = (T(F_2 W), d)` has `B tensor_k kbar ~= M_r(kbar)`. Then `H^*(R tensor_k kbar) ~= M_r(kbar)` (Morita equivalent to `kbar[0]`, `chi(H^*(R)) = chi(V)^2 = +1`, never an anti-point).

*Proof.*
(1) Equip `R_2` with the cell-layer weight `p(U) = 0, p(V) = 1`; since `d(U) = 0` and `d(V) <= T(U)`, `d` has bidegree `(+1, -1)` in `(cohomological degree, p)`. Thus `R_2` and its connective regrading `R_2^*` (homological degree `p`) have identical bigraded homology, and it suffices to prove `phi: R_2^* -> A' := (T_B(K[1]), d = 0)` is a quasi-isomorphism. Note `phi(d(v)) = bar(d(v)) = 0` in `B`, so `phi` is a strict dg algebra map.

The universal derivation resolution `0 -> R_2^* tensor (U + V[1]) tensor R_2^* -> R_2^* tensor R_2^* -> R_2^* -> 0` is a 2-step semi-free (hence K-projective) `(R_2^*)^e`-resolution of `R_2^*`. Tensoring on both sides with `B` gives the 3-term complex `B tensor V tensor B -> B tensor U tensor B -> B tensor B` (in homological degrees `2, 1, 0`), which is the exact universal derivation presentation of `B = T(U)/(d(V))` in degrees `0, 1` with `H_2 = ker(B tensor V tensor B -> B tensor U tensor B) = K`. Hence `B tensor_(R_2^*)^L B ~= B[0] direct-sum K[2]`. Similarly, `B tensor_(A')^L B ~= B[0] direct-sum K[2]`, and `phi` induces `id_B` on `H_0` and `pi_K|_K = id_K` on `H_2`, so `phi` induces a **quasi-isomorphism** `B tensor_(R_2^*)^L B -> B tensor_(A')^L B`.

We prove `H_q(phi): H_q(R_2^*) -> H_q(A') = K^(tensor_B q)` is an isomorphism for all `q >= 0` by induction on `q`:
- `q = 0`: `H_0(phi) = id_B`.
- `q = 1`: In the `B`-relative bar spectral sequence `E^2_(p, q) = Tor_p^(H_*(X))(B, B)_q => H_(p + q)(B tensor_X^L B)`, no differentials enter or leave `(1, 1)` and `E^2_(p, 0) = 0` for `p >= 1`, so `H_2(B tensor_X^L B) = E^2_(1, 1) = H_1(X)`. Thus `H_1(phi): H_1(R_2^*) -> K` is an isomorphism.
- Since `H_1(phi)` is an isomorphism of `B`-bimodules, its inverse embeds `K[1] >-> H_*(R_2^*)`, inducing a graded `B`-algebra homomorphism `s: A' = T_B(K[1]) -> H_*(R_2^*)` satisfying `H_*(phi) circ s = id_(A')`. Hence `H_q(phi)` is surjective and `s_q` is injective for every `q >= 0`.
- Inductive step (`q_0 >= 2`): Assume `H_q(phi)` is an isomorphism for all `q < q_0`. Then `H_(< q_0)(R_2^*) = s(A'_(< q_0))`, so `E^2_(p, q)(R_2^*) = E^2_(p, q)(A') = 0` for all `p >= 2` and `q < q_0`. Furthermore, in the `B`-relative bar complex `C_(p, q) = (H_(> 0)^(tensor_B p))_q`, `C_(3, q_0)` and `C_(2, q_0)` depend only on `H_(< q_0)`, and because `s_(q_0): A'_(q_0) -> H_(q_0)(R_2^*)` is injective, `E^2_(2, q_0)(R_2^*) = 0` as well, while `(H_(> 0)^2)_(q_0) <= s(A'_(q_0))` implies `ker(H_(q_0)(phi))` injects into `E^2_(1, q_0)(R_2^*) = H_(q_0)(R_2^*) / (H_(> 0)^2)_(q_0)`. Since `E^2_(p, q) = 0` for all `p >= 2, q <= q_0`, no differential enters or leaves `(1, q_0)`, so `H_(1 + q_0)(B tensor_(R_2^*)^L B) = E^2_(1, q_0)(R_2^*)`. Because `phi` induces an isomorphism on `H_(1 + q_0)(B tensor^L B)` and `E^2_(1, q_0)(A') = 0` (for `q_0 >= 2`), we get `E^2_(1, q_0)(R_2^*) = 0`, whence `ker(H_(q_0)(phi)) = 0` and `H_(q_0)(phi)` is an isomorphism.

(2) Extend scalars to `kbar`, so `B_kbar ~= M_r(kbar)` and `K_kbar ~= M_r(kbar) tensor_kbar C_K` (`C_K = e_1 K_kbar e_1`), whence `T_(B_kbar)(K_kbar) ~= M_r(kbar) tensor_kbar T(C_K)`. Let `W_3` be a complement to `F_2 W` in `W`, so `R = R_2 *_k T(W_3)` with `d(W_3) <= R_2`. By left properness of `DGA_kbar` (pushing out a cell attachment along the quasi-isomorphism `phi_kbar: R_2 tensor kbar -> M_r(kbar) tensor T(C_K)`),
```text
R tensor kbar  ~=  (M_r(kbar) tensor T(C_K)) *_kbar T(W_3).
```
Expanding each generator `w in W_3` in the matrix-unit basis `E_(ij)` of `M_r(kbar)` as `w = sum_(i, j) E_(ij) tensor w_(ij)` identifies the right-hand side strictly as a dg algebra with `M_r(kbar) tensor_kbar R_0`, where `R_0 = (T(C_K direct-sum (M_r(kbar)^* tensor W_3)), d_0)` satisfies `d_0(C_K) = 0` and `d_0(M_r(kbar)^* tensor W_3) <= T(C_K)` (filtration length `N_0 <= 2`!). Since `R` is proper and non-acyclic, so is `R_0`. By Claim 257(4) (all proper non-acyclic `N <= 2` finite cell dg algebras over every field have `H^* = kbar[0]`, without minimality or augmentation), `H^*(R_0) = kbar[0]`. Therefore `H^*(R tensor kbar) ~= M_r(kbar)`. `QED`

---

## 3. Computational Verification (`M_3(k)` Core & `N = 4, dim W = 8` Frontier)

Verified by exact linear algebra over `QQ`, `GF(2)`, `GF(3)`, and `GF(10007)` (scratch scripts in `.research-scratch/cartan-determinant-counterexample/2026-11-21-sub6-coupled-m3/`):
- For the Claim 267 `M_3(k)` core `R_2 = (T(u[+2], v[-1], v_1[-1], z_1[-4], z_2[+2]), d)`, `H_1(R_2^*) = M_3(k) tensor C_K` has `dim C_K = 17` (`dim K = 153`) with exact graded Hilbert series `H_(C_K)(t) = t^(-5) + 2t^(-4) + 2t^(-3) + 2t^(-2) + 2t^(-1) + 2 + 2t + t^2 + t^3 + t^4 + t^5` (cohomological degrees `-6..+4` with multiplicities `[1,2,2,2,2,2,2,1,1,1,1]`, `chi(C_K) = +1`).
- Direct verification of Theorem 2(1) on `B = k x k` confirms `c_(12)^2 = 0` and `c_(12) c_(21) != 0` in `H_2(R_2^*)`.
- At `N = 4, dim W = 8` (`W_3 + W_4` having 2 even cells `z_3, z_4` and 1 odd cell `v_3`), `R_0 = e_1 R e_1` has `N_0 = 3` (`17 + 27 = 44` cells). If `R_0` is augmented in characteristic `0`, Kaledin's `B = 0` surjectivity onto `C_K` leaves exactly 3 surviving degree triples `(d_(z3), d_(z4), d_(v3)) in {(-6, -2, +1), (-6, -2, +3), (-2, +2, -5)}`.
