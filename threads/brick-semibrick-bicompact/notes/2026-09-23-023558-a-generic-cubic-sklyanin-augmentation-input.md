# A generic cubic Sklyanin augmentation input

Date: 2026-09-23T02:35:58+09:00
Agent: /root
Status: proved/agent, using the identified literature inputs

This note certifies an input for the higher-degree augmentation route.
It does not construct a bicompact torsion pair. Work over C and put

    S=C<x,y>/(y^2 x+x y^2+3 y x y+2 x^3,
               x^2 y+y x^2+3 x y x+2 y^3).                    (1)

Then S is a cubic Sklyanin domain whose point automorphism has infinite
order. Its only finite-dimensional simple module is the augmentation
simple. For A=A_3, the four-vertex Beilinson truncation of S[e], one has
dim A=40. Its augmentation brick B has an open orbit and

    dim Ext^1_A(B,B)=2,             dim Ext^2_A(B,B)=2.         (2)

The one-simple wide category Filt_A(B) has open membership in every
dimension vector, but is neither covariantly nor contravariantly finite.
The finite-simple obstruction of Claim 115 therefore cannot exclude
this input. Its quadratic obstruction has a different truncation and
does not apply either. Whether B can be a canonical bicompact label
remains open.

## Source scope

The following inputs were checked separately.

