# Ordinary rigidity and the injective-dimension test for generic modules

Date: 2026-09-24T02:38:02+09:00
Agent: /root
Status: proved/agent

This note tests the ordinary-rigidity route into the large-module Euler
argument. It supplies an elementary sufficient condition and an explicit
boundary to that condition. It does not prove that a brick-infinite algebra
has a module satisfying the condition, or resolve a campaign conjecture.

## A sufficient condition

Let A be a finite-dimensional algebra over an algebraically closed field
of arbitrary characteristic. A generic module means an indecomposable,
infinite-dimensional module of finite length over its endomorphism ring.
Let N be such a module, and put B=A/ann_A(N).

Suppose

    id_B N <= 1,             Ext^1_B(N,N)=0.                 (1)

Then N is a generic grain over B. Consequently A has an integral weight
outside its g-vector fan and an infinite semibrick. If B is E-tame, or
the individual Euler class of N is tame, A has infinitely many pairwise
Hom-orthogonal bricks of one fixed dimension as well.

The second condition in (1) follows, in particular, from ordinary
self-extension vanishing over A: inflation embeds Ext^1_B(N,N) in
Ext^1_A(N,N). The injective-dimension condition is imposed over B, not
silently over A.

Here a grain over B is an indecomposable pure-injective module satisfying
Ext^1_B(X,N)=0 for every finite-dimensional X embedding in a finite sum
of copies of N. To prove the assertion, take such an embedding and write

    0 -> X -> N^m -> Y -> 0.

The exact sequence obtained by applying Hom_B(-,N) contains

    Ext^1_B(N^m,N) -> Ext^1_B(X,N) -> Ext^2_B(Y,N).

Both outer terms vanish by (1). Thus Ext^1_B(X,N)=0. Endofiniteness
implies pure-injectivity, so N is a grain. The missing-weight and
infinite-semibrick conclusions now follow from
[the Euler-functional theorem](2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md)
applied to B and then inflated or lifted to A. The fixed-dimension
conclusion is the
[tame-Euler-class consequence](2026-09-23-210846-e-tame-generic-grains-yield-bounded-dimension-brick-families.md).

In particular, if A is E-finite, or every wide subcategory of mod A is
functorially finite, an ordinary rigid generic A-module N must have
injective dimension at least two, possibly infinite, over A/ann_A(N).
Neither residual hypothesis has been shown to exclude this alternative.

## A rigid generic brick which is not a grain

The condition on injective dimension cannot be removed from this test.
The following example works over every field k, including every
algebraically closed field in arbitrary characteristic. Its endomorphism
field is commutative.

Use left modules, with arrows acting from the source space to the target
space and path products written as compositions. Let A have vertices
0,1,2, arrows

    a_0,a_1,a_2 : 0 -> 1,
    b_0,b_1,b_2 : 1 -> 2,

and relations

    b_i a_j - b_j a_i = 0       (0 <= i < j <= 2).           (2)

This is the usual three-vertex Beilinson algebra. Its dimension is
3+6+(9-3)=15. Put R=k[x,y] and K=k(x,y). Define G by taking K at each
vertex and assigning

    a_0=b_0=1,       a_1=b_1=x,       a_2=b_2=y,

where x and y act by multiplication. Then

    End_A(G)=K,       endolength(G)=3,
    Ext^1_A(G,G)=0,   id_A G=2.                              (3)

Moreover the finite module X=rad(Ae_0), of dimension vector (0,3,6),
embeds in G and satisfies

    Ext^1_A(X,G) = K != 0.                                  (4)

Thus G is an ordinary rigid generic brick and is pure-injective, but
fails the defining extension vanishing for a grain.

### Endomorphisms, faithfulness and self-extensions

The identity arrows force an endomorphism of G to be the same k-linear
map on all three copies of K. The other arrows force it to commute with
x and y. It is therefore R-linear, hence K-linear, because every nonzero
element of R acts invertibly on K. Conversely multiplication by any
element of K gives an endomorphism. This proves End_A(G)=K and the
endolength assertion. Since K has infinite k-dimension, G is generic.

G is faithful. In each adjacent-vertex corner the arrow operators are
the linearly independent polynomials 1,x,y. In the 0-to-2 corner the
path operators have basis 1,x,y,x^2,xy,y^2. These are independent too,
and different vertex corners act in different matrix positions. Thus
the representation of the 15-dimensional algebra has zero kernel.

