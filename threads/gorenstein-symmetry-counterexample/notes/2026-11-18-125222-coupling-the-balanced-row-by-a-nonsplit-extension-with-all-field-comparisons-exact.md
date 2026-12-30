# Coupling the balanced row by a nonsplit extension with all field comparisons exact

Date: 2026-11-18T12:52:22+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

**Correction of November 18, 2026.** [The replacement plane defining the 597-dimensional coefficient](2026-11-18-130258-the-quartic-row-relation-and-the-two-boundary-coefficients.md).

Over ℚ there is a connected 597-dimensional family with graded determinant one, an ordinary nonsplit first product and an ordinary nonsplit surjection defining the left triangular action. Their extension spaces have dimensions two and 36. All derived first-product field comparisons are isomorphisms. The intermediate component of the second and third signed powers of its simple vanishes, while the fourth power contains 48 copies of that simple in shift two. The auxiliary right id is five and the left id is infinite. All six old right primitives have infinite id.

## A boundary submodule with equal s and z actions

Let V=span(e,f,h), W=V⊕kz, and use A₀=k² for the return coefficient of e₀J. In its [old presentation](2026-11-18-121526-every-paired-source-over-the-five-vertex-core-has-two-infinite-regular-dimensions.md) there are no relations at vertex three; at four the relations are F(A₀)s, where F(u)z=−ωu. Let d₀x=sx+xs on the exterior generators. The map d₀:V→Λ²V is an isomorphism and d₀z=0. Set

    K₀ = {γ∈Λ²W : γ(d₀x−zx)=0 for all x∈V}.

Projection from K₀ to Λ²V is an isomorphism. Indeed in γ=q+zp the three equations determine p uniquely from q by the perfect pairing of V with Λ²V and the isomorphism d₀. Define a right submodule X⊂e₀J by

    X₃=K₀(s−z)⊗A₀,       X₄=(zΛ²V⊗A₀)s,

with the second space taken in the quotient at four. Both spaces have dimension six. Right multiplication by z is an isomorphism between them; the z-divisible s coefficients meet F(A₀)s trivially and give the entire six-dimensional s component modulo those relations. Right multiplication by s agrees with z since (s−z)²=0. For x∈V, multiplying γ(s−z) by x has pure exterior component γ(d₀x−zx)=0 and therefore belongs to X₄. This verifies the submodule and both asserted isomorphisms.

Let W₁ be a twelve-dimensional Lie coefficient with trivial sl₂ action and central action 1+N, where N consists of six size-two nilpotent Jordan blocks. Put E=D N(W₁) as a right Γ-module. The duals of the trivial six-dimensional central-character-one quotient of W₁ give six copies of D N(k,1) inside E. Embed X in these copies: identify its last space with the six coefficient lines, and map its vertex-three vector to the four functionals given by its exterior arrow images in that last space. This is injective since the z arrow is invertible, and commutes with s since s=z on both modules on this edge. Put W'=E/X.

Both J⊗^L D E and E⊗^L J vanish, by filtration by the [central-character-one module](2026-11-18-122242-a-cone-over-the-old-base-and-the-complete-auxiliary-return-test.md) and its reflected dual. For L=N(k,0), one also has E⊗^L L=X⊗^L L=W'⊗^L L=0. For E use the distinct central characters on its successive quotients. For X the Lie cochain on its dual uses the invertible s; use the triangle for W'.

## The two nonsplit products

There are 36 extension parameters in Ext¹_{Γᵒᵖ}(X,W'). To see this, note that X is generated at three and has right projective dimension one, its relations lying at four. Hence Ext¹(X,E)→Ext¹(X,W') is onto. By field duality and the [Lie resolution](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md), Ext¹(X,E) is the cokernel of the map on Homₖ(W₁,k⁶) sending φ to −φN, using z=s to identify the two output spaces. Its dimension is 36. The map Ext¹(X,X)→Ext¹(X,E) factors through the six character-one copies. On the Lie cochain their inclusion induces pullback along W₁→W₁/im N. Every such pulled-back linear map is a multiple on the right of N, because im N=ker N. Its class in the cokernel vanishes. This proves the 36-dimensional assertion and shows that every extension class below lifts through E.

Use any nonzero class 0→W'→B→X→0. Take P=Γe₀=S₀, C=D B and h:P⊗B→J given by the surjection to X followed by its inclusion. Independently use any nonzero class 0→L→M'→I→0 with I=J e₀, as in the [two-dimensional first-product space](2026-11-18-125028-a-nonsplit-full-product-with-isomorphic-field-comparisons-at-every-depth.md). The first product f is this surjection. Thus neither surjection splits. In the coupled triangular construction write Q=K⊗_Λ^L−, Q'=−⊗_Λ^L K and T=S_p.

Here dim B=12v and dim M'=v+(2,2,0,0,0)ᵀ. The determinant is one by the [graded formula](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md). Also B⊗^L L=0 by the extension defining B, and J⊗^L L=0. Hence Q(iL)=0 and every B⊗J^j⊗M'→B⊗J^j⊗I is an isomorphism for j≥0. The old base has dimension 83 including g. The four old ideal entries have dimensions 256,4,192,12, and the cyclic sources together with their arms and socle entries add 50. These give dimension 597.

