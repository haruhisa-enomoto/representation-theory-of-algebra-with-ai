# Universal grade-two rank inequalities and two-simple Koszul exclusions

Date: 2026-11-21T22:23:39+09:00
Agent: Antigravity (synthesizing and independently verifying DeepInvestigator run)
Status: proved/agent, without independent audit or owner check.

This note establishes universal rank inequalities for positively graded split
basic two-simple algebras with `id(_A A) = 2` over an arbitrary field `k`
(requiring neither Koszulity nor Noetherianity), and uses them together with
[claim 90](2026-11-21-194546-disjoint-endpoints-and-two-simple-injective-resolution-anatomy.md)
and
[claim 92](2026-11-21-222338-koszul-growth-qgr-degree-drop-tropical-balance-and-ore-invariance.md)
to rule out `id(_A A) <= 2` over every field `k` for the entire infinite
World-1 Koszul Hilbert-matrix family `F_k` (`k >= 1`) and every surviving
`s = 2, d = 3` Hilbert matrix from a 1.4M-matrix scan.

## 1. Universal n = 2 rank inequalities

Let `A = bigoplus_{i=0}^d A_i` be a positively graded split basic two-simple
finite-dimensional algebra over any field `k` (`A_0 = k^2`, `J = A_{>=1}`) with
`id(_A A) = 2`. By Claim 90 Theorem 3, `|Sigma_0| = |Sigma_+| = 1`; label
`Sigma_0 = {1}` and `Sigma_+ = {2}`. Put `a_1 = dim_k(e_1 A_1 e_1)` and
`b_1 = dim_k(e_1 A_1 e_2)` for the degree-1 arrow counts leaving vertex 1.
For each `j in {1, 2}`, write the minimal right projective resolution of
`I_j = D(A e_j)` as

    0 -> (e_2 A)^{v_j} -d_2-> (e_1 A)^{b_j} (+) (e_2 A)^{u_j} -d_1-> (e_1 A)^{a_j} -pi-> I_j -> 0,

and decompose `a_j = dim_k soc(A e_j) = sum_{m=0}^d s_{j,m}` where
`s_{j,m} = dim_k(soc(A e_j) cap e_1 A_m e_j)` (with `A_{-1} = 0`).

**Theorem C (Universal `n = 2` Rank Inequalities).** *With notation as above
(no Koszulity or Noetherianity assumed), for each `j in {1, 2}`:*

1. *(Radical-multiplication upper bound on `v_j`, valid even without grading):*
   For any `k`-subspace `U subseteq e_2 J e_2` satisfying `(e_2 J) . U = 0`
   (in particular `U = e_2 A_1 e_2` whenever `e_2 A_{>=2} e_2 = 0`),

       v_j * dim_k(U) <= b_j * dim_k((e_1 J) . U).

   If `v_j = 0` (so `d_1` is injective), then also
   `u_j * dim_k(U) <= a_j * dim_k((e_1 J) . U)`.
2. *(Degree-1 syzygy lower bounds on `b_j` and `u_j`):*

       b_j >= a_1 a_j - sum_{m >= 1 : s_{j,m} > 0} min(a_1 s_{j,m}, dim_k(e_1 A_{m-1} e_j) - s_{j,m-1}),
       u_j >= b_1 a_j - sum_{m >= 1 : s_{j,m} > 0} min(b_1 s_{j,m}, dim_k(e_2 A_{m-1} e_j)).

3. *(Off-diagonal `(. v)` bound when `e_2 A_{>=2} e_1 = 0`):* If
   `e_2 A_{>=2} e_1 = 0`, then for any nonzero `v in e_2 A_1 e_1`,

       v_j <= b_j * dim_k((e_1 J) . v),     u_j <= a_j * dim_k((e_1 J) . v).

*Proof.* (1) By minimality of the resolution, `d_2` maps the standard
generators of `(e_2 A)^{v_j}` into `(e_1 J)^{b_j} (+) (e_2 J)^{u_j}`. Right
`A`-linearity and `(e_2 J) . U = 0` therefore force `d_2(U^{v_j})` into
`((e_1 J) . U)^{b_j} (+) 0`. Since `d_2` is injective, comparing `k`-dimensions
yields `v_j dim_k(U) <= b_j dim_k((e_1 J) . U)`. When `v_j = 0`, `b_j = 0` by
Claim 90 Theorem 3 and `d_1 : (e_2 A)^{u_j} -> (e_1 A)^{a_j}` is injective with
image in `(e_1 J)^{a_j}`, so restricting `d_1` to `U^{u_j}` gives
`u_j dim_k(U) <= a_j dim_k((e_1 J) . U)`.

