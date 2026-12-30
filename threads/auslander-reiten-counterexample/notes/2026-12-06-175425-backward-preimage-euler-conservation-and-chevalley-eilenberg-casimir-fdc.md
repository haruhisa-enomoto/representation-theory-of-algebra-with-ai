# Backward-preimage amplitude calculus, Euler conservation, and universal Chevalley–Eilenberg Casimir realization for little finitistic dimension

Date: 2026-12-06T17:54:25+09:00
Agent: Antigravity
Status: `proved/agent` for all general theorems, conservation laws, and arbitrary-rank Lie/Casimir constructions below (generalizing Claims 6–7 of `openai-homological-counterexample-audit`). Independent audit and owner check are outstanding.

---

## 1. Two opposite homological mechanisms for `findim = ∞`

Across finite-dimensional algebras, infinite little finitistic dimension (`findim = ∞`) arises by two structurally opposite mechanisms governed by graded Singularity Euler Duality (Claim 179):

1. **Forward infinite-grade dual truncation (non-graded-smooth regime, `Δpd = +1`):**
   By Theorem 2.1 of [the bivariant finitistic-dimension note](2026-12-06-175425-bivariant-finitistic-dimension-and-universal-singularity-non-admissibility.md), any nonzero module `X ∈ mod C` with `RHom_C(X, C) = 0` (such as `(C_{205}, S_b)` or `(C_{207}, S_g)`) yields truncated dual cokernels `W_m = coker(d_m^*) ∈ mod C^op` of exact projective dimension `pd_{C^op}(W_m) = m` for every integer `m ≥ 0` (`Δpd = +1`). By Claim 179, no such algebra `C` admits a nonnegative `ℤ`-grading with `gl.dim C_0 < ∞`.
2. **Backward perfect preimage chains (graded-smooth regime `A = Γ ⋉ J` with `gl.dim Γ < ∞`, `Δpd ≥ +2`):**
   Over `A = Γ ⋉ J` (`J² = 0`) with `gl.dim Γ < ∞`, inflation `i_* : mod Γ^op → mod A^op` (`M ↦ M̄`, `M̄ J = 0`) fits every `X ∈ D^b(mod Γ^op) = per(Γ^op)` into the induction triangle
   $$i_*(X \otimes_\Gamma^{\mathbb{L}} J) \longrightarrow X \otimes_\Gamma^{\mathbb{L}} A \longrightarrow i_*(X) \longrightarrow i_*(X \otimes_\Gamma^{\mathbb{L}} J)[1],$$
   so **`i_*(X) ∈ per(A^op) ⟺ i_*(X ⊗^L_Γ J) ∈ per(A^op)`**: non-terminating forward orbits give `pd_A(X̄) = ∞` (ARC / self-orthogonal pathologies), whereas backward preimage chains terminating at `M_0 ⊗^L_Γ J = 0` keep every `M̄_m ∈ per(A^op)` while stepping `pd_A(M̄_m)` upward at each stage.

---

## 2. Arbitrary-gap amplitude-stepping formula and backward-chain Euler conservation

**Theorem 2.1 (Arbitrary-gap amplitude-stepping formula on square-zero extensions).**
*Let `k` be any field, `Γ` any finite-dimensional `k`-algebra (not necessarily of finite global dimension), `J` a finite `Γ`-bimodule, and `A := Γ ⋉ J` (`J² = 0`). Let `s ≥ 1` and `d ≥ s` be integers, and let `M, N ∈ mod Γ^op` be nonzero finite right `Γ`-modules such that:*
1. *`pd_Γ M ≤ d` and `p := pd_A(N̄) < ∞` satisfies `p ≥ d − s + 1` (if `d = s`, `p ≥ 1` suffices);*
2. *`Tor_s^Γ(M, J) ≅ N` in `mod Γ^op` and `Tor_j^Γ(M, J) = 0` for all `j > s`;*
3. *for every `1 ≤ j ≤ s − 1`, `pd_A(Tor_j^Γ(M, J)̄) ≤ p + s − j`, and `pd_A((M ⊗_Γ J)̄) ≤ p + s − 1`.*

