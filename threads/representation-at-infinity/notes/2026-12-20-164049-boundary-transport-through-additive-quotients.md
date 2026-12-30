# Boundary transport through additive quotients

Date: 2026-12-20T16:40:49+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A and B be finite-dimensional algebras, possibly over different
fields. For finite modules U,V let [U],[V] be the ideals of maps
factoring through their additive closures. Suppose given an
additive equivalence

    E : (mod A)/[U] → (mod B)/[V].                                    (1)

Use [the Hom profiles and translation](./2026-12-20-145434-translation-on-limits-of-hom-dimensions.md)
and [the abelian categories of tests](./2026-12-20-152504-full-exact-embeddings-and-the-size-of-endomorphism-rings.md).
Write F_A for the coherent covariant tests, D_h for their quotient
by the zero tests at h, and

    F_A^U = {G∈F_A : G(U)=0},       D_h^U = F_A^U / (F_A^U∩N_h).

All dimensions are over the field on the relevant side.

**Theorem.** Equivalence (1) gives a continuous linear isomorphism
J on the cones over the closed convex hulls of the two boundaries.
It carries indecomposable boundary rays onto indecomposable boundary
rays and satisfies JT_A=T_B J. Writing c(h)=(Jh)(B) and j(h)=Jh/c(h)
gives a homeomorphism conjugating projective translation and

    a_B(jh) = a_A(h) c(t_A h) / c(h),                                 (2)

where a is the dimension change. In particular the exponential
rates at infinity agree. For a k-linear equivalence over the same
field, j and its inverse are Lipschitz for the uniform distances
sup_{M≠0}|h(M)−g(M)|/|M|.

For every h in the closed convex hull of the boundary there is
an exact equivalence D_h^U≃D_{j(h)}^V respecting sizes up to
the factor 1/c(h). Both sides embed fully faithfully and exactly
in the corresponding D, with image closed under subquotients.
Every object has a finite filtration by this image. Consequently
the ordered Grothendieck groups of the full categories, including
their size maps up to scale, correspond. Their simples and
endomorphism division rings correspond as well. The image need
not be closed under extensions.

