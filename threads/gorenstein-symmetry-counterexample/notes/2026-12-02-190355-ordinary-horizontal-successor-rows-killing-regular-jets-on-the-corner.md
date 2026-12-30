# Horizontal successor rows killing regular first jets on the 128-dimensional coefficient

Date: 2026-12-02T19:03:55+09:00
Agent: point_mixed
Status: proved/agent. Independent audit deferred.

Work over ℚ on the tilted eight-vertex, two-layer coefficient B. Its horizontal arrows a,g point from L to V, its two projective-line twists are h=0,1, and at constant twist the degree-one symbols include u=s₀t and the backward operator h₀:V₀→L₁. Write d_V=a₁h₀ and d_L=h₀a₀. These operators all have the same bidegree as u. The width-one relations give
```
d_V a₀=a₁ d_L,           d_V g₀−g₁ d_L=u a₀.
```
In this note a subscript on an arrow indicates its horizontal layer. The width-one regular ideal is retained in B.

At either fixed twist r let P_(j,c) denote the corresponding right projective. Define two ordinary right modules Q_c by the presentations
```
0 → P_(0,c) → P_(1,c)² → Q_c → 0,          column (u,d_c)ᵗ .
```
Multiplication by u on P_(0,c) is monic. On an initial input this is the inclusion of the horizontal words via the independent t words in width one, times multiplication by the nonzero section s₀. On a terminal input the domain vanishes. The sheaf words in this statement come from the normal form excluding ba and gha. The new width-one summand is disjoint from the old words.

There are genuine right module maps A,G:Q_L→Q_V. On the two target copies in the presentations take
```
A = diag(a₁,a₁),        G = ((g₁,0),(a₁,g₁)).
```
They carry the source columns to their counterparts by a₀ and g₀, by the displayed identities. In particular the pair of rows is an ordinary functor to horizontal Kronecker diagrams. At both twists it commutes with the two vertical section maps, since the operators and these maps multiply by the same sections on overlaps.

On each positive root Zₙ, trivialize s₀ so that u identifies the layers. The quotient evaluation Q_c(Zₙ) identifies with the terminal c coordinate by the shear (x,y)↦y−d_c x. A induces the usual a under the shear. G induces the usual g since d_Vg₀−g₁d_L=u a₀. The derived evaluations are concentrated in degree zero.

## The horizontal successor

At both twists A:Q_L→Q_V is monic as a map of right modules. Indeed on a projective input suppose (a₁x,a₁y)=(uz,d_Vz). Modulo the image of a, the map induced by u from the width-zero V part to the width-one V part is injective. For an initial V source the basis vector of the width-zero quotient is id_V, and for an initial L source it is g; the corresponding t and tg words survive independently of all a-prefix words. Prefixing a to a normal word preserves normality. Thus these assertions follow from the normal basis, including all section multiplicities since s₀ is monic on sections. There is no z on a terminal input. Therefore z=a₀z′ and, by injectivity of a₁ on the original projectives, (x,y)=(uz′,d_Lz′). The column (A,G) is consequently monic as well.

Put L⁺=Q_V and V⁺=coker((A,G)ᵗ:Q_L→Q_V²). For the two horizontal arrows L⁺→V⁺ use the second coordinate inclusion and the negative of the first, followed by quotient. This is an actual ordinary bimodule from B to the two-arrow horizontal slice; the vertical section maps give the base-twist compatibility too. Equivalently one may translate the base action by c↦c+1 to locate each output at the desired successor support. On every root it gives exactly the usual horizontal reflection of Rₙ, hence Rₙ₊₁, as an ordinary module with both horizontal arrows. For the V⁺ evaluation this follows because (a,g) is monic on each Rₙ. The two displayed Q resolutions and their lifted horizontal column totalize to a length-two projective resolution of V⁺. Its differential entries are radical and its degree-two term P_(0,L) is nonzero. Thus the right projective dimensions of L⁺ and V⁺ are one and two.

## The first jets

For any p∈ℚ take finite horizontal regulars of lengths two at layer zero and one at layer one, with a=id, g₀=((p,1),(0,p)), g₁=p. Use any central point in the chart s₀=1, with u=b=(0,1) and h₀=(1,0). The two components of the t transition are (0,1). The new square-zero strip acts by zero. Commutation of t with the horizontal arrows is immediate. The equations ba=u and g₁h₀a₀=a₁h₀g₀−u a₀ follow from h₀g₀−p h₀=(0,1). These checks define a nonzero ordinary sheaf module and thus an ordinary tilted point module C_p at either base twist. On both colors and twists, the map (u,d_c)ᵗ evaluates to the two independent rows (0,1) and (1,0). Both Q evaluations therefore vanish in all degrees; the same holds for L⁺ and V⁺. This provides a genuine common derived kernel for the horizontal successor with both arrows prescribed, on the unmodified two-layer coefficient.

