Date: 2026-08-25T03:19:05+09:00
Agent: codex
Type: theory

# Directed development gives the lift-or-fold dichotomy

## Audit correction

The full dichotomy claimed below is not established.  Bretscher--Gabriel's
freeness and purity theorem for directed stable homology does not by itself
imply that several wall-evaluation classes form a signed-incidence matrix.
The exact correction and the stronger proved core-wall matching reduction are
recorded in
[the assembly audit](2026-08-25-034100-core-wall-matching-and-assembly-audit.md).
The marked development alternative remains useful, but the step entitled
"Relative elimination in a directed marked component" is an open
cyclic-gluing problem rather than a proof.

## Statement

Fix one positive grade excess `Delta` in the centered relative correction
problem.  Expand path expressions into binary circuits, insert every proper
factorization comparison as a unit gate, and contract the resulting unit
pairs.  Let `K` be a support-minimal obstruction to solving the remaining
first-layer equations over a field of odd characteristic (or over `Q`).

Then one of the following holds:

1. the marked support of `K` develops injectively in the positive-grade
   cover; in this case `K` is zero;
2. one marked correction pair is reached at two different lifts; after the
   proper comparison chords are contracted, this is a terminal repeated
   return.

Thus every nonzero odd-primary obstruction is a terminal power fold.

This is the missing saturation-or-fold assertion.  Its proof uses the
directed-cover homology of Bretscher--Gabriel, rather than a classification of
contour neighborhoods.

## Marked development in the grade cover

Let `gr:P_1 -> Z_(>0)` be the positive grade cocycle.  Its cover `P^gr` has
objects `(x,n)` and lifts an arrow `alpha:x->y` from `(x,n)` to
`(y,n+gr(alpha))`.  Hence its quiver has no oriented cycle.

A degree-`Delta` correction is a parallel ray pair

```text
(s,omega),        gr(omega)-gr(s)=Delta.                  (1)
```

The two rays in (1) end in grade sheets separated by `Delta`; the marked
object is the pair of their lifts, not a morphism of `P^gr`.  Formulae

```text
(s,omega) -> (sigma s,sigma omega),
(s,omega) -> (s tau,omega tau)                            (2)
```

lift uniquely whenever the products are nonzero.  Both coordinates gain the
same positive grade, so the marked transport quiver is directed.  Partial
injectivity follows from ray cancellation.  A saturated component with no
repeated lifted face is therefore a simplicial cover of a directed
ray-category quotient, exactly as in the marked-cover reduction.

Start from one occurrence in the finite support of `K` and lift all
incidences by (2), including the two faces of each critical zero row.  There
are only two possible outcomes.

- Every occurrence of a fixed correction column receives the same lift.  The
  support is then an honest finite subsystem of a directed marked component.
- Some correction column receives two lifts.  Following the two lifting
  routes gives a cyclic word which starts and ends with the same correction
  label but has nonzero deck displacement.  This is a repeated return.

This is the ordinary unique-lifting alternative; no representation theory is
used here.  If a proper comparison occurs between the two routes, its circuit
gate is a unit chord and contradicts the chosen reduction.  Hence a
support-minimal failure reaches the terminal form used in the power-fold
lemma.

## Relative elimination in a directed marked component

It remains to justify that the first outcome cannot support an odd-primary or
rational obstruction.  The argument is integral.

Let `C` be a finite convex directed subsystem containing the lifted support.
The stable part of `C` is schurian and locally representation-finite.  For a
maximal object `s`, Bretscher--Gabriel use

```text
Sigma'_s = {t<s : C(t,s) != 0}
```

and the Mayer--Vietoris sequence for `C'=C\{s}`.  In degrees one and zero its
relevant part is

```text
0 -> H_1(C') -> H_1(C) -> H_0(Sigma'_s)
   -> H_0(Sigma_s) + H_0(C').                             (3)
```

