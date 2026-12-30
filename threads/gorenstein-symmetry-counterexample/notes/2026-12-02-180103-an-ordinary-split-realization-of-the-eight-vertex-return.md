# An ordinary realization of the 1,600-dimensional return on the eight-vertex corner

Date: 2026-12-02T18:01:03+09:00
Agent: point_mixed, with the right-row conservativity argument of Codex
Status: proved/agent. Independent audit deferred.

Work over ℚ. Use the two-layer coefficient B of dimension 128, the eight-by-eight return table T and restricted roots Zₙ of [the eight-vertex corner](2026-12-02-174645-the-eight-vertex-corner-and-its-width-one-ideal.md). Order vertices by increasing layer j, twist h, then colors V,L. There is an ordinary B-bimodule of dimension 1,600 with table T which takes every Zₙ to Zₙ₊₁ by derived tensor. The left width-one regular ideal acts nontrivially on this bimodule. Its right projective dimension is three. Both regular injective dimensions of the resulting 1,728-dimensional square-zero extension are infinite.

## A bimodule vanishing on the roots

The ordinary algebra of either single layer is H=K_v⊗K_h, the two-arrow Kronecker algebra in each of the vertical base and horizontal directions. The vertical arrows s₀,s₁ point from h=1 to h=0, and the horizontal arrows a,g from L to V. For each j write P_j for the direct sum of the four right B-projectives in layer j, as an (H,B)-bimodule with the left H-action given by composition. The cross-layer arrow s₀t gives an H-linear right projective map P₀→P₁. It is injective. Indeed at an initial input vertex the width-zero words embed as the width-one t words multiplied by the section s₀. The latter are part of the width-one normal basis, and multiplication by a nonzero section is injective. There is no terminal part in P₀. Write D for its cokernel. On any Zₙ the induced map between these projective evaluations is an isomorphism at both twists and both colors. Thus D⊗ᴸ_B Zₙ=0.

Let I_h be the horizontal injective left simple at L and I_v the vertical injective left simple at h=1, both of dimension (0,1) in their respective orderings. Let R_h be the regular horizontal with (a,g)=(0,1), and R_v the regular vertical with (s₀,s₁)=(1,0), both of dimension (1,1). Consider the four right H-modules W obtained by taking the linear duals of

1. R_v⊗R_h,
2. R_v⊗I_h,
3. I_v⊗R_h,
4. I_v⊗I_h.

For each, E(W)=W⊗ᴸ_H D is an ordinary right B-module vanishing on the entire root sequence by associativity. To check that it is ordinary it suffices to prove Ext_H^{>0}(D e_i,D_k W)=0 for every input vertex; D_k denotes vector-space duality. For an input in layer one, D e_i is the corresponding left H-projective. For an input in layer zero at twist r and color c its two pieces have the following external tensor descriptions.

- The width-one t words modulo s₀t times the width-zero words give the vertical regular (s₀,s₁)=(0,1) tensored with the horizontal projective at c. Indeed the vertical values at twist h are sections of O(1+r−h) modulo s₀ times sections of O(r−h). These quotients are the single point fibre at s₀=0, including the case r−h=−1.
- The one-backward-letter normal words and new ideal give the vertical projective at r tensored with a horizontal module Y_c in which a is monic. The sections of these words are those of O(r−h). The only mixing of the horizontal action with the preceding t words is by multiples of s₀t in the relations ba=s₀t and gha=ahg−s₀ta, so it vanishes in the quotient. At s₀t=0 the old normal words avoid ba and gha. Prefixing a to any composable normal word preserves normality and yields distinct words. The new regular summand has a=id.

Consequently the displayed pieces split as H-modules. For any horizontal Y with a monic, Hom_K(Y,R_h) has dimension dim V−dim L. Indeed its map at V is a functional annihilating a(L), and its map at L is then determined by g. This is the horizontal Euler value, so Ext¹_K(Y,R_h)=0. In the vertical direction the two regulars are at distinct points and have zero Ext¹. Injectivity of the other targets and the Künneth formula complete the check.

## The table

Let F₀ be the old two-arrow reflection on this coefficient, with the new strip ignored. Its ordinary bimodule is obtained by the same injective column of horizontal arrows as on the three-layer coefficient, or by restricting that bimodule to the corner. It carries Zₙ to Zₙ₊₁. Its K₀ table A has four diagonal copies of the matrix ((2,−1),(1,0)).

In the eight rows of T−A the two four-column layer blocks are −Q and Q. The following table gives the row of Q and four nonnegative multiplicities in the order of the W's above.

| Output (j,h,c) | Q | Multiplicities |
| --- | --- | --- |
| (0,0,V) | (12,−9,−6,5) | (12,3,6,2) |
| (0,0,L) | (9,−6,−5,4) | (9,3,4,2) |
| (0,1,V) | (6,−5,0,1) | (6,1,6,2) |
| (0,1,L) | (5,−4,−1,2) | (5,1,4,2) |
| (1,0,V) | (10,−8,−6,5) | (10,2,4,1) |
| (1,0,L) | (8,−6,−5,4) | (8,2,3,1) |
| (1,1,V) | (6,−5,−2,2) | (6,1,4,1) |
| (1,1,L) | (5,−4,−2,2) | (5,1,3,1) |