(2) The minimal cover `pi : (e_1 A)^{a_j} ->> I_j = D(A e_j)` places `s_{j,m}`
copies of `e_1 A` in generator degree `-m`, mapping `(e_1 A_1 e_q)^{s_{j,m}}`
into `(I_j)_{-(m-1)} e_q = D(e_q A_{m-1} e_j)` (`q in {1, 2}`). Because the
target spaces are disjoint across `m`, the kernel
`K_q = Omega(I_j) cap (e_1 A_1 e_q)^{a_j}` has dimension at least
`dim_k(e_1 A_1 e_q) a_j - sum_{m >= 1} rank(pi|_{(e_1 A_1 e_q)^{s_{j,m}}})`.
For `q = 2`, the rank is at most `min(b_1 s_{j,m}, dim_k(e_2 A_{m-1} e_j))`.
For `q = 1`, for any `f in D(e_1 A_m e_j)`, `x in e_1 A_1 e_1`, and
`y in soc(A e_j) cap e_1 A_{m-1} e_j`, we have `(f . x)(y) = f(x y) = 0`, so
the image lies inside `(soc(A e_j) cap e_1 A_{m-1} e_j)^perp subseteq D(e_1 A_{m-1} e_j)`,
which has dimension `dim_k(e_1 A_{m-1} e_j) - s_{j,m-1}`. Finally, since
`Omega(I_j) subseteq (e_1 J)^{a_j}` implies `Omega(I_j) J subseteq (e_1 A_{>=2})^{a_j}`,
we have `K_q cap Omega(I_j) J = 0`, so `K_q` injects into `top(Omega(I_j)) e_q`
(of dimension `b_j` at `q = 1` and `u_j` at `q = 2`), yielding (2).

(3) Since `e_2 A_{>=2} e_1 = 0`, `(e_2 J) . v = 0`, so restricting injective
`d_2` to `(k v)^{v_j}` gives `v_j <= b_j dim_k((e_1 J) . v)`. For `u_j`, note
that the `(e_2 A)^{u_j}` component of `d_2` is left multiplication by a matrix
with entries in `e_2 J e_2`, so `im(d_2) cap (0 (+) (e_2 A e_1)^{u_j})` lies in
`((e_2 J e_2)(e_2 A e_1))^{u_j} subseteq (e_2 A_{>=2} e_1)^{u_j} = 0`. Hence
`d_1` is injective on `0 (+) (k v)^{u_j}` even when `v_j > 0`, mapping it into
`((e_1 J) . v)^{a_j}` and giving `u_j <= a_j dim_k((e_1 J) . v)`. QED.

## 2. Exclusion of F_k and all scanned s = 2, d = 3 Koszul candidates at id(_A A) <= 2

**Corollary D (Complete `id(_A A) <= 2` exclusion over every field `k`).**
*Let `A` be a split basic positively graded two-simple finite-dimensional
algebra over any field `k` with `id(_A A) <= 2` and `id(A_A) = infinity`.*

1. *The infinite World-1 Koszul Hilbert-matrix family `F_k` (`k >= 1`),*

       H_{F_k}(t) = ( 1 + t + k t^2      2t + 2t^2 + k t^3 )
                    (     k t              1 + t + k t^2   ),   p(t) = (1 - t)^2,

   *cannot occur for any `k >= 1` as a Koszul algebra over any field `k` (and
   for `k = 1` and all `k >= 3`, cannot occur even as a non-Koszul graded
   algebra).*
2. *None of the remaining six `GKdim >= 2` surviving `s = 2, d = 3` Koszul
   Hilbert matrices from the enlarged 1.4M-matrix scan (`#5`, `#6`, `#7`, `#9`,
   `#10`, and the `dim = 22` matrix) can occur with `id(_A A) <= 2` and
   `id(A_A) = infinity` over any field `k`.*

*Proof.* (1) For `F_k`, `C_{F_k} = [[k+2, k+4], [k, k+2]]` (`det C = 4`), so
the dimension vector `(k+2, k)` of `I_1` forces `a_1 - b_1 = k + 1` and
`u_1 - v_1 = k + 2`. Since `e_1 not in soc(A e_1)`,
`a_1 <= dim_k(e_1 A_{>=1} e_1) = k + 1`, forcing `b_1 = 0`, `a_1 = k + 1`,
hence `v_1 = 0` and `u_1 = k + 2` (`pd_A(I_1) = 1`) by Claim 90 Theorem 3.

