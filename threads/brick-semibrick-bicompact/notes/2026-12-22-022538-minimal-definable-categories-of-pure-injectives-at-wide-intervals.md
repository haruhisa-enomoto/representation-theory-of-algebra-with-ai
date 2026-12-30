# Minimal definable categories at maximal proper wide intervals

Date: 2026-12-22T02:25:38+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional E-finite algebra over any field k.
Take a maximal proper wide interval I=[u,s] of corank at least
two as in the [classification of the infinite families](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md).
Let L be its [center field](2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md) and put κ=|k|^{ℵ₀}.
We work in ordinary left modules, with injective copresentations
in degrees 0,1. Prod means closure under products and direct
summands. The letter Zg denotes the Ziegler spectrum.

## The result

There is a minimal nonzero definable subcategory 𝒟_I⊆Mod A
with the following properties.

1. All nonzero members have the same vanishing tests on
   coherent functors. In particular their finite left Hom
   annihilator is s. There are exactly κ indecomposable
   pure-injectives in 𝒟_I up to isomorphism. They are all
   topologically indistinguishable in Zg(A).
2. For X∈u^⊥ and Y∈𝒟_I,

       Ext¹_A(X,Y) = PExt¹_A(X,Y).

   For Y pure-injective this vanishes. In particular all the
   pure-injectives in this category are mutually Ext¹-orthogonal.
3. The category of its pure-injectives modulo the categorical
   radical is equivalent to the Gabriel–Oberst spectral category
   of Q_I. In particular it contains as a direct factor the
   product of the spectral categories of any family of at most
   κ countably dimensional L-algebras.
4. There are κ pairwise disjoint superdecomposable pure-injective
   A-modules in 𝒟_I, each isomorphic to its square and to every
   nonzero summand of itself. Their endomorphism rings modulo
   the radical are simple regular rings with center L. There
   are κ indecomposable pure-injectives with any prescribed
   division algebra as in the
   [spectral category theorem](2026-12-22-022347-spectral-categories-of-arbitrary-countable-algebras-in-a-single-class.md)
   as endomorphism ring modulo the radical, for example L(x).
   These statements about the quotient rings do not identify
   the endomorphism rings themselves.

In particular an E-finite algebra is brick-finite if it has
no superdecomposable pure-injective module. In that implication
one can even assume only the absence of such a module among
the summands of cosilting modules. Indeed the product of any
nonempty set of copies of a cosilting module has the same Prod
and is cosilting, and we use summands of such products below.

## Identifying the points

