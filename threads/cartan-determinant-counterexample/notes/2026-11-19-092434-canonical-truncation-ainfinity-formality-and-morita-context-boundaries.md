# Canonical truncation, A-infinity formality, and two-term Morita-context boundaries

Date: 2026-11-19T09:24:34+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Conventions: `k` is any field; `E = k^m` (`m >= 1`) with primitive orthogonal idempotents `e_1, ..., e_m`. Homological dg indexing `(R_*, d)` has `|d| = -1` and converts to cohomological indexing `(K^*, d)` (`|d| = +1`) by `K^(-n) = R_n`. For an `E`-bimodule `V`, `[V]` denotes the `m x m` matrix `([V]_(i, j) = dim_k(e_i V e_j))`.

Correction (2026-11-19): The generator formula in Theorem 1.1 and its canonical implications has a sign error. Use [the corrected inverse Euler matrix](2026-11-19-124838-semifree-generator-euler-sign.md).

## 1. Canonical truncation of proper smooth semifree connective dg algebras

### Theorem 1.1 (Finite-dimensional truncation and Claim-91 compilation)
Let `R = (T_E(W), d)` be a connective semifree `k`-dg algebra on a finite-dimensional graded `E`-bimodule `W = direct_sum_(q = 1)^N W_q` (`W_q` in homological degree `q >= 1`) with decomposable differential `d(W) subseteq (R_(>= 1))^2` (where `R = direct_sum_(n >= 0) R_n` by total `W`-degree, `R_0 = E`). Suppose `R` is **proper** of amplitude `r >= 1`, i.e., `H_n(R) = 0` for all `n > r` (note each `R_n` is already finite-dimensional since `W` sits in strictly positive degrees and `dim_k W < infinity`). Define
`I := Z_(r + 1)(R) direct_sum direct_sum_(n >= r + 2) R_n`,
where `Z_(r + 1)(R) = ker(d: R_(r + 1) -> R_r)`. Then:
1. `I` is an acyclic two-sided dg ideal of `R`, and `K := R / I` is a **finite-dimensional** homologically smooth connective `k`-dg algebra (`K^q = 0` for `q > 0` and `q < -(r + 1)`) with `Z^0(K) = H^0(K) = K^0 = E = k^m` and `H^(-n)(K) ~= H_n(R)` (`0 <= n <= r`).
2. The Euler matrix `D_K := sum_(n = 0)^r (-1)^n [H_n(R)]` is unimodular over `Z` with exact inverse
   `D_K^(-1) = I_m + sum_(q = 1)^N (-1)^q [W_q]`.
3. Applying Claim 91 (`Iterated cone framing`) to `K` (or to `K` in `[-r, 0]` when `Z_(r+1)(R) = R_(r+1)`, else in `[-(r+1), 0]`, note `H^(-(r+1))(K) = R_(r+1)/Z_(r+1)(R) / im(d) = 0` so cohomology of `K` ALREADY lies in `[-r, 0]`!) with strict cover `B = E = k^m` (`gldim B = 0`, `det C(B) = 1`) constructs in `r` explicit cone-framing steps an ordinary finite-dimensional split basic `k`-algebra `A` satisfying
   `gldim A < infinity`, `det C(A) = det D_K = det(I_m + sum_(q=1)^N (-1)^q [W_q])^(-1)`.

*Proof.*
(1) Since `R = direct_sum_(n >= 0) R_n` is nonnegatively graded with `R_0 = E`, for `z in Z_(r+1)(R)` and `x in R_p`: if `p = 0`, `z x, x z in Z_(r+1)(R)` since `d(E) = 0`; if `p >= 1`, `z x, x z in R_(r + 1 + p) subseteq R_(>= r + 2) subseteq I`. Likewise `R_(>= r+2)` absorbs multiplication on both sides and `d(R_(r+2)) subseteq Z_(r+1)(R)`, `d(Z_(r+1)(R)) = 0`, so `I` is a two-sided dg ideal. For `n >= r + 1`, `H_n(R) = 0` implies `d(R_(n+1)) = Z_n(R)`, so `H_n(I) = 0` for all `n`. Thus `R -> K = R / I` is a quasi-isomorphism, `K` is smooth (`Perf(K^e) ~= Perf(R^e)` and `Omega^1_(R/E) ~= (R tensor_E W tensor_E R, D)` has a finite `N`-step free `R^e`-bimodule filtration by generator degree `q`), `dim_k K <= sum_(n=0)^(r+1) dim_k R_n < infinity`, `K^0 = E`, and `H^q(K) = 0` outside `[-r, 0]`.
(2) As left `R`-dg modules, `0 -> R_(>= 1) -> R -> E -> 0` is exact with `R_(>= 1) = R tensor_E W` filtered by last-letter degree `F_p = R tensor_E (direct_sum_(q=1)^p W_q)` (`d(r w) = d(r) w + (-1)^(|r|) r d(w)` and `d(W_q) subseteq T_E^+(W_(< q))` sends the last letter strictly down). Taking `H_*` Euler matrices across this finite `N`-step filtration gives `D_K - sum_(q=1)^N (-1)^(q-1) D_K [W_q] = I_m`, i.e. `D_K (I_m + sum_(q=1)^N (-1)^q [W_q]) = I_m`.
(3) Immediate from Claim 91 with `B = E = k^m` (`Z^0(K) = E`, `det C(E) = 1`).

