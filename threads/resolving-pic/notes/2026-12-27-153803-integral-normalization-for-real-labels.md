# Integral normalization on the two signs of real fixed labels

Date: 2026-12-27T15:38:03+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check. Uses [real signs](2026-12-27-153253-real-and-quaternionic-fixed-labels.md)
and the [prescribed-diagram construction](2026-12-27-153802-prescribing-projective-classes-and-evaluation.md).

We obtain sharp lower bounds on all determinantal valuations of the
geometric projective Cartan matrix D over ℝ. The signs are those
of the real and quaternionic fixed labels. Write e₊, e₋, e=e₊+e₋ as
in the real signs note. In particular e equals the ordinary projective
minus relative injective count and is even. Put

    a=|e|/2,          d=max(0,e₊)+max(0,e₋).

**Theorem.** The lower bounds on the Smith factors of D at 2 are
those of the following diagonal matrices, padded out by units to the
dimension of D. Superscripts are multiplicities.

    e≥0 :      0^a,    2^a,   4^{d−2a}.
    e≤0 :      0^a,    1^a,   4^d.

The meaning of lower bound is on the valuations of all determinantal
divisors. Every minor of a given size is divisible by the product
of that many smallest indicated entries, including all padding
units first. A divisor zero means vanishing. In particular the
full geometric Cartan has nullity at least a over ℚ, and at least
d+max(0,−e/2) modulo 2. The other Cartan has the same assertions
with the signs of the defects reversed.

Moreover we can replace the original pair by another pair over ℝ,
preserving the three separate count discrepancies, so that for the
projective Cartan all these bounds are attained, with exactly the
displayed Smith form even over ℤ. One can choose instead to attain
the analogous bounds for the other Cartan. The statement about
attainment is conditional only on existence of the given pair.
It does not assert existence of unequal pairs.

## The signed lattices

Use G={1,σ} for conjugation. A signed lattice here is a G-lattice
that is a summand of a permutation lattice, with a specified
decomposition into two sign parts of

    π(L)=(L/2L)^σ / (1+σ)(L/2L).

Maps are equivariant integral maps preserving these parts. Use T₊,T₋
for a trivial rank-one lattice with the specified sign and R=ℤ[G]
for an exchanged pair. Maps between the two different trivial types
are the even integers. Maps between the same trivial types are
unrestricted. Maps to R from a trivial type and vice versa are integer
multiples of the orbit-sum inclusion n and augmentation s, respectively.
The composite s n is 2. There is no sign restriction on R since π(R)=0.

Every signed lattice is a direct sum of these three types. Indeed
L⁻=ker(1+σ:L→L) equals (1−σ)L since this holds on permutation
lattices and passes to summands. Take a basis u_j of L⁻ and lift to
m_j with (1−σ)m_j=u_j. Then m_j+σm_j are independent modulo
2 in L^σ. A combination divisible there by 2 gives, on subtracting
half that invariant sum from the corresponding combination of m_j,
an element of L⁻. Its image by 1−σ is thus divisible by 2 in L⁻.
Choose a basis of L^σ beginning with lifts of these independent
residues. This is possible because elementary elimination over
𝔽₂ lifts to integral unimodular operations. Change each m_j by
an invariant to make m_j+σm_j equal to the chosen basis vector.
The m_j and the full basis of L^σ generate L and are independent,
by applying 1−σ. Replacing the matched invariant basis vectors by
σm_j gives the regular blocks. The remaining fixed basis vectors
can be changed to realize the prescribed signs, again by lifting
basis changes modulo two.

In the geometric diagram

    U −P→ X −Q→ U,             D=Q P,

the label lattice U has the signed decomposition given by its
labels. The exact group X has the signed decomposition on π(X) of
the real signs note. There are p₊,p₋,p_c copies of T₊,T₋,R in U
and r₊,r₋,r_c in X, where

    p₊−r₊=e₊,       p₋−r₋=e₋,       p_c−r_c=−e/2.

The two arrows preserve these signs by the same note. The integral
pairing identifies the group of the right class with the dual of X,
including the signs. Also the integral split presentation from the
projective and core labels onto the two exact groups together is a
signed isomorphism. Indeed the images of fixed labels lie in their
respective sign parts and the map is an isomorphism on π. Thus the
surjection from the sum of the two label lattices onto X is split
in this category too.

## The determinantal lower bounds

Work over ℤ₂, with the same notion of signs. First suppose the
composite D on each of the three multiplicity spaces over 𝔽₂ has
rank the smaller of the multiplicities of the corresponding type in
U and X. For the two fixed types the operations giving those spaces
are the two parts of π. For the exchanged type take the image of
1+σ modulo two. On a regular block the latter operation gives its
ordinary augmentation modulo two. Thus all three operations are
functorial.

