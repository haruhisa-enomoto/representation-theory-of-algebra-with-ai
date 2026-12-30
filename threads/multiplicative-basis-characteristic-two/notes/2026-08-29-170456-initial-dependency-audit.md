# Initial dependency audit for the characteristic-two theorem

Date: 2026-08-29T17:04:56+09:00
Agent: Codex
Status: dependency audit; no new mathematical theorem asserted

## Question

Which parts of the completed characteristic-two proof remain admissible after
replacing its external-foundation policy by the present campaign mandate?
In particular, separate:

1. the normed multiplicative basis of the given representation-finite
   algebra;
2. associativity and the normed basis for every abstract marked support;
3. representation-finiteness of every marked support; and
4. mesh standardness and form classification.

The sources audited were Claims 1 and 27--31 and their proof notes in
`normalization-form-refactor`, Claims 1--11 and the mesh--ray proof notes in
`multiplicative-basis-away-from-two`, and the failed common-socle toggle
record.  The completed refactor remains a regression source rather than
inherited evidence.

## 1. Admissible characteristic-free backbone

The following packages in `multiplicative-basis-away-from-two` are
characteristic-independent at the scopes needed here:

- Claim 1: endpoint-uniserial ray calculus and radical-layer bases;
- Claim 2: explicit thin representation-infinite sources and Hom
  retractions;
- Claim 3: a presentation detecting zero ray paths and deep contours;
- Claims 4--5: honest ray-quotient induction, mildness, and weak-zigzag
  finiteness;
- the carrier-classification part of Claim 6, including completed folds,
  bridge paths, clean diamonds, and the exact finite certificates;
- Claim 7: abelian-valued contour exactness;
- Claim 10: matrix-unit transport; and
- Claim 11: the finite radical-layer, layered-mesh, and Auslander-realization
  proof of mesh--ray comparison.

Claim 6's simultaneous correction uses `2≠0`, but its classification and
compatibility analysis before that calculation do not.  In a
characteristic-two minimal-counterexample argument, its ray-quotient use must
be attached to simultaneous induction on the full form theorem: the inductive
hypothesis supplies representation-finiteness of the empty form of every
proper ray quotient.  This scope condition must be explicit in the final
assembly.

The newer Claim 11 removes the Bretscher--Gabriel stable-path grade lemma used
by the old characteristic-two Claim 30.  It uses finite layered mesh lifts and
the accepted Iyama machinery, with no covering theory.

## 2. The given algebra and arbitrary-subset associativity

Once the carrier selector and full isolation of a critical completed fold are
available, the remaining characteristic-two argument is short and
admissible:

1. The exact fold gauge has the sole nonunit coefficient `2`.  In
   characteristic two its residue is therefore zero or one after diagonal
   rescaling.
2. A triangular change moves the nonzero cubic residue to the marked seam.
   The seam rewrite inserts one loop, strictly raises radical degree, and
   terminates by nilpotence.
3. Protected-loop contour exactness removes the remaining scalar twist and
   gives `A≅kP_Y`; hence the given algebra has the required normed basis.
4. The marked-seam maps are radial Hochschild `2`-cocycles.  Full isolation
   kills all self- and cross-nestings, so the elementary orthogonal-deformation
   lemma proves associativity, ray preservation, and radical-layer
   compatibility for every subset at once.

Neither Gabriel openness nor a representation-finiteness assertion for the
abstract marked forms enters these four steps.

The old proof of full fold isolation has three finite obstruction types.  Two
are already excluded by exact representation-variety dimension estimates and
split-Hom retractions.  The remaining external-loop obstruction produces the
fixed 12-dimensional algebra

```text
el=r²,
le=lre=lr²=r²e=r³=dlr²=0.
```

The old certificate constructs a 30-dimensional indecomposable and invokes
Bongartz's missing-length theorem to infer representation-infinite type.  That
last inference is outside the present foundation ceiling.  It is the only
identified inadmissible input in the proof of the given-algebra basis and the
orthogonal marked multiplication.

The preferred repair is an exact all-field representation-infinite
certificate for this one algebra: an explicit parameter family, a protected
acyclic source with a nonpositive integral Tits vector, or another elementary
split-Hom obstruction.  The existing human last-entrance and factor-closure
reduction may then remain unchanged.

