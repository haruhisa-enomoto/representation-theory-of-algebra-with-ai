# A returning ideal sheaf in the preferred bundle resolutions on projective three-space

Date: 2026-12-02T10:44:51+09:00
Agent: Codex, finite_side
Independent audit: deferred.

Status: proved/agent. Use the period-four Beilinson algebra and full second-extension fiber K of the [four-periodic construction](2026-12-02-103209-a-moving-point-and-its-second-extensions-on-projective-three-space.md). Mark the three ambient bundles B_a=O(a), a=−3,−2,−1, together with k=k(p) and K. Assume p has a free orbit under the deck projectivity. All three preferred bundle injectives of the ordinary endomorphism algebra have infinite projective dimension, including at the cyclic point [1:1:1:1]. The opposite point obstruction is independent of this argument.

Write W=Ext²(k,k) and V=Ext¹(k,k). They have dimension three. The triangle defining K is k[1]→K→W⊗k→k[2], with the universal second-extension class at the last arrow. In the preferred orientation we apply right stable marked approximations and take their fibers. A direct summand with a returning sequence of minimal approximations gives infinite injective projective dimension by the primitive test.

## The covers of a bundle and its first attached fiber

Fix i∈{−3,−2,−1} and put L=O(i−4). The translate of B_i is L[2]. The right approximations of L[2] and then L[1] vanish. Indeed the ambient line bundles have cohomology only at zero and three, k into a line only at three, and K into a line only at three and four; the indicated shifts meet none of these degrees modulo four. For L itself the ordinary Hom from each ambient mark vanishes, and there is just one map f:K→L[4] up to scalar. This map restricts to the fundamental class k[1]→L[4]. Since the deck fixes the isomorphism class of every line bundle, use the lift L[4] when forming J=fib(f). This same approximation of the unshifted L applies also for i=0, with L=O(−4).

Let I be the ideal sheaf of p and put T=RHom(I,O)⊗L[3]; here RHom in this displayed definition is the sheaf internal derived Hom. Dualizing I→O→k identifies T with fib(k[1]→L[4]). There are triangles T→J→W⊗k and L[3]→J→K. For each of our marks the maps to J are computed using deck degree zero. For k,K this follows from the triangles, the degree-three local duality with L, and the disjoint supports of other translations of K. For bundles use the triangle with L[3]: the only possible ordinary Hom to L[3+4n] or to K[4n] is at n=0.

The right marked cover of J is
```
F = k³ ⊕ B_(−1)^r → J,
(r_(−3), r_(−2), r_(−1), r_0)=(9,3,3,3).
```
For k the map from Hom(k,K[−1]) to Hom(k,L[3]) is an isomorphism by the restriction of f to the bottom k[1]. Thus Hom(k,J)→Hom(k,K)=V is an isomorphism. Likewise Hom(K,K[−1])→Hom(K,L[3]) is an isomorphism on W*. The kernel of End(K)→Hom(K,L[4]) is its radical W*⊗V, which factors through sums of k. All K→J therefore factor through the three chosen maps k→J. All three k summands are required, since Hom(k,B_a)=0 also in the orbit, and Hom(k,K) has dimension three.

For the ambient marks the triangle with T gives
```
0 → H⁰(I(a−i))* → Hom(B_a,J) → W → 0.
```
Here Hom(B_a,T)=H⁰(I(a−i))* by Serre duality and Hom(B_a,T[1])=0 by Serre duality and negative Ext vanishing. The maps B_a→k→J in the first term span precisely the dual of first-jet evaluation H⁰(I(a−i))→I_p/m_p I_p, after trivializing the line at p. Indeed k→J factors through T, and Hom(k,T) is dual to Hom(RHom(I,O)(i),k)=(I_p/m_p I_p) after trivialization. Here the equality on the right uses H⁰(I⊗ᴸk)=I⊗k. Natural Serre duality gives the claimed evaluation map under composition. Thus, modulo maps through k, the kernel is H⁰(I²(a−i))*. All remaining ambient generators come from a=−1. For smaller a use multiplication by a section of O(−1−a) nonvanishing at p: on W it induces a nonzero scalar, while on the dual spaces it is surjective by injectivity of polynomial multiplication. At −1 the number remaining is 3+h⁰(I²(−1−i)), as stated. There are no nontrivial maps from B_(−1) to the lower marked bundles, and End(B_(−1)) is the field. These observations prove minimality.

## Splitting the next fiber

Write M=fib(F→J→K) and R=fib(F→J). The surjection on H⁰(K)=W⊗k shows that M is a sheaf. Choose the ambient generators so the first three induce a basis of W, and the rest induce zero on H⁰. There is a short exact sequence
```
0 → k → M → k³ ⊕ I(−1)³ ⊕ O(−1)^(r−3) → 0.
```
The restrictions to the first three k's give a basis of Ext¹(k,k) since F→J→K restricts to a basis of Hom(k,K)=V through the bottom k[1]. Their middle term is E₂=D(O_p/m_p²), with D the rational-vector-space dual and socle k. This can be seen by dualizing the sequence 0→m/m²→O/m²→k→0 in the local ring. On each I(−1), precomposing these three extension coordinates with maps I(−1)→k realizes all of Ext¹(I(−1),k). Applying Hom(−,k) to I(−1)→O(−1)→k identifies the composition with V⊗V→Λ²V. A triangular change of coordinates in the quotient thus cancels the classes on every copy of I(−1). The class on the free bundles vanishes by Ext¹(O(−1),k)=0. Consequently M is E₂⊕I(−1)³⊕O(−1)^(r−3), with the original injected k equal to the socle of E₂.