We can now split off an identity diagram on the matched summands.
Take B in the source and B′ in the target having multiplicities
the smaller of the two numbers at each type, such that projection of
D|B to B′ gives an isomorphism on each multiplicity space. Use the
corresponding nonzero minors there. The resulting map is an
isomorphism of signed lattices over ℤ₂. Indeed each diagonal type
block is invertible over its local endomorphism ring ℤ₂ or ℤ₂[G],
and eliminating one such block by signed operations does not change
the other multiplicity spaces. In the middle take P(B) and the
kernel of Q followed by projection to B′. Use the corresponding
complements in the source and target. The decomposition argument
for signed lattices applies over ℤ₂ as well.

When e≥0, the residual source and target are d fixed types. The
residual middle term has d−2a fixed types and a regular blocks.
If there are fixed types in both terms, they have opposite signs
across the two terms. Therefore on the residual source the matrix
of the composite has the form

    4 A′ A + 2 B′ B,

where A has d−2a rows and B has a rows. This uses the even maps
between opposite signs and the composite s n. Its rank is at most
d−a. In a minor of size j one can use the second summand in at
most a columns, by its rank. This gives divisibility by
2^{j+max(0,j−a)}.

When e≤0 the residual source and target comprise d fixed types and
a regular blocks. The middle term has d+2a fixed types. Again any
fixed types across the arrows have opposite signs. Thus a regular
block in the source maps through its augmentation, and the matching
target block receives only orbit sums. After splitting these off as
ordinary ℤ₂-linear maps there are a zero entries. The remaining
matrix has size d+a, with the d fixed rows and d fixed columns
each multiplied by 2, so their intersections are divisible by 4.
Every minor of size j is divisible by 2^{2 max(0,j−a)}.
Together with the common identity blocks these are exactly the
claimed lower bounds.

To drop the extra rank hypothesis take the universal signed arrows
with indeterminate entries. For a fixed pair of differing signs use
twice an indeterminate, and for each other Hom space use the free
coefficients in the bases just described. Work over the polynomial
ring over ℤ₂ localized at the prime ideal generated by 2. This is
a local ring in which every nonzero element is a unit times a power
of 2. The multiplicity ranks are maximal there, since the identity
on the matched summands and zero elsewhere is an allowed
specialization. The elimination argument above works over this
ring. For the decomposition of signed summands, the basis choices
modulo two can be lifted directly over the local ring, by the unit
determinant condition. Thus the claimed divisibility holds for all
universal minors in the localization, hence coefficient by coefficient
in the polynomial ring. Specializing gives the bounds for arbitrary
signed diagrams.

## Realizing the bounds by real tests

In the lattice bases indicated above, take both arrows to be
identity maps on the matched summands. In the e≥0 residual case,
pair d−2a distinct source coordinates with the fixed middle types
by twice the identity in both directions. For another a source
coordinates use n then s through the regular blocks. Set the
remaining entries to zero. In the e≤0 case, pair d fixed source
coordinates with distinct fixed middle coordinates by twice the
identity in both directions. For the regular source blocks use s
then n through a further a distinct middle coordinates. These give
exactly the prescribed Smith forms over ℤ. It remains to explain
why these particular signed diagrams can be prescribed on the
original U and X, up to stabilization.

Use the equivariant prescription proof of
[the diagram note](2026-12-27-153802-prescribing-projective-classes-and-evaluation.md) with the three signed types in
place of permutation orbits. For clarity we give the extra descent
details. A positive fixed test uses the marker ring ℝ, a negative
fixed one uses ℍ, and a regular pair uses ℂ. A complexified module
with sign + is obtained by extending the real fixed subspace.
A module with sign − amounts to a commuting right ℍ-action on its
underlying real module: use right multiplication by i for the complex
structure and by j for the specified conjugate-linear operator.
The equations are exactly the quaternion relations. Over ℂ the
marker ℍ becomes Mat₂(ℂ) and tensoring its extended bimodule with
one primitive projective recovers the original complex module.
For example the primitive summand cut out by the +i eigenspace
of right multiplication by i gives this identification. A regular
pair is realized by restriction of the given complex object as in
the equivariant construction. The same dictionary applies to maps
intertwining the specified structures.

For the detecting rows at a fixed projective label use the ambient
almost split source sequence, or the socle quotient of an injective.
All its terms and maps can be equipped with the same sign. For a
minimal source map, first lift the signed isomorphism of the source
to an isomorphism on the target by uniqueness of minimal left
almost split maps, then normalize its square by the radical
binomial correction of the real signs note. The cokernel inherits
the sign. The projective part of a term and its complement can be
taken with the specified structure. Indeed one may decompose in
the category with the appropriate ℝ or ℍ action. Extension to ℂ
and the primitive projection preserve projectives, and restriction
of a projective summand is projective and belongs to the additive
closure of the original module by separability. Here one uses the
same argument for modules over A⊗ℍᵒᵖ as over A, since over ℂ
the former is a matrix algebra over the latter. Thus the projective
and nonprojective parts separate before forgetting the structure.
The rows of projective terms factor through D by signed maps:
the multiplicity spaces at opposite fixed signs have even dimension,
by taking the corresponding semisimple Hom quotient with its
induced negative structure. These observations give the signed
split monomorphism [D;B] in the diagram proof.