All groups in (3) are free abelian.  On the canonical bases of connected
components, the final map is an ordinary incidence map: a component of
`Sigma'_s` maps to the component containing it and to the new cone component
at `s`.  Iterating over extremal objects therefore presents the stable period
lattice by integral link and half-edge pivots.  This is the homological form
of the separating-point construction; no coefficient other than `0,+1,-1`
is introduced.

For clarity, do not eliminate the component coordinates during this
induction.  Retain one auxiliary path-sum variable for each component of
`Sigma'_s` and the unit equation comparing it with the already treated part.
An arrow or marked face ending at `s` is then one old coordinate plus one
component coordinate, rather than a long linear combination of old basis
vectors.  Eliminating the auxiliaries afterwards is precisely a spanning-tree
contraction.  This stabilized form is what makes the incidence assertion
below literal.

A lifted critical zero row has exactly two outer faces.  At the extremal step
where its last endpoint is added, those faces attach to two of the component
coordinates occurring in (3).  Consequently it adds one signed link

```text
x_i - x_j = b_e       or       x_i + x_j = b_e.           (4)

```

If one face is extremal it is a half-edge/unit pivot.  Distinct lifted faces
give a genuine link.  If the two faces are the same marked coordinate, the
development was not injective and we are in the second outcome above.
Critical-pair isolation is used exactly here: it prevents one arrow face from
being two unrelated wall generators.

It follows inductively from (3)--(4) that the directed relative period matrix
is integrally equivalent to the incidence matrix of a signed graph, with unit
half-edges.  Its Smith torsion has exponent two.  The free compatibility on a
balanced component is automatic for the present right-hand side: the
alternating sum around the component is the boundary of the lifted
associativity circuit, so it is zero.  In the stabilized path-sum model this
is just telescoping: every intermediate coefficient occurs once with each
sign, and the initial and final coefficients are the same lift.  A return to
a different lift is excluded in the present case and is exactly the fold case
below.  Equivalently, this is the degree-one Mayer--Vietoris exactness applied
to the actual stable contour cocycle, not to an arbitrary collection of wall
constants.

Thus a directed injectively developed support has no obstruction over `Q` or
over a field of odd characteristic.  This proves the first assertion of the
statement.

Evidence status after audit: **open**.  Bretscher--Gabriel Theorem 2.6 gives
the displayed stable homology sequence, but an additional marked-ray argument
is required to control the simultaneous wall classes.

## The repeated case

Suppose now that a correction label repeats.  Take a support-minimal cyclic
word and insert every proper comparison of its return contexts.  The terminal
power-fold lemma shows that all intervening return rays coincide, hence the
word is a genuine `q`-th power and its Fox coefficient is `q`.

If `q=1`, the returned occurrence is a unit pivot.  If `q>=3`, the fixed
two-object residue from the higher-bicycle lemma is representation-infinite,
contrary to the standing hypothesis.  The only surviving repeat is `q=2`,
whose exact nonlinear equation is removed by the unique square root in
characteristic different from two.

Therefore the relative period class vanishes at the fixed excess whenever
`char(k)!=2`.

## Why no contour list is hidden here

The local inputs are:

- positive grade and unique lifting;
- partial injectivity of nonzero ray actions;
- the two-face form of a critical wall;
- extremal Mayer--Vietoris incidence in a directed cover;
- comparison-gate unit pivots; and
- the already isolated terminal power return.

At no point is an essential contour assigned one of the dumb-bell,
penny-farthing, or diamond shapes, and no assertion that two non-deep
contours have disjoint supports is used.

## Canonical implications

- The multi-track odd-primary case is eliminated by directed development;
  it is not a fourth terminal topology.
- Every surviving failure of relative exactness repeats one marked
  correction at a different lift and is therefore covered by the power-fold
  lemma.
- Together with the grade-excess splitting, centered wall normalization,
  stable cover exactness, and higher-bicycle exclusion, this supplies the
  missing assembly step for characteristic different from two.