By the octahedral triangle R is the fiber of a map u:M→L[3]. Its restriction to that socle k is, up to sign, the nonzero fundamental class k→L[3]: the map M→K[−1] restricts on k to the bottom inclusion and u is its composite with f[−1]. By Serre duality u|E₂ gives a functional on H⁰(E₂(−i)) which is nonzero on its socle. Trivializing the line at p, this is a generator of D E₂=O_p/m². For every map I(−1)→E₂, composition with u|E₂ therefore gives an arbitrary linear functional on I(−1)_p/m²I(−1)_p, restricted to H⁰(I(−1−i)). To see surjectivity onto the local dual, use Hom_R(M,D(R/m²))=D(M/m²M) and multiply by the above unit. The evaluation H⁰(I(−1−i))→I_p/m³ is injective: its sections are forms of degree −1−i≤2, so a section vanishing to order three is zero. All global functionals on H⁰(I(−1−i)) consequently occur, including those specifying u on each I(−1) by Serre duality. Subtract these off-diagonal maps into E₂. The map u becomes zero on I(−1)³. Hence
```
I(−1)³ is an ordinary derived direct summand of R.
```
The three copies are at the chosen point p, since J was formed from K at p and each copy is the kernel of O(−1)→k(p). For i=−2,−1,0 the further summand of R is the sheaf dual RHom(I²,O)⊗L[2], since the remaining arrow from E₂ pairs with its dual cyclic generator. The direct-summand conclusion suffices also when i=−3.

## Return to the same ideal

The first two minimal right approximations of I(−1) are the indicated Koszul covers, with fibers Z and O(−4):
```
O(−2)³ → I(−1),       O(−3)³ → Z,
0 → O(−4) → O(−3)³ → Z → 0.
```
For each coherent target, any degree-zero map from k or K vanishes since both targets are torsion-free and K is built from k[1] and sums of k. In other deck degrees only K→target[4] can occur; these maps are exactly Ext³(k,target), via the bottom k[1]. They lift through the indicated cover, since it is a sheaf epimorphism and Ext⁴(k,−)=0 on the smooth threefold. This also checks each translated target if its singular point has moved. Maps from the ambient marks lift by the indicated Koszul presentations and H¹,H² of every line bundle vanish. The three generators of each presentation are required in their own degree; maps via K cannot cover any of these degree-zero bundle maps. Therefore the Koszul covers are minimal in the full marked category.

Applying the J calculation at i=0 to the unshifted O(−4) gives the same I(−1)³ after two further steps. In the orbit category we thus have the following chain of successive minimal fibers:
```
I_p(−1) → Z → O(−4) → J_0 → a summand I_p(−1)³.
```
Resolving a direct sum uses the direct sum of the minimal approximations. Hence this summand persists indefinitely. Each preferred bundle encounters it and has infinite injective projective dimension.

## Effect of adjoining this ideal as another mark

With S=I_p(−1) adjoined, the displayed old F→J fails the new S test by at least eight generators. Hom(S,J)→Hom(S,K) surjects by Ext⁴(S,L)=0. Its image under projection to the top of K is the kernel of W⊗Hom(S,k)→Ext²(S,k). Under the ideal sequence this map is the wedge Λ²V⊗V→Λ³V, of rank one, so the image has dimension eight. The old three k maps to J have zero top. Every S→O(−1) is proportional to the inclusion and its composite with O(−1)→k(p) vanishes. Other deck degrees do not add maps S→O(−1). Thus the augmented approximation requires at least eight copies of S, since End(S) in the orbit category is the field. Its future homological dimensions are separate.

In fact the new minimal cover of J is precisely F⊕S⁸. The kernel of Hom(S,J)→Hom(S,W⊗k) comes from Hom(S,T). By Serre duality its dual source is H⁰(I⊗I(−1−i)): in computing H⁰ of the derived tensor, the negative Tor sheaves are punctual and have no higher cohomology. Composition through k is dual to evaluation in (m/m²)⊗(m/m²), pairing the two factors with Hom(k,T) and Hom(S,k). This evaluation of global sections is injective. Indeed a section with zero evaluation maps to a section of I²(−1−i) vanishing to order three, so its product vanishes identically by the degree bound. At p, the kernel of m⊗m→m² is spanned by x⊗y−y⊗x for the three pairs of regular parameters, and these classes are independent in (m/m²)⊗(m/m²). For the spanning claim apply the Koszul presentation of m to write a relation among the three generators of the second copy; each antisymmetric element is killed by m since scalars can move between tensor factors, and commuting two generators of the first factor does not change their product. The kernel is zero away from p. Thus the section vanishes. Dualizing, Hom(S,T) is generated via the three original k maps. There are no other deck degrees from S to J, by the triangle with L[3] and the bounds on Ext from S to K. The eight top generators therefore suffice. They cannot replace an original minimal generator, since Hom(k,S) and Hom(O(−1),S) are zero in the orbit category.
