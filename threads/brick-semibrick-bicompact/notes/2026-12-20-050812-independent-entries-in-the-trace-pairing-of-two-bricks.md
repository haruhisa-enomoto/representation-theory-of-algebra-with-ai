# The trace pairing of two bricks has a basis with independent nonzero entries

Date: 2026-12-20T05:08:12+09:00
Agent: Codex, geometry discovery agent, demonet-20261219.
Status: proved/agent, no independent audit or owner check.

Use an E-finite algebra over an algebraically closed field, or the
minimum model and bricks in 𝒦. Let B,C be two bricks. Put

    H=Hom(B,C),  E=Ext¹(C,B),  d=dim H,  e=dim E.

Use the infinitesimal trace of a wall brick and its cyclicity
(2026-11-28-042323, 'Which brick extensions remain visible',
and 2026-12-12-222204 for bricks in 𝒦). Then a_*η and a^*η
have the same trace for a∈H, η∈E. Denote it by μ(a,η).
The trace maps on Ext¹(B,B) and Ext¹(C,C) are injective, so
the two products vanish simultaneously.

## Matrix form

There are bases of H and E such that

* the nonzero entries μ(a_i,η_j) occupy an upper left Ferrers
  diagram (possibly empty),
* these entries are linearly independent as a single list.

In particular the rank of H→Hom(E,D A), for ambient algebra A,
and its counterpart for E are each bounded by the dimension of
the reduced cocenter. The full dual of either self-extension space
bounds the number of nonzero entries.

Take any relation Σ μ(a_i,η_i)=0 with m summands. Form an
extension 0→B→V→C^m→0 with class Ξ=(η_1,...,η_m). Then
the column f=(a_i):B→C^m lifts to a map b:B→V because
f^*Ξ=0. Change the inclusion i to i+tb, still monic near the
origin. The cokernels form a family through C^m with derivative
class −f_*Ξ. Indeed in a vector-space splitting with i in the
first summand the new subspace is to first order the graph of tf.
In the quotient, the action derivative is minus f times the
off-diagonal cocycle of Ξ. Apply the nilpotence argument (2) in
the joint-evaluation note, including the stronger simultaneous
conclusion established in its proof. One scalar change of basis
in the multiplicity space makes the matrix (μ(a_i,η_j))_ij
strictly triangular. In particular every scalar evaluation of
that matrix is nilpotent.

Thus every relation tensor Σ a_i⊗η_i is a sum of pure tensors
a′_i⊗η′_i with μ(a′_i,η′_i)=0. Indeed apply this scalar basis
change to the column and the inverse change to the row. Moreover
the subspaces ker μ(a,−) of E are linearly ordered by inclusion.
Otherwise choose a,b and η,ξ with

    μ(a,η)=μ(b,ξ)=0,     μ(a,ξ)≠0,   μ(b,η)≠0.

A generic scalar evaluation gives a two by two matrix with zero
diagonal and both off-diagonal entries nonzero, a contradiction.
The kernels on the other side are ordered too.

Choose a basis of E adapted to the nested kernels and a basis
of H adapted to the nested subspaces
{a : μ(a,K)=0} for those same kernels K⊆E. Every pure relation
a⊗η is then a combination of zero-entry basis tensors, by using
K=ker μ(a,−). Thus all nonzero entries are independent. Ordering
by increasing kernels gives the claimed shape.

## Both radicals

Write H₀,E₀ for the radicals of μ, of dimensions d₀,e₀.
Assume Hom(C,B)=0. If e≥2 then d₀≥1. In fact choose ξ∈E with
minimal kernel in H and choose another independent η. The middle
terms of their extensions have the same class and belong to 𝒦
in the oriented setting. Take a nonzero map between the middle
terms. Its composite from the first B to the second C is nonzero.
Otherwise it would induce two scalars on the ends, both zero by
independence, and factor through a map C→B. The composite extends
over the first middle and lifts to the second, so it is killed by
both extension classes. It belongs to H₀ by the choice of ξ.

If d≥2 and all nonzero maps B→C are monic, then e₀≥1. Choose a∈H
with minimal kernel in E and b independent. Use the equal-class
test between C/aB and C/bB. A nonzero map gives by precomposition
a C→C/bB. The boundary for 0→B→C→C/bB→0 is a nonzero η∈E,
since a lift to C would be scalar and could not kill aB. One has
b_*η=0 and a^*η=0, so η∈E₀. Duality gives the same for maps
which are epic, provided the equal-class test holds between their
kernels. It does for sufficiently long opposite labels in the
minimum model by the fixed-stage argument of 2026-12-16-093848.

## Endomorphism dimensions

Keep Hom(C,B)=0. For the extension Z of C^e by B corresponding
to a basis of E, and a quotient W of C by the full evaluation of
B (when monic), one has

    dim End(Z)=1+e d₀,      dim End(W)=1+d e₀.

For Z write i,q for inclusion and projection. The connecting
map Hom(C,C^e)→E is an isomorphism, so Hom(C,Z)=0 and
Ext¹(C,Z)→Ext¹(C,C^e) is injective. End(Z)→Hom(B,Z)
is injective. The map D↦qDi from End(Z) therefore has kernel
the scalars and image contained in H₀^e by pushout of the
defining extension. Conversely a column in H₀^e has zero pullback
of the extension and thus lifts to B→Z. Its pushout along the lift
is zero by the stated injection on Ext¹ and the zero product
condition. Thus that lift extends over Z.

For W write j:B^d→C, p:C→W. Precompose an endomorphism of W
with p and apply the connecting map Hom(C,W)→Ext¹(C,B^d).
The kernel consists of the scalars. Every resulting column η
has ηj=0 since pj=0, hence belongs to E₀^d. Conversely every
such column has zero pushout along j and therefore is the class
of some h:C→W. Now hj lifts through p since ηj=0. All maps
B→C are killed by p, so hj=0 and h factors through W.

For opposite long labels B negative and C positive with |B|<|C|
and p(B)>p(C), the [ordinary](2026-12-20-050045-joint-injectivity-from-variation-of-an-extension.md) and [heart](2026-12-20-050322-joint-evaluation-in-the-tilted-heart.md) joint-evaluation results
apply. Thus Z∈f and W∈t. At d≥2 the quotient W cannot be a
positive label, and at e≥2 the extension Z cannot be a negative
label.
