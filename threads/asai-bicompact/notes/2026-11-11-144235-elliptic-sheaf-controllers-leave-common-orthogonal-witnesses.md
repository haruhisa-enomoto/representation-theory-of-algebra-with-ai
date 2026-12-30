# Elliptic sheaf controllers leave common orthogonal witnesses

Date: 2026-11-11T14:42:35+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Let C be a smooth projective elliptic curve over an algebraically closed
field, in arbitrary characteristic. For any coherent sheaves V,W with
Hom_C(V,W)=0, the category

    {B : Hom_C(V,B)=0=Hom_C(B,W)}                       (1)

contains infinitely many pairwise Hom-orthogonal stable sheaves of the
same rank and degree. If rank V>0, they can be chosen to be vector
bundles of rank at most rank V. If rank V=0, they can be chosen to be
skyscraper sheaves of length one.

Consequently an encoding of V,W as finite-dimensional modules cannot
give bicompact controllers if it also preserves the two relevant Hom
spaces for one of these nonzero sheaves. This excludes the ordinary
elliptic-sheaf construction below. It does not exclude arbitrary elliptic
families in a module category, or the noncommutative Sklyanin proposal.

## Bundle input and source scope

We use the existence of infinitely many indecomposable vector bundles of
each positive rank r and degree d with gcd(r,d)=1. Atiyah's *Vector Bundles
Over an Elliptic Curve*, Proc. London Math. Soc. (3) 7 (1957), 414--452,
[Theorem 7 and its corollary, p. 434](https://math.berkeley.edu/~nadler/atiyah.classification.pdf),
identify their isomorphism classes with Pic^d(C) by determinant. Part II,
containing this theorem, is valid in arbitrary characteristic, as stated
in the introduction on p. 414. Only this existence/classification input is
used; the characteristic-zero tensor-product results in Part III are not.
The source was inspected at the displayed theorem and its field-scope
statement. The argument below is not a theorem attributed to Atiyah.

These coprime indecomposable bundles are stable. Here is the reduction
needed for that conclusion. On C, the canonical line bundle is trivial,
so Serre duality gives

    Ext^1_C(E,F)=D Hom_C(F,E).                          (2)

The Harder--Narasimhan filtration of a vector bundle splits: the extension
of its lower-slope part by its highest-slope part has zero Ext by (2)
and the vanishing of Hom from higher to lower slopes. Repeat on the
lower part. Thus an indecomposable bundle is semistable. When r,d are
coprime, a proper positive-rank subbundle cannot have the same slope
d/r, so semistability implies stability. Distinct stable bundles of the
same slope are Hom-orthogonal.

## Proof of the witness assertion

Write V=V_b direct-sum V_t and W=W_b direct-sum W_t, where subscripts
b and t denote vector bundles and torsion sheaves. This splitting follows
from (2): the extension of a vector bundle by a torsion sheaf splits,
since there is no map from a torsion sheaf to a vector bundle.

If V_b=0, take B=k(x) for any closed point outside the supports of V_t
and W_t. Then Hom(V,B)=0 by disjoint support, and Hom(B,W)=0 by disjoint
support and the absence of maps from torsion to a vector bundle. Infinitely
many points are available, and their skyscraper sheaves are pairwise
Hom-orthogonal. This includes V=0 and imposes no restriction on W_b.

Now suppose V_b is nonzero. Then W_t=0: every nonzero torsion sheaf
receives a nonzero map from every positive-rank vector bundle. Let

    a = minimum slope of a Harder--Narasimhan summand of V_b.

If W is nonzero, let b be its maximum such slope. We have a>=b. Indeed,
if a<b, the corresponding direct summands V_a and W_b would satisfy

    chi(V_a,W_b)=rank(V_a) rank(W_b) (b-a)>0.

Riemann--Roch would force Hom(V_a,W_b) to be nonzero, contrary to
Hom(V,W)=0. The direct-summand assertion here uses the splitting proved
above. When W=0 there is no condition involving b.

Write a=d/r in lowest terms, with r>0. A summand of V_b has slope a,
so r<=rank V. There are infinitely many stable bundles B of rank r
and degree d. Remove the finitely many isomorphism classes occurring
among the stable Jordan--Hölder factors of the slope-a summands of V_b
and W. For every remaining B, the equal-slope factors are Hom-orthogonal
to B, while all other summands of V_b have larger slope and all other
summands of W have smaller slope. Applying Hom to the Jordan--Hölder
filtrations therefore gives

    Hom(V_b,B)=0=Hom(B,W).

Also Hom(V_t,B)=0. This proves (1), the rank bound and the infinite
semibrick assertion. The degree d is fixed by the minimum slope of V_b;
no bound on degrees independent of V is being asserted.

## Transport to finite-dimensional modules

Let A be finite-dimensional and let M,N be finite right A-modules. If
(T(M),F(N)) is a torsion pair, then

    Hom_A(M,X)=0=Hom_A(X,N)  implies  X=0.             (3)

Indeed the first vanishing puts X in T(M)^perp=F(N), and the second
puts X in ^perp F(N)=T(M). Their intersection is zero.

Suppose a proposed construction assigns A-modules Phi(V),Phi(W),Phi(B)
to the sheaves above, with Phi(B) nonzero, and identifies

    Hom_A(Phi(V),Phi(B)) with Hom_C(V,B),
    Hom_A(Phi(B),Phi(W)) with Hom_C(B,W).

Then (3) rules out (T(Phi(V)),F(Phi(W))) being a torsion pair. A fully
faithful functor on a window containing these three objects suffices.
No exactness assumption is needed for this obstruction. If orthogonality
of V,W is inferred from that of their images, faithfulness on Hom(V,W)
is also required.

This is a conditional transport statement. A construction preserving only
some quotient diagrams does not automatically preserve these Hom spaces or
include B. We do not posit an exact fully faithful embedding of all of
coh C into finite-dimensional mod A.

## A non-returning translation is not enough

Choose the origin 0 of C and a degree-zero line bundle
P=O_C(p-0). Set V=O_C and W=P. For every x in C put K_x=O_C(-x).
There are sequences

    0 -> K_x -> O_C -> k(x) -> 0,
    0 -> K_x -> P   -> k(x+p) -> 0.                    (4)

For the second, P(x) has degree one and its unique effective divisor is
x+p. If p has infinite order, the translation x -> x+p has no periodic
points. Thus (4) realizes exactly the common-kernel, translated-quotient
shape suggested by the
[dependency correspondence](2026-11-11-123744-simple-module-envelopes-rank-two-and-apr-tilts.md#5-remark-dependency-as-a-correspondence-heuristic).
Here Hom(O_C,P)=0, since P is nontrivial of degree zero.

Nevertheless every degree-zero line bundle L other than O_C and P is
a witness:

    Hom(O_C,L)=H^0(L)=0,
    Hom(L,P)=H^0(P tensor L^(-1))=0.                   (5)

A nontrivial degree-zero line bundle has no section, since an effective
divisor of degree zero is zero. Consequently (4) alone cannot certify a
bicompact pair in any encoding retaining L and the Hom identifications
in (5). Adding finitely many degree-zero line-bundle controllers still
leaves all but finitely many choices of L available. More generally the
witness theorem applies to any finite coherent-sheaf controllers whose
mutual Hom remains zero.

This is a route obstruction and a test for proposed realizations, not a
resolution of Asai. The remaining elliptic proposal must explain how it
avoids these witnesses, for instance because its controllers are not
objects of this ordinary curve category or because its encoding does not
retain the relevant Hom-orthogonal family.