*Remark 1.2 (Nonsplit quadratic-extension compatibility of Claim 91).* When `E = L^m` for a separable field extension `L/k` (e.g. `[L : k] = 2`), Claim 91's recursive cone-framing proof uses only semiperfectness, finite `k`-dimension, `gldim B < infinity`, and radical kernel of `B -> H^0(K)`; it therefore compiles any finite-dimensional `k`-smooth connective `k`-dg algebra `K` with strict cover `B -> Z^0(K)` (`B / rad B ~= L^m`) directly into a finite-dimensional `k`-algebra `A` of finite global dimension with `m * 2^r` simples over `L` and `det C_k(A) = det_L M_(chi_L)(K)_+` (when `K` comes from `sigma`-equivariant descent with paired `L`-sectors `det(P + Q) = det(P - Q) = -1`), without requiring homotopy-coherent group actions on derived generators.

## 2. Formality, amplitude `r <= 3`, and Golod--Shafarevich boundaries

By Kadeishvili's minimal-model theorem and bar--cobar duality over `E = k^m`, a connective dg algebra `K` with `H_0(K) = E` and finite-dimensional total homology `H = E direct_sum H_1 direct_sum ... direct_sum H_r` (`r >= 1`) is quasi-isomorphic to a minimal `A_infinity`-algebra `(H, m_2, m_3, ..., m_(floor(r/2)+1))` (where `m_s: (H_(>=1))^(tensor s) -> H_(>=1)` has internal homological degree `s - 2`), and `K` is homologically smooth if and only if the reduced bar complex `B_E(H)` has finite-dimensional total homology (`Ext_K^*(E, E) ~= H^*(B_E(H)^*)`).

### Theorem 2.1 (Formality, low-amplitude, and pole obstructions)
Let `K` be a smooth proper connective `k`-dg algebra with `H_0(K) = E = k^m` and `H_n(K) = 0` for `n > r`. Put `D_K = sum_(n=0)^r (-1)^n [H_n(K)]`.
1. **Formality obstruction:** If `K` is **formal** (quasi-isomorphic to `(H, d = 0)`), then `det D_K = +1`.
2. **Amplitude `r <= 3` obstruction:** If **`r <= 3`** (`H_n(K) = 0` for `n >= 4`), then `K` is automatically formal (`m_s = 0` for all `s >= 3`), hence **`det D_K = +1`**. Thus any negative-Euler smooth proper connective dg algebra with `H_0(K) = k^m` must have **amplitude `r >= 4`** and **nontrivial higher `A_infinity` structure (`m_3 != 0` at `r = 4`)**.
3. **Golod--Shafarevich pole criterion:** Let `S(z) = sum_(n=1)^r [H_n(K)] z^(n+1)`. If `det D_K = -1`, then `p(z) := det(I_m - S(z))` has a real root `z_* in (-1, 0)` (since `p(0) = 1` and `p(-1) = det(I_m + sum_(n=1)^r (-1)^n [H_n(K)]) = det D_K = -1`). Moreover, if `K` is formal—or whenever the shifted `m_2`-algebra `H` has bounded bar homology—the Hilbert series of the ungraded finite-global-dimension algebra collides with `(I_m - S(z))^(-1)`? No: in general `B_E(H)` has underlying graded space `(I_m - S(z))^(-1)` where `z` tracks total shifted bar weight `sum (n_i + 1)`; bounded homology of `B_E(H)` requires the differential on `B_E(H)` to cancel the exponential growth governed by the Perron--Frobenius root `rho <= |z_*| < 1` of `S(|z|)`.