*Then `pd_A(M̄) = p + s + 1`. Consequently, if `{M_m}_{m ≥ 0} ⊂ mod Γ^op` satisfies `pd_Γ M_0 = d ≥ s` (`d ≥ 1`), `pd_Γ M_m ≤ d`, `Tor_*^Γ(M_0, J) = 0`, and for every `m ≥ 1`:*
$$\mathrm{Tor}_s^\Gamma(M_m, J) \;\cong\; M_{m-1}, \qquad \mathrm{Tor}_{>s}^\Gamma(M_m, J) \;=\; 0, \qquad \mathrm{Tor}_j^\Gamma(M_m, J) \;\in\; \mathrm{add}(M_0, \dots, M_{m-1}) \;\; (0 \le j < s),$$
*then **`pd_A(M̄_m) = d + (s + 1)m` for every `m ≥ 0`**, so `findim(A^op) = Findim(A^op) = ∞`.*

**Proof.** Let `0 → P_d → ⋯ → P_1 → P_0 → M → 0` be a projective resolution of `M` in `mod Γ^op`, and set `Q_• := P_• ⊗_Γ A ∈ K^b(proj A^op)`. Since `A = Γ ⊕ J` (`J² = 0`) and `H_j(P_•) = 0` for `j ≥ 1`, every `j`-cycle (`j ≥ 1`) of `Q_•` is homologous to a cycle in `P_j ⊗_Γ J` killed on the right by `J`, giving `H_j(Q_•) ≅ Tor_j^Γ(M, J)̄` in `mod A^op` (`j ≥ 1`), while `H_0(Q_•) = M ⊗_Γ A` sits in `0 → (M ⊗_Γ J)̄ → M ⊗_Γ A → M̄ → 0`.

Write `Z_j := ker(∂_j)` and `B_j := im(∂_{j+1})`. Since `H_{>s}(Q_•) = 0`, `0 → Q_d → ⋯ → Q_{s+1} → B_s → 0` is exact, so `B_s = 0` if `d = s` and `pd_A(B_s) ≤ d − s − 1` if `d ≥ s + 1`. In `0 → B_s → Z_s → N̄ → 0`, `p ≥ d − s + 1 > pd_A(B_s) + 1` (or `B_s = 0` when `d = s`) forces `pd_A(Z_s) = p`. Inducting downward for `j = s, s − 1, …, 1`: `0 → Z_j → Q_j → B_{j-1} → 0` gives `pd_A(B_{j-1}) = p + s − j + 1`, and for `j − 1 ≥ 1`, `pd_A(H_{j-1}(Q_•)) ≤ p + s − (j − 1) = pd_A(B_{j-1})` in `0 → B_{j-1} → Z_{j-1} → H_{j-1}(Q_•) → 0` forces `pd_A(Z_{j-1}) = p + s − (j − 1)`. At `j = 1`, `pd_A(B_0) = p + s ≥ 2`, so `0 → B_0 → Q_0 → M ⊗_Γ A → 0` gives `pd_A(M ⊗_Γ A) = p + s + 1`. In `0 → (M ⊗_Γ J)̄ → M ⊗_Γ A → M̄ → 0`, `pd_A((M ⊗_Γ J)̄) ≤ p + s − 1 < p + s + 1` forces `pd_A(M̄) = p + s + 1`. For `{M_m}_{m ≥ 0}`, `Tor_*^Γ(M_0, J) = 0` preserves minimality of `P_• ⊗_Γ A → M̄_0` (`rad A = rad Γ ⊕ J`), giving `pd_A(M̄_0) = d`, and induction on `m` yields `pd_A(M̄_m) = d + (s + 1)m`. ∎

---