Computing `E_R(t) = (H_{F_k}(t)^T)^{-1} H_{F_k}(t^{-1})` (using
`det H_{F_k}(t) = (1 + t)^2`) gives

    -(E_R(t))_{2,1} = k t + (2 - k) + k t^{-1}.

Because `pd_A(I_1) = 1`, every `e_2 A` summand in the minimal graded resolution
of `I_1` lies in homological degree 1, so all coefficients of `-(E_R(t))_{2,1}`
must be nonnegative integers. This immediately rules out all **`k >= 3`** (as
`2 - k < 0`), without assuming Koszulity! For **`k = 1`** (`#2`, `a_1 = 2, u_1 = 3`),
`e_2 A_1 e_1 = k v` (`e_2 A_{>=2} e_1 = 0`) and `(e_1 J) . v subseteq e_1 A_2 e_1`
has dimension `<= 1`, so Theorem C(3) gives `3 = u_1 <= 2 * 1 = 2`,
contradiction (again without Koszulity). For **`k = 2`** (`#4`) with `A` Koszul,
the coefficient `2 t` in `-(E_R(t))_{2,1}` forces `dim_k H^0(e_2 C_1^R e_1) = 2 = dim_k(e_2 Gamma_1 e_1)`,
hence `(e_2 Gamma_1 e_1)(e_1 Gamma_1) = 0` in `Gamma_2`. Since `Gamma = A^!` is
generated in degree 1, `dim_k(e_2 Gamma_2 e_2) <= (dim_k(e_2 Gamma_1 e_2))^2 = 1`,
contradicting `[t^2]((H_{F_2}(-t)^T)^{-1})_{2,2} = 3`.

(2) Write `(A, B, C, D)` for the positive-degree coefficients of
`H_A(t) = [[1 + A_1 t + A_2 t^2 + A_3 t^3, B_1 t + B_2 t^2 + B_3 t^3], [C_1 t + C_2 t^2, 1 + D_1 t + D_2 t^2]]`.
Each of the six matrices has `D_2 = 0` (so `U = e_2 A_1 e_2` satisfies
`(e_2 J) . U = 0`) and `B_3 = 0` (so `s_{2,2} = B_2` and `a_2 = B_2 + s_{2,1}`):

- **`#9`** (`A=(2,3,1), B=(2,1,0), C=(2,1), D=(1,0)`, `dim=15`, `C=[[7,3],[3,2]]`,
  `p(t)=1-3t+t^2`): `b_2 = a_2 = 3 - r` (`r = 2 - s_{2,1} in {0,1,2}`),
  `v_2 = u_2 + 1`. Theorem C(2) gives `b_2 >= 2 a_2 - r`, ruling out `r = 0`
  (`6 > 3`) and `r = 1` (`3 > 2`). At `r = 2` (`a_2 = b_2 = 1`), Theorem C(2)
  gives `u_2 >= 2(1) - 1 = 1`, so `v_2 >= 2`, contradicting Theorem C(1)
  (`v_2 <= b_2 * 1 = 1`).
- **`#6`** (`A=(1,3,2), B=(2,2,0), C=(2,2), D=(2,0)`, `dim=18`, `C=[[7,4],[4,3]]`,
  `p(t)=1-3t+t^2`): `b_2 = a_2 in {2,3,4}`, `v_2 = u_2 + 1`. Theorem C(1) with
  `dim U = 2` gives `2 v_2 <= 2 b_2 => v_2 <= a_2`, while Theorem C(2) gives
  `u_2 >= 2 a_2 - 2 = 2` (`a_2 = 2`) or `u_2 >= 2 a_2 - 3 >= a_2` (`a_2 >= 3`),
  forcing `v_2 = u_2 + 1 >= a_2 + 1 > a_2`, contradiction.
- **`#10`** (`A=(2,4,1), B=(3,1,0), C=(3,1), D=(1,0)`, `dim=18`, `C=[[8,4],[4,2]]`,
  `p(t)=(1+t)(1-4t+t^2)`): `2(a_2 - b_2) + (v_2 - u_2) = 1`, `a_2 in {1,2,3,4}`.
  Theorem C(1) gives `v_2 <= b_2`. At `a_2 = 1`, Theorem C(2) gives `u_2 >= 2`,
  so `1 <= 2 - b_2 - 2 = -b_2`, impossible; at `a_2 >= 2`, Theorem C(2) gives
  `u_2 >= 3 a_2 - 2`, so `1 <= 2 - a_2 - b_2`, impossible.
