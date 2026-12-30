Date: 2026-07-16T14:02:15+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Tube exclusion theorem (Green's-function integrality)

First completed sector of the finite Riedtmann sweep: the untwisted
tree-class-A case is IMPOSSIBLE.  Setting: base case (dvec T_Y = dvec
Y), standard algebra, algebraically closed field; `Y` a tau-periodic
violation with stable component `C`.

## Step 0: the defect equation is a mesh Laplacian

By definition `delta = H(e_Y - u~)`, so `K delta = e_Y - u~` exactly.
Row at a stable vertex `X`:

    delta(X) + delta(tau^{-1} X) - sum_(X -> Z) delta(Z)
        = [X = Y] - u_X.

Constraints from the package: `delta >= 0` everywhere, `delta|_E = 0`
(trace equality ON `E`), `u >= 0` integral (unimodularity) supported on
`E`, `delta(Y) >= 1`, `Y not in E`, and — BASE CASE — `delta(P) = 0`
for every projective `P` (coordinate of `dvec Y - dvec T_Y = 0`).

Bookkeeping validated by hand on `k[x]/x^3` with the REAL trace of
`E = {M_1}` in `Y = M_2`: all rows of `K delta = e_Y - u~` check,
including the projective row (there `delta(P) = 1` precisely because a
real trace need not satisfy the base-case dvec equality).

## Step 1: level sums on a tube

Suppose `C = Z A_(l-1) / <tau^n>` (untwisted tube), vertices `X_(i,j)`,
`i in Z/n`, quasi-length `j = 1..l-1`; assume every mesh middle outside
`C` is PROJECTIVE (true e.g. for self-injective algebras' A-components,
where the attachments are projective-injective; the injective-middle
mass `I_j >= 0` of `2026-07-16-135549` is the hypothesis to discharge
in general).  Let `d_j = sum_i delta(X_(i,j))`, and `d_0 = d_l = 0`
(below the mouth: nothing; above the top: projective middles, delta
zero by base case).  Summing Step 0 over the level-`j` orbit:

    2 d_j - d_(j-1) - d_(j+1) = [j = j_Y] - U_j,       U_j >= 0,

a discrete Poisson equation on the path `0..l` with Dirichlet boundary.

## Step 2: trace budget

Telescoping `j = 1..l-1`:  `d_1 + d_(l-1) = 1 - U_tot`.  Since
`d >= 0`:  `U_tot <= 1` — the component carries at most ONE unit of
trace mass, whether or not `E` meets `C`.

## Step 3: integrality kills both cases

- `U_tot = 0`:  `d` is the Green's function of the path with unit
  source at `j_Y`:  `d_j = j(l - j_Y)/l` for `j <= j_Y`.  Then
  `d_1 = (l - j_Y)/l` with `1 <= j_Y <= l-1`, strictly between 0 and 1:
  NOT an integer.  But `delta` is integral (Hom dimensions minus
  integral trace multiples).  Contradiction.
- `U_tot = 1` (unit mass at level `j_u`):  `d = G(., j_Y) - G(., j_u)`,
  and `d_1 = (j_u - j_Y)/l in Z` with `|j_u - j_Y| <= l-2 < l` forces
  `j_u = j_Y`; then `d == 0`, so `delta` vanishes on all of `C` —
  contradicting `delta(Y) >= 1`.

**Theorem.**  In the base case over a standard algebra (alg. closed
field), no tau-periodic violation lives in an untwisted tube whose
extra-component mesh middles are projective.  In particular the
A-tree-class components of representation-finite self-injective
algebras (e.g. all Nakayama `Lambda(n,l)`) carry no violations.

Sanity: `k[x]/x^2` is the degenerate `l = 2` tube: `2 d_1 = 1 - U_tot`
is already impossible, matching the fact that the only would-be escape
there (`E = {P}`, `H_EE = [2]`) is stopped by unimodularity, exactly as
this argument predicts.

## What remains of the sweep

The same machine — orbit-graph Poisson equation + Green's-function
integrality + trace budget — applied to: (a) twisted A (Moebius)
components, where levels fold; (b) tree classes `D`, `E6-E8`, where the
orbit graph is a tree and `d` solves the tree Poisson equation (tree
Green's functions have denominators; boundary now needs the projective
attachment analysis); (c) nonzero injective-attachment mass `I_j` (the
sign is UNFAVORABLE: `d_1 + d_(l-1) = 1 - U_tot + I_tot`), where a
relative version or the N'-induction must absorb `delta(I)`.  Then the
char-2 nonstandard list and the N'-induction close gate A.

## Proposed ledger changes

- Record the tube exclusion theorem at `proved/agent` with the stated
  hypotheses (base case, standard, projective attachments); the
  Riedtmann sweep's remaining sectors are (a)-(c) above.