Here are the literature conventions and the precise inputs.
Use Angeleri Hügel–Laking–Sentieri,
[Mutation of torsion pairs for finite-dimensional algebras](https://arxiv.org/abs/2602.15798v1),
ALS2_arXiv.tex lines 513–530, 635, 996–1021, 1026–1030,
1055–1066 and 1150. Write N_b for the maximal rigid set
at a torsion class b. Their tilted heart is H_b[−1] for
our large HRS heart H_b. The tilted cohomology functor gives
an additive equivalence

    Prod N_b ≃ Inj H_b

with the shift understood, inducing a homeomorphism from N_b
to the spectrum of indecomposable injectives of H_b. In the
derived Ziegler spectrum the closed rigid set for I is

    M_I = N_u ∩ N_s.

The correspondence reverses containment since the inverse
takes all pairs whose maximal rigid sets contain the given
set. At the lower endpoint the torsion class in the tilted
heart left orthogonal to the injectives from M_I is, in the
authors' convention, (Gen s)∩u^⊥. Thus in our convention it
is (Ind W_I)[1], where W_I=s∩u^⊥. This is precisely the
kernel at the lower endpoint in
[the quotient Q_I](2026-12-22-015934-simple-objects-represent-all-classes-of-the-injective-spectrum.md).
Since M_I is closed, it therefore identifies with the spectrum
of Q_I via the section of the quotient. Equivalently use the
closed-set and finite-type torsion pair correspondence of
[Torsion pairs via the Ziegler spectrum](https://arxiv.org/abs/2403.00475v1),
source lines 1195–1204. In particular M_I is one nonsingleton
indiscrete class of size κ by the spectral category theorem.
In addition

    Prod M_I ≃ Inj Q_I.                                        (1)

Indeed the injectives in the section are exactly those with
no maps from the kernel. They are summands of products of the
indecomposable ones. To see this, the indecomposable injectives
cogenerate Q_I. Inside each nonzero subobject take a nonzero
finitely generated subobject and map onto a simple. A map to
its envelope extends to the whole object. Thus the product
of all these tests is monic, and splits for an injective.
The section preserves products.

No point of M_I has zero ordinary H⁰. Otherwise it would be
a finite indecomposable injective shifted to degree 1, by
minimal decomposition of a copresentation. Its image E under
tilted cohomology would be finitely presented, as the tilt
restricts to the finite derived category. This cannot occur.
Indeed Hom(−,E) on the small heart is exact, finite-dimensional
and annihilates precisely S_I(u), since the class occupies
the complement of the largest open avoiding E. Thus dimension
would be strictly positive on nonzero objects of the small
quotient h_u/S_I(u), forcing it to be length. This contradicts
[the corank criterion](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md).

Write μ_M for a minimal injective copresentation of a module M.
For the following standard facts use
[Angeleri Hügel–Laking–Sentieri](https://arxiv.org/abs/2403.00475v1),
source lines 347–350, 718–756, 841–846, or the closedness
assertion in the mutation paper cited above. A two-term
complex of injectives decomposes into μ_M, a contractible
complex and a shifted injective, for M its H⁰. For an
indecomposable pure-injective complex with M nonzero, M is
indecomposable pure-injective and determines the complex.
Each set Z_b of the nonzero H⁰ of the points of N_b is
closed in Zg(A). It follows that

    Z_I := {H⁰(μ) : μ∈M_I} = Z_u ∩ Z_s

is closed and the correspondence from M_I is bijective.

All these modules have identical vanishing tests. A coherent
functor on modules is presented by a map between Hom functors
from finite modules. After composing with H⁰, each such Hom
functor is a kernel between finite powers of Hom_D(A,−),
using a finite presentation of its source. Thus the composite
test is coherent in the compact derived representables too.
One can take kernels there by completing maps of compact
objects to triangles, then use presentations. The nonvanishing
loci of these tests are Ziegler open. Alternatively H⁰ commutes
with products and takes pure triangles to pure exact sequences
on modules, by these tests. Since M_I is indiscrete, Z_I is
indiscrete. The definable category with this closed set of
points is therefore minimal nonzero. Write it as 𝒟_I. Here
we use the usual correspondence for Zg(A), as in the appendix
of the same 2024 paper, lines 1265–1278 and the preceding
fundamental correspondence. A coherent test vanishing at a
nonzero object cuts out a nonzero definable subcategory,
hence vanishes throughout 𝒟_I. The common finite Hom
annihilator is s by the inverse formula for the upper
endpoint in the 2026 paper.

## Passing from complexes to modules

The pure-injectives in 𝒟_I are Prod Z_I. For example use
the tensor embedding into the functor category as in the
2024 paper, lines 1265–1278. The injectives for the closed
set are the injectives in the section of a locally coherent
quotient, hence summands of products of the points as in
(1). Conversely this product closure consists of pure-injectives
in the definable subcategory.

Every object of Prod M_I is the minimal copresentation of its
H⁰ up to homotopy. Indeed products of two-term complexes of
injectives represent their derived products. The decomposition
above leaves no shifted injective summand, since any such
nonzero summand would contain an indecomposable one, which
would be a point of M_I by closedness. Conversely for every
summand of a product of Z_I the minimal copresentation is a
summand of the corresponding product of complexes, by the
same decomposition and additivity on finite direct sums.

The functor H⁰ is full on minimal copresentations. Extend the
module map to the first injective term and then the induced
map on images to the second term. Moreover it reflects
isomorphisms. A lift of an isomorphism is invertible on the
first term by essentiality of the original module in it, and
then on the second term by essentiality of the image of the
differential. Consequently its kernel on maps lies in the
categorical radical, by the test with identity minus any
composite. Fullness and reflection also show that it reflects
and preserves the radical. We obtain an equivalence

    Inj Q_I / rad  ≃  (pure-injectives of 𝒟_I) / rad.

This proves assertions 3 and 4 by the spectral category theorem.
The decompositions in 4 also transfer directly because direct
summands on modules lift to minimal copresentations.

## First extensions

For any Y∈Prod Z_I its copresentation μ_Y belongs to Prod N_u.
The cosilting torsion-free class u^⊥ consists of the modules
on which Hom into the cosilting differential is surjective,
so the same holds for μ_Y by products and summands. Here
use the torsion pair and cosilting correspondence, or the
description of the lower endpoint in the 2026 paper. Thus
Ext¹_A(X,Y)=0 for X∈u^⊥. This last implication follows by
lifting maps into the image of the differential. For arbitrary
Y∈𝒟_I embed Y purely in its pure-injective envelope in 𝒟_I.
For a finite X∈u^⊥ this gives an injection on Ext¹ by purity,
so still gives zero. Any extension with arbitrary X∈u^⊥ now
splits on pullback along all finite modules mapping to X,
by first restricting to their finite images. This is exactly
assertion 2. Since 𝒟_I⊆s^⊥⊆u^⊥ by the finite tests, it gives
the stated mutual orthogonality.
