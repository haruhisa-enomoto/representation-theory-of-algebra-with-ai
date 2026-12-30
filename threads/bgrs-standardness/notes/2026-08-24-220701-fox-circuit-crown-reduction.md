Date: 2026-08-24T22:07:01+09:00
Agent: codex
Type: theory

# Fox circuits and strict crown reduction

## Binary circuit expansion is a unit stabilization

Let `F(X)` be a finite system of noncommutative path expressions and let
`H(X)` be a subexpression occurring in it.  Introduce a new formal variable
`z`, replace the chosen occurrence of `H` by `z`, and append the defining
equation

```text
z-H(X)=0.                                                   (1)
```

Fix any graded residual layer on which the first variations have scalar or
integral coefficients.  Write

```text
A = partial_X F(X,z),    b = partial_z F(X,z),
h = partial_X H(X).
```

The augmented Jacobian is

```text
[  A    b ]
[ -h    1 ].                                                (2)
```

Subtracting `b` times the last row from the old rows changes (2) into

```text
[ A+bh  0 ]
[  -h   1 ].                                                (3)
```

The upper-left block is the original Jacobian by the chain rule.  Column
operations using the final unit entry then clear `-h`.  Thus (2) is integrally
equivalent to

```text
diag(partial_X F(X,H(X)), 1).                               (4)
```

Repeating this operation expands every path expression into a chosen binary
multiplication circuit without changing the cokernel, its Smith torsion, or
surjectivity over any field.  The expansion is also exact before
linearization: equation (1) uniquely eliminates `z`.  In a filtered
normalization, solving the unit blocks and substituting back therefore
integrates the same finite correction as the original Fox system.

Evidence status: **proved/agent**.

This gives a precise meaning to the earlier instruction to collapse preferred
factorizations.  One may choose one circuit for each path and omit all other
bracketings; the reassociation cycles of the raw bar complex are absent, while
the original Fox derivative is unchanged up to unit stabilization.

## Prefix chains

Let `P` be a ray category and let

```text
p = alpha_1 alpha_2 ... alpha_n : x -> y
```

be a path in its quiver.  Suppose every proper prefix of `p` is nonzero.  This
holds when `p` is nonzero, and also when `p` is a minimal ray-zero path.  If
`L_i` is the ray of the prefix preceding `alpha_i`, then

```text
1_x = L_1 < L_2 < ... < L_n                              (5)
```

in the factorization poset `x/P`, where `r <= s` means `s=rq` for some ray
`q`.

Indeed, for `i<j`, the intervening subpath gives `L_j=L_i q`.  The equality
`L_j=L_i` is impossible: ray cancellation applied to
`L_i q=L_i 1` would make the nonempty path `q` an identity.  Dually, the
suffixes form a strict chain in `P/y`.

Evidence status: **proved/agent**.

After the circuit expansion above, each path branch of a primitive residual
has its incidences arranged along the two strict chains (5).  A contour row
with several path branches may be split into its branches and a tree of
pairwise root-identification equations; these added equations again have unit
pivots.  Thus the failure of all incidences of an unsplit contour row to lie in
one chain is not an obstruction to using prefix order.

## Chord-or-crown lemma

Recall the elementary consequence of the Jans--Roiter criterion: if `P` has
no closed chain, the poset `x/P` contains no full crown with at least six
vertices.  Here a full crown is a cyclic sequence

```text
l_1, l_2, ..., l_2s, l_1,       s >= 3,                    (6)
```

whose consecutive terms are alternately less and greater, and whose
nonconsecutive terms are incomparable.

Consider any cyclic sequence (6) in `x/P` in which consecutive terms are
comparable.  If consecutive labels are distinct, then one of the following
must occur:

1. two successive inequalities point in the same direction, in which case
   transitivity gives a comparison chord `l_i`--`l_(i+2)`;
2. all inequalities alternate but some nonconsecutive terms are comparable,
   again giving a comparison chord;
3. the sequence is a full crown.

The third case is impossible for `2s >= 6`.  Hence every strict comparable
cycle of length at least six has a comparison chord.  A four-cycle is the
only strict chordless exception; as already recorded, its bipartite
orientation is the affine square and must either be reduced by its filling
datum or excluded by a cleaving test.

Evidence status: **proved/agent**.

Combining this with the circuit lemma gives a rigorous matrix move whenever a
comparison chord is represented by an inserted factorization gate: insertion
adds a unit block, and pivoting that block cuts the longer cycle.  Iterating
contracts every strict cycle transported into one one-sided factorization
poset, except for affine squares.

## Power folds

The exact nonlinear correction at a folded loop is also uniform.  In the
truncated polynomial ring `k[t]/(t^N)`, suppose

```text
f(t) = a t^q (1+h(t)),        a != 0, h in t k[t]/(t^N).     (7)
```

If `q` is invertible in `k`, choose `b^q=a` and the truncated binomial root
`g(t)=(1+h(t))^(1/q)`.  The coordinate

```text
u = b t g(t)                                                   (8)
```

has nonzero linear term and hence is a new radical generator, and (7) becomes
`f(t)=u^q`.  Conversely, if `char(k)` divides `q`, the coefficient of
`t^(q+1)` cannot be changed by a target coordinate `t -> ct(1+dt+...)`:
its variation is multiplied by `q`.  A source-coordinate change begins in
degree `2q` and also cannot alter that first resonant coefficient.

Thus the integer `q` in a folded Fox block is exactly the derivative of a
one-variable power map.  This recovers the bicycle root correction without
any binomial case analysis.  Once the transport lemma identifies an
unanchored fold with a bicycle, the previously proved higher-bicycle result
excludes `q >= 3`; the surviving order-two fold is removable exactly away
from characteristic two.

Evidence status: **proved/agent**.

## Remaining transport lemma

The lemmas above complete the formal circuit, strict-cycle, and nonlinear
power parts.  The remaining representation-theoretic assertion is now:

> **Transport lemma (target).**  After splitting primitive residuals into
> path circuits and contracting their unit gates, the two uniserial context
> flags at every correction column can be transported consistently into a
> one-sided factorization poset.  Failure of such transport either gives a
> cleaving affine square or identifies both the left and right flags around a
> closed oriented walk.  In the latter case the reduced block is the power
> fold of a bicycle.

Once transport is available, the chord-or-crown lemma eliminates every strict
cycle, equal-label cycles give signed links or power folds, and the
signed-incidence Smith lemma finishes over `k[1/2]`.

The unresolved point is not formal Fox calculus.  It is proving that changing
from a right-factor flag to a left-factor flag cannot branch: a branching
change must be converted into a cleaving representation-infinite diagram.
This is the conceptual replacement required for Roiter's transit lemma and
the BGRS local contour list.

## Canonical implications

- Preferred-factorization collapse is an exact unit stabilization, not a
  heuristic quotient of the bar complex.
- Stable paths and minimal ray-zero paths supply strict prefix and suffix
  chains automatically.
- All strict transported cycles of length at least six reduce by a chord or
  contradict the Jans--Roiter criterion; only the affine square remains.
- The entire unresolved local geometry is the change of side between the two
  uniserial context flags.  A nonbranching return is a one-variable power
  fold, already understood algebraically.
