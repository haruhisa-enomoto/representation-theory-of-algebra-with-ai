# Prüfer modules and formal families without repeated wide factors

Date: 2026-12-22T04:38:57+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over an arbitrary field k. Fix a nonzero
finite module M which is multiplicity-free in a wide
subcategory W of mod A. In particular M can be the sum
of **any finite semibrick**. We classify Prüfer modules P
with a chosen locally nilpotent surjection u and kernel
isomorphic to M, and hence all formal one-parameter families
with special fiber M. We do not mark the isomorphism with M.
For the meaning of Prüfer see [Claim 203](2026-12-22-042620-a-curve-of-full-exact-embeddings-and-pruefer-modules-of-finite-bricks.md).

## A description by flags

Choose Y in W, with an increasing filtration in W

    … ⊆ Y_j ⊆ Y_{j+1} ⊆ …      (j∈ℤ),
    Y_j=0 for j≪0,    Y_j=Y for j≫0,    ⊕_j Y_{j+1}/Y_j ≅ M.

Then

    P = ⊕_j Y/Y_j,     u : Y/Y_j ↠ Y/Y_{j+1}                    (1)

is such a pair. **Every pair occurs this way.** Up to
isomorphism of Y one can translate the filtration indices
independently on each indecomposable summand of Y, and
these are the only identifications of pairs. In particular
the tower and the corresponding adic limit take the forms

    ker uⁿ ≅ ⊕_j Y_{j+n}/Y_j,          lim (ker uⁿ,u) ≅ ∏_j Y_j.

The adic limit in this formula is taken in all A-modules.
Equivalently, every k[[t]]-free formal family of finite
rank with special fiber M is isomorphic to the family

    Σ_j tʲ Y_j[[t]]  ⊂  Y((t)),

i.e. the lattice of series whose jth coefficient belongs
to Y_j. We use k[[t]]-linear isomorphisms compatible with
the A-action.

Only **finitely many finite bricks** are needed for all
these descriptions together at a given M. All P and their
finite stages are sums of them, and the adic modules are
products of them. Every P contains an infinite direct sum
of a fixed nonzero Y and only a finite correction, with Y
itself a sum of a semibrick. For each pair, eventually

    ker u^{n+1} ≅ ker uⁿ ⊕ Y.

The Y that occur are exactly the degeneration predecessors
of M in the Riedtmann–Zwara order. Their flags, including
the partitions giving the intervening degenerations, are
described in the [degeneration flag theorem](2026-12-22-043752-multiplicity-free-objects-in-wide-subcategories-and-degeneration-flags.md).
Compare [Ringel, §4](https://arxiv.org/abs/0705.3905v1),
where the existence of a suitable Prüfer module detects a
given degeneration. The assertion here controls **all**
Prüfer modules for this class of special fibers.

## Proof

For every u the kernels U_n=ker uⁿ lie in W by extension
closure. Each U_n is free over k[t]/tⁿ for t acting by u,
since U_n→U_{n−1} is onto with kernel M. The inverse limit
over these maps is a finite free lattice with special fiber
M. Conversely take the successive reductions of any such
lattice L and form the direct limit with transition maps
multiplication by t. This is L[1/t]/L with the required
shift. These operations are mutually inverse on isomorphism
classes since the reductions record both the inclusions and
the shift.

By [Claims 9 and 11](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md)
W is equivalent to the finite modules of a finite-dimensional
basic E-finite algebra C over k. We can perform the two
constructions entirely in the reductions using the exact
equivalence. Indeed it preserves the kernels and transition
maps and hence freeness over the truncated base with the
new rank given by the dimension of the corresponding special
fiber. An isomorphism obtained at all levels, compatible
with the maps, transports back. Thus it suffices to work
in W=mod C. We keep the same notation in this proof.

### The generic fiber

For K=k((t)), every finite division k-algebra D stays
division after extension, by taking leading coefficients in
D((t)). In particular C_K is still basic with the same
simple types. All finite bricks over C_K are scalar extensions
of bricks over C. For this last fact apply the [base change
argument](2026-11-22-091644-audit-of-the-arbitrary-field-equivalences-and-the-rank-three-reductions.md#3-rank-two-and-the-exchange-walls)
for a rational function field verbatim with Laurent series
on the surjectivity side. To spell it out, E-finiteness
ascends by Claim 10 since the simple centers remain fields.
Every brick over K is therefore the
[DIJ quotient](2026-11-22-125001-single-brick-dij-bijection-grothendieck-cancellativity-and-algebra-operations.md)
of an indecomposable τ-rigid module. Its minimal projective
presentation has the class of a two-term presilting object
over k by E-finiteness and equality of the projective bases.
Base change gives the same presentation up to isomorphism
by uniqueness in that class. Degree-zero cohomology and the
DIJ quotient commute with this base change, as the residue
division ring of an indecomposable endomorphism ring remains
division and thus the radical extends to the radical. This
proves the required descent.

Let e_i be the primitive idempotents of C. The ranks of e_i L
are the k-dimensions of e_i M. These are zero or the
dimensions of the corresponding simple division rings.
Consequently L[1/t] has multiplicity-free composition class
over C_K. Each of its indecomposable summands is a brick
by the image and kernel argument of the flag theorem. Hence

    L[1/t] ≅ Y((t))

for some multiplicity-free Y∈mod C.

### The lattice has a grading

Place L in Y((t)) by this isomorphism, between
tᵇY[[t]] and tᵃY[[t]] with a<b. Modulo the smaller lattice
it is a shift-stable subobject of Y^{b−a}. The
[shift lemma](2026-12-22-043752-multiplicity-free-objects-in-wide-subcategories-and-degeneration-flags.md) says precisely that it is
graded, with nested coefficient subobjects Y_j. This proves
the lattice formula. Reduction modulo t gives the associated
graded M, and passage to the quotient by L gives (1).
Truncating gives the indicated U_n. The inverse limit is
the product of the coefficient modules, also in mod A after
passing to all modules. For the latter assertion the formula
uses the inverse limit of the transported, finite direct-sum
description of L/tⁿL. In each fixed coordinate j the
reductions are Y_j/Y_{j−n}, eventually Y_j, and the maps
are the coordinate projections. No assertion about an
equivalence on arbitrary products is needed.

The indecomposable summands of Y have disjoint simple
supports, with zero cross Hom, and every subobject splits
along them. The latter follows from uniqueness by support.
The generic isomorphism type determines the summands over k.
Indeed a nonzero map between the summands exists over k
by base change of finite-module Hom. It becomes an
isomorphism over K as
it is between isomorphic bricks there. Any generic
automorphism on one summand is a Laurent series over its
division ring, hence a power of t times a unit series. A
unit series preserves every flag lattice on that summand
since each automorphism preserves every subobject by
support. This proves the assertion about identifications.

Finally only finitely many bricks of bounded dimension exist
over C by Claim 10 (also clear over finite k). This applies
to every indecomposable summand of every subquotient in
the description, because the W-class of Y is fixed. For
n greater than the width of the flag, increasing n by one
adds exactly one Y to the finite sum for U_n. This proves
all finiteness assertions.

In particular, over an arbitrary A, E-finiteness is
equivalent to the exhaustiveness of (1) for all sums of
finite semibricks. If E-finiteness fails, [Claim 203](2026-12-22-042620-a-curve-of-full-exact-embeddings-and-pruefer-modules-of-finite-bricks.md)
gives a counterexample with a single brick as basis, even
requiring the Prüfer module to be indecomposable. Allowing
repeated W-factors without further hypotheses would lose
the multiplicity-free generic fiber argument.