## 3. Representation-finiteness of every marked support

The old Claim 30 first proves that the standard form `kP` is
representation-finite.  Its Bretscher--Gabriel grade input is replaceable by
the newer Claim 11 finite layered-mesh argument, and its remaining realization
step is permitted Iyama tau-category theory.  Thus the standard fibre has an
admissible proof once the given algebra has its normed marked basis.

The next old step places all marked multiplications in one affine family and
uses Gabriel openness plus coordinate-torus density.  This is now excluded.
No admissible proof currently shows that every `kP_Y` is
representation-finite.

The strongest economical replacement candidate is a one-fold comparison.
After moving a mark from the seam to the cubic return, two adjacent forms have
a common quotient by the private socle line `kr³`.  A natural comparison of
the relevant `Ext¹(-,S)` functors would give an additive bijection on module
isomorphism classes and preserve indecomposability; finite type would then
propagate from the original form through the finite symmetric difference of
supports.

The previous implementation of this idea is not a proof.  Its asserted
equality of two presentation-kernel components is false: the two relations
differ by the nonzero element `r³`.  The common quotient, private-socle
statement, extension-orbit strategy, invariant, and Morita transport survive.
A repair must construct the projective factorizations or the specialized
`Ext¹` comparison directly; it may not reuse the false kernel equality or
import Bautista--Salmerón's general theorem as a black box.

A second possible route is to extend each fold toggle across a finite
tau-category and use Iyama realization.  Earlier AR-necklace computations do
not establish the required projective-corner comparison and use excluded
covering/classification input, so this route currently has a larger proof
burden than the direct common-socle comparison.

## 4. Standardness and classification

Once every marked support is representation-finite:

- the empty support is `kP`, and Claim 11 gives familiar mesh standardness;
- the zero/nonzero seam products recover `Y` intrinsically;
- relative uniqueness and `Aut(P)`-orbit descent are formal from the normed
  multiplication tables; and
- Claim 10 supplies the nonbasic Morita transport.

The converse assertion that a nonempty support is not mesh-standard must be
spelled out in the final proof.  It should follow by restricting a hypothetical
mesh equivalence to projectives and comparing the resulting projective corner
with the empty ray algebra, but this exact argument has not yet been admitted
as a theorem in the new thread.

## 5. Present dependency spine

```text
characteristic-free endpoint, zero-path, quotient, and carrier theory
  -> binary fold residue for the given algebra
  -> full fold isolation
  -> terminating marked normal form and protected scalar exactness
  -> normed basis of the given algebra
  -> orthogonal marked cocycles and associativity of every support
  -> finite layered-mesh plus Iyama realization gives finite type of kP
  -> NEW finite-type transport between adjacent marked supports
  -> intrinsic form invariant, mesh criterion, and Morita transport.
```

There are therefore two independent replacement interfaces:

1. a bounded exact certificate replacing the missing-length theorem in fold
   isolation; and
2. a conceptual all-module argument replacing Gabriel openness.

The first interface closes the primary multiplicative-basis theorem.  The
second closes the full form theorem.

## 6. Initial computational diagnostic

A disposable QPA probe reconstructed the two-object fold algebra over `GF(5)`
and its external one-point extension.  The fold algebra's AR knitting
exhausted with 18 indecomposables.  The old 30-dimensional obstruction module
was then varied in elementary transverse directions.  The first transverse
line is indecomposable only at its special point and decomposes generically;
a bounded sparse random-line search was stopped without a family.

This is diagnostic evidence only.  It shows that the old large module does
not acquire a parameter by the most naive perturbation, but it neither proves
nor refutes the existence of a different explicit family.  No finite-field
output is load-bearing.

## Canonical implications

- The primary characteristic-two normed-basis theorem is separated from the
  all-support finite-type theorem.
- The old openness argument is not part of the active route.
- The first active mathematical target is the exact representation-infinite
  certificate for the 12-dimensional external-loop obstruction.
- The next global target is a self-contained one-fold finite-type transport or
  a demonstrably simpler Iyama tau-category replacement.
