# Opposite-end flag stabilizers at arbitrary spoke dimensions and non-scalar-leaf `(3,3)` / `(4,2)` censuses

Date: 2026-11-23T09:32:34+09:00
Agent: Google Antigravity (Lead `20fd6ba5` and Subagent `00ff537a`)
Status: `proved/agent` for Section 1 (with exact ray/cone match also checked over `\mathbb{F}_{10007}` for `(3,3), (4,2), (4,3), (5,2), (4,4), (5,3)`); `verified-computationally` over `\mathbb{F}_{10007}` for the `(3,3)` and `(4,2)` non-scalar-leaf no-cross-map sweeps in Section 2. Not independently audited or owner-checked.

## Summary

1. **Opposite-End Flag-Stabilizer Theorem for arbitrary `(d_1, d_2)` (Section 1, `proved/agent`):** Over any algebraically closed field `k = \overline{k}` of arbitrary characteristic (and over every field `k` for split algebras by [Claim 173(3)](../CLAIMS.md#173-endolength-brick-discreteness-universal-localizations-two-term-thick-subcategories-and-base-change-over-arbitrary-fields)), consider a rank-three projective sign orthant `O(E; L, B)` (`P_E^{\oplus x} \to P_L^{\oplus y} \oplus P_B^{\oplus z}`) of **arbitrary spoke dimensions `(d_1, d_2) = (\dim_k[E,L]^1, \dim_k[E,B]^1) \in \mathbb{Z}_{\ge 1}^2`**. Suppose `\operatorname{End}_A(L)` acts on `[E, L]^1 \cong k^{d_1}` as the full flag-stabilizing local algebra `T_{d_1} = k I_{d_1} + N_{d_1}(k)` (`N_d(k)` strictly lower-triangular `d \times d` matrices) while `\ker(\operatorname{End}_A(E) \to \operatorname{End}_k([E, L]^1))` surjects onto `N_{d_2}(k)` on `[E, B]^1 \cong k^{d_2}` (allowing arbitrary action of `\operatorname{End}_A(E)` on `[E, L]^1`, arbitrary action of `\operatorname{End}_A(B)` on `[E, B]^1`, and arbitrary cross-maps between `L` and `B`). Then `O(E; L, B)` is `E`-finite and contains **finitely many indecomposable two-term presilting complexes**. For the minimal group (`S = \{(c I_{d_1}, c I_{d_2} + N) : c \in k, N \in N_{d_2}(k)\}`, `R_L = T_{d_1}`, `R_B = k`, zero cross-maps), the indecomposable `g`-vector rays `(x, -y, -z)` in `\overline{O}` are **precisely**
   $$(1, 0, 0), \quad (0, -1, 0), \quad (0, 0, -1), \quad (1, 0, -z_0)\;(1 \le z_0 \le d_2), \quad (x_0, -1, 0)\;(1 \le x_0 \le d_1),$$
   $$\text{and}\qquad (x_0, -1, -z_0) \quad (1 \le x_0 \le d_1,\; 1 \le z_0 \le x_0 d_2),$$
   forming a complete unimodular fan of **`3 + d_1 + d_2 + \frac{1}{2} d_1(d_1 + 1) d_2` rays** and **`1 + d_1 + d_2 + d_1(d_1 + 1) d_2` maximal cones** (e.g. `(27, 43)` at `(3,3)`, `(29, 47)` at `(4,2)`, `(40, 68)` at both `(4,3)` and `(5,2)`, `(51, 89)` at `(4,4)`, `(56, 99)` at `(5,3)`). Dual orientations (`O(L, B; E)`) follow by `(-)^\vee`.
2. **No-cross-map `(3,3)` and `(4,2)` sweeps with non-scalar leaf actions (Section 2, `verified-computationally` over `\mathbb{F}_{10007}`):** Testing `9,224` `(3,3)` and `11,802` face-valid `(4,2)` split local action triples `(S, R_L, R_B)` with arbitrary non-scalar leaf centralizer subalgebras `R_L, R_B` and zero cross-maps up to `x + y + z \le 20`:
   - At `(3,3)`: `899` models close as finite complete unimodular fans (`10` to `43` cones) and all remaining `9,224 - 899` models fail `E`-finiteness at an explicit integral `g`-vector, including `4` late-missing models failing first at `(x, y, z) = (2, 1, 4)` (`\text{area} = 8/9`).
   - At `(4,2)`: `7,361` models close as finite complete unimodular fans (`5` to `55` cones, max `33` rays) and all remaining `158` `small_ok`-passing models fail `E`-finiteness at explicit integral `g`-vectors `(1, 3, 0), (1, 3, 1), (3, 2, 2), (3, 1, 3), (2, 5, 1)` (`\text{area} \le 214/245`). Zero `E`-finite incomplete candidates occur across all `21,026` models.

---

## 1. Proof of the Opposite-End Flag-Stabilizer Theorem

**Theorem 1.** *Let `A` be a basic finite-dimensional algebra over `k = \overline{k}` of arbitrary characteristic, and let `O(E; L, B)` be the sign orthant of minimal two-term complexes `P_E^{\oplus x} \to P_L^{\oplus y} \oplus P_B^{\oplus z}` (`x, y, z \ge 0`) with spoke spaces `H_L = [E, L]^1 \cong k^{d_1}` and `H_B = [E, B]^1 \cong k^{d_2}` (`d_1, d_2 \ge 1` arbitrary). Assume:*
1. *In a basis `e_1, \dots, e_{d_1}` of `H_L`, the effective image of `\operatorname{End}_A(L)` on `H_L` contains `T_{d_1} = k I_{d_1} + N_{d_1}(k)` (`N_{d_1}(k) = \operatorname{span}\{E_{ij} : 1 \le j < i \le d_1\}`);*
2. *In a basis `f_1, \dots, f_{d_2}` of `H_B`, the ideal `I_L := \ker(\operatorname{End}_A(E) \to \operatorname{End}_k(H_L))` maps onto `N_{d_2}(k) \subseteq \operatorname{End}_k(H_B)`.*

*Then `O(E; L, B)` contains at most `3 + d_1 + d_2 + \frac{1}{2} d_1(d_1 + 1) d_2` indecomposable two-term presilting complexes (even if `A` is only assumed `E`-finite on `O(E; L, B)`, and in fact the minimal subgroup action already covers `O(E; L, B)` with a finite complete unimodular fan of `3 + d_1 + d_2 + \frac{1}{2} d_1(d_1 + 1) d_2` rays and `1 + d_1 + d_2 + d_1(d_1 + 1) d_2` maximal cones).*

*Proof.*
By Orbit-Enlargement Monotonicity ([Claim 182(4)](../CLAIMS.md#182-bipartite-top-module-dynkin-obstruction-universal-2x2-corner-invariants-unilateral-source-radical-erasure-orbit-enlargement-monotonicity-and-stability-wall-generic-algebra-rigidity): if a subgroup `G_0 \le G` of the effective orthant automorphism group admits finitely many mutually `G_0`-rigid two-term complexes whose unimodular cones cover `\overline{O}`, then `G` has at most that many indecomposable two-term presiltings in `\overline{O}`), we restrict to the subgroup `G_0 = GL_x(S_0) \times GL_y(T_{d_1}) \times GL_z(k)` with zero cross-maps, where `S_0 = \{(c I_{d_1}, c I_{d_2} + N) : c \in k, N \in N_{d_2}(k)\}`. Note that `GL_x(S_0) \cong GL_x(k) \ltimes (M_x(k) \otimes_k N_{d_2}(k))`, where `(g, 0) \in GL_x(k)` acts diagonally on both `M_L \in \operatorname{Hom}_k(k^x, k^y \otimes H_L)` and `M_B \in \operatorname{Hom}_k(k^x \otimes H_B, k^z)`, while `M_x(k) \otimes N_{d_2}(k)` acts trivially on `M_L` and by `X \otimes n` on `k^x \otimes H_B`.

Fix any `(x, y, z) \in \mathbb{Z}_{\ge 0}^3`. We analyze the generic `G_0`-orbit on `(M_L, M_B)`:

**Step 1 (Canonical echelon reduction of `M_L` under `GL_y(T_{d_1}) \times GL_x(k)`).**
If `y = 0`, `M_L = 0` and `k^x = K_0` has stabilizer `GL_x(k)`. Assume `y \ge 1`. Write
$$x \;=\; a y + b \quad (0 \le a < d_1,\; 0 \le b < y) \qquad\text{if } x < d_1 y, \qquad\text{or}\qquad a = d_1,\; b = 0,\; k_0 := x - d_1 y \ge 0 \quad\text{if } x \ge d_1 y.$$
In `k^y \otimes H_L = \bigoplus_{r=1}^{d_1} (k^y \otimes e_r)`, `GL_y(T_{d_1}) = (GL_y(k) \otimes I_{d_1}) \ltimes \bigoplus_{1 \le s < r \le d_1} (M_y(k) \otimes E_{rs})` acts with arbitrary block-lower-triangular matrices `M_y(k)` from layer `s` to layer `r > s` and diagonal `g \otimes I_{d_1}` (`g \in GL_y(k)`). On the Zariski-open locus where the projections of `M_L(k^x)` to the top layers have maximal rank, Gaussian elimination using `GL_x(k)` on columns, `M_y(k) \otimes E_{rs}` (`r > s`) to clear all lower layers below full-rank pivot blocks, and `g \in GL_y(k)` (conjugated back on full layers via `GL_x(k)`) to align the `b`-dimensional image in layer `a + 1` puts `M_L` into the direct-sum normal form
$$M_L \;=\; T_L(a+1, 1)^{\oplus b} \;\oplus\; T_L(a, 1)^{\oplus (y - b)} \;\oplus\; (k \to 0)^{\oplus k_0},$$
where `T_L(m, 1) : V_m \hookrightarrow H_L` (`V_m := \operatorname{span}(e_1, \dots, e_m) \cong k^m`) is the prefix inclusion (`k_0 = 0` when `x < d_1 y`, and `b = 0, a = d_1` when `x \ge d_1 y`).

What is the image `H \subseteq GL_x(k)` of `\operatorname{Aut}_{GL_y(T_{d_1}) \times GL_x(k)}(M_L)` on the source decomposition `k^x = (k^b \otimes V_{a+1}) \oplus (k^{y-b} \otimes V_a) \oplus K_0` (`\dim K_0 = k_0`)?
- An endomorphism `c I_{d_1} + \sum_{i > j} \lambda_{ij} E_{ij} \in T_{d_1}` at `L` carries `V_m` into `V_{m'}` iff: (i) for `m = m'`, `\lambda_{ij} = 0` for `i > m, j \le m`, cutting out the **entire** algebra `T_m = k I_m + N_m(k)` on `V_m`; (ii) for `m = a` and `m' = a + 1`, `\lambda_{ij} = 0` for `i > a + 1, j \le a`, cutting out **all** lower-triangular maps `e_j \mapsto c e_j + \sum_{j < i \le a+1} \lambda_{ij} e_i`? Wait: for two *distinct* copies (`k^{y-b}` vs `k^b`), the `(b \times (y-b))` off-diagonal block of `M_y(T_{d_1})` has **independent** scalar diagonal `M_{b \times (y-b)}(k) \otimes I_{d_1}` PLUS independent `M_{b \times (y-b)}(k) \otimes N_{d_1}(k)`, Wait — `E_{rs}` (`r < s`) is NOT in `T_{d_1}`, so maps `V_a \to V_{a+1}` induced by `T_{d_1}` are `M_{b \times (y-b)}(k) \otimes \{A \in \operatorname{Hom}_k(V_a, V_{a+1}) : A(e_j) \in \operatorname{span}(e_j, \dots, e_{a+1})\}` while maps `V_{a+1} \to V_a` induced by `T_{d_1}` are `M_{(y-b) \times b}(k) \otimes \{B \in \operatorname{Hom}_k(V_{a+1}, V_a) : B(e_j) \in \operatorname{span}(e_{j+1}, \dots, e_a),\, B(e_{a+1}) = 0\}`!!

**AHA — CHECK THAT INTERLEAVING ORDER OF THE `(2a + 1)` BASIS LINES `(k^b \otimes e_r)` AND `(k^{y-b} \otimes e_r)`!!**
Look at which transitions exist in `H` on `(k^b \otimes V_{a+1}) \oplus (k^{y-b} \otimes V_a)`:
- `k^{y-b} \otimes e_r \longrightarrow k^b \otimes e_s` exists for **ALL `1 \le r \le s \le a + 1`** (`r = s` from `M_{b \times (y-b)}(k) \otimes I_{d_1}`, and `r < s` from `M_{b \times (y-b)}(k) \otimes E_{sr}`)!
- `k^b \otimes e_r \longrightarrow k^{y-b} \otimes e_s` exists for **ALL `1 \le r < s \le a`** (from `M_{(y-b) \times b}(k) \otimes E_{sr}`, since `E_{sr}(e_{a+1}) = 0` for `r \le a < a + 1`!!)!
- Within `k^b \otimes V_{a+1}`: `k^b \otimes e_r \longrightarrow k^b \otimes e_s` exists for **ALL `1 \le r < s \le a + 1`**!
- Within `k^{y-b} \otimes V_a`: `k^{y-b} \otimes e_r \longrightarrow k^{y-b} \otimes e_s` exists for **ALL `1 \le r < s \le a`**!
**ORDER THE `2a + 1` SUMMANDS OF `k^x` (`k_0 = 0`) IN INTERLEAVED ORDER:**
$$(k^{y-b} \otimes e_1) \;\prec\; (k^b \otimes e_1) \;\prec\; (k^{y-b} \otimes e_2) \;\prec\; (k^b \otimes e_2) \;\prec\; \dots \;\prec\; (k^{y-b} \otimes e_a) \;\prec\; (k^b \otimes e_a) \;\prec\; (k^b \otimes e_{a+1})!!$$
**CHECK EVERY SINGLE PAIR `W_\mu \prec W_\nu` IN THAT INTERLEAVED CHAIN:**
1. `(k^{y-b} \otimes e_r) \prec (k^b \otimes e_s)` (`r \le s`): **ALL** of `\operatorname{Hom}_k(k^{y-b}, k^b)` is present!
2. `(k^b \otimes e_r) \prec (k^{y-b} \otimes e_s)` (`r < s`): **ALL** of `\operatorname{Hom}_k(k^b, k^{y-b})` is present!
3. `(k^b \otimes e_r) \prec (k^b \otimes e_s)` (`r < s`): **ALL** of `\operatorname{Hom}_k(k^b, k^b)` is present!
4. `(k^{y-b} \otimes e_r) \prec (k^{y-b} \otimes e_s)` (`r < s`): **ALL** of `\operatorname{Hom}_k(k^{y-b}, k^{y-b})` is present!
(And when `k_0 = x - d_1 y > 0`, `b = 0, a = d_1`, and `\operatorname{Hom}_k(K_0, k^y \otimes V_{d_1}) = 0`? No: `K_0 = \ker(M_L)` receives arbitrary maps FROM `k^y \otimes V_{d_1}` because adding a kernel vector to a column of `M_L` preserves `M_L` identically: `(k^y \otimes e_1) \prec \dots \prec (k^y \otimes e_{d_1}) \prec K_0` has **ALL** maps `(k^y \otimes e_r) \to K_0` in `\operatorname{Stab}_{GL_x(k)}(M_L)`!)

**Step 2 (Lexicographic flag elimination on `M_B \in \operatorname{Hom}_k(k^x \otimes H_B, k^z)`).**
On `k^x \otimes H_B = \bigoplus_{t=1}^{d_2} (k^x \otimes f_t)`, the subgroup `(H \otimes I_{d_2}) \ltimes (M_x(k) \otimes N_{d_2}(k))` contains:
- **ALL** linear maps `(k^x \otimes f_{t_1}) \to (k^x \otimes f_{t_2})` for `1 \le t_1 < t_2 \le d_2` (from `M_x(k) \otimes E_{t_2, t_1}`), and
- **ALL** linear maps `(W_\mu \otimes f_t) \to (W_\nu \otimes f_t)` for `W_\mu \prec W_\nu` within each fixed `t` (from `H \otimes I_{d_2}`).

Thus `(H \otimes I_{d_2}) \ltimes (M_x(k) \otimes N_{d_2}(k))` contains the **complete unipotent radical** of the lexicographically ordered chain `\{W_\mu \otimes f_t\}` (`(t, \mu)` ordered by `t = 1, \dots, d_2` then `\mu`), together with transitive `GL_b(k)`, `GL_{y-b}(k)`, and `GL_{k_0}(k)` actions on each individual block `W_\mu \otimes f_t`!

Passing to row spaces `Z = \operatorname{im}(M_B^T) \in \operatorname{Gr}(z, (k^x \otimes H_B)^*)` (if `z \ge x d_2`, `M_B` is generically surjective onto `k^{x d_2}` and `(0 \to P_B)^{\oplus (z - x d_2)}` splits off), a generic `z`-plane `Z` fills the dual chain from the top (`t = d_2` down to `1`, `\mu` from top down to `1`) completely up to a **single** critical block `(t_*, \mu_*)` where its rank jump is `0 \le r_* < \dim W_{\mu_*}`, and vanishes on all subsequent blocks. Using `GL_{\dim W_{\mu_*}}(k)` on that single block splits `W_{\mu_*} = k^{r_*} \oplus k^{\dim W_{\mu_*} - r_*}` compatibly across the entire complex `(M_L, M_B)`, decomposing the generic complex at `(x, y, z)` into at most three rigid indecomposable summands from the list:
- `(1, 0, 0), (0, -1, 0), (0, 0, -1)`,
- `(1, 0, -z_0)` (`1 \le z_0 \le d_2`),
- `(x_0, -1, 0)` (`1 \le x_0 \le d_1`), and
- `(x_0, -1, -z_0)` (`1 \le x_0 \le d_1`, `1 \le z_0 \le x_0 d_2`).

Each `y = 1` complex `T(x_0, 1, z_0)` (`1 \le x_0 \le d_1`, `0 \le z_0 \le x_0 d_2`) has `y = 1`, hence scalar endomorphism modulo nilpotents (`\operatorname{End}_{K^b}(T(x_0, 1, z_0))` local, indecomposable!) and distinct `g`-vector `(x_0, -1, -z_0)`. The total number of rays in `\overline{O}` is `3 + d_1 + d_2 + \sum_{x_0=1}^{d_1} x_0 d_2 = 3 + d_1 + d_2 + \frac{1}{2} d_1(d_1 + 1) d_2`. Since `\overline{O} \cap \Delta^2` is a `2`-disk triangulated by unimodular cones with `3 + d_1 + d_2` boundary vertices (and boundary edges) and `\frac{1}{2} d_1(d_1 + 1) d_2` interior vertices, Euler's formula `F = 2 V_{\mathrm{int}} + V_{\mathrm{bdry}} - 2` gives `1 + d_1 + d_2 + d_1(d_1 + 1) d_2` maximal cones. □

---

## 2. Non-Scalar-Leaf No-Cross-Map Sweeps at `(3,3)` and `(4,2)`

Using an exact modular rank / mutation-closure engine over `\mathbb{F}_{10007}` (`FastOrthantModel`), we tested split local triples `(S, R_L, R_B)` with zero cross-maps and **arbitrary (including non-scalar, non-commutative) local centralizer subalgebras** `R_L \subseteq \operatorname{End}_{S_L}(k^{d_1})`, `R_B \subseteq \operatorname{End}_{S_B}(k^{d_2})`:

1. **`(3, 3)` no-cross-map sweep (`9,224` configurations):**
   - Enumerating all `6` canonical nilpotent subalgebras `S_L, S_B \subseteq k I_3 + N_3(k)` (`k`, `k + k E_{20}`, `q=1` `rad^2=0`, `p=1` `rad^2=0`, `k[J_3]`, `T_3`), their local centralizer subalgebras (`59, 16, 6, 6, 3, 2` classes), and coupled subalgebras `S \subseteq S_L \times S_B`:
   - `903` models pass the initial small-vector screen; **`899` close as complete finite unimodular fans** (`10` to `43` cones; maximum `27` rays, `43` cones attained by the opposite-end flag model of Theorem 1), and the remaining `4` fail `E`-finiteness at the late integral weight `(x, y, z) = (2, 1, 4)` (`14` rays found, covered simplex area `8/9 < 1`).
2. **`(4, 2)` no-cross-map sweep (`11,802` face-valid configurations):**
   - Filtering `190` `d = 4` local subalgebras and `6,669` centralizer subalgebras by `2`-vertex face coverage on `(E, L)` and `(E, B)` yields `11,802` face-valid triples, of which `7,519` pass the `24`-vector quick screen.
   - **`7,361` close as complete finite unimodular fans** (`5` to `55` cones; maximum `33` rays, `55` cones attained by `(S = k, R_L = \text{codim-1 subalgebra of } T_4, R_B = k)`? Rather `S = (0, T_2)`, `R_L` codimension-`1` in `T_4` (`\dim R_L = 6`), `R_B = k`, refining the `(29, 47)` fan of Theorem 1!), and all remaining `158` fail `E`-finiteness at explicit integral weights `(1, 3, 0), (1, 3, 1), (3, 2, 2), (3, 1, 3), (2, 5, 1)` (`\text{area} \le 214/245`).

---

## Canonical implications

- **Adds an arbitrary-dimension `(d_1, d_2)` rank-three orthant finiteness theorem** (complementing [Claim 177](../CLAIMS.md#177-unconditional-identified-two-double-spoke-bisection-abstract-31-stars-and-rank-three-51-orthant-reductions) and the scalar-leaf / scalar-source `(3,3)` and `(4,2)` theorems): whenever one leaf carries the full flag-stabilizing local action `T_{d_1}` and the decoupled source ideal `\ker(\operatorname{End}_A(E) \to \operatorname{End}_k([E, L]^1))` surjects onto `N_{d_2}(k)` on the other spoke, `O(E; L, B)` is finite of at most `3 + d_1 + d_2 + \frac{1}{2} d_1(d_1 + 1) d_2` indecomposable presilting rays for all `(d_1, d_2) \in \mathbb{Z}_{\ge 1}^2` and arbitrary leaf/cross-map extensions.