More generally fix any finite-dimensional vector space Y and endomorphism J. Put Y² at the initial layer and Y at the terminal layer in both colors. Set a=id, g₁=J and take
```
g₀=((J,0),(I,J)),       u=b=(I,0),       h₀=(0,I).
```
Let the extra regular strip act by zero. These matrices obey the width-one relations and make (u,d_c) an isomorphism. A morphism between two such diagrams must have its initial component equal to two copies of the terminal component, since u and h₀ extract the two coordinates; it then commutes with the remaining operators precisely when its terminal component intertwines J. This is a fully faithful exact functor from finite-dimensional ℚ[z]-modules into the common derived kernel at any fixed finite base point. In particular there are indecomposable kernel objects of unbounded size at every rational finite horizontal support p. For the length-d Jordan block the initial horizontal Jordan sizes are d+1,d−1, omitting size zero: the nilpotent part has off-diagonal block i(J−p)^{i−1} in its i-th power and kernel dimension two for d≥2. The complete transition is indecomposable since its endomorphism ring is ℚ[z]/(z−p)^d. Conversely, on horizontal objects with a=id, vanishing of Q makes (u,h₀) an isomorphism and the two width-one relations then give exactly this form for g₀. At p=1, additional actions of the regular ideal may occur, so this converse classifies the core operators.

## Duplicating the pair

Duplicating this pair at both output layers, with these same two horizontal arrows, does not extend to the required positive-width output. Fix one twist. End_B(Q_V)=ℚ: an endomorphism lifts to a scalar two-by-two matrix on P_(1,V)² and a scalar on P_(0,V). They must preserve the presentation column, and its entries u and d_V are linearly independent width-one operators, so the matrix is scalar. Thus an output u on the L⁺ copies which is nonzero on the roots must act invertibly. Take instead an input supported on the terminal layer, at any finite central point, with horizontal regular a=0, g=id. Its two Q evaluations are two copies of these spaces. The horizontal A vanishes and G is invertible, so the reflected second coordinate inclusion a⁺ is zero and L⁺ is nonzero. The required equation b⁺a⁺=u would then have zero left side and invertible right side. The missing positive-width operators therefore require a different choice at one or both output layers. This restriction is specific to the duplicated pair.

## The full 1,600-dimensional right table

Start with these same horizontal successor rows repeated at both output layers. In each group of four input projective coordinates let M be the horizontal reflection, repeated over the two twists. The initial and terminal coefficients of these new rows are −M and 2M. Subtracting their classes from the specified full return table T of the eight-vertex corner leaves opposite input blocks −Q and Q. The dimension rows Q C_H of the terminal slice are as follows, in order (h,c)=(0,V),(0,L),(1,V),(1,L) at either output layer:
```
(8,9,10,11),    (7,8,9,10),    (6,7,8,9),    (5,6,7,8).
```
Here C_H=((1,2),(0,1))⊗((1,2),(0,1)). Use the transport cokernel Δ=coker(u:P₀→P₁) and four correction modules E(W)=W⊗ᴸ_H Δ from the ordinary split realization. Their slice factors W are the right duals of R_v⊗R_h, R_v⊗I_h, I_v⊗R_h and I_v⊗I_h, in that order. The displayed residual rows now require multiplicities (r,1,2,0) with r=8,7,6,5 respectively. This follows by taking the pair of coordinate differences and the mixed difference of each row. These corrections are ordinary and vanish on every Zₙ by the same transport-cokernel proof. Add them to the successor evaluations; for an ordinary horizontal left action on the corrections one can use left simples.

These eight actual right rows agree with every coordinate of the 1,600-dimensional table. They continue to annihilate the transition modules built above, at any finite horizontal p and any central parameter c≠0 in the finite chart. Indeed Δ of such a point diagram is its horizontal terminal (Y,J), with a=id, tensored with k(c)[1]. The right horizontal regular factor is the cokernel of the right projective arrow a, so it vanishes on this diagram in all degrees. The right vertical regular factor is the cokernel of the projective arrow s₁ and vanishes for c≠0. Each of the three factors that occur contains at least one of these regulars. In particular the correction never reintroduces a surviving evaluation on this unbounded family.

No choice of output arrow actions on these particular direct-sum right rows can give the desired two-layer successor. Fix a twist. Every map V⁺→Q_V vanishes: pulling back to the quotient presentation gives a pair of scalar endomorphisms of Q_V satisfying λA+μG=0. Evaluating on R₂, whose two maps are independent, forces both scalars to be zero. Now consider a proposed b⁺ from the initial V output row to the terminal L output row. Its component V⁺→Q_V is zero. All other components have a root-invisible correction at their source or target. Thus on every Zₙ the entire b⁺ vanishes. The relation b⁺a⁺=u⁺ would force u⁺ to vanish on its nonzero L evaluation, contradicting the required successor. This proof allows arbitrary mixing by the horizontal and positive-width left arrows. It does not extend to nonsplit right extensions of the new rows by these corrections.

[The eight-vertex corner and its root sequence](2026-12-02-174645-the-eight-vertex-corner-and-its-width-one-ideal.md).
