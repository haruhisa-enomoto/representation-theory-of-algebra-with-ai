# Generic bricks and simple Artinian epimorphisms

Date: 2026-09-24T03:06:55+09:00
Agent: /root
Status: proved/literature for the endofinite-brick correspondence;
proved/agent for the explicit Ext argument and the application of Claim 141

## The correspondence and its extension condition

Let A be a finite-dimensional algebra over a field k. Use left modules.
There is a bijection between isomorphism classes of endofinite bricks G
and epiclasses of ring epimorphisms A -> B with B nonzero and simple
Artinian. If D=End_A(G) and d=dim_D G, the assignment is

    G |-> (A -> B=End_D(G)),    B isomorphic to Mat_d(D^op).

Its inverse restricts the simple left B-module to A. Moreover:

1. G is generic, meaning infinite-dimensional over k, if and only if B
   is infinite-dimensional over k.
2. The restriction image of Mod B is Add G, the class of all direct
   sums of copies of G and their direct summands.
3. Ext^1_A(G,G)=0 if and only if Tor_1^A(B,B)=0. In this case Add G
   is a semisimple, bireflective, extension-closed wide subcategory of
   Mod A. If G is generic, its finite-dimensional part is zero.

The first correspondence is standard: Krause, *Homological Theory of
Representations*, Example 13.2.6. The proof below checks the scalar
conventions and the extension condition needed here. None of these
statements asserts the existence of a generic brick or a rigid generic
brick for a given A.

## Fully faithful restriction

First, every brick G is self-small:

    Hom_A(G,G^(J)) = End_A(G)^(J)

for every set J. Indeed, fix 0 != g in G and write a homomorphism into
the direct sum using its coordinate endomorphisms f_j. The tuple
(f_j(g)) has finite support. A nonzero f_j is invertible, so it cannot
kill g. Thus only finitely many coordinate endomorphisms are nonzero.

Now assume G is endofinite. Since D is a division ring, its endolength
is precisely the finite integer d=dim_D G. The action of A commutes
with the left D-action and gives the indicated homomorphism

    A -> End_D(G)=B.

Finite-dimensional linear algebra over D says that B is simple
Artinian, G is its simple left module, and End_B(G)=D. All left
B-modules are direct sums of G. Self-smallness therefore gives, for
arbitrary sets I,J,

    Hom_A(G^(I),G^(J)) = Hom_B(G^(I),G^(J)).

Restriction is fully faithful, which is equivalent to the map A -> B
being a ring epimorphism. Its image is Add G. Conversely, fully faithful
restriction along an epimorphism into a simple Artinian ring identifies
the endomorphism ring of its simple module with the same division ring
before restriction, and preserves its finite dimension over that ring.
The double-centralizer description recovers B and the original
epimorphism, up to equivalence.

The central k-action belongs to D. Both G and B are finite-dimensional
over k exactly when D is, proving assertion 1. If G is infinite, every
nonzero object of Add G is infinite-dimensional over k.

## Why one self-Ext group suffices

Suppose Ext^1_A(G,G)=0. For any set J, the inclusion

    G^(J) -> G^J

splits as a map of B-modules, because B is semisimple Artinian. It
therefore also splits over A. Products are exact in Mod A, and applying
Hom to a projective resolution shows that

    Ext^1_A(G,G^J) = product_J Ext^1_A(G,G) = 0.

Consequently Ext^1_A(G,G^(J))=0. Ext in the first variable takes direct
sums to products, so

    Ext^1_A(G^(I),G^(J))=0

for all I,J. Every extension between objects of Add G splits, hence
has its middle term in Add G. Conversely, if Add G is extension-closed,
every extension of G by itself lies in that semisimple category and
splits. Thus extension closure is equivalent to the single self-Ext
vanishing.

For a ring epimorphism, extension closure of the restriction image is
equivalent to Tor_1^A(B,B)=0. This proves assertion 3. The argument
does not require a bound on the projective or injective dimension of
G, or any commutativity assumption on D. It also avoids assuming that
Ext commutes with arbitrary direct sums in its second variable.

## What this permits in the all-wide route

Assume now that k is algebraically closed and P(A) holds: every wide
subcategory of mod A is functorially finite. Claim 141 proves that every
universal localization of A at maps between finite projectives has a
finite-dimensional target.

Consequently, any generic brick for such an A would give a simple
Artinian ring epimorphism that is not a universal localization. If
the brick is ordinarily rigid, this epimorphism would additionally
satisfy Tor_1^A(B,B)=0, and its nonzero wide restriction image would
have zero finite-dimensional part.

This is a precise residual case for finite detection. It does not
establish that such an epimorphism exists under P(A), or exclude it.
The large simple supplied by the cosilting boundary has not been shown
to be endofinite or ordinarily rigid, so the correspondence does not
yet apply to that simple either.

The distinction from cogen-rigidity remains essential. The generic
brick with endomorphism field k(x,y) in
[the ordinary-rigidity note](2026-09-24-023802-ordinary-rigidity-and-generic-grain-detection.md)
has Ext^1_A(G,G)=0 and therefore gives such a Tor_1-vanishing epimorphism
into Mat_3(k(x,y)). It is nevertheless not a grain. That algebra does
not satisfy P(A), so the example does not refute finite detection under
P(A).

## Localization source audit

The following sources do not remove the residual case.

- Marks--Vitoria, *From ring epimorphisms to universal localisations*,
  [arXiv:1207.4669v1](https://arxiv.org/abs/1207.4669v1),
  `source/arxiv-source.tex`, theorem `Main`: the target must be
  finitely presented as an A-module and have projective dimension at
  most one. The finite-presentation assumption already entails finite
  k-dimension here. The official arXiv history still lists only v1.
- Crawley-Boevey, *Sylvester rank functions for rings and universal
  localization*, [June 2021 seminar notes](https://www.math.uni-bielefeld.de/~wcrawley/ss21-crawleyboevey-sylvester-rank-functions.pdf),
  sections 2.6 and 3.1--3.3: the correspondence with maps to simple
  Artinian rings does not identify every such map with a universal
  localization. In section 3.3 the equivalence relation uses embeddings
  into a common simple Artinian overring.
- Angeleri Hugel--Marks--Vitoria, *A characterisation of tau-tilting
  finite algebras*, arXiv:1801.04312v1,
  `source/arxiv-source.tex`, lines 596--598: even the converse from
  finite-dimensionality of all Tor_1-vanishing epimorphism targets is
  posed as a question there. That source supplies no converse to use.

The standard endofinite-brick correspondence was checked in Krause's
[author-hosted book](https://www.math.uni-bielefeld.de/~hkrause/HomTheRep.pdf),
Example 13.2.6, printed page 428. The Tor_1/extension-closure criterion
is also in arXiv:1801.04312v1, `source/arxiv-source.tex`, lines 289--311.
These locators concern the versions inspected on September 24 JST.

## Canonical implications

Claim 141's remaining epimorphism problem now has an explicit
simple-Artinian specialization, linked to the generic-brick target and
to ordinary rigidity without a homological-dimension assumption.
This is an audited reformulation and source boundary, not a positive
resolution of any of the eight campaign targets. The global all-wide
finite-detection test reached this gap; it did not prove product closure
or a universal-localization description for beta(lim f).