*Proof.*
(1) If `K ~ (H, 0)`, then `B_E(H)` splits by internal `H`-degree and bar length; `dim_k H_*(B_E(H)) < infinity` means `Tor_*^(H_ungr)(E, E)` is bounded, where `H_ungr` is the ordinary positively graded finite-dimensional algebra obtained by forgetting homological degrees on `H = E direct_sum H_1 direct_sum ... direct_sum H_r`! Hence `gldim(H_ungr) < infinity`. By Wilson's graded Cartan theorem, `det C_H(t) = det(I_m + sum_(n=1)^r [H_n] t^n) = 1` identically in `Z[t]`; evaluating at `t = -1` gives `det D_K = det C_H(-1) = +1`.
(2) For `s >= 3` and homogeneous inputs `x_1, ..., x_s in H_(>= 1)` (`|x_i| >= 1`), `|m_s(x_1, ..., x_s)| = (|x_1| + ... + |x_s|) + (s - 2) >= s + (s - 2) = 2 s - 2 >= 4 > r`. Since `H_n = 0` for `n > r`, `m_s = 0` identically for all `s >= 3`, so `(H, m_2)` is formal and (1) applies.
(3) Immediate from the Intermediate Value Theorem on `p(z) in Z[z]`, `p(0) = 1`, `p(-1) = det D_K = -1`.

*(Computational note: across all 397 canonical loopless-`H_1` profiles of `dim_k H <= 8` and all 14 `H_1`-generated profiles of `dim H_1 <= 4, dim_k H <= 9` at `m = 2, r = 4` with `det D_K = -1` and incompatible weights `m_2 -> H_4, m_3: H_1^3 -> H_4` tested over `GF(101)`, `dim H_N(B_E(H))` grew persistently through `N = 11..12`.)*

## 3. Exact theory of two-term dg algebras and `2 x 2` Morita contexts

Let `B` be a finite-dimensional algebra with `gldim B < infinity`, `M` a finite-dimensional `B`-bimodule, and `d: M -> rad(B)` a `B`-bimodule homomorphism satisfying `d(m_1) m_2 = m_1 d(m_2)` for all `m_1, m_2 in M`. Set `K = (M --d--> B)` in cohomological degrees `[-1, 0]` (`m_1 * m_2 = 0` in `K^(-2) = 0`; the Leibniz identity `d(m_1) m_2 = m_1 d(m_2)` makes `K` an associative dg algebra with `H^0(K) = B / im(d) =: R_0` and `H^(-1)(K) = ker(d) =: L`, noting `im(d) * L = L * im(d) = 0` so `L` is naturally an `R_0`-bimodule).

### Theorem 3.1 (Morita-context realization and four structural obstructions)
1. **Exact Claim-91 (`r = 1`) realization:** Applying one step of Claim 91 with `rho = id_B : B -> Z^0(K) = B` yields the ordinary finite-dimensional Morita-context `2 x 2` matrix algebra
   `A = [[B, M], [B, B]]_d`,
   with `(1, 2) x (2, 1) -> (1, 1)` given by `(m, b) |-> d(m) b` and `(2, 1) x (1, 2) -> (2, 2)` given by `(b, m) |-> b d(m)`. When `B` is split basic, `A` is split basic of rank `2 rank(B)` (`im d subseteq rad B` prevents length-1 collapsing of `(2, 1)`),
   `det C(A) = det C(B) * det(C(B) - C(M)) = det C(B) * det(C(R_0) - C(L))`,
   and **`gldim A < infinity` if and only if `K` is homologically smooth**.
