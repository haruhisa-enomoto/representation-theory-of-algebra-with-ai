# Diagonal two-sided-socle fan invariance, heart semistable bounds, and Jasso-corner descent in Grassmannian systems

Date: 2026-11-11T13:57:33+09:00
Agent: Antigravity (`session 5296954f`)
Status: `proved/agent; not independently audited or owner-checked`

## Summary

Building on [Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation)
and [Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness),
we establish three structural theorems sharpening both the algebra-level
two-sided-socle reduction and the Grassmannian one-point extension geometry
`Gamma = [R, E; 0, k]`:

1. **Diagonal two-sided-socle fan invariance (`Theorem 1`)**: Over **any**
   field `k` (without assuming `E`-finiteness), let `A` be a basic
   finite-dimensional `k`-algebra with complete primitive orthogonal idempotents
   `e_1, ..., e_n`, `J = rad A`, and `I_2 = {x in J : J x = 0 = x J}`. For any
   two-sided sub-ideal `I <= direct-sum_{i=1}^n e_i I_2 e_i` (`C = A/I`),
   reduction `C tensor_A -` induces `g`-vector-preserving bijections
   `2-psilt(A) ->~ 2-psilt(C)` and `2-silt(A) ->~ 2-silt(C)`, so
   `Sigma(A) = Sigma(C)` identically.