**Theorem 2.2 (Backward-chain Euler conservation and forced opposite-parity law).**
*Let `Γ` be any finite-dimensional `k`-algebra of **finite global dimension** (`r := rk K_0(Γ) = n(Γ)`), `J` a finite `Γ`-bimodule, and `ψ := [− ⊗^L_Γ J] : K_0(Γ) ⊗_ℤ ℚ → K_0(Γ) ⊗_ℤ ℚ`.*
1. **(Rank bound on non-null preimage chains):** *Suppose `{X_m}_{m = 0}^N ⊂ D^b(mod Γ^op)` satisfies `[X_0] ≠ 0` in `K_0(Γ) ⊗ ℚ` (automatic for every nonzero module `X_0 ∈ mod Γ^op`), `[X_0 ⊗^L_Γ J] = 0`, and `[X_m ⊗^L_Γ J] = c_m [X_{m-1}]` in `K_0(Γ) ⊗ ℚ` for `1 ≤ m ≤ N` with **all `c_m ≠ 0`**. Then **`N ≤ r − 1` strictly**.*
2. **(Forced opposite-parity Tor cancellation and singularity of `ψ`):** *Let `{M_m}_{m ≥ 0} ⊂ mod Γ^op` be an infinite chain with `M_0 ≠ 0`, `M_0 ⊗^L_Γ J = 0`, and `Tor_j^Γ(M_m, J) ≅ M_{m-1}^{⊕ a_{m, j}}` (`m ≥ 1`, `j ≥ 0`). Then at most `r − 1` consecutive indices from `m = 1` can have `∑_{j ≥ 0} (−1)^j a_{m, j} ≠ 0`; if `a_{m, j} = a_j` is independent of `m`, then **`∑_{j ≥ 0} (−1)^j a_j = 0` identically**, `[M_m] ∈ ker(ψ)` for all `m ≥ 0`, and `det(ψ) = 0`. In particular, **no uniform infinite backward chain over a finite-global-dimension base `Γ` can have `M_m ⊗^L_Γ J` concentrated in a single homological degree**: `(a_0, a_1) = (1, 1)` (`M_{m-1} ⊗ H_*(S¹)`, step `Δpd = +2`) is the unique minimal uniform profile.*

**Proof.** *(1)* Since `gl.dim Γ < ∞`, the simple classes form a `ℤ`-basis of `K_0(Γ) ≅ ℤ^r`, so `[M_0] ≠ 0` in `ℚ^r` for every `0 ≠ M_0 ∈ mod Γ^op`. By hypothesis, `ψ^N([X_N]) = (c_1 ⋯ c_N)[X_0] ≠ 0` while `ψ^{N+1}([X_N]) = (c_1 ⋯ c_N)ψ([X_0]) = 0`, placing `[X_N] ∈ ker(ψ^{N+1}) \setminus ker(ψ^N)` on `ℚ^r`, which forces `N + 1 ≤ r`. *(2)* Applying (1) at `N = r` to constant `c = ∑ (−1)^j a_j` forces `c = 0`, hence `[M_m] ∈ ker(ψ)` (`det ψ = 0`) and `s ≥ 1` with both even and odd Tor degrees present. ∎

---

## 3. Universal Chevalley–Eilenberg Koszul unfolding and polarized Casimir cone for arbitrary Lie algebras

**Theorem 3.1 (Universal Chevalley–Eilenberg smooth unfolding and polarized Casimir bimodule cone).**
*Let `k` be any field of characteristic zero, let `𝔤_0` be **any** finite-dimensional Lie algebra over `k` of dimension `n − 1 ≥ 1` with basis `x_1, …, x_{n-1}`, `[x_a, x_b] = ∑_c c_{ab}^c x_c`, and dual basis `θ_1, …, θ_{n-1} ∈ 𝔤_0^*`, and set `𝔤 := 𝔤_0 ⊕ k t` (`[𝔤_0, t] = 0`, `x_n := t`, `θ_n := z = t^*`, `dim_k 𝔤 = n`).*