Consider the full subcategory of Mod A on which a_0 and b_0 are
invertible. After identifying the three vertex spaces, the first two
relations in (2) identify the two x-operators and the two y-operators;
the third relation says that x and y commute. This gives an exact
equivalence of this subcategory with Mod R. Its inclusion is fully
faithful and extension-closed: in an extension between two such
representations the two distinguished arrows are invertible by the
short five lemma on the vertex-space sequences.

An A-extension of G by G consequently corresponds to an R-extension

    0 -> K -> V -> K -> 0.

Every nonzero r in R acts invertibly on V, again by the short five
lemma. Therefore V has a unique compatible K-vector-space structure,
and the displayed sequence is a sequence of K-vector spaces. It splits.
This proves Ext^1_A(G,G)=0 without assuming that arbitrary higher Ext
groups are preserved by the preceding subcategory equivalence.

### A finite witness to the failure of cogen-rigidity

Write P_i=Ae_i and S_i for the corresponding simple. There is a
projective resolution

    0 -> P_2^3 -> P_1^3 -> P_0 -> S_0 -> 0.                 (5)

The map P_1^3 -> P_0 is given by a_0,a_1,a_2. At vertex 1 it is an
isomorphism onto the radical of P_0 there. At vertex 2 its kernel is
the three-dimensional space spanned by the relations (2), proving
exactness of (5). The other two simples have resolutions of lengths
one and zero. Hence A has global dimension two.

Applying Hom_A(-,G) to (5) gives the cochain complex

    K --d_0--> K^3 --d_1--> K^3,

    d_0(z) = (z,xz,yz),
    d_1(u_0,u_1,u_2)
      = (u_1-xu_0, u_2-yu_0, xu_2-yu_1).

Its last image consists exactly of the triples

    (v,w,xw-yv),       v,w in K.

The map (q_1,q_2,q_3) |-> q_3-xq_2+yq_1 identifies the cokernel with K.
Consequently Ext^2_A(S_0,G)=K, and id_A G=2 follows.

The morphism P_0 -> G taking e_0 to 1 is injective. Its vertex-space
maps send the standard path bases to 1, then 1,x,y, then
1,x,y,x^2,xy,y^2. All three lists are linearly independent over k.
In particular X=rad P_0 embeds in G. Dimension shifting along
0 -> X -> P_0 -> S_0 -> 0 gives (4).

One can also see exactly where the truncated Euler expression fails.
Set

    epsilon(M) = dim_K Ext^1_A(M,G) - dim_K Hom_A(M,G).

The above complex and the resolutions of S_1,S_2 give

    epsilon(S_0)=0,  epsilon(S_1)=2,  epsilon(S_2)=-1,
    epsilon(P_0)=-1.

But [P_0]=[S_0]+3[S_1]+6[S_2], whose indicated epsilon-values sum to
zero. Thus epsilon is not additive on K_0(mod A). The missing Ext^2
term is a concrete obstruction to using the earlier Euler argument
with ordinary rigidity alone.

This algebra is not a counterexample to any campaign target. In the
campaign's algebraically closed setting, its quotient on vertices 0 and 1
is the three-arrow Kronecker algebra and already has infinitely many
finite-dimensional nonrigid bricks of dimension vector (1,1). The example tests a proposed
intermediate implication, not the cofinite-rigidity hypothesis on all
finite-dimensional bricks.

## Evidence and canonical implications

All calculations above are symbolic proofs valid over every field;
no finite-field test or computational search is used. The standard
endofiniteness input is also stated explicitly in Krause, *The Spectrum
of a Module Category*, Section 6.4, printed page 46: endofinite modules
are Sigma-pure-injective. The checked local derivative is
`references/derived/text/krause-spectrum-module-category-endofinite.txt`,
physical PDF page 50.

Claim 139 gains the sufficient condition (1) and the resulting
restriction on ordinary rigid generic modules over E-finite algebras
and algebras satisfying all-wide approximation. The example prevents
dropping that condition even when the generic module is a brick with a
commutative endomorphism field. The conjectural task remains to produce
the required large module and its injective-dimension control from a
target hypothesis. None of the eight full targets is resolved.
