# Arbitrary-phase Newton degree-four cap positivity

Date: 2026-08-13T04:03:11+09:00
Agent: codex
Type: theorem with closed finite quadratic-cone certificate
Strand: BIP-I
Campaign: rank-four bipartite maximality

## Summary

Use the notation of Claims 74 and 76.  Fix endpoint phase lengths
`alpha,gamma in {1,2}` and an arbitrary parity chamber

```text
L_j = 2a_j + epsilon_j,
a_j >= 0,  epsilon_j in {1,2}.                       (1)
```

For every multiindex `rho` of total degree four, the multivariate Newton
coefficient indexed by `rho` in

```text
C_(alpha,gamma)(L_1,...,L_h)
 - C_(alpha,gamma)(2,L-4,2),   L=sum_j L_j,          (2)
```

is nonnegative.  This holds for every number of phases, with no bound on
their lengths.  Since the equal-length bipartite term cancels, the same
statement holds for the gap-cross difference.

The operator reduction is `proved/agent` and field-independent.  The final
finite quadratic-cone inequalities are `verified-computationally` by exact
integer and rational arithmetic.  This settles the top surviving variable
layer after Claim 76's degree drop.  Newton degrees zero through three remain
open.

## 1. Marked alternating blocks

Let `Lambda` be Claim 74's contracted order-six kernel functional.  A phase
half-length increment inserts an alternating pair with transfer `P_s`.  Thus
a Newton coefficient of total degree `k` is represented by `k` ordered
marked alternating two-letter blocks, each acted on by `P_s-I`.  Equivalently,
each marked block must contribute a nonempty subsequence.

Write

```text
M_k(B;G_1,...,G_k)                                  (3)
```

for the resulting contraction, where `B` is the unmarked residue word and
the marked blocks occur in their prescribed gaps.  Because `Lambda` is
truncated at subsequence order six, `M_k` can select at most `6-k` letters
from `B`.

For `k=5`, Claim 76's exact identities give a stronger conclusion than
positivity.  With `U=D_++D_-`:

- if no base letter is selected, the contribution is `Lambda(U^5)` plus the
  sum of the five possible ordered-pair corrections
  `Lambda(U^t V_s U^(4-t))`;
- if one base letter is selected, its contribution is
  `Lambda(U^t D_s U^(5-t))`.

Equations (10)--(12) of Claim 76 make both expressions independent of every
block sign, base-letter sign, and insertion position.  Consequently

```text
M_5(B;G_1,...,G_5) = A_(alpha,gamma)
                       + |B| b_(alpha,gamma),        (4)
```

and direct evaluation on the cap identifies (4) with its fifth Newton
coefficient `T_5(|B|)`.

## 2. Exact alternating-pair cancellation

Suppose two adjacent unmarked letters in one marked-block compartment are
opposite.  Let `B'` be obtained by deleting them.  Splitting the subsequence
selection according to whether that pair contributes nothing or a nonempty
subsequence gives

```text
M_4(B)-M_4(B') = M_5(B';G_1,...,G_4,G),              (5)
```

where `G` is the deleted alternating pair placed in its former position.
The cap coefficients satisfy the parallel Newton identity

```text
T_4(|B|)-T_4(|B'|) = T_5(|B'|).                     (6)
```

Equations (4)--(6) show that deleting an adjacent opposite pair preserves the
degree-four cap gap exactly.

Perform this cancellation separately in the five compartments cut out by
the four marked blocks.  Each compartment reduces to a constant signed word.
Thus it is enough to treat

```text
s_0^(n_0) G_1 s_1^(n_1) G_2 ... G_4 s_4^(n_4),
n_i >= 0,  s_i in {+,-}.                            (7)
```

This deliberately relaxes the original phase constraints: all endpoint
signs, block signs, compartment signs, and nonnegative compartment lengths
allowed by (7) are included.

## 3. The five-variable quadratic cone

In (7), each marked block must contribute at least one selected letter, so at
most two base letters can be selected.  For fixed signs and endpoint kernel,
the gap is therefore the exact quadratic

```text
Q(n) = A + sum_i B_i n_i
         + sum_i C_ii binom(n_i,2)
         + sum_(i<j) C_ij n_i n_j
         - T_4(sum_i n_i).                          (8)
```

Write each compartment length as

```text
n_i=r_i+2m_i,  r_i in {0,1},  m_i>=0.               (9)
```

On every fixed residue vector `r`, equation (8) is an ordinary quadratic in
the five variables `m_i`.  Its coefficients are obtained directly by
contracting the universal kernel; no interpolation or bounded-length
sampling occurs.

Global sign complement and left-right reversal reduce the endpoint data to
length types `(1,1)`, `(1,2)`, `(2,2)`, initial sign `+`, and either final
sign.  The exact certificate checks these kernel symmetries entrywise before
using them.  The remaining finite space consists of

```text
3 endpoint-length types * 2 final signs
 * 2^4 marked-block signs * 2^5 compartment signs
 = 3072 profiles,                                      (10)
```

and `3072*2^5=98304` residue chambers.

## 4. Exact positivity certificate

Let `H` be the Hessian of (8) in the variables `m_i`.  There are only `48`
distinct Hessians.  Exact Sylvester tests prove

```text
H - 100 I > 0                                        (11)
```

for each of them; all `240` leading principal minors are positive, with
smallest recorded value `86`.

For every residue chamber, the verifier solves the nonnegative-orthant
quadratic program by exact rational KKT equations over all faces.  Its global
minimum `q_*` satisfies

```text
q_* >= -33/2.                                        (12)
```

If `m_*` is the orthant minimizer, (11)--(12) imply

```text
Q(m) >= -33/2 + 50 ||m-m_*||^2.                     (13)
```

Any negative integral point must therefore be a coordinatewise floor or
ceiling neighbor of `m_*`: outside that set at least one coordinate is at
distance at least one, and the right side of (13) is positive.  The verifier
checks all `365843` such neighbors exactly.  Their minimum is zero.  Hence
`Q(m)>=0` for every integral `m>=0`, proving the theorem.

The continuous lower bound is sharp: one chamber has minimum `-33/2` at a
point with coordinates `(1/4,0,0,1/2,1/4)`.  Thus the final integrality step
is essential; ordinary coefficientwise positivity of the quadratic is false.

## Evidence

- [`Exact reduced-cone certificate`](../../../results/type-a-pretorsion-combinatorics/rank_four_degree_four_newton_v1.md)
- Machine-readable exact output:
  `rank_four_degree_four_newton_v1.json`
- Verification program:
  [`rank_four_degree_four_newton.py`](../../../experiments/type-a-pretorsion-combinatorics/rank_four_degree_four_newton.py)

## Canonical implications

- Promote arbitrary-phase cap positivity in total Newton degree four from
  bounded chamber evidence to an all-phase theorem.
- Replace the live variable-layer boundary by Newton degrees zero through
  three; the top surviving layer is settled.
- Record alternating-pair cancellation plus the five-compartment quadratic
  cone as the reusable mechanism for the remaining lower layers.