1. Kevin De Laet, *On the center of 3-dimensional and 4-dimensional
   Sklyanin algebras*, [arXiv:1612.06158v1](https://arxiv.org/abs/1612.06158v1),
   source `computational_proof.tex`, lines 408--421, gives the cubic
   two-generator presentation and its smooth (2,2)-curve condition.
   Lines 452--468 describe its point correspondence. Lines 471--486
   give the normal element of degree four and its centrality. These
   statements concern cubic algebras of global dimension three.

2. M. Artin, J. Tate and M. Van den Bergh, *Modules over regular algebras
   of dimension 3*, Inventiones Mathematicae 106 (1991), 335--388,
   [DOI 10.1007/BF01243916](https://doi.org/10.1007/BF01243916),
   Theorem 7.3(i), printed page 371, proves simplicity of the degree-zero
   central localization when the orbit of the polarization in Pic(E) is
   infinite. The section treats both the two-generator and three-generator
   cases; its factors of two are stated immediately above the theorem.
   Proposition 7.7 on printed page 372 identifies the critical graded
   modules over S/(g) of GK dimension one with shifted point modules.
   Equivalently, the torsion quotient category is coh(E), with the shift
   acting on support by the point automorphism, as explained on page 336.
   The domain result for noetherian regular algebras of dimension at most
   four is proved in Section 3.

3. D. Rogalski, S. J. Sierra and J. T. Stafford, *Noncommutative Blowups
   of Elliptic Algebras*, [arXiv:1308.2216v2](https://arxiv.org/abs/1308.2216v2),
   source `arxiv-source.tex`, lines 528--536, explicitly includes both
   cubic and quadratic Sklyanin algebras. Here generic means that the
   point automorphism has infinite order. Lines 2583--2595 explicitly
   apply the simplicity theorem to both cases. The central quotient is
   the twisted homogeneous coordinate ring of the elliptic curve.

The original Artin--Tate--Van den Bergh paper was read from the owner's
Benson copy, with original SHA-256
`fb180e92c2ab4939349c54689d7f77db2d4b9b614749f002a6891f5df19fc8ed`.
The repository preparation tool produced the derivatives
`references/derived/text/artin-tate-vandenbergh-regular-dimension-three.ocr.txt`
and `references/derived/text/artin-tate-vandenbergh-regular-dimension-three-section7.ocr.txt`.
The statements on printed pages 336, 370--372 were checked against page
images. The argument below derives the finite-simple assertion from
these inputs; it does not transfer the finite-simple theorem for the
three-generator quadratic presentation by analogy.

## The curve and its automorphism

The curve associated to (1) is

    E: 5 x_0 y_0 x_1 y_1
       +3(x_0^2 y_1^2+y_0^2 x_1^2)
       -2(x_0^2 x_1^2+y_0^2 y_1^2)=0                        (3)

in P^1 times P^1. It is smooth in every characteristic outside
{2,3,5,7}. Here is a direct check. In the affine chart with coordinates
u=x_0/y_0 and v=x_1/y_1, its equation is

    f(u,v)=5uv+3(u^2+v^2)-2(u^2 v^2+1)=0.

One has

    v f_u-u f_v=(v^2-u^2)(5-4uv).

At a singular point, either u=v, u=-v, or uv=5/4. In the first
case the nonzero critical solutions have u^2=11/4 and f=105/8.
In the second they have u^2=1/4 and f=-15/8. The zero solution
has f=-2. The third case forces 6u=0 in f_u=0, a contradiction.
These computations exclude singularities in the affine chart. If the
first coordinate is infinity, equation (3) becomes 3y_1^2=2x_1^2;
both coordinates are nonzero and the derivative transverse to that
boundary is 5x_1 y_1. Symmetry handles the other boundary. The pair
of infinite coordinates is not on E. This proves the smoothness claim.
The smooth (2,2)-curve is connected and has genus one.

Its point automorphism is obtained by taking the kernel of

    [ y_0 y_1+2x_0 x_1      x_0 y_1+3y_0 x_1 ]
    [ y_0 x_1+3x_0 y_1      x_0 x_1+2y_0 y_1 ] .           (4)

It sends ((x_0:y_0),(x_1:y_1)) to ((x_1:y_1),(x_2:y_2)),
where the last coordinate is this kernel. The determinant of (4)
is the negative of (3). The matrix never has rank zero in the
characteristics under consideration: its four zero entries would
force all four products x_0 x_1, x_0 y_1, y_0 x_1, y_0 y_1 to vanish.
Thus the formula is regular. Reversal symmetry of the cubic relations
gives its inverse. On the affine chart it reads

    sigma(u,v)=(v,-(u+3v)/(1+2uv)).                          (5)

It has no geometric fixed point. Such a point would be a nonzero
scalar solution of the two cubic relations, which reduce to

    x(5y^2+2x^2)=0,             y(5x^2+2y^2)=0.

Neither coordinate can vanish; if both are nonzero, the equations
would require 25=4. These are impossible in the stated characteristics.
An automorphism of a smooth genus-one curve with no geometric fixed
point is a translation. Indeed, after choosing an origin, any nonidentity
group-automorphism part would make 1-alpha a surjective isogeny and
would therefore give a fixed point.

We can certify infinite order over Q, hence over C, with two good
reductions. Formula (5) has the following cycles; every listed pair
uses affine coordinates, and the final pair returns to the first.

| Prime | One cycle |
| --- | --- |
| 11 | (2,6), (6,8), (8,4), (4,9), (9,5), (5,3), (3,7), (7,2) |
| 13 | (2,5), (5,6), (6,9), (9,9), (9,6), (6,5), (5,2), (2,10), (10,10), (10,2) |

Substitution in (3)--(5) checks every entry. At primes 11 and 13 the
curves are smooth and sigma is a translation, so its reduction has
order 8 and 10, respectively. If sigma had finite order N, reduction
at a good prime p could discard only the p-primary part of that order.
For completeness, this is the elementary formal-group test: a torsion
point in the reduction kernel has parameter z in pZ_p, and for an
integer n prime to p, [n](z)=n z+terms of higher degree has the same
p-adic valuation as z and cannot be zero. A point in either displayed
cycle lifts by smoothness and gives an origin for this argument over Q_p.
Consequently N/8 would be a power of 11, whereas N/10 would be a
power of 13. Their 2-primary parts already contradict one another.
Thus sigma has infinite order.

The cubic Sklyanin inputs now apply to (1). In particular S is a
noetherian domain, and the nonzero x in S_1 is nonnilpotent.

## Finite-dimensional simples

The following argument works for every cubic or quadratic Sklyanin
algebra with an infinite-order translation, under the source hypotheses.
Let g be its central regular element, of degree gamma=4 or 3, and let
V be a finite-dimensional simple module. Schur's lemma makes g act
by a scalar c.

If c is nonzero, the representation extends to S[g^-1] and restricts
to a unital representation of S[g^-1]_0. The polarization has positive
degree, so its orbit under a nontorsion translation is infinite. Theorem
7.3(i) makes this degree-zero ring simple. It is infinite-dimensional:
it contains the nested spaces S_(gamma n) g^-n, whose dimensions are
unbounded. Indeed, they have at least the dimensions of the corresponding
pieces of S/(g); these grow linearly by the positive degree of the line
bundle on E.
A unital homomorphism from this simple ring to End_C(V) would be
injective, which is impossible. Hence c=0.

Now V is a module over C=S/(g), the twisted homogeneous coordinate
ring of E. Suppose V is not the augmentation simple. The positive
ideal then satisfies C_+ V=V, and since C is generated in degree one,
C_1 V=V. Form the graded module

    M=direct-sum_(n>=0) V t^n,
    a(v t^n)=(av)t^(n+deg a)       for homogeneous a in C.

It is generated in degree zero, has constant positive Hilbert function,
and multiplication by t identifies its tail with its shift. In qgr C
it therefore corresponds to a nonzero finite-length coherent sheaf on E
isomorphic to its shifted sheaf. The support of this sheaf is a finite
nonempty set invariant under sigma. A nontorsion translation has no
finite orbit, which is a contradiction. Thus V is the augmentation
simple after all.

Every finite-dimensional S-module consequently has only augmentation
composition factors and is annihilated by some power of S_+.

## The forty-dimensional algebra and its wide category

Let R=S[e] and A=A_3. The degrees zero through three of S have
dimensions 1,2,4,6, so those of R have dimensions 1,3,7,13. Hence

    dim A=4+3*3+2*7+13=40.

The augmentation B has dimension vector (1,1,1,1), with identity
e-arrows and zero x,y-arrows. Its projective resolution is

    0 -> P_4^2 -> P_2^2 -> P_1 -> B -> 0.                     (6)

The two cubic relations give the kernel at the last vertex; they are
independent and there is no later vertex. Applying Hom(-,B) makes the
two differentials zero, proving (2).

In dimension (r,r,r,r), invertible e-arrows identify a representation
with a finite-dimensional S-module of dimension r, together with
vertex identifications. All such modules are augmentation-nilpotent
by the preceding proof. Therefore this invertible-e locus is exactly
Filt_A(B). In every other dimension vector its membership locus is
empty. Thus membership is open in every dimension, and at r=1 the
locus is one orbit, proving that B is open.

Nevertheless Filt_A(B) has no left approximation of P_1. If
P_1->E were one, the S-module corresponding to E would be killed
by (S_+)^N for some N. Taking V=S/(S_+)^(N+1), the map P_1->V_B
whose first component sends its generator to 1 would factor through E.
Maps between invertible-e representations are S-linear, so this
factorization would force (S_+)^N to kill 1 in V. That is false:
S is a domain with a nonzero degree-one element. This excludes
covariant finiteness. Applying the same argument to S^op and dualizing
excludes contravariant finiteness. Here S^op is again identified with
S by word reversal, since the two relations in (1) are reversal-invariant.

## Consequence for the campaign

First there is a stronger necessary condition, valid for every homogeneous
presentation in the preceding general prolongation theorem. Suppose B is
a lower canonical label of a bicompact pair and U is one of its upper
canonical labels. Put Q=Q_U, H=S^op, and

    b=sum_(j=2)^(m+1) dim U_j.

For every integer r>=1 and every matrix F of degree-one graded H-linear
maps on Q^r, one has

    F^(br)=0.                                                (7)

In particular, if f_1,...,f_l are any degree-one graded endomorphisms
of Q, then

    (f_l ... f_1)^b=0.                                      (8)

Here is a proof which uses the canonical boundary, beyond an open orbit
for U itself. The construction of Q is universal prolongation from a
truncated graded H-module: its presentation represents maps out of that
truncation. It is therefore right exact in the truncated module. Since
we first take duals, an exact sequence 0->X->Y->Z->0 of modules satisfying
the B Hom--Ext conditions induces a right-exact sequence

    Q_Z -> Q_Y -> Q_X -> 0,

compatible with e. Those Hom--Ext conditions are closed under extensions.
The e-action on Q is killed by its b-th power, by the preceding theorem.
Induction along a U-filtration consequently shows that the e-action on
Q_V is killed by its br-th power for every V in Filt(U) of length r.
Injectivity of Q_Z->Q_Y is not needed: its image is already killed by
the same power as Q_Z.

Now fix the S-arrow restriction of U^r. Its e-lift space is precisely
the vector space of matrices in (7), and the prolongation of this fixed
restriction is Q^r. Claim 99 says that Filt(U) has open membership in
the whole representation variety. Its inverse image in this fibre is
therefore a nonempty open set, containing the original e-action on U^r.
Every module in this set has U-filtration length r, by its dimension
vector, so its e-action satisfies (7). The equation in (7) is closed
on the fibre: it can be checked on a finite generating set in finitely
many homogeneous pieces of Q^r. It therefore holds on the entire
irreducible vector space. For (8), put f_1,...,f_l on a cyclic block
matrix on Q^l. Its l-th power has the cyclic products on the diagonal;
(7) then gives (8).

This argument works in every characteristic. It does not make all
positive-degree endomorphisms nilpotent: for example, the central element
g has degree four in the cubic case, and has not been expressed as a
product of degree-one H-linear endomorphisms of Q.

This gives a concrete domain input outside the two exclusions already
proved in Claim 115. It does not assert that such an input has a
bicompact completion. If B is a lower canonical label of a bicompact
pair, the [general prolongation theorem](2026-09-23-021543-graded-prolongation-in-arbitrary-relation-degree.md)
requires an upper label U with all of the following properties:

- Hom(B,U)=Ext^1(B,U)=0 and U has an open orbit;
- Q_U is infinite-dimensional, generated in degrees zero and one;
- every r-by-r matrix F of degree-one endomorphisms of Q_U satisfies
  F^(r*(dim U_2+dim U_3+dim U_4))=0, for every r>=1;
- the other canonical lower labels satisfy both the cross Hom and
  Ext conditions with U.

The second ordinary simple is forced into the torsion class, and the
regular graded tails and the displayed last-two-vertex family are
forced into the torsion-free class. The small rigid upper candidate
has finite prolongation and cannot meet the persistence requirement.
Existence or impossibility of the required compatible upper label
remains undecided. No full campaign target is resolved.

This note strengthens Claim 114 by (7)--(8) and supplies a checked live
input with a precise remaining test. It does not add another catalog
claim merely for an example of larger dimension. The exploratory
standard-module pool is not a census of
possible canonical labels and is not used in this proof.
