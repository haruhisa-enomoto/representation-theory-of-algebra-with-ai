# Kernel structure at minimal missing quotients (QPA controls)

- Script: `experiments/op-invariance/kernel_semibrick_qpa.py`
- Command: `uv run python experiments/op-invariance/kernel_semibrick_qpa.py`
- Data: `data/op-invariance/kernel_semibrick_qpa.json`; oracle cache as in
  the E-orthogonality QPA battery.
- Date: 2026-07-16
- Conventions: GF(2) oracle; for each G0+G1-passing non-closed `E` and
  each minimal-dimension missing quotient `Q`: minimal right
  `add E`-approximation built from functor-top lifts; `[X, K]` for all
  `X in ind A` computed as `[X, T_0] - rank Hom(X, rho)` (no arrow
  matrices needed); the iso class of `K` recovered by Auslander
  uniqueness (`H^{-1}`-division of the Hom vector; nonnegativity and
  integrality asserted); `Ext^1(A, B) = dim Hombar(B, tau A)` with
  stable Hom modulo **injective**-factoring (maps through the injective
  envelope), validated against the Euler form on both hereditary
  controls (244 pairs, exact agreement).  `Ext^1(T_0, K)` and
  `Ext^1(Q, K_j)` recorded per instance.  Scope: 13 controls with
  `N <= 16` (Auslander_kx3 skipped), GF(2).

## Results (3,660 instances)

Scope note (correction 2026-07-16-213214): by criterion exactness no
non-closed subset passes full gates, so ALL minimal-missing-quotient
instances live in the G0+G1 stratum; "the violating instances fail G2"
is automatic, and the laws below are stratum statistics, not
full-gates verifications.

1. **E-orthogonality at Q**: `Hom(add E, K) = 0` in 3,660/3,660.

2. **On 3,611 of 3,660 G0+G1 instances all of the following hold**
   (and on every serial instance, where kernels are rigid bricks):
   - `K` is a **rigid semibrick**: `[K,K] = #(indec summands of K)`
     (pairwise Hom-orthogonal bricks) and `Ext^1(K,K) = 0`;
   - **cover-rigidity** `Ext^1(T_0, K) = 0`;
   - **stable-once** `dim Ext^1(Q, K_j) = 1` for every summand `K_j`;
   - hence `[K,K] - Ext^1(K,K) = #summands >= 1` (End-dominance).

3. **The remaining 49 instances genuinely violate these refinements**,
   so none of them is a G0+G1 theorem:
   - lollipop_r3, `E = {P_1}`, `Q = S_1`, `K = S_2` (loop simple):
     `Ext^1(K,K) = 1 = [K,K]` — **End-dominance fails at G0+G1 strength**;
   - star_tail: instances with `dim Ext^1(Q, K_j) = 2`,
     `Ext^1(T_0,K) = 1`, non-semibrick kernels (`[K,K] = 3` with 2
     summands) and a repeated summand (`K = K_0^2`, `[K,K] = 4`).

   So the Schur gate is genuinely load-bearing for the kernel-structure
   half of the knitting converse, while E-orthogonality itself has held
   at G0+G1 strength everywhere tested.

Joint `([K,K], Ext^1(K,K))` distribution: (1,0): 3411, (2,0): 230,
(3,0): 15, (4,0): 3, (1,1): 1 (the G2-failing lollipop instance).