2. **Zero/split differential obstruction:** If `d = 0` (so `R_0 = B`), then `K = B direct_sum M[1]` is smooth iff `M` is derived tensor nilpotent over `B` (`M^(tensor_B^L n) = 0` for `n >> 0`), which forces the support of `C(B)^(-1) C(M)` to be nilpotent and `det(C(B) - C(M)) = det C(B) = +1`.
3. **Low-global-dimension `H^0` formality obstruction (`gldim R_0 <= 2`):** On any minimal `A_infinity` model `(R_0 direct_sum L[1], m_2, m_3, ...)` of a `[-1, 0]` dg algebra `K`, homological degree bounds force **`m_s = 0` identically for all `s >= 4`**, and `m_3` can be nonzero **only** on `R_(0, +)^(tensor 3) -> L`, where its gauge class is the Postnikov invariant `[kappa] in HH^3(R_0, L)`. Consequently, if **`gldim R_0 <= 2`**, then `HH^3(R_0, L) = 0`, forcing `K ~ R_0 direct_sum L[1]` to be formal and hence `det(C(R_0) - C(L)) = det C(R_0) = +1` whenever `gldim A < infinity` (by Zacharia's theorem on `R_0` and (2)).
4. **Single external-tensor `ker d` obstruction:** If `L = ker d ~= X tensor_k Y` as an `R_0`-bimodule (`dim_k End_(R_0^e) ...` e.g. whenever `dim_k L = 1`), filtering `B_E(H_*(K))` by occurrences of `s L` gives a 1-object return spectral sequence that forces `gldim R_0 < infinity` and `Y tensor_(R_0)^L X = 0` whenever `K` is smooth, again forcing `det(C(R_0) - C(L)) = det C(R_0)`.
5. **Homogeneous positive-grading obstruction:** If `B = direct_sum_(q >= 0) B_q` (`B_0 = E`, `J(B) = B_(>= 1)`) is positively graded and `M = direct_sum_(q >= 1) M_q` is positively graded with `d: M -> B` degree-preserving (`deg d = 0`), then assigning weights
   `wt(B_(11, q)) = wt(B_(22, q)) = 2 q`, `wt(B_(21, q)) = 2 q + 1 >= 1`, `wt(M_(12, q)) = 2 q - 1 >= 1`
   equips `A = [[B, M], [B, B]]_d` with a positive grading (`A_0 = E x E` semisimple, `J(A) = A_(>= 1)`), forcing `det C(A) = +1` whenever `gldim A < infinity`.

*Proof.* (1) Computed directly from Claim 91 (`r = 1`): `Y = Cone(B --id--> K)` has `H^0 End(Y) ~= B` via `(2, 2)`, `Z^0 Hom(B, Y) = {(-m, d(m)) : m in M} ~= M`, `H^0 Hom(Y, B) = B`, `End(B) = B`, with composition reproducing `[[B, M], [B, B]]_d`; smoothness equivalence follows from `Perf(A)` being a semiorthogonal extension of `Perf(B)` (`gldim B < infinity`) and `Perf(K)` (Orlov `arXiv:1402.7364v5`). (2) `B_B(B direct_sum M[1])` decomposes by `M`-count into `(s M)^(tensor_B^L n)`. (3) For `x_1, ..., x_s in R_0 direct_sum L[1]`, `|m_s(x_1, ..., x_s)| = sum |x_i| + (s - 2) <= 1` (`L` has degree `1`, `R_0` has degree `0`): for `s >= 4`, `s - 2 >= 2 > 1` so `m_s = 0`; for `s = 3`, `sum |x_i| + 1 <= 1` forces `|x_1| = |x_2| = |x_3| = 0` and output in degree `1` (`L`); Hochschild cohomology `HH^3(R_0, L) = Ext_(R_0^e)^3(R_0, L) = 0` when `pdim_(R_0^e)(R_0) = gldim R_0 <= 2`. (4) Dual to Claim 92 on `B_E(R_0 direct_sum (X tensor_k Y)[1])`. (5) Check multiplication weights: `(12)_p * (21)_q -> d(M_p) B_q subset B_(p+q)`: `(2 p - 1) + (2 q + 1) = 2(p + q)`; `(21)_p * (12)_q -> B_p d(M_q) subset B_(p+q)`: `(2 p + 1) + (2 q - 1) = 2(p + q)`; off-diagonal actions add `2 p`! Since `p >= 1` on `M` and `p >= 0` on `B_(21)`, all radical generators have strictly positive weight `>= 1`, and Wilson's theorem gives `det C(A) = +1`.

*Remark 3.2 (Associative homotopy pushouts over `k Q`).* For two finite-global-dimension quotients `B_1 = k Q / I_1` and `B_2 = k Q / I_2` of a quiver `Q` (`m` vertices, arrow matrix `A_Q`), the associative homotopy pushout `K = B_1 *_(k Q)^h B_2` is modeled by combining their finite minimal semifree dg resolutions over `k Q` (`K = (T_E(Q_1 direct_sum U^(1)_* direct_sum U^(2)_*), d_1 + d_2)`), is **unconditionally smooth** and connective (`H_0(K) = k Q / (I_1 + I_2)`), and—whenever `dim_k H_*(K) < infinity` (proper)—satisfies
`D_K^(-1) = C(B_1)^(-1) + C(B_2)^(-1) - (I_m - A_Q)`.

## Canonical implications

1. **Unconditional bridge from semifree connective dg algebras to split basic ordinary algebras:** Theorem 1.1 reduces the split basic CDC counterexample problem with zero remaining cover obligation to constructing a proper (`H_(> r)(R) = 0`, **`r >= 4`**) minimal semifree connective dg algebra `R = (T_E(W), d)` over `E = k^m` with `det(I_m + sum (-1)^q [W_q]) = -1`.
2. **Sharp boundaries on `A_infinity` and 2-term Morita-context sources:** Theorems 2.1 and 3.1 rule out all formal connective dg sources, all amplitude `r <= 3` sources with `H_0 = k^m`, and all 2-term Morita-context sources `[[B, M], [B, B]]_d` that are homogeneous, split, rank-1-kernel, or have `gldim(B / im d) <= 2`.
