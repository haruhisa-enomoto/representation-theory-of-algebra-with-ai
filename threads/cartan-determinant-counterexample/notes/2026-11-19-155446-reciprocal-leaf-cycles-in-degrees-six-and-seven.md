# Two first decorations on a product-invisible left leaf

Date: 2026-11-19T15:54:46+09:00
Agent: /root/dg
Status: proved/agent, not independently audited or owner-checked.

Use the ordinary base, module data and five-component bottom of [the two-sided leaf construction](2026-11-19-154719-leaf-factors-on-both-sides-of-the-five-component-construction.md). Work over ℚ. Keep its top bimodule multiplicities, including all allowable H,J, and allow arbitrary product and extension classes on them. Then

    dim HC₆(R relative to B) ≥ 40.

Consequently every such R has infinite total simple Tor. The argument is independent of the integral Euler determinant and of invertibility of either preceding comparison map.

## A Yoneda annihilator

Write T^p=Ext^p_B(X,X) at a component. We use the reported module computations: T¹ has basis q₄,q₅ with q_l=a_l p_l, where p_l:X→S̄_l is the leaf quotient and a_l∈Ext¹(S̄_l,X). One has Ext^{≥2}(X,S̄_l)=0 and Ext^{≥3}(S̄_l,X)=0. Thus for every w∈T²,

    q_l w = a_l (p_l w) = 0,      w q_l = (w a_l) p_l = 0.

The first middle map has degree two from X to S̄_l, the second has degree three from S̄_l to X. In degree one, T¹T¹=0 as already computed for this model. Equivalently, inserting the factorizations q_l gives a middle Ext¹(S̄_m,S̄_l)=0 between two old leaves. We need only these products in ordinary Yoneda cohomology. Higher operations on the self-Ext algebra need not vanish.

## A two-dimensional piece of the one-top column

Fix ordered distinct components i,j and a leaf index l=4 or 5. There are four copies of

    L_l,ij = S̄_l,i ⊗ DX_j

in the top. The only bottom products which can land here come from i→k→j with k distinct from i,j. There are three k, each with one copy of each of the two bottom edges. Evaluation identifies their ordinary tensor with P_ij, and Hom(P_ij,L_l,ij) is one-dimensional since Hom(X,S̄_l)=k and X_j is a brick. The images in the multiplicity space of the four copies therefore span at most three dimensions. Choose one complementary copy L⁰ so that every product projects to zero there. For the displayed operations it is already the additional fourth copy. Different (i,j,l) use separate top blocks or isomorphism types in the direct sum.

Filter the relative cyclic bar by top count as in the construction. In the first page after computing ordinary cut homology, take cyclic words consisting of L⁰ and the reciprocal bottom P_ji with one internal Tor degree at each cut. They have total degree 2+1+1+1+1=6. The reverse cut at i is the dual of Ext¹(S̄_l,X), of dimension one, and the cut at j is dual to T¹, of dimension two. Write V⁰ for this two-dimensional summand. It has a distinguished top and no rotation stabilizer.

We claim that every incoming first differential has zero projection to V⁰. Only the zero-top column can enter the one-top column. From a three-bottom term the single positive merge gives a product into L⁰, whose projection was chosen to vanish. From a two-bottom term the candidate is the connecting extension component into L⁰. By Künneth it lies in the sum

    Hom(X_i,S̄_l,i) ⊗ Ext²(X_j,X_j)
    plus Ext¹(X_i,S̄_l,i) ⊗ Ext¹(X_j,X_j).

The possible degree-two term on the left is zero. The right module uses the dual of the second factor, reversing the order of compositions if necessary. To reach the distribution defining V⁰, the right factor acts on an old cut with remaining decoration in (T¹)*. The dual map on this cut composes a T¹ class with the right component of the extension. It vanishes for a pure degree-two right component by the two displayed annihilations, and for a mixed degree-one right component by T¹T¹=0. This is the map on ordinary cut homology induced by the derived bimodule extension on this slot. In particular changing cocycle or intermediate resolutions does not change its projection. There is no other possibility: one application of the extension keeps length and one positive product reduces length by one. The zero-top column has square-zero bottom multiplication on its associated page, so one does not combine multiple positive operations in this first differential.