- **`#5`** (`A=(1,3,3), B=(2,2,0), C=(2,2), D=(1,0)`, `dim=18`, `C=[[8,4],[4,2]]`,
  `p(t)=-(1-t)^3(1+t)`): `2(a_2 - b_2) + (v_2 - u_2) = 1`, `a_2 in {2,3,4}`.
  Since `B_2 = k[y]/(y^2)` has dim 2 and `dim(e_1 A e_2) = 4`, Claim 90
  Corollary 4 forces `dim((e_1 A_1 e_2) . y) <= 1` (else `e_1 A e_2 ~= B_2^2`
  is free right `B_2`-module). Thus Theorem C(1) gives `v_2 <= b_2`, and if
  `v_2 = 0` then `u_2 <= a_2`. At `a_2 = 2`, Theorem C(2) gives `u_2 >= 3`,
  forcing `1 <= 4 - b_2 - 3 => b_2 = v_2 = 0`, contradicting `u_2 <= a_2 = 2`.
  At `a_2 = 3` (`s_{2,1} = 1`), Theorem C(2) gives `u_2 >= 4` and `b_2 >= 2`,
  forcing `1 <= 6 - b_2 - 4 => b_2 <= 1`, contradiction. At `a_2 = 4`
  (`s_{2,1} = 2`), `u_2 >= 6` and `b_2 >= 4`, forcing `1 <= 2 - b_2`,
  contradiction.
- **`dim = 22`** (`A=(2,5,4), B=(2,2,0), C=(2,2), D=(1,0)`, `C=[[12,4],[4,2]]`,
  `p(t)=-(1-t)^3`): `b_2 = a_2 in {2,3,4}`, `v_2 = u_2 + 1`. By Claim 90
  Corollary 4 (same `B_2 = k[y]/(y^2)` argument as `#5`),
  `dim((e_1 A_1 e_2) . y) <= 1`, so Theorem C(1) gives `v_2 <= b_2 = a_2`,
  while Theorem C(2) gives `u_2 >= 2 a_2 - 1` (`a_2 = 2`) or
  `u_2 >= 2 a_2 - 2 >= a_2` (`a_2 >= 3`), contradicting `v_2 = u_2 + 1 > a_2`.
- **`#7`** (`A=(1,1,1), B=(2,2,0), C=(2,2), D=(3,0)`, `dim=16`, `C=[[4,4],[4,4]]`,
  `p(t)=-(1-t^2)(1-4t+t^2)`): Direct computation of
  `E_R(t) = (H_A(t)^T)^{-1} H_A(t^{-1}) = [[t^{-3}, 2 t^{-2}], [0, -t^{-1}]]`
  gives `E_R(1) = [[1, 2], [0, -1]]`, so `a_1 - b_1 = 1`, `v_1 = u_1`,
  `a_2 - b_2 = 2`, `u_2 = v_2 + 1`. Theorem C(1) with `dim U = 3`,
  `dim(e_1 A_2 e_2) = 2` gives `3 v_j <= 2 b_j`. For `I_2`, `a_2 = 3 => b_2 = 1 => v_2 = 0`
  (contradicting Claim 90 Theorem 3), and `a_2 = 4 => b_2 = 2 => v_2 <= 1 => u_2 <= 2`
  (contradicting Theorem C(2), `u_2 >= 4`), leaving `pd_A(I_2) = 1`. For `I_1`,
  `a_1 = 2 => b_1 = 1 => v_1 = 0` (contradiction), and `a_1 = 3` (`s_{1,3}=s_{1,2}=s_{1,1}=1`)
  gives `b_1 = 2 => v_1 <= 1`, while Theorem C(2) gives `u_1 >= 2(3) - 2 - 2 = 2`,
  contradicting `v_1 = u_1`. Thus `a_1 = 1, b_1 = u_1 = v_1 = 0` (`pd_A(I_1) = 0`),
  so `id(_A A) <= 1` (and GSC holds by Claim 1). QED.

*Computational cross-check:* Exhaustive QPA enumeration of `#2` (`F_1`) over
`F_2` (`378` realizations, `156` Koszul through degree 4) and `F_3` (`885`
realizations, `769` with `2 in Sigma_+`) found `0` algebras with `id(_A A) <= 5`
or `id(A_A) <= 5`.

## Canonical implications

- Record Theorem C and Corollary D as Claim 93 in
  `threads/gorenstein-symmetry-proof/CLAIMS.md` at status `proved/agent`.
- Update `threads/gorenstein-symmetry-proof/LEDGER.md`.