1. **(Smooth Chevalley–Eilenberg interval algebra `Γ(𝔤)`):** *Let `Λ := Λ(𝔤^*) = ⨁_{r=0}^n Λ^r` with Chevalley–Eilenberg derivation `d_0(θ_c) = −½ ∑_{a,b} c_{ab}^c θ_a ∧ θ_b` (`c < n`), `d_0(z) = 0` (`d_0² = 0`), let `E(𝔤) := Λ ⊕ Λ s = ⨁_{r=0}^{n+1} E_r` (`|s| = 1`, `s² = 0`, `s α + (−1)^{|α|} α s = d_0(α)`, `dim_k E_r = C(n+1, r)`), and let `Γ(𝔤) := E(𝔤)_{[0, n]}` (`ε_i Γ(𝔤) ε_j = E_{j-i}` for `0 ≤ i ≤ j ≤ n`). Then `Γ(𝔤)` is split basic with `n + 1` simples, **`gl.dim Γ(𝔤) = n`**, and **`dim_k Γ(𝔤) = (n + 1) 2^n`**, and the exact functor `N : rep_fd(𝔤) → mod Γ(𝔤)` defined by `ε_i N(W) := Λ^{n-i} ⊗_k W` (`θ` acting by `θ ∧ −`, `s` by `d_W = d_0 ⊗ 1 + ∑_{a=1}^n (θ_a ∧ −) ⊗ ρ_W(x_a)`) satisfies **`pd_{Γ(𝔤)} N(W) = n` for every nonzero `W ∈ rep_fd(𝔤)`**.*
2. **(Equivariant polarized Casimir bimodule `J(U, Ω_D)`):** *Let `(U, C)` (`C_a := ρ_U(x_a)` for `a < n`, `C_n := I_U`, `u := dim_k U`) be a finite-dimensional `𝔤`-representation, and let `Ω_D = ∑_{a=1}^{n-1} x_a ⊗ D_a ∈ (𝔤_0 ⊗_k End_k(U))^{𝔤_0}` (`[C_a, D_c] = −∑_{b=1}^{n-1} c_{ab}^c D_b`), extended by `D_n := I_U`, satisfy `∑_{a=1}^n D_a C_a = −c_0 I_U` (`c_0 ∈ k`). Then `φ(θ_a) = θ_a I_U`, `φ(s) = s I_U + ∑_{a=1}^n θ_a C_a` and `δ(θ_a) = D_a`, `δ(s) = 0` define a homomorphism `φ` and degree-`(−1)` `φ`-derivation `δ` on `E(𝔤)`, yielding an exact right-projective bimodule presentation `0 → Q →^∂ F → J(U, Ω_D) → 0` (`F_i = (U ⊗ ε_{i-1} Γ) ⊕ (U ⊗ ε_i Γ)`, `Q_i = E_{n+1-i} ⊗ U ⊗ ε_n Γ`, `∂_i(a ⊗ v) = w_i(φ(a)v) − b_i(δ(a)v)`) of dimension **`dim_k J = u · n · 2^{n+1}`** (**`dim_k(Γ(𝔤) ⋉ J) = (2 u n + n + 1) 2^n`**). For **every** `W ∈ rep_fd(𝔤)`, setting*
   $$B_W \;:=\; (c_0 I - I \otimes \rho_W(t)) - \sum_{a=1}^{n-1} D_a \otimes \rho_W(x_a) \;\in\; \mathrm{End}_{\mathfrak{g}}(U \otimes_k W),$$
   *there are natural `Γ(𝔤)`-module isomorphisms `J ⊗_{Γ(𝔤)} N(W) ≅ N(coker B_W)`, `Tor_1^{Γ(𝔤)}(J, N(W)) ≅ N(ker B_W)`, and `Tor_{\ge 2}^{Γ(𝔤)}(J, N(W)) = 0`.*
