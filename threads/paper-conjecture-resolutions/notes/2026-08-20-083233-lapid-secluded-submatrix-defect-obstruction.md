# Lapid's secluded-submatrix conjecture reaches a generic-defect wall

Date: 2026-08-20T08:32:33+09:00
Agent: Codex (GPT-5)

## Target

Erez Lapid, *A greedy open-orbit criterion for solvable algebraic group
actions, with applications to Lusztig's nilpotent varieties*,
arXiv:2608.14413v1, Conjecture 4.15, TeX lines 1419--1427, conjectures that
every secluded submatrix of a rigid incidence matrix is rigid.  A secluded
submatrix selects a union of connected components of the row--column
bipartite graph of the ones.

The paper works over an algebraically closed field of arbitrary
characteristic.  Its Theorem 4.4 reduces rigidity to generic full row rank of
the commutator matrix `M(lambda)` and verifies the conjecture for every
incidence matrix with at most ten ones.

## Exact algebraic reduction

Let `P` be the set of ones of an incidence matrix.  Write `i <= j` when both
coordinates of `i` are at most the corresponding coordinates of `j`, and
write `i <s j` when both inequalities are strict.  Set

```text
A = span{e_ij : i <= j},       J = span{e_ij : i <s j}.
```

Thus `A` is the incidence algebra used in the paper and `J` is its
strict-comparability ideal.  If `L` is in `J`, the tangent map to the
conjugation orbit is

```text
ad_L : A -> J,       X |-> [X,L].
```

Define the generic defect

```text
delta(A,J) = dim J - max_{L in J} rank(ad_L).
```

The incidence matrix is rigid exactly when `delta(A,J)=0`.

If `e` is the diagonal idempotent selecting a secluded submatrix, then
seclusion is precisely what makes every cross-corner weak comparison strict:

```text
eA(1-e) = eJ(1-e),       (1-e)Ae = (1-e)Je.
```

Equivalently, the image of `e` is central in `A/J`.  The conjecture would
follow from the corner-defect inequality

```text
delta(A,J) >= delta(eAe,eJe).
```

The stronger symmetric inequality suggested by every screen is

```text
delta(A,J) >= delta(eAe,eJe)
              + delta((1-e)A(1-e),(1-e)J(1-e)).
```

This is the precise unresolved step.

## Why the immediate corner proof does not work

A tempting argument is to lift the central idempotent `e mod J` to an
idempotent commuting with a generic `L`.  That is false even for the
two-by-two upper-triangular algebra.  With `J=K e_12`, `L=e_12`, and
`e=e_11`, the class of `e` is central in `A/J`, but every idempotent congruent
to `e_11` modulo `J` has the form `e_11+a e_12` and satisfies

```text
[e_11+a e_12,e_12] = e_12 != 0.
```

Nor does corner projection intertwine commutators: the internal block of
`[X,L]` contains the cross terms
`X_12 L_21 - L_12 X_21`.  Consequently global surjectivity can, in principle,
use cross variables to repair an internal rank defect.  A proof must exploit
the special two-coordinate incidence structure, not merely centrality modulo
an ideal or a formal fixed-point argument.

## Diagnostic boundary screens

The smallest nonrigid incidence submatrices have four ones and relative
permutation patterns `1324` and `2143`; their strict-comparability cover graph
is a four-cycle.  Since the source proves the conjecture through ten ones, a
smallest counterexample has at least eleven ones.

Disposable exact-matrix code implemented the paper's commutator matrix and
tested rank after evaluations modulo the prime `1000003`.  Full evaluated row
rank is a one-sided exact certificate of characteristic-zero rigidity; a rank
defect is only diagnostic.  The following targeted screens found no full-rank
ambient matrix containing a tested nonrigid secluded part:

- 100,000 random connected seven-one complements for each of the two
  four-one minimal patterns;
- 200,000 arbitrary disconnected eleven-one matrices, of which 160,688 had
  a certified full-rank ambient evaluation;
- 200,000 complements for nonrigid selected matrices of each size five and
  six, using all 94 and all 3,108 small nonrigid matrices as the selection
  pools;
- 100,000 complements using all 88,636 nonrigid seven-one matrices as the
  selection pool;
- 200,000 larger complements for each minimal four-one pattern at fifteen
  total ones.

In every targeted nonrigid-part screen, the smallest observed ambient defect
was exactly one, equal to the selected defect.  These runs are substantial
evidence for the displayed defect inequality, but they have no proof status:
rank-deficient evaluations do not certify generic rank deficiency and the
sampled complements are not exhaustive.

## Released boundary

The conjecture remains open.  A successful return now requires either:

1. a proof of the corner-defect inequality for the two-coordinate incidence
   algebra and strict-comparability ideal; or
2. a certified full-rank ambient commutator matrix together with an exact
   nonrigidity certificate for a secluded corner.

Generic central-idempotent lifting, naive block projection, fixed-torus
arguments, smooth permutation refinements, and extensive searches at the
first possible boundary did not cross this step.  The target is released so
the campaign can pursue a formal conjecture with a stronger exact route.
