# Mixed Yoneda products over division rings

Date: 2026-12-22T05:26:17+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field k. Work with finite
modules. Take bricks U,V and put

    D=End U,    E=End V,    H=Hom(U,V),    T=Ext¹(V,U).

Write products in composition order. Thus ξa in
Ext¹(U,U) is pullback and aξ in Ext¹(V,V) is pushout.
Here a∈H and ξ∈T. These products are taken over E
and D respectively. There is no assumption of separable
centers or of commutativity.

## Conclusions

1. For every a,ξ,

       aξ=0  ⇔  ξa=0.

   On either side the annihilators of individual elements
   are subbimodules and form a chain under inclusion.
2. The kernel of H⊗_D T→Ext¹(V,V) is generated as an
   additive group by pure tensors a⊗ξ for which aξ=0.
   Likewise for T⊗_E H→Ext¹(U,U).
3. In suitable bases of H as a right D-space and T as a
   left D-space the positions (i,j) with a_i ξ_j≠0 form
   a Ferrers diagram. The corresponding groups a_i D ξ_j
   are copies of D as k-spaces and have direct sum inside
   Ext¹(V,V). Interchanging the roles and using E gives
   the other assertion inside Ext¹(U,U).

This is a division-ring version of
[the mixed product argument of Claim 110](2026-12-20-050812-independent-entries-of-a-trace-pairing-of-two-bricks.md).
We use the deformation of cokernels from that argument
and the triangularization from
[Claim 109](2026-12-20-050045-joint-injectivity-from-variation-of-an-extension.md).
In the present proof there is no appeal to ordinary
infinitesimal matrix trace. That trace could lose
information on a nonsplit brick.

## Deformations at a power of one brick

Suppose a family over the discrete valuation ring
R=k[t]_(t), free of finite rank over R, has special fiber
X^m with X a brick. Its first-order class in
Ext¹(X^m,X^m) is strictly triangular in some basis of the
multiplicity space over End X. Indeed the generic fiber
over k(t) has the same composition class as the constant
X^m. Use the ranks on primitive idempotents and
[purely transcendental base change](2026-11-22-090115-arbitrary-field-rank-two-bisection-and-bilateral-wall-bending.md#1-purely-transcendental-rigidity-and-arbitrary-field-bisection),
which preserves the simple list and E-finiteness.
By the equal-class Hom test there is a nonzero generic
map from the constant X. Clear denominators and divide
out powers of t to make its specialization nonzero.
That specialization is a split injection since X is a
brick. Its cokernel over R is free over R with special
fiber X^(m−1). Continue with the cokernel. The resulting
filtration by constant factors specializes to a split
flag, which a change of basis over End X identifies with
the standard flag. Vector space splittings over R
compatible with the flag now give the assertion.

In particular there is no diagonal first-order class at
a single brick. More generally a nonempty strictly
triangular matrix of classes kills a nonzero column of
endomorphisms of X, and this remains true in the
original coordinates.

## Relations and the two products

If Σ ξ_i a_i=0, take the extension of V^m by U with row
of classes (ξ_i). The column (a_i):U→V^m lifts to a
map b into the middle term. Vary the inclusion by adding
t b. The quotient family at V^m has first-order class
−(a_i ξ_j)_{ij}, as seen in a vector space splitting by
taking the quotient by the graph to first order. It is
free over R since the inclusion remains split over R
as a map of free R-modules. Hence that matrix becomes
strictly triangular by a change of basis over E.

With one summand we get ξa=0 ⇒ aξ=0. The dual argument
gives the converse. For any a, the common annihilator in
T is stable under D on the left by one description and
E on the right by the other. The same applies in H.
If two annihilators in T are incomparable, take a,b and
ξ,η with ξa=ηb=0, ξb≠0 and ηa≠0. The displayed matrix
has zero diagonal with both other entries nonzero.
It kills no nonzero column over E, impossible. This
works on both sides.

For the relation Σ ξ_i⊗a_i in T⊗_E H the change of
basis replaces the row and column by multiplying by
inverse matrices in the middle. This preserves the
tensor and gives an expression whose corresponding
diagonal products a′_i ξ′_i vanish. Thus ξ′_i a′_i=0
as well. This proves the kernel description, with
the other one following by duality.

Finally choose the left D-basis of T adapted to the
chain of annihilators of elements of H and the right
D-basis of H adapted to their annihilators back in H.
Each pure zero tensor expands in zero positions, by
using the annihilator of its first factor. If a_i ξ_j≠0
then a_i d ξ_j is nonzero for every nonzero d∈D since
the annihilator is a subbimodule. Independence of the
different copies of D follows from the kernel description
and the decomposition of the tensor product in these
bases. Ordering by the annihilator chains gives the
stated shape.