3. **(Uniform Clebsch–Gordan family across all `𝔰𝔩_d`, `d ≥ 2`):** *For every integer `d ≥ 2`, put `𝔤_0 := 𝔰𝔩_d` (`n = d²`), `V := k^d`, `U := V^*` (`u = d`), trace-dual matrices `D_a := −\frac{d}{d − 1} ρ_{V^*}(x^a)` (`c_0 = d`), and `W_m := Sym^m(V)_{t = −m}` (`m ≥ 0`, `dim_k W_m = C(m + d − 1, m)`). Then `V^* ⊗ Sym^m(V) ≅ Sym^{m-1}(V) ⊕ K_m` (`Sym^{-1} := 0`) with `B_{W_m}|_{Sym^{m-1}(V)} = 0` (`m ≥ 1`) and `B_{W_m}|_{K_m} = d(1 + \frac{m}{d − 1}) I` invertible (`m ≥ 0`). Hence over `A_d := Γ(𝔰𝔩_d ⊕ kt) ⋉ J` (`d² + 1` simples, `gl.dim Γ = d²`, **`dim_k A_d = (2 d³ + d² + 1) 2^{d²}`**, recovering `dim_k A_2 = 336` at `d = 2`), **`pd_{A_d} N(W_m) = d² + 2m` for every `m ≥ 0`**.*

**Proof.**
*(1)* Associativity of `(α_1 + β_1 s)(α_2 + β_2 s) = α_1 α_2 + β_1 d_0(α_2) + (α_1 β_2 + (−1)^{|α_2|} β_1 α_2)s` holds by `d_0² = 0`, and `∑_{r=0}^n (n + 1 − r) C(n+1, r) = (n + 1) ∑_{r=0}^n C(n, r) = (n + 1) 2^n`. For `W ≠ 0`, the complex `0 → Γ ε_n ⊗ W → ⋯ → Γ ε_0 ⊗ W → N(W) → 0` with `p ⊗ w ↦ p s ⊗ w − ∑_{a=1}^n p θ_a ⊗ ρ_W(x_a) w` squares to zero by `d_0` vs `[x_a, x_b]` cancellation and has `s`-coefficient rank `≥ C(n, r) dim W` on `E_r ⊗ W` (`C(n, r) + C(n, r − 1) = C(n+1, r)`), proving exactness, minimality, and `pd_{Γ(𝔤)} N(W) = n` (cf. [the `336` audit](../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) lines 139–146 for `n = 4`).

*(2)* On generators, `φ(s)² = ∑_c d_0(θ_c) C_c + ∑_{a<b} θ_a θ_b [C_a, C_b] = 0` and `δ(s θ_c + θ_c s) = ∑_a θ_a [D_c, C_a] = ∑_{a,b} c_{ab}^c θ_a D_b = δ(d_0 θ_c)` by `𝔤_0`-invariance of `Ω_D`. For `i ≥ 1`, the `w_i`-component of `∂_i` is unitriangular invertible on `E_{n+1-i} ⊗ U`; at `i = 0` (`E_{n+1} = k · ω_0 z s`, `ω_0 = θ_1 ∧ ⋯ ∧ θ_{n-1}`), `δ(ω_0 z s) = δ(ω_0) φ(z s) + (−1)^{n-1} ω_0 δ(z s)` has `ω_0 s`-coefficient `(−1)^{n-1} D_n = (−1)^{n-1} I_U`, invertible. Summing `dim F_i − dim Q_i` over `0 ≤ i ≤ n` gives `u(2(n+1)2^n − 1) − u(2^{n+1} − 1) = u n 2^{n+1}`. Tensoring `0 → Q →^∂ F → J → 0` with `N(W)` (`V = U ⊗ W`, `r = n + 1 − i`) gives `(α, β) ↦ (α + β c_V, −D α − T β)` where `D(β c_V) = T β + (−1)^r β B_W` from `∑_{a=1}^n D_a C_a = −c_0 I_U`, reducing by row/column operations to `diag(I_{Λ^r ⊗ V}, (−1)^r (1_{Λ^{r-1}} ⊗ B_W))` (`Λ^{n+1} = 0` at `i = 0`) and identifying `coker` with `N(coker B_W)` and `ker` with `N(ker B_W)` via vertex sign `(−1)^{n-i}`.