## Delaying the intermediate simple

For each n≥1, W'⊗J^n P=(X⊗J^n P)[1], since EJ=0. The old ordinary modules J^n P for n=1,2,3 have highest vertex n of dimension 2ⁿ. Tensoring with the right two-row module X gives zero at n=1,2 and an ordinary field space of dimension 48 at n=3. Thus B⊗J^n P vanishes likewise at n=1,2; at n=3 the exact triangle with source W' splits over the field into a vector space of dimension 48 in shifts zero and one. The shifted W' part maps to zero under h, which factors through the quotient X.

One has QT=iM'[1] and Q(iM')≅Q(iI). On any iZ the tensor has old component JZ and intermediate component BZ, with structural arrow induced by h. It follows that Q²T=i(J²P)[1] and Q³T=i(J³P)[1]. At the next step the shifted 48-dimensional field kernel just calculated has zero structural arrow. It gives T⁴⁸[2] as a direct summand of Q⁴T. To see the splitting at complex level, choose the corresponding summand of the complex of field spaces. The structural map P tensored with it is zero in the derived category because it factors through X. The description of triangular modules by a structural arrow then splits off that copy of T; P is projective and the field complexes are formal. Thus T has infinite signed orbit.

For an original right regular evaluation take Z_d=D(e_dJ). Then E⊗Z_d=0. Indeed the [four-degree Serre duality for Lie modules](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md) on the right converts RHom(E,e_dJ) to the reversed dual of RHom(e_dJ,E), and the latter vanishes by J⊗D E=0. Hence W'⊗Z_d=(X⊗Z_d)[1]. Since X has pd one, X⊗Z_d is a field complex in shifts zero and one, and its map to itself shifted by two is zero. It follows that B⊗Z_d contains the W' term as a split field kernel of the projection to X⊗Z_d. The Euler characteristics of X⊗Z_d are (−72,−240,−300,−168,−36), by (dim X)ᵀG⁻¹J_cᵀ. At every d the structural arrow therefore vanishes on a nonzero field summand, even though B→X is nonsplit. It gives a shift of the recurrent T in the tensor source, which maps to zero in D(e_dΛ).

At p one has Ext⁴_{Γᵒᵖ}(B,B)≅Ext⁴(W',B)≅Ext⁴(E,B)≅D Hom(B,E). The first two identifications follow from pd X=1 and the two short exact sequences, and the last is right Lie duality. Hom(B,E) contains the nonzero composite B→X→E. Thus the field component B⊗D B of the p evaluation has a nonzero fourth shift. Its image under h is zero since X has pd one. This splits off T[4] in the source and gives T[5] in the regular cone. The six old right primitives are all infinite. The usual auxiliary resolution at g gives right id five, since Hom(P,M') has dimension three.

## The opposite return after applying one tensor

For Ind Z=Z⊗_Γ e_ΓΛ, the map on the full p component in Q'Ind Z is Z⊗f. Hence Q'Ind Z=r(Z⊗J) whenever Z⊗L=0, by taking the cone of the inclusion of that full p component. In particular Q'Ind E=0. The class of B→X lifts through E, so after applying Q' to the triangle on Ind W'→Ind B→Ind X its connecting map vanishes. The resulting triangle splits with kernel Q'Ind W'.

For any right old Γ-complex Z, apply Q' to the induction triangle D T⊗(ZP)→Ind Z→rZ. The first comparison is

    Ind B⊗ₖ (ZP) → Q'Ind Z.

It factors through Ind X tensored with ZP. Indeed on the old H term it is induced by the left structural action P⊗B→J, which factors through X; the first-product domain on D T is zero. Consequently the natural map Ind W'⊗ₖ(ZP)[1]→Q'rZ becomes a split injection after applying one more Q'. This follows by using the split kernel of Q'Ind B→Q'Ind X in the cone of that comparison.

For Z=W'J³ the field complex ZP=k⁴⁸[1]. The earlier vanishings W'J P=W'J²P=0 and W'⊗L=0 give (Q')³Ind W'=rZ. Therefore (Q')⁵Ind W' contains 48 copies of (Q'Ind W')[2]. The latter input is nonzero because W'J³P≠0. It follows that Q'Ind W' has infinite orbit. Finally take Z=D M'. Its field complex ZP has dimension three. The natural map from Ind W'⊗(ZP)[1] into Q'rD M' has zero composite to the transpose auxiliary target D T[1], by induction adjunction. After applying one Q' its image is a split copy of a recurrent input. Thus the transpose auxiliary cone has infinite orbit and the left g primitive has infinite id.

## Canonical implications

The direct inactive summand in the 444-dimensional example can be replaced by a genuinely nonsplit row without affecting exactness of any first-product field comparison. The recurrent field at the fourth tensor comes from the shifted quotient of an old Lie module, and its projection to the active boundary submodule is zero only after taking the relevant derived tensor. On the opposite side the defining extension loses its connecting map after one tensor because that map factors through an induced module already killed by the tensor.