To check this arithmetic let C_H=((1,2),(0,1))⊗((1,2),(0,1)). The four multiplicities give a sum W with right dimension vector Q C_H. Thus its class in the right H-projective basis is Q. Since D is the cokernel of P₀→P₁, E(W) has right projective coefficients (−Q,Q). This proves the table row by row.

## A nonzero output action and the resulting infinite dimensions

First equip the corrections with left simple actions. A nonzero action of the width-one regular strip is obtained by assembling three copies of the first E(W), one each at (0,0,L), (1,0,L), (1,0,V). Each occurs with positive multiplicity. On these three copies use the external product of E(W) with the following fixed ordinary left B-module. Its three listed coordinates have dimension one. Both terminal horizontal arrows act by the identity. The generator of the new width-one strip from the initial L to the terminal L at twist zero acts by the identity; its two horizontal images agree at terminal V. All old positive-width arrows and all remaining generators act by zero. This defines a representation. The displayed regular target gives precisely the required left horizontal action on the strip, its source has the right L-simple action, and at twist zero the selected generator is the constant section of O(0). Compositions involving any nonzero vertical source or target outside these coordinates vanish. The remaining correction copies retain left simple actions.

Adjoin this ordinary correction bimodule to the old reflection bimodule by direct sum and denote the resulting derived functor by G. The added strip acts nontrivially since E(W) restricts to W on the terminal input layer. The correction vanishes on all Zₙ. Its dimension table together with that of F₀ is the prescribed T C. In particular its total bimodule dimension, including F₀, is 1,600.

For any of the four W, tensor a minimal projective H-resolution with the two-term P₀→P₁ and totalize. The resulting terms are projective right B-modules and resolve E(W) by the established acyclicity. Every same-layer differential is radical, as is the cross-layer differential. Hence this resolution is minimal of length pd_H(W)+1. The product of the two dual regulars has projective dimension two, by taking the external product of their length-one minimal resolutions. The other W have projective dimension at most two. Since the old row bimodule has right projective dimension at most one, the full bimodule has right projective dimension three.

The unbounded second self-extensions along the Zₙ rule out finite left regular dimension by the corner argument. To test the right side, note that G=F₀⊕S as an exact functor, so G^{m+1}GᴿZₙ contains F₀^{m+1}F₀ᴿZₙ as a direct summand for each m≥0. The ideal-annihilating splitting in the corner note applied to F₀ gives a retract Zₙ₊ₘ in this last object for n≥2, together with the summand F₀^{m+1}F₀ᴿ i_(0,L)k(n)[−2]. This further summand is nonzero, since both the old K₀ action and its right adjoint are invertible and the point evaluation has nonzero class. Thus G^{m+1}GᴿZₙ cannot be isomorphic to the indecomposable GᵐZₙ, ruling out finite right regular dimension.

## Changing the left actions alone

More generally, suppose an ordinary bimodule with this class contains the old right evaluation row as a direct summand at each output vertex. The old evaluation rows jointly detect every bounded complex: the L row evaluates the old V coordinate, and the new V row is the cone of the joint map from old L into two copies of old V. Simultaneous vanishing on all vertices forces the input to be zero. This remains true for the enlarged ordinary rows under any compatible choice of left arrows. Thus the derived functor G is conservative. A finite right side would make an iterate of G carry its counit to an isomorphism; conservativity then gives the counit itself and, by the triangle identities, the unit. But an equivalence acts invertibly on K₀, whereas the corner table has rank four out of eight. Any realization of this table giving finite right regular dimension must change the right modules sufficiently to lose their joint detection property.

## The full 2,272-dimensional bimodule

For the original twelve vertices let F be the ordinary two-arrow reflection, of bimodule dimension 896. Subtracting its six diagonal reflection blocks from the full 2,272 table gives zero in the last four rows and last four columns. The upper-left eight-by-eight block is precisely T−A above. Inflate the correction bimodule S from the initial corner on both sides, letting all terminal vertex spaces be zero. The right projectives of the initial corner remain right projectives of the full coefficient, since no paths enter the first two layers from the last. The same minimal right resolution therefore computes the inflated correction on any input by first restricting the input to these two layers. In particular it annihilates each Xₙ. Left inflation is exact and satisfies the full relations, since an arrow entering the removed layer acts by zero.

Thus F⊕S is a genuine ordinary bimodule advancing all Xₙ, with the complete prescribed table and right projective dimension three. The correction has dimension 1,376 and the full algebra has dimension 560+2,272=2,832. Its left regular injective dimension is infinite by growth of second self-Ext. Its right side is infinite already in the initial eight-vertex corner, since finite right dimension would bound that corner. The same right-row conservativity argument holds on twelve vertices for any other coupling that retains all the old reflection evaluations as right-row summands.