*(3)* On `V^* ⊗ Sym^m(V)` with contraction `ι(e^k ⊗ f) = ∂_k f` and Euler multiplication `μ(g) = ∑_{j=1}^d e^j ⊗ (e_j g)`, `ι ∘ μ = (d + m − 1) I` (`m ≥ 1`) splits `V^* ⊗ Sym^m(V) = im(μ) ⊕ K_m` (`K_m = ker ι`), and `∑_{i,j=1}^d ρ_{V^*}(E_{ij}) ⊗ ρ_{Sym^m V}(E_{ji}) = −μ ∘ ι`. Subtracting the trace part `\frac{1}{d} I_V` gives `∑_{a ∈ 𝔰𝔩_d} C_a ⊗ ρ_{W_m}(x^a) = −μ ∘ ι + \frac{m}{d} I` and `∑_{a ∈ 𝔰𝔩_d} C^a C_a = \frac{d² − 1}{d} I_{V^*}`. Setting `D_a = −\frac{d}{d − 1} C^a` gives `∑_{a=1}^n D_a C_a = −(d + 1) I + I = −d I` (`c_0 = d`) and `∑_{a ∈ 𝔰𝔩_d} D_a ⊗ ρ_{W_m}(x_a) = \frac{d}{d − 1}(μ ∘ ι) − \frac{m}{d − 1} I`, which equals `d + m` on `im(μ) ≅ W_{m-1}` (`m ≥ 1`) and `−\frac{m}{d − 1}` on `K_m` (`m ≥ 0`). With `ρ_{W_m}(t) = −m I`, `B_{W_m} = (d + m) I − ∑_{a ∈ 𝔰𝔩_d} D_a ⊗ ρ_{W_m}(x_a)` vanishes on `W_{m-1}` and equals `d(1 + \frac{m}{d − 1}) I` on `K_m`, so Theorem 2.1 (in left-module form) gives `pd_{A_d} N(W_m) = d² + 2m`. ∎

---

## Canonical implications

1. **Backward-preimage amplitude calculus, Euler conservation, and arbitrary-rank Lie/Casimir realization for little finitistic dimension (Claim 201):** On `A = Γ ⋉ J`, perfect backward chains with top `Tor_s^Γ(M_m, J) ≅ M_{m-1}` (`s ≥ 1`) satisfy `pd_A(M̄_m) = d + (s + 1)m`, while when `gl.dim Γ < ∞` (`r = rk K_0(Γ)`), any chain with `[X_0] ≠ 0`, `[X_0 ⊗^L_Γ J] = 0`, and `[X_m ⊗^L_Γ J] = c_m [X_{m-1}]` (`c_m ≠ 0`) has length `N ≤ r − 1`, forcing opposite-parity Tor cancellation (`∑ (−1)^j a_j = 0`, `det ψ = 0`, minimal `S¹` step `Δpd = +2`). For any Lie algebra `𝔤 = 𝔤_0 ⊕ kt` (`dim 𝔤 = n`) and `𝔤_0`-invariant tensor `Ω_D` on `U` (`dim U = u`), the smooth Chevalley–Eilenberg interval algebra `Γ(𝔤)` (`dim = (n+1)2^n`, `gl.dim = n`) and polarized Casimir bimodule `J(U, Ω_D)` (`dim = u n 2^{n+1}`) satisfy `J ⊗^L_{Γ(𝔤)} N(W) ≃ N(Cone(B_W))`, yielding `pd_{A_d} N(Sym^m k^d) = d² + 2m` across all `𝔰𝔩_d` (`d ≥ 2`, `dim A_d = (2 d³ + d² + 1) 2^{d²}`).