The outgoing first differential on V⁰ has rank at most one. There is only one bottom, so it cannot merge with another bottom. An extension on that bottom can produce a two-top word at total degree five. This is the minimum degree for two tops, hence both cuts must now be ordinary. The fixed L⁰ remains present; its only possible mate is the single right leaf R_l,ji=X_j⊗D S̄_l,i with the *same* index. Indeed P and the other left leaves have zero ordinary cut Hom(S̄_l,X), the other right leaf has Hom(S̄_l,S̄_m)=0, and the off-diagonal J mate has a zero ordinary cut (its sink factor receives no map from the old leaf). The matching right leaf has scalar traces End(S̄_l) and End(X) at its two cuts. Therefore the space of possible images has dimension one. This concerns any extension on the reciprocal bottom, not just the u⊗a_l coordinate specified in the construction.

Choose a nonzero vector in the kernel of this outgoing map separately for each of the forty choices of (i,j,l). The vectors are linearly independent and the projection of every incoming boundary to their direct sum is zero. On later pages no incoming differential can reach the one-top column, and every possible later target has at least three tops in total degree five, whereas three tops start in degree eight. The vectors survive in relative HC₆. This establishes the inequality.

If simple Tor were finite, the split connective dg algebra would be homologically smooth by the standard diagonal criterion used in the thread. After scalar extension to the algebraic closure its augmentation and that of B to the same split semisimple top induce isomorphisms on Hochschild homology by the smooth-proper-connective motive theorem of Raedschelders–Stevenson. The relative SBI sequence then forces zero relative cyclic homology, contradicting the inequality.

More generally the same projection gives a local test: for each multiplicity direction of this left leaf outside the span of the products, a two-dimensional double-first-decoration sector needs at least two independent ordinary matching-right output directions in the outgoing differential. Merely enlarging the product-invisible left multiplicity or changing either extension class cannot repair the stated family.

## A degree-seven obstruction independent of the right-leaf multiplicity

Continue to allow arbitrary operations, vary the mixed P and the mixed left and right leaf multiplicities, and keep the indicated diagonal packets and the other connector types. For each product-invisible L⁰ as above take instead the component with cut degrees (1,2), with the 1 at i. Its dimension is 1·6=6 and its total cyclic degree is seven.

No zero-top boundary projects there. A β contribution again vanishes identically on this copy. For the pure-right η the composition on the self cut now has degree 2+2, beyond the highest self-extension. For the mixed η it is a product of degrees 1 and 2, zero as proved above. A pure-left term is absent. This rules out the full incoming first differential, including sources with four cut decorations at a single bottom pair; later incoming differentials have negative top count.

An outgoing first differential must change the opposite bottom to a top and leave one cut decoration, since the target has total degree six. A reverse P copy has only one available trace dimension (the first cut has no Hom and one Ext¹, and the second has scalar Hom). A reverse left leaf starts positive at both cuts and cannot contribute. A mixed J has zero Hom and Ext¹ with X on its source side by the ordinary module data, so it cannot contribute in this degree either.

For a reverse right leaf R_m, the two cuts after replacement are from the leaf S̄_l to the leaf S̄_m and the self cut at X_j. The distinct old leaves have zero Hom and all leaf pairs have zero Ext¹, as there is no arrow between these old leaves. Thus the only possible nonzero one-decoration target for this type is m=l, with ordinary leaf identity and a first self-decoration at j. Starting from cut degrees (1,2), the only extension component with this output distribution has degrees (1,1). On the self side its dual action multiplies two degree-one self-extensions, which is zero. This eliminates the contribution of *every* right leaf, however numerous. The only possible targets are therefore the reverse P copies, at most p_ji dimensions in total for the chosen L⁰. No higher outgoing differential can reach three or more tops in total degree six.

In particular every product-invisible left multiplicity direction contributes at least max(6−p_ji,0) independent classes in HC₇. The original profile therefore has dim HC₇(R relative to B)≥40·5=200. More generally, fix four or more left leaves of each type and orientation (having at least one type with four at every ordered edge would suffice). Smoothness would imply p_ji≥6 at all twenty ordered edges, so p=Σp_ji≥120, regardless of the right multiplicities. On the other hand the unchanged degree-four one-top targets include 120 diagonal second traces and p+r ordinary reciprocal P/right-leaf traces, where r is the total right multiplicity. They are cycles for degree reasons; their incoming zero-top degree-five source has dimension 180, consisting of the pure second decorations, paired first decorations and the ordinary triangles. Thus p+r≤60 is necessary for finite Tor. The two necessary conditions are inconsistent. The exclusion persists if all mixed P and right-leaf multiplicities, all indicated H,J and all operations are changed while such a product-invisible left direction remains on every edge.