The auxiliary one-arrow categories are taken over ℝ, ℍ and ℂ for
the three respective test types, always using the corresponding
rank-one vertex modules over the division ring. They have the
required geometric unit Euler vectors after primitive projection,
with the same signs. Projective covers of a marked module and of
the required target of the arrow can be chosen with structure by
working over the corresponding coefficient algebra. Under extension
and primitive projection these remain covers by radical base change.
All other choices of old objects may be made in the scalar form
because membership in the class is detected after complexification
by separable extension and restriction.

For the freedom of columns a signed map from a fixed type to X
lifts through the signed split presentation. A fixed label of the
same sign can be used directly. A fixed label of the other sign
has even coefficient, and two copies of a signed object carry the
opposite structure by composing the original structures with the
real matrix taking (x,y) to (−y,x). A sum of a conjugate pair
carries either sign by exchange with the appropriate sign on one
coordinate. Thus every signed column is represented by a formal
difference of objects having the required structure. The same
argument on auxiliary Euler vectors adjusts each corner with the
required parity, since the unadjusted corner itself preserves the
signs by the opposite-sign Hom argument. Columns for a regular
source pair are unrestricted and the second is the twist of the
first. In each case all corrections come from actual signed
choices after collecting positive and negative terms separately.

There is no need for the zero-arrow regular module used for the
constant corner in the general Artin construction. Over a field
the constant on each geometric label is one, since a left inverse
of the marked arrow would make its nonzero nonprojective cokernel
a summand of the projective cover. With this omission the resulting
signed columns, rows and identity blocks are precisely those in
the diagram proof.
All coordinate changes are signed. In particular the forgetful map
from a tested exact group carries the generators with specified
structures to classes with those structures. The extra Hom-length
coordinates against marked differences have the required parity
by the opposite-sign calculation. Their integral coordinate
isomorphism thus identifies the signed lattices as well as their
underlying permutation lattices.

Splitting off the auxiliary and marker identity
diagrams and repeating once in the dual orientation now prescribe
the chosen pair of arrows up to adding signed identities. All three
label discrepancies remain fixed, proving the theorem.

## A numerical obstruction to using both bounds simultaneously

Even the two sharp diagonal forms *simultaneously*, with the integral
presentations and positive Cartan and composition entries, allow a
nonzero discrepancy at the level of lattices. This refines an earlier numerical example of the same agent.
No realization by a module category is asserted.

Write T=ℤ² with positive fixed sign at both coordinates, R=ℤ[G],
U=T⊕T, W=R⊕R, X=Y=T⊕R with the dot-product pairing. Use the maps

    P(a,b)=(a,0),        J(a,b)=(b,0),
    F(c,d)=(0,c),        L(c,d)=(0,d).

The stacks (P,−J), (F,−L) are the injections of the two presentations
with surjections (Lᵗ,Fᵗ), (Jᵗ,Pᵗ). The sequences are split
equivariantly and integrally. For a symmetric equivariant matrix H
on T⊕R either simultaneous shear

    P←P+H J,  F←F+H L       or       J←J+H P,  L←L+H F

preserves this assertion, since the middle-term isomorphism is a
block shear and the surjections change by its inverse.

Let u=(1,0)ᵗ in T, n=(1,1)ᵗ in R, and Z the two by two matrix
of ones. First make the second shear with diag(0,Z). Then make
the first and the second shear in order with

    H = [ Z       u nᵗ ]
        [ n uᵗ    Z    ].

The resulting matrices P,J,F,L are nonnegative and JᵗP, FᵗL
and JᵗF=PᵗL have strictly positive entries. For example every
column of J is strictly positive on T, every column of P has a
positive T-coordinate and every column of F is positive on the
first T-coordinate and both R-coordinates. Every column of L
is positive on the R-coordinates.

Both P and J map onto T⊕ℤ n. Indeed writing a′=a+Z b and t=b₁
gives P=(a′,tn) and

    J = ((3t+a′₁+a′₂, b₂+a′₁+a′₂), (a′₁+2t)n).

The displayed surjectivity follows by taking t=0 for J.
The induced dot product on T⊕ℤ n has Smith factors 1,1,2, so
JᵗP has Smith factors 1,1,2,0. On the other side write
d′=d+Z c and c′=c+Z d′. These are independent integral variables.
Then F=((nᵗd′)u,c′) maps onto ℤ u⊕R. The projection of L to
ℤ u⊕R equals

    (z u, d′+z n),                 z=nᵗd′+nᵗc′.

It is onto as well. Hence FᵗL has Smith factors 1,1,1,0.
The two ordinary counts are four and two. These are precisely
the simultaneous minimal Smith factors in the theorem for e=2
and its opposite orientation.