This includes stable equivalences and ordinary AR translation,
by taking the usual stable-to-costable equivalence
τ:(mod A)/[A]→(mod A)/[D_k A]. For background on the special
case of stable equivalence and the finite exceptions in commuting
with translation, see [Auslander–Reiten–Smalø, Chapter X](https://doi.org/10.1017/CBO9780511623608.011)
and [Chen et al.](https://arxiv.org/abs/1706.08301v1),
arxiv-source.tex lines 945–952, 982–1014, citing Auslander–Reiten.
We give the proof for (1) directly. It does not require an additive
lift between module categories.

## 1. Replacing tests by tests on the quotient

The category F_A^U is Serre. It is the category of finitely
presented covariant additive functors on (mod A)/[U] with values
in abelian groups. Indeed a quotient representable is coherent
before passage to the quotient, using a left add U approximation
built from a basis of Hom(M,U). Conversely the final representable
in a presentation of a functor vanishing on U maps onto it through
the quotient representable. In the original presentation the
relations from the preceding representable still generate the
kernel there, and factor through its quotient representable.
Scalar actions on values of additive functors are recovered
from scalar endomorphisms of their arguments. Thus (1) identifies
the two Serre subcategories even for an additive equivalence.

Every G in F_A admits a finite filtration with factors in F_A^U
or simple functors supported on indecomposable summands of U.
We include a size bound useful later. Write B_M=Hom(M,−).
For a presentation

    B_M → B_N → G → 0

put s=|M|+|N|. The factors of the first kind can be taken with
the sum of their presentation sizes at most C_U s, for a constant
also allowed to depend on the algebra.

Indeed take a map B_P→G with P in add U inducing a projective
cover at U over End(U). Such maps lift by Yoneda on each summand
and |P|=O_U(s) since dim G(U)≤|U||N|. Its cokernel vanishes on U
and has relations from B_{M⊕P}. Its kernel K is contained in
rad B_P. This follows by evaluation at U and minimality of the
cover: a nonradical component on any indecomposable input could
only occur at a summand of P. The image of B_P modulo the image
of rad B_P is therefore a sum of the indicated simple functors.

Continue with G'=rad B_P/K. At U its value is the radical of
the previous End(U)-module G(U), so there are at most the Loewy
length of End(U) many such steps, followed by a test vanishing
on U. To see the presentation bound lift B_P→G to B_N. Then K
is the projection of the kernel of B_P⊕B_M→B_N using this lift
and the original relations. This kernel is representable by
the cokernel of the corresponding module map, of size ≤|P|+|M|.
The radical of B_P is the image from B_R for a sum of left
almost split maps P→R, with |R|=O_U(|P|) since the indecomposable
types are fixed. Lift the representable generating K to B_R
by projectivity. Its relations together with B_{coker(P→R)}
give a presentation of G' of size O_U(s). This proves the
bound by the fixed number of iterations. The case U=0 is
immediate.

## 2. The cone and its categorical information

Indecomposables outside add U remain indecomposable and distinct
in the quotient, since its ideal on each such object is radical.
They give all indecomposables there by direct sum decomposition.
For each such X use the representative EX without summands in
add V. Put

    d_X = dim(End(X)/rad),           r_X = d_{EX}/d_X.

The residue division rings are identified as abstract rings.
For G in F_A^U and its transport G' the equality

    dim G'(EX) = r_X dim G(X)                                        (3)

follows by composition length over the corresponding local
endomorphism rings in the quotients. In the k-linear case r_X=1.

Now send H_X=hom(−,X) to H_{EX}/r_X. Every output coordinate
is given by a finite linear combination of input coordinates:
filter the test on the output side as in §1, discard the simples
at add V which evaluate to zero, transport the other factors
back and use (3). The same construction gives the inverse and
their composite is the identity on these finite rays. The
mass |EX|/(r_X |X|) is bounded above, and bounded away from zero
by the inverse. Hence these continuous linear formulas extend
to the asserted cone isomorphism by closure, additivity and
the bijection of escaping families. They also work on cones
generated by finite modules having no deleted summands.
They give precisely the correspondence of sizes on F_A^U
and F_B^V. This proves the equivalence on the two indicated
test quotients.

The inclusion D_h^U→D_h is full by the roof description of
morphisms in a Serre quotient: subobjects of the source and
quotients of the target remain in F_A^U. It is faithful, exact
and closed under subquotients since subobjects in a Serre
quotient lift to subobjects. The filtration in §1 descends
to one with all terms in this image, since finite-support
tests have size zero throughout the cone on the boundary.
The ordered K₀ isomorphism follows by sending an object to
the sum of its filtration factors. Two filtrations have common
refinements by subquotients, so the sum in the smaller category
is independent of the filtration, and concatenating filtrations
gives additivity. Positivity works in both directions. Simple
objects are exactly the same up to isomorphism by the filtration
and closure under subquotients.

## 3. Detecting translation in the additive quotient

Away from finitely many indecomposables X, the almost split
sequence ending in X exists and all its terms avoid add U as
summands. Indeed exclude the projectives, the summands of U,
their possible inverse translates and the targets of irreducibles
out of these summands, of which there are only finitely many by
left almost split maps. In the quotient category C write
C(−,Z) for a contravariant representable. The beginning of a
minimal projective resolution of the simple at X is

    C(−,τX) → C(−,E_X) → C(−,X) → S_X → 0,

where E_X is the almost split middle term. Exactness at the
middle follows since a composite factoring through add U can
be subtracted using a lift from that object to E_X by right
almost splitness. The remaining composite vanishes before
passage to the quotient. The right almost split map stays
minimal: an endomorphism fixing it modulo [U] can be corrected
by a map factoring through U by the same lifting, and the
correction is radical. The leftmost map is nonzero since its
irreducible components cannot factor through add U, and the
source is indecomposable. Hence it gives a minimal cover of
the kernel. This identifies τX using just C. One can work in
the category of all additive functors for this argument.

Apply the same reasoning on the other side and discard the
finitely many further exceptions. It follows that E(τX)≅τ(EX)
on the remaining indecomposables. Residue dimensions on each
side are unchanged by τ from the stable-to-costable equivalence,
so r_{τX}=r_X there. Passage to escaping limits proves JT_A=T_B J
and then (2). Both c and its reciprocal are bounded by compactness,
so iterated dimension changes agree up to uniform constant factors.
This also proves the assertions when E itself is τ, with J=T_A
and j=t_A by the finite formulas.

## 4. Uniform estimates in the k-linear case

For any test presented with size s its values on two profiles
differ by at most 2s times their uniform distance, using the
three representables including the module cokernel. For a test
vanishing on V, a presentation by quotient representables of
size s on the B side transports to one of size O(s) on the A
side. Indeed the inverse dimension bound in §2 is linear when
r_X=1, discarding any summands in add V first. Returning to
ordinary representables costs only another constant factor:
for the final representable impose also the relations from
a left add U approximation, of size O_U(s), and lift the given
relation map using representatives of the morphisms in the
quotient. Apply these observations to the filtration in §1
of the output representable B_M. The sum of presentation sizes
on the input side is O(|M|), proving the uniform bound for J.
The same holds for its inverse. Mass is evaluation on a single
fixed test and is bounded away from zero, so normalization
retains Lipschitz continuity.