2. **Unconditional minimal Demonet counterexample structure, active-summand
   forcing, and Iyama--Yang heart bounds (`Theorem 2`)**: Over `k = k-bar`,
   **without** assuming second brick Brauer--Thrall, any `(rank A, dim_k A)`-minimal
   counterexample `A` to Demonet's conjecture has `rank A = n >= 3`,
   `e_i I_2 e_i = 0` for all `i`, all proper Jasso reductions `B_U` (`U != 0`),
   proper corners `eAe`, and proper quotients `A/I` (`I != 0`) brick-finite,
   `Sigma(A) \ {0}` open and locally finite in `K_0(A-proj)_R \ {0}`, and only
   finitely many unfaithful bricks. Across any `1`-dimensional ideal
   `I_1 = k gamma_0 <= e_{i_0} I_2 e_{j_0}` (`i_0 != j_0`, `C_1 = A/I_1`) and
   any chamber `W = direct-sum_{r=1}^n W_r in 2-silt(C_1)` containing infinitely
   many rays of `2-psilt(A)`:
   - every summand `W_r` (`[W_r] = b^(r) - c^(r)`) satisfies
     `c^(r)_{i_0} + b^(r)_{j_0} >= 1`;
   - under Iyama--Yang's equivalence `Phi_W = Hom_{D^b(C_1-mod)}(W, -) :
     H_W(C_1) = W[!= 0]^perp ->~ mod-R` (`R = End_{K^b(C_1-proj)}(W)`),
     `S_{j_0}, S_{i_0}[1] in H_W(C_1)` satisfy `Phi_W(S_{j_0}) ~= D(W^+)` and
     `Phi_W(S_{i_0}[1]) ~= D(W^-)`;
   - for every `eta = sum_{r=1}^n alpha_r [W_r] in C^+_{C_1}(W)` (`alpha_r > 0`)
     and every nonzero `B in W_eta(A)` (`C_1-mod <= A-mod`), `d(B) :=
     dim_k(gamma_0 B) >= 1` and `[B] = [F-tilde_0] - [T-tilde_0[1]]` in
     `K_0(H_W(C_1))` for a submodule `Phi_W(F-tilde_0) <= D(W^+)^(d(B))` and
     quotient `D(W^-)^(d(B)) ->> Phi_W(T-tilde_0[1])` in `mod-R`, forcing
     `-d(B) c^(r)_{i_0} <= [W_r](B) <= d(B) b^(r)_{j_0}` for `1 <= r <= n`.
3. **Interior Jasso-corner descent in `Gamma = [R, E; 0, k]` and rank-two
   mutation chains (`Theorem 3`)**: For any `E`-finite Grassmannian system
   `(R, E, W^+)` of rank `m >= 1` over `k = k-bar`:
   - for `m = 1`, `C_1 = T(1)` is the unique indecomposable rigid object;
   - for `m >= 2` and any basic rigid `F = U_1 direct-sum ... direct-sum U_s in
     E_Gamma <= 2-psilt(Gamma)` (`1 <= s <= m`) whose open cone `C^+_Gamma(F)`
     meets `H_B(R_{>0}^m) = {(alpha, -d^-(alpha)) : alpha in R_{>0}^m}`,
     `phi_F(B) = S_1^{B_F}` is simple in `mod B_F`, `pi_F([Z]) = [red_F(Z)]`
     maps `H_B(Z) = {(z, -d^-(z)) : z in Z^m}` surjectively onto
     `K_0(proj B-bar_F)` (`B-bar_F := (1 - e_1^{B_F}) B_F (1 - e_1^{B_F})`) with
     kernel `direct-sum_{u=1}^s Z[U_u]`, `B-bar_F` is an `E`-finite basic
     algebra of rank `m - s < m`, and `red_F` restricts to a bijection from
     basic rigid objects of `E_Gamma` compatible with `F` onto `2-psilt(B-bar_F)`;
   - consequently, for `m <= 3` (unconditionally, by [Claim 1](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples)),
     `Sigma_E intersect R_{>0}^m` is open and locally finite in `R_{>0}^m` with
     bivalent interior walls; and for `m = 2`, `E(R, E, W^+)` has infinitely
     many indecomposable rigid objects if and only if there is an irrational
     slope `s_* in R_{>0} \ Q` accumulated from below by an unimodular rigid
     chain `Z_0 = C_1, Z_1, Z_2, ...` (`det(a(Z_t), a(Z_{t+1})) = 1`,
     `a(Z_{t-1}) + a(Z_{t+1}) = mu_t a(Z_t)`, `mu_t >= 1`, with one-sided
     `Ext^1_E`-orthogonality between `Z_{t-1}` and `Z_{t+1}`), while every rigid
     `Y` of slope `> s_*` forms a directed `Ext^1_E` two-cycle with every `Z_t`.

We use left `A`-modules (`P_i = A e_i`) in Sections 1--2 to match
[Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation),
and right `Gamma`-modules in Section 3 to match
[Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness).

---

## 1. Diagonal two-sided-socle fan invariance

### Theorem 1

Let `A` be a basic finite-dimensional algebra over an arbitrary field `k` with
complete primitive orthogonal idempotents `e_1, ..., e_n`, `J = rad A`,
`I_2 = {x in J : J x = 0 = x J}`, and let `I <= direct-sum_{i=1}^n e_i I_2 e_i`
be any two-sided ideal of `A` (when `A/J ~= k^n`, in particular when `k = k-bar`,
every `k`-subspace of `direct-sum_{i=1}^n e_i I_2 e_i` is automatically a
two-sided ideal because `e_t (e_i I_2 e_i) = delta_{t,i} e_i I_2 e_i` and
`J I_2 = 0 = I_2 J`). For `C := A/I`, base change `C tensor_A - : K^b(A-proj)
-> K^b(C-proj)` induces `g`-vector-preserving bijections
```text
2-psilt(A) ->~ 2-psilt(C)    and    2-silt(A) ->~ 2-silt(C).
```
In particular, `Sigma(A) = Sigma(C)` in `K_0(A-proj)_R ~= K_0(C-proj)_R`, so `A`
is `E`-finite (respectively `tau`-tilting finite) if and only if `C` is.

### Proof of Theorem 1

Put `C = A/I` and `P-bar_i = C e_i` (`1 <= i <= n`).

1. By [Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation)
   (Theorem 1(2) of [socle-derivations note](2026-11-11-114852-e-finite-socle-derivations-and-stability-wall-coverage.md),
   which uses only `I <= J` and no `E`-finiteness assumption for forward
   reduction), for every minimal rigid two-term complex `X = (Q^(-1) -> Q^0)`
   in `K^{[-1,0]}(A-proj)`, `C tensor_A X` is minimal rigid in
   `K^{[-1,0]}(C-proj)` with the same `g`-vector `[C tensor_A X] = [X]`.
2. Conversely, let `W_0 = (Q-bar^(-1) --delta_0--> Q-bar^0)` be **any** minimal
   rigid two-term complex in `K^{[-1,0]}(C-proj)`, where `Q-bar^0 =
   direct-sum_{i=1}^n P-bar_i^(b_i)` and `Q-bar^(-1) = direct-sum_{i=1}^n
   P-bar_i^(c_i)`. Minimality (`im(delta_0) <= (rad C) Q-bar^0`) and rigidity of
   `W_0` imply sign-coherence `min(b_i, c_i) = 0` for every `i = 1, ..., n`
   (Adachi--Iyama--Reiten; directly: if `P-bar_i` occurred in both `Q-bar^(-1)`
   and `Q-bar^0`, the identity map `P-bar_i -> P-bar_i` could not factor through
   `(rad C) Q-bar^0 + im(delta_0) <= (rad C) Q-bar^0`, giving a nonzero map in
   `Hom_{K^b(C-proj)}(W_0, W_0[1])`).
3. Let `Q^0 = direct-sum_{i=1}^n P_i^(b_i)` and `Q^(-1) = direct-sum_{i=1}^n
   P_i^(c_i)` (`P_i = A e_i`). Because `e_i I e_j = 0` for `i != j` and
   `c_i b_i = 0` for all `i`, the kernel of reduction `Hom_A(Q^(-1), Q^0) ->>
   Hom_C(Q-bar^(-1), Q-bar^0)` is
   ```text
   V_I(W_0) = Hom_A(Q^(-1), I Q^0) ~= direct-sum_{i,j=1}^n M_{c_i x b_j}(e_i I e_j)
            = direct-sum_{i=1}^n M_{c_i x b_i}(e_i I e_i) = 0.
   ```
   Hence `W_0` admits a **unique** lift `X_0 = (Q^(-1) --delta--> Q^0)` in
   `K^{[-1,0]}(A-proj)` (`im(delta) <= J Q^0`, since `I <= J`).
4. By [Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation)
   (Theorem 1(3) of [socle-derivations note](2026-11-11-114852-e-finite-socle-derivations-and-stability-wall-coverage.md),
   which likewise requires no `E`-finiteness assumption), `X_0` is rigid in
   `K^b(A-proj)` if and only if `Psi_0 : End_{K^b(C-proj)}(W_0) -> V_I(W_0) = 0`
   is surjective, which holds trivially; moreover `End_{K^b(A-proj)}(X_0) ->>
   End_{K^b(C-proj)}(W_0)` has square-zero kernel, so `X_0` splits into the exact
   same number of pairwise nonisomorphic indecomposable summands as `W_0`.
5. Uniqueness of the lift `X_0` shows that `C tensor_A -` is a bijection on
   isomorphism classes of minimal rigid two-term complexes preserving
   indecomposability, direct-sum compatibility (`X_1 direct-sum X_2` is rigid iff
   `W_1 direct-sum W_2` is rigid), number of nonisomorphic summands, and
   `g`-vectors. QED.

### Remark 1.1 (Unipotent diagonal gauge transitivity)

For any twisted-derivation system `(R, M, omega)` (`R` basic finite-dimensional
over any field `k` with `R / J_R ~= k^m` and `omega(f_r) = 0`), if
`omega_{rr} : f_r J_R f_r ->> f_r M f_r` is surjective with linear section
`s_r : f_r M f_r -> f_r J_R f_r`, then the unipotent radical `1 + f_r J_R f_r <=
(f_r R f_r)^x` acts **transitively** on `f_r M f_r`: for any `m in f_r M^(t) f_r`
(`M^(t) = sum_{p+q=t} J_R^p M J_R^q`), setting `h = f_r - s_r(m) in 1 + f_r J_R f_r`
gives `h * m = ((f_r - s_r(m)) m - m) h^(-1) = -s_r(m) m h^(-1) in f_r M^(t+1) f_r`,
which reaches `0` in `<= 2L` steps where `J_R^L = 0`.

---

## 2. Minimal Demonet counterexample structure and Iyama--Yang heart bounds

### Theorem 2

Assume `k = k-bar` of arbitrary characteristic, and let `A` be a
`(rank A, dim_k A)`-minimal counterexample to Demonet's conjecture (`A` basic,
`E`-finite, and brick-infinite), **without** assuming second brick Brauer--Thrall.

1. **Unconditional descent consequences**: `rank A = n >= 3`, `e_i I_2 e_i = 0`
   for `1 <= i <= n`, every Jasso reduction `B_U` (`0 != U in 2-psilt A`), every
   proper corner `eAe` (`e != 0, 1`), and every proper quotient `A/I` (`I != 0`)
   is brick-finite; `Sigma(A) \ {0}` is open and locally finite in
   `K_0(A-proj)_R \ {0}`; and `A` has only finitely many unfaithful bricks.
2. **Active-summand forcing across `C_1 = A / (k gamma_0)`**: Choose any nonzero
   `gamma_0 in e_{i_0} I_2 e_{j_0}` (necessarily `i_0 != j_0` by Part (1)), put
   `I_1 = k gamma_0` and `C_1 = A / I_1`, and let `W = direct-sum_{r=1}^n W_r in
   2-silt(C_1)` (`[W_r] = sum_{t=1}^n (b^(r)_t - c^(r)_t)[P_t]`, `min(b^(r)_t,
   c^(r)_t) = 0`) be a chamber containing infinitely many rays of `2-psilt(A)`.
   Then `b^(r)_{i_0} = 0` and `c^(r)_{j_0} = 0` for all `r`, and **every**
   summand `W_r` (`1 <= r <= n`) satisfies `c^(r)_{i_0} + b^(r)_{j_0} >= 1`.
3. **Chamber semistable filtration and Iyama--Yang heart bounds**: Let `R =
   End_{K^b(C_1-proj)}(W)` and let `Phi_W = Hom_{D^b(C_1-mod)}(W, -) : H_W(C_1) =
   W[!= 0]^perp ->~ mod-R` be Iyama--Yang's equivalence (`H_W(C_1)` the HRS tilt
   of `C_1-mod` at `(T_W(C_1), F_W(C_1))`). Then:
   - `S_{j_0} in T_W(C_1) <= H_W(C_1)` and `S_{i_0}[1] in F_W(C_1)[1] <= H_W(C_1)`,
     with `Phi_W(S_{j_0}) ~= D(W^+)` (`dim_k(Phi_W(S_{j_0}) f_r) = b^(r)_{j_0}`)
     and `Phi_W(S_{i_0}[1]) ~= D(W^-)` (`dim_k(Phi_W(S_{i_0}[1]) f_r) = c^(r)_{i_0}`);
   - for every real vector `eta = sum_{r=1}^n alpha_r [W_r] in C^+_{C_1}(W)`
     (`alpha_r > 0` for `1 <= r <= n`) and every nonzero `eta`-semistable module
     `B in W_eta(A)` (`C_1-mod <= A-mod`), `d(B) := dim_k(gamma_0 B) >= 1`, and
     in `K_0(A-mod) = K_0(C_1-mod) = K_0(H_W(C_1))` one has
     `[B] = [F-tilde_0] - [T-tilde_0[1]]` for objects `F-tilde_0, T-tilde_0[1] in
     H_W(C_1)` admitting a monomorphism `Phi_W(F-tilde_0) >-> D(W^+)^(d(B))` and
     an epimorphism `D(W^-)^(d(B)) ->> Phi_W(T-tilde_0[1])` in `mod-R`. In
     particular, `-d(B) c^(r)_{i_0} <= [W_r](B) <= d(B) b^(r)_{j_0}` for all
     `1 <= r <= n`.

### Proof of Theorem 2

**Part (1).** `n >= 3` holds by [Claim 1](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples).
If `e_i I_2 e_i != 0` for some `i`, Theorem 1 gives `2-silt(A) ->~
2-silt(A / (e_i I_2 e_i))` with `A / (e_i I_2 e_i)` `E`-finite of strictly
smaller `k`-dimension, contradicting minimality of `A`. By
[Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation),
every proper `B_U`, `eAe`, and `A/I` is `E`-finite of strictly smaller `(rank,
dim_k)`, hence brick-finite (`tau`-tilting finite) by minimality of `A`.
[Claim 3](../CLAIMS.md#3-tau-tilting-finite-jasso-reductions-give-closed-interval-coverage-and-open-nonzero-fan-support)
then yields openness and local finiteness of `Sigma(A) \ {0}`. Finally, if `A`
had infinitely many unfaithful bricks, [Claim 15](../CLAIMS.md#15-stable-families-from-brick-finite-annihilator-quotients)
(using only that every proper quotient `A/I` is brick-finite) would produce
infinitely many unfaithful bricks of one fixed dimension stable for a single
integral weight, contradicting `E`-finiteness of `A` by
[brick-conjectures:5](../../brick-conjectures/CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family).

**Part (2).** Since `C_1(W)` is not a single cone of `2-silt(A)`, `M = V_{I_1}(W)
= Hom_k(W^-, W^+) != 0` (`W^- = e_{i_0} top Q_W^(-1)`, `W^+ = e_{j_0} top Q_W^0`),
so at least one `r_1` has `c^(r_1)_{i_0} >= 1` and at least one `r_2` has
`b^(r_2)_{j_0} >= 1`. Sign-coherence of the rigid complex `W in 2-silt(C_1)`
(`add Q_W^0 intersect add Q_W^(-1) = 0`) therefore forces `b^(r)_{i_0} = 0` and
`c^(r)_{j_0} = 0` for **every** `r = 1, ..., n`.

Suppose for contradiction that some `r_0 in {1, ..., n}` has `c^(r_0)_{i_0} = 0`
and `b^(r_0)_{j_0} = 0`. Then `f_{r_0} W^- = 0 = f_{r_0} W^+`, so in the
one-point extension `E = W^+ direct-sum W^-` of [Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness)
(`Theorem 3`), `f_{r_0} E = 0`, whence `f_{r_0} M = 0 = M f_{r_0}` and
`omega(f_{r_0} R) = 0 = omega(R f_{r_0})` (`(f_{r_0} R) E <= f_{r_0} E = 0`).
Consequently, for every `(a, eps)` with `a in Z_{>=0}^n`, `V_{a, e_{r_0}}(M) = 0
= V_{e_{r_0}, a}(M)` and `Psi_{eps, 0} = 0 = Psi_{0, eps}`, giving
`Ext^1_E(T(a), C_{r_0}) = 0 = Ext^1_E(C_{r_0}, T(a))` where `C_{r_0} = T(e_{r_0})`
lifts to a nonzero `U_0 in 2-psilt(A)` of `g`-vector `[W_{r_0}]`. Thus for every
indecomposable `X in 2-psilt(A)` with `[X] in C_{C_1}(W)`, `X direct-sum U_0` is
rigid in `K^b(A-proj)`, placing `X` in `2-psilt_{U_0}(A) ->~ 2-psilt(B_{U_0})`,
which is **finite** by Part (1), a contradiction.

**Part (3).** By Iyama--Yang (`[IY, Prop. 4.8]`) and Br\"ustle--Yang (`[BY,
Thm. 4.9]`; see Asai `[1905.02180v2, Props. 2.11, 3.18, 3.21]`), `H_W(C_1) =
W[!= 0]^perp` is the HRS tilt of `C_1-mod` at `(T_W(C_1), F_W(C_1))`, and
`Phi_W = Hom_{D^b(C_1-mod)}(W, -)` is an equivalence `H_W(C_1) ->~ mod-R`. For
`eta = sum_{r=1}^n alpha_r [W_r] in C^+_{C_1}(W)` (`alpha_r > 0`), Yurikusa's
theorem (`[1905.02180v2, Prop. 2.21]`) gives `(T-bar_eta(C_1), F_eta(C_1)) =
(T_eta(C_1), F-bar_eta(C_1)) = (T_W(C_1), F_W(C_1))` and `W_eta(C_1) = {0}`.
Using Part (2), `eta(S_{j_0}) = sum_r alpha_r b^(r)_{j_0} > 0` and `eta(S_{i_0})
= -sum_r alpha_r c^(r)_{i_0} < 0`; since `S_{j_0}` and `S_{i_0}` are simple in
`C_1-mod`, `S_{j_0} in T_W(C_1) <= H_W(C_1)` and `S_{i_0} in F_W(C_1)` (so
`S_{i_0}[1] in H_W(C_1)`). Because `b^(r)_{i_0} = 0` and `c^(r)_{j_0} = 0`,
computing `Hom_{K^b(C_1-proj)}(W, -)` via projective resolutions identifies
`Phi_W(S_{j_0}) ~= Hom_{C_1}(Q_W^0, S_{j_0}) ~= D(W^+)` (`f_r`-dimension
`b^(r)_{j_0}`) and `Phi_W(S_{i_0}[1]) ~= Hom_{C_1}(Q_W^(-1), S_{i_0}) ~= D(W^-)`
(`f_r`-dimension `c^(r)_{i_0}`).

Now let `0 != B in W_eta(A) = T-bar_eta(A) intersect F-bar_eta(A)`. Since
`C_1-mod <= A-mod` has identical submodules and quotients, `W_eta(A) intersect
C_1-mod = W_eta(C_1) = {0}`, so `gamma_0 B != 0` (`d(B) := dim_k(gamma_0 B) >= 1`).
Because `J gamma_0 = 0 = gamma_0 J` and `gamma_0^2 = 0`, `K(B) := gamma_0 B ~=
S_{i_0}^(d(B))` and `N(B) := {b in B : gamma_0 b = 0}` are `A`-submodules of `B`
with `K(B) <= N(B) <= B`, `B / N(B) ~= S_{j_0}^(d(B))`, `N(B) in F-bar_eta(A)
intersect C_1-mod = F_W(C_1)`, and `B-bar := B / K(B) in T-bar_eta(A) intersect
C_1-mod = T_W(C_1)`.

Put `M_0 := N(B) / K(B) in C_1-mod` and take its canonical `(T_W(C_1), F_W(C_1))`
short exact sequence `0 -> T_0 -> M_0 -> F_0 -> 0`.
- Pulling back `T_0 <= M_0 = N(B)/K(B)` into `N(B) in F_W(C_1)` yields
  `T-tilde_0 <= N(B)` (hence `T-tilde_0 in F_W(C_1)`) and an exact sequence
  `0 -> K(B) -> T-tilde_0 -> T_0 -> 0` in `C_1-mod`, which rotates in
  `D^b(C_1-mod)` to the exact triangle `T_0 -> K(B)[1] -> T-tilde_0[1] -> T_0[1]`.
  Since all three terms `T_0, K(B)[1] = S_{i_0}[1]^(d(B)), T-tilde_0[1]` lie in
  `H_W(C_1)`, this is a short exact sequence `0 -> T_0 -> S_{i_0}[1]^(d(B)) ->>
  T-tilde_0[1] -> 0` in `H_W(C_1)`.
- Dually, `F-tilde_0 := B-bar / T_0` is a quotient of `B-bar in T_W(C_1)` (hence
  `F-tilde_0 in T_W(C_1) <= H_W(C_1)`) fitting into `0 -> F_0 -> F-tilde_0 ->
  S_{j_0}^(d(B)) -> 0` in `C_1-mod`, which rotates to a short exact sequence
  `0 -> F-tilde_0 >-> S_{j_0}^(d(B)) -> F_0[1] -> 0` in `H_W(C_1)`.

In `K_0(A-mod) = K_0(D^b(C_1-mod))`, `[B] = d(B)[S_{i_0}] + [T_0] + [F_0] +
d(B)[S_{j_0}] = (-[T-tilde_0[1]]) + [F-tilde_0]`. Since `[W_r](X) =
dim_k(Phi_W(X) f_r)` for every `X in H_W(C_1)` (`k = k-bar`), the subobject and
quotient inclusions in `mod-R` immediately force `-d(B) c^(r)_{i_0} <= [W_r](B)
<= d(B) b^(r)_{j_0}`. QED.

---

## 3. Interior Jasso-corner descent in `Gamma = [R, E; 0, k]` and `m = 2` mutation chains

Let `(R, E, W^+)` be an `E`-finite Grassmannian system of rank `m >= 1` over
`k = k-bar` (`0 -> W^+ -> E -q-> W^- -> 0`, `M = Hom_k(W^-, W^+)`, `c^-_r =
dim_k(f_r W^-)`, `d^-(z) = sum_{r=1}^m c^-_r z_r`), realized inside `mod-Gamma`
(`Gamma = [R, E; 0, k]`, rank `m + 1`) as `E_Gamma = {M_Gamma(a, L_eps)} <=
B^perp intersect ^perp(tau^(-1) B)` where `B = (D(W^-), k, phi_B)` has
`End_Gamma(B) ~= k` and `dimvec B = (c^-_1, ..., c^-_m, 1)` ([Claim 45](../CLAIMS.md#45-twisted-derivation-systems-embed-into-a-hereditary-exact-category-and-reduce-demonets-conjecture-to-grassmannian-orbit-finiteness),
`Theorem 3`). Write `theta_z := (z_1, ..., z_m, -d^-(z)) in K_0(proj-Gamma)_R`
and `H_B(Z) := {theta in K_0(proj-Gamma) : theta(B) = 0} = {theta_z : z in Z^m}`
(equality because `(dimvec B)_inf = 1`).

### Theorem 3

1. **Rank `m = 1` closure**: For every `E`-finite `(R, M, omega)` over `k = k-bar`
   and every `r in {1, ..., m}`, `T(k e_r) ~= C_r^(k)` (`C_r := T(e_r)`) for all
   `k >= 0`. In particular, for `m = 1`, `C_1` is the unique indecomposable rigid
   object up to isomorphism.
2. **Interior Jasso-corner descent (`m >= 2`)**: Let `F = U_1 direct-sum ...
   direct-sum U_s` (`1 <= s <= m`) be a basic rigid object in `E_Gamma` whose
   open cone `C^+_Gamma(F)` meets `H_B(R_{>0}^m) = {theta_alpha : alpha in
   R_{>0}^m}`. Let `B_F` be the Jasso reduction of `Gamma` at `F` (`rank B_F =
   m + 1 - s`, equivalence `phi_F : W_F ->~ mod B_F`). Then:
   - `B` is simple in `W_F`, so `S_1^{B_F} := phi_F(B)` is simple in `mod B_F`
     with `End_{B_F}(S_1^{B_F}) ~= k`;
   - Asai's linear projection `pi_F : K_0(proj-Gamma)_R -> K_0(proj B_F)_R`
     satisfies `pi_F([Z]) = [red_F(Z)]` for all `Z in 2-psilt_F(Gamma)` and maps
     `H_B(Z)` **surjectively** onto `H_1^{B_F}(Z) := direct-sum_{i=2}^{m+1-s}
     Z[P_i^{B_F}] ~= K_0(proj B-bar_F)` with kernel `direct-sum_{u=1}^s Z[U_u]`,
     where `B-bar_F := (1 - e_1^{B_F}) B_F (1 - e_1^{B_F})` is an idempotent
     corner algebra of rank `m - s < m`;
   - `B-bar_F` is an **`E`-finite** basic finite-dimensional `k`-algebra, and
     `red_F` restricts to a bijection from basic rigid objects of `E_Gamma`
     compatible with `F` onto `2-psilt(B-bar_F)` (identifying `2-psilt_F(Gamma)`
     with classes in `H_B(Z)` and `2-psilt(B-bar_F)`).
3. **Openness, interior wall bivalence, and `m = 2` mutation characterization**:
   - Whenever Demonet's conjecture holds in ranks `<= m - 1` (hence
     **unconditionally for all `m <= 3`** by [Claim 1](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples)),
     `Sigma_E intersect R_{>0}^m` is open and locally finite in `R_{>0}^m`, and
     every interior wall `F = U_1 direct-sum ... direct-sum U_{m-1}` (`s = m - 1`)
     has `rank B-bar_F = 1`, hence is completed inside `E_Gamma` by exactly two
     indecomposable rigid objects `Z_+, Z_-` satisfying `a(Z_+) + a(Z_-) in
     sum_{u=1}^{m-1} Z a(U_u)` and `Ext^1_E(Z_+, Z_-) = 0`.
   - For `m = 2`, `E(R, E, W^+)` has infinitely many nonisomorphic indecomposable
     rigid objects if and only if there exists an irrational slope `s_* in
     R_{>0} \ Q` and an infinite sequence of indecomposable rigid objects
     `Z_0 = C_1, Z_1, Z_2, ...` (`a(Z_t) = (x_t, y_t) in Z_{>0}^2` for `t >= 1`)
     such that `x_t y_{t+1} - y_t x_{t+1} = 1` for all `t >= 0`, `y_t / x_t`
     strictly increases to `s_*`, `a(Z_{t-1}) + a(Z_{t+1}) = mu_t a(Z_t)`
     (`mu_t in Z_{>=1}`) with `Ext^1_E(Z_{t-1}, Z_{t+1}) = 0` or
     `Ext^1_E(Z_{t+1}, Z_{t-1}) = 0`, and for every rigid `Y in E(R, E, W^+)`
     with `y(Y)/x(Y) > s_*` and every `t >= 0`, both `Ext^1_E(Z_t, Y) != 0` and
     `Ext^1_E(Y, Z_t) != 0`.

### Proof of Theorem 3

**Part (1).** Since `C_r = T(e_r)` is rigid, `C_r^(k)` is rigid of class `k e_r`,
so `T(k e_r) ~= C_r^(k)` by uniqueness (`Claim 45`, `Theorem 1(4)`).

**Part (2).** Pick `theta_{alpha_0} in C^+_Gamma(F) intersect H_B(R_{>0}^m)`
(`alpha_0 in R_{>0}^m`). By Yurikusa's theorem (`[1905.02180v2, Prop. 2.21]`),
`W_F = W_{theta_{alpha_0}}`, while `theta_{alpha_0} in Theta^circ_Gamma(B)`
(`Claim 45`, `Theorem 3(3)`) means every proper nonzero submodule `Y < B` has
`theta_{alpha_0}(Y) < 0` (`Y notin W_F`). Since `B in W_F`, `B` is simple in
`W_F`, so `S_1^{B_F} := phi_F(B)` is simple in `mod B_F` with `d_1 =
dim_k End_{B_F}(S_1^{B_F}) = dim_k End_Gamma(B) = 1`.

Order the Bongartz completion `T_{Bong} = T_1 direct-sum ... direct-sum T_{m+1-s}
direct-sum F in 2-silt(Gamma)` of `F` so its dual `2`-term simple-minded
collection `{X_1, ..., X_{m+1}}` has `X_1 = B` and `{X_1, ..., X_{m+1-s}}` the
simples of `W_F` (`[1905.02180v2, Prop. 3.21]`). Since `k = k-bar`, every simple
object of a length heart has `1`-dimensional endomorphism algebra (`d_i = 1`),
so `[T_1], ..., [T_{m+1-s}], [U_1], ..., [U_s]` is a `Z`-basis of `K_0(proj-Gamma)`
with `<T_i, X_j> = delta_{ij}` and `<U_u, X_j> = 0` (`1 <= j <= m + 1 - s`). By
`[1905.02180v2, Lem. 3.24]`, `pi_F(theta) = sum_{i=1}^{m+1-s} theta(X_i)[P_i^{B_F}]`
sends `[T_i] |-> [P_i^{B_F}]` and `[U_u] |-> 0`, and has `[P_1^{B_F}]`-coordinate
`theta(B)`. Thus `pi_F` maps `H_B(Z) = {theta in K_0(proj-Gamma) : theta(B) = 0}`
surjectively onto `H_1^{B_F}(Z) = direct-sum_{i=2}^{m+1-s} Z[P_i^{B_F}]` with
kernel `direct-sum_{u=1}^s Z[U_u]`.

For any `T' = direct-sum_{i=1}^{m+1-s} T'_i direct-sum F in 2-silt_F(Gamma)` with
dual `2`-term simple-minded collection `{X'_1, ..., X'_{m+1}}` and `red_F(T') =
direct-sum_{i=1}^{m+1-s} T-bar'_i in 2-silt(B_F)` with dual collection `{Y'_1, ...,
Y'_{m+1-s}}`, `[1905.02180v2, Props. 2.23, 3.22]` identify each `Y'_j` (`+-`
shift) with `phi_F(X'_j)` (`X'_j in W_F` or `X'_j[-1] in W_F`), so `[1905.02180v2,
Lem. 3.24(2)]` gives `pi_F([T'_i])(Y'_j) = [T'_i](X'_j) = delta_{ij} =
[T-bar'_i](Y'_j)` for all `1 <= i, j <= m + 1 - s`, proving `pi_F([T'_i]) =
[T-bar'_i]` identically on `2-psilt_F(Gamma)`.

Now identify `H_1^{B_F}(Z)` with `K_0(proj B-bar_F)` (`e-bar := 1 - e_1^{B_F}`,
`B-bar_F = e-bar B_F e-bar`): for `i >= 2`, `P_i^{B_F} = e_i^{B_F} B_F`, and the
fully faithful functor `- tensor_{B-bar_F} e-bar B_F : K^{[-1,0]}(proj B-bar_F)
-> K^{[-1,0]}(proj B_F)` induces a bijection from `2-psilt(B-bar_F)` onto
`{Y in 2-psilt(B_F) : [Y] in H_1^{B_F}(Z)}` because sign-coherence forces any
minimal rigid two-term complex over `B_F` with zero `[P_1^{B_F}]`-coordinate to
have no `P_1^{B_F}` summands in either degree `0` or `-1`!

Take any `v in K_0(proj B-bar_F) = H_1^{B_F}(Z)` and choose `theta_z in H_B(Z)`
(`z in Z^m`) with `pi_F(theta_z) = v`. Since `theta_{alpha_0} = sum_{u=1}^s c_u
[U_u] in C^+_Gamma(F) intersect H_B(R_{>0}^m)` (`c_u > 0`), we may replace `c_u`
by positive rationals and clear denominators to obtain `eta_0 = sum_{u=1}^s m_u
[U_u] = theta_{w_0}` with `m_u in Z_{>0}` and `w_0 in Z_{>0}^m`, lying in the
open cone `N_F` around `C^+_Gamma(F)` (`[1905.02180v2, Lem. 3.23]`). For `M in
Z_{>0}` sufficiently large, `z + M w_0 in Z_{>0}^m` and `theta_{z + M w_0} =
theta_z + M eta_0 in N_F`. By `E`-finiteness of `(R, E, W^+)`, `V_M :=
T(z + M w_0) in E_Gamma` is rigid (`tau_Gamma`-rigid of `pd <= 1`) with
`[V_M] = theta_{z + M w_0} in N_F`. Since `N_F` is a union of TF equivalence
classes, the basic presilting summand `V-bar_M` of `V_M` satisfies
`C^+_Gamma(V-bar_M) <= N_F`, hence `F in add(V-bar_M)` (`[1905.02180v2,
Lem. 2.20(3)]`), i.e. `V_M = Z'_M direct-sum F'` (`F' in add F`, `Z'_M` rigid
with no summand in `add F`), and `[red_F(Z'_M)] = pi_F([V_M]) = pi_F(theta_z +
M eta_0) = v`! Thus `B-bar_F` is `E`-finite of rank `m - s < m`. Conversely, if
`Y in 2-psilt(B-bar_F) <= 2-psilt(B_F)` lifts to `V = red_F^(-1)(Y) in
2-psilt_F(Gamma)` (`[V] in H_B(Z)` up to `Z`-span of `[U_u]`), picking `M >> 1`
so `pi_F^(-1)([Y]) + M eta_0 = theta_{a_M}` has `a_M in Z_{>0}^m` shows `T(a_M)`
decomposes in the summand-closed subcategory `E_Gamma` into summands generating
`V`, so every summand of `V` lies in `E_Gamma`!

**Part (3).** When Demonet holds in ranks `<= m - 1`, `2-silt(B-bar_F)` is finite
and complete in `H_1^{B_F}(R)` for every `F` meeting `H_B(R_{>0}^m)`, so lifting
its finitely many `m`-dimensional cofaces covers an open neighborhood of
`C^+_Gamma(F) intersect H_B(R_{>0}^m)` in `H_B(R_{>0}^m) ~= R_{>0}^m` with local
finiteness (exact same star argument as [Claim 3](../CLAIMS.md#3-tau-tilting-finite-jasso-reductions-give-closed-interval-coverage-and-open-nonzero-fan-support)).
When `s = m - 1`, `rank B-bar_F = 1`, so `2-silt(B-bar_F) = {P-bar_2, P-bar_2[1]}`,
giving two completions `Z_+, Z_-` with `pi_F([Z_+] + [Z_-]) = [P_2^{B_F}] -
[P_2^{B_F}] = 0` (hence `a(Z_+) + a(Z_-) in sum_{u=1}^{m-1} Z a(U_u)`). Moreover,
in `mod B_F`, `T-bar_{P_2^{B_F}} = mod B_F` gives `T-bar_{F direct-sum Z_+} =
T-bar_F` by `[1905.02180v2, Prop. 3.22(1)]`, so `Z_- in T_{F direct-sum Z_-} <=
T-bar_F = T-bar_{F direct-sum Z_+} <= ^perp(tau_Gamma Z_+)`, proving
`Ext^1_E(Z_+, Z_-) = Ext^1_Gamma(Z_+, Z_-) = 0`!

Finally, for `m = 2`, openness of `N_{C_1}` around `C^+_Gamma(C_1)` (`C_1 =
T(1, 0)`) puts `theta_{(k, 1)} in N_{C_1}` for all `k >= p_1`. Then `C_1 in
add T(p_1, 1)`; since `T(p_1, 1)` has at most `m = 2` nonisomorphic summands
(`Claim 45`, `Theorem 1(4)`), `T(p_1, 1) ~= C_1^(c) direct-sum Z_1` with `Z_1`
indecomposable of class `(x_1, 1)` (`x_1 = p_1 - c >= 0`), covering `{x >= x_1 y}`
by the single cone `cone((1, 0), (x_1, 1))`; dually `C_2 = T(0, 1)` and `Z'_1`
(`a(Z'_1) = (1, q_1)`) cover `{y >= q_1 x}`. If `E` has infinitely many
indecomposable rigid objects, `x_1 >= 1`, `q_1 >= 1`, and iterating interior
wall mutation (`s = 1`, `rank B-bar_{Z_t} = 1`) from `(Z_0, Z_1) = (C_1, Z_1)`
yields an infinite chain `Z_0, Z_1, Z_2, ...` with `det(a(Z_t), a(Z_{t+1})) = 1`
(since `pi_{Z_t}` maps `a(Z_{t+1})` and `a(Z_{t-1})` to `+- [P_2^{B_{Z_t}}]`),
`a(Z_{t-1}) + a(Z_{t+1}) = mu_t a(Z_t)` (`mu_t >= 1`), and `y_t / x_t` strictly
increasing and bounded above by `q_1`. Its limit `s_* = lim_{t->inf} y_t / x_t in
(0, q_1]` cannot lie in `Sigma_E` by local finiteness of `Sigma_E intersect R_{>0}^2`,
hence is irrational because `Q_{>=0}^2 <= Sigma_E`; and if `Ext^1_E(Z_t, Y) = 0`
or `Ext^1_E(Y, Z_t) = 0` held for some rigid `Y` of slope `> s_*`,
[Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite)
bisection (`Claim 45`, `Theorem 1(4)`) would cover `cone(a(Z_t), a(Y)) ni (1, s_*)`
by finitely many cones, a contradiction. QED.

---

## Canonical implications

- Adds [Claim 46](../CLAIMS.md#46-diagonal-two-sided-socle-quotients-preserve-the-two-term-silting-fan-and-interior-jasso-corners-descend-grassmannian-systems)
  to `threads/brick-semibrick-bicompact/CLAIMS.md`.
- Updates `LEDGER.md`, `ACTIVE.md`, and `coordination/antigravity-5296954f.md`.
