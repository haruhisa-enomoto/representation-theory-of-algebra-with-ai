# A Heller-style relation twist preserves the negative atom's recurrence

Date: 2026-08-11T22:07:11+09:00
Agent: codex

## Motivation

The construction in Chen--Liu--Lu--Zhang, arXiv:2608.09777v1, changes a
Heller comparison by a square-zero almost-vanishing natural transformation.
It preserves the additive category, suspension, and local exact triangles,
while changing the coherence needed for the octahedral axiom.  The closest
Cartan-determinant analogue would preserve a negative Cartan matrix while
changing the relation data responsible for an infinite relative resolution.

The existing three-Kronecker orientation atom supplies an exact finite test.
Its five-simple endomorphism algebra has dimension 31 and Cartan determinant
`-1`, but its first simple satisfies

```text
Omega^4(S) ~= Omega^2(S) direct-sum Omega^2(S).
```

Its presentation has seven nonmonomial closing relations.  Independently
deleting the second term of each relation gives a binary deformation cube
that leaves the quiver and leading monomial constraints fixed.

## Exact computation

Over `GF(2)`, QPA verified all `2^7=128` cells.  Every cell has dimension 31,
the original Cartan matrix, and determinant `-1`.  More strongly, every cell
has exactly the same syzygy dimension vectors and the same doubling
isomorphism

```text
dimvec Omega^2(S)=(6,2,2,2,4),
Omega^4(S) ~= Omega^2(S)^2.
```

Since `Omega^2(S)` is nonzero and nonprojective, this certifies infinite
projective dimension in every cell.  The exact scope, presentation,
certificate, and regeneration command are in the
[`computation record`](../../../results/cartan-determinant-counterexample/three-kronecker-atom-relation-deformations-gf2.md).

## Theoretical conclusion

The literal coefficient-switching transfer does not work.  In this atom the
Cartan sign and the syzygy-growth mechanism are not separated by the seven
closing coefficients: the entire flat binary family retains the same
nonnegative transition recurrence.  This is a concrete instance of a broader
"defect conservation" observed in the partial-generator compiler: changing
low-order coherence tends to move or preserve the return cycle rather than
make it contractible.

For the Cartan campaign, a genuine analogue of the 2608.09777 mechanism must
therefore modify the leading approximation cone or its support graph while
leaving the Hom/Cartan matrix fixed.  Lower-term relation switching inside a
fixed Gröbner stratum is too weak for this atom.

## Relation to other repository conjectures

The closest conceptual target is instead the Periodicity Conjecture.  Its
remaining obstruction is already a coherence defect: a twisted bimodule
period

```text
Omega^n_(A^e)(A) ~= _1 A_phi
```

fixes the simple objects, while the outer automorphism `phi` records the
failure of their periodicity operators to assemble into an untwisted natural
period.  The paper's `1+Delta` is exactly the model of a localized unipotent
monodromy.  To refute Periodicity by this idea over characteristic zero, one
would need to realize such a unipotent transformation as the actual
bimodule-syzygy twist of an ordinary finite-dimensional algebra and prove its
outer class has infinite order.  The paper does not supply that realization:
its chosen distinguished triangles fail `TR4`, whereas stable module
categories of self-injective algebras are triangulated.

The Extension and tau-Hochschild conjectures are weaker matches.  In the
paper's verified module package the marked object is Ext-one-rigid but
two-periodic, and the named modules have no Peirce-Hom gaps.  Consequently the
package itself supplies neither a simple with bounded nonzero self-Ext nor an
infinite Ext pair invisible to the relevant Peirce component.  Any transfer
would need a new ordinary algebra whose associative or `A_infinity`
multiplication changes the resolution tail; the Heller twist alone leaves
ordinary Ext unchanged.

## Canonical implications

- Close the seven-coefficient deformation cube of the negative
  three-Kronecker atom: all 128 `GF(2)` cells have infinite global dimension
  by the same exact syzygy-doubling certificate.
- Do not treat the Heller twist itself as an ordinary-algebra construction.
  Its useful transferable datum is localized unipotent monodromy; the missing
  step is an associative, octahedrally coherent realization.
