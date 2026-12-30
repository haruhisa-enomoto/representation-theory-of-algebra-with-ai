# The first raising module detects every original product

Date: 2026-11-18T15:56:33+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Use the [triangular algebra with a signed first product](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md) on the characteristic-zero five-vertex pair Γ,J, with column P₀=Γe₀. Its old ideal is J⊕U⊗ₖB, its intermediate row is C, its structural map is (g,α⊗q) with g:C→R₀=e₀J, q:C→B and α:P₀→U, and its first product is (f_J,f_U):M→I⊕U with I=Je₀. Here B e₀=k. Write Q for signed derived tensor, i for old inflation, T for the intermediate simple and Vα=(U,k,α) for the pointed module. Tensor powers and pairings below are derived, except when indicated.

Suppose U≠0, q≠0, dim B=v=(1,4,6,4,1), B⊗^L J=0, R₀⊗^L D B=0 and B⊗^L U=0. Then the associated ordinary algebra has infinite right regular injective dimension for every first product, every g and every pointing. In particular this holds for B=G₀/xG₁ whenever the exterior coefficient matrix Dₓ is invertible and the x-arrow complex on U is exact. The point presentation, its dual and the row calculation giving the two vanishings for J are in the [exterior point computation](2026-11-18-151753-the-rank-one-exterior-quadric-excludes-every-joint-row-in-the-balanced-filtration-construction.md#returning-points-on-the-entire-projective-quadric). In its kernel and cokernel formula an invertible Dₓ gives zero.

## An embedding into the first raising module

Let Lⱼ=N(Vⱼ,j+2) and Hⱼ=D Lⱼ. The old right tensors are H₀J=0 and HⱼJ=Hⱼ₋₁⊕Hⱼ₋₁[1] for j>0. In particular every Hⱼ has unshifted predecessors of arbitrary length. In I the spaces at zero and one are both S=k². Its exterior arrows are Dₑ=2E, D_f=2F, Dₕ=H and D_z=1, with E=e₁₂, F=e₂₁, H=diag(1,−1). Its s arrow is zero. These are the [original column matrices](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md#bimodule-and-tor-e5e13-pages-68).

There is an injection I→L₁. At zero it sends v to ω⊗Av, with ω=efhz and A=E−F invertible. At one use the unique element in Λ³(k⁴)⊗k² whose left wedge with x equals ω⊗A Dₓv for each exterior letter x. This prescription commutes with the exterior arrows. Since d₀ vanishes on exterior cubics, the remaining s-arrow equation is

    2EAE + 2FAF + HAH + 3A = 0.

It follows from EAE=−E, FAF=F and HAH=−A. The map also injects at one because z acts isomorphically on I. Thus if f_J≠0 then Hom(M,L₁)≠0, by composition, and H₁⊗M has nonzero ordinary homology. The least d with H_d⊗M≠0 is at most one.

## The last nonzero field

For any initial triangular module Y write Xₐ=(QᵃY)_Γ and Vₐ=(QᵃY)ₚ. The signed triangle gives

    Vₐ₊₁ = C⊗Xₐ,
    Xₐ₊₁ = cone(M⊗ₖVₐ → J⊗Xₐ ⊕ U⊗ₖ(B⊗Xₐ)).

The first component of the arrow factors through I⊗ₖVₐ by f_J and the structural map P₀⊗ₖVₐ→Xₐ. Tensoring by B gives B⊗Xₐ₊₁=(B⊗M)⊗ₖVₐ[1], since BJ=BU=0.

Suppose Q eventually kills Y and b is the last index with V_b≠0. For a>b the old transition contains J⊗Xₐ as a direct summand. Eventual death and the unshifted predecessors of Hⱼ give Hⱼ⊗Xₐ=0 for every j and every a>b. If B⊗M≠0, then B⊗X_{b+1}≠0. The old transition from b+1 to b+2 also contains U⊗ₖ(B⊗X_{b+1}) as a direct summand. Hence all Hⱼ⊗U vanish.

More generally, whenever all Hⱼ kill U and Y has old input U or zero, the existence of such a last field forces every Hⱼ to kill M. Indeed if d is the first index detecting M, all Hⱼ with j<d kill every Xₐ by induction in the displayed triangle. Thus H_d⊗J⊗X_b=0, including d=0. Its added target vanishes as well. The cone gives H_d⊗X_{b+1}=(H_d⊗M)⊗ₖV_b[1]≠0, a contradiction. This argument needs no vanishing of B⊗M and no bound on d.

It remains to treat B⊗M=0 when f_J≠0. For old input U or zero, B kills every Xₐ, including the initial one. At the least detecting index d≤1 the old target H_d⊗J⊗X_b vanishes whenever b≥1. For d=1 it is a sum of shifts of H₀⊗X_b, which is zero for b≥1 by H₀⊗M=0 and H₀J=0. For d=0 the target is always zero. This again contradicts the nonzero source at the last field.

For Y=T a last field at b=0 has zero old target as well. For Y=Vα and b=0 only d=1 could give a nonzero target. It is H₀⊗U together with its shift by one. The map must be an isomorphism, as H₁ kills X₁. It factors through H₁⊗I=(H₁J)e₀, concentrated in degrees zero and one. The Euler characteristic of H₀⊗U is zero, since H₀ and B both have dimension vector v and BU=0. If H₀⊗U is nonzero it has positive homology and the target has homology in degree at least two. If it is zero the nonzero source cannot inject. Both possibilities exclude b=0.

We have proved that for f_J≠0 both T and Vα survive every power. For Y=iU the initial field is zero, so eventual death permits no nonzero field at any step. In this case the old transitions are just J, since BU=BJ=0. Conversely those transitions and zero fields suffice for death. In particular,

    Q eventually kills iU  ⇔  JⁿU=0 for some n and C⊗JᵃU=0 for every a≥0.

## How positive field classes enter the ordinary regular resolution

At an old vertex l with U_l≠0 the signed forward regular input has old component D R_l⊕(D B)ᵈ, d=dim U_l. Its field complex is in homological degrees at most zero. Consider one copy of D B. In any positive degree j its structural field maps only to the added coefficient U⊗Torⱼ(B,D B), since R₀⊗D B=0. The signed arrow to the added part factors over the field through the nonpositive input field and has zero projection to this block. The remaining old input components land in their own added blocks.

Consequently a nonzero class of Torⱼ(C,D B) in the kernel of q gives T[j] as a summand of the evaluated source. Any independent image gives Vα[j]. A complement of the image in Torⱼ(B,D B) gives iU[j]. To obtain the splittings, split the field complexes into their homology and choose bases for the image and kernel of q in each degree. Maps from P₀ into the old complex in a fixed degree are computed by its bottom homology since P₀ is projective. The structural maps on this isolated block are α times the indicated vector maps. All these positive shifts map to zero in the ordinary evaluation target. This is the [signed regular test](2026-11-18-151212-the-original-field-projection-must-cover-all-first-extensions-in-the-opposite-orientation.md#the-original-projection-in-every-positive-degree) on the specific D B input.

There is some positive self-extension of B, since χ(B,B)=0 by its dimension vector and its endomorphisms include the identity. Hence a finite right side must kill at least one of iU and Vα. If T and Vα persist, it must kill iU and must have Extʲ(C,B)=0 for every j>0.

For f_J≠0, eventual death of iU now gives JⁿU=0 and C⊗U=0. By the [enveloping algebra dimension identity](2026-11-18-155633-the-enveloping-algebra-forces-balanced-dimensions-for-modules-killed-by-the-original-ideal.md), dim U=t v for a positive integer t. The two Euler characteristics satisfy χ(C⊗U)=t χ(RHom(C,B)), as is seen on each right projective. The zero on the left and the positive Ext vanishings therefore give Hom(C,B)=0. This contradicts q≠0.

For f_J=0 the old restriction of QY always contains J⊗Y_Γ as a direct summand. If either iU or Vα dies then JⁿU=0, so all Hⱼ kill U. Under finite right regular dimension some H_d must detect M. Otherwise right inducing Hⱼ through the triangular and full degree-zero bases gives ordinary right modules of projective dimension 4+2j for all j. Indeed each Hⱼ kills both M and U, the new source columns disappear on its induction, and the old ideal tensor acts just by J, as in the [right induction and dimension formula](2026-11-18-131024-death-of-the-intermediate-simple-preserves-the-entire-right-lowering-sequence.md#the-ordinary-right-projective-dimensions). These unbounded finite dimensions contradict finite right regular dimension. The last-field argument with Hⱼ⊗U=0 shows that both T and Vα persist. Thus again Extʲ(C,B)=0 for all j>0. The old part of the intermediate forward regular cone contains (J⊗D C)[1], since its target has zero old part. Every further old power retains its J iterate. If H₀⊗D C were nonzero the right predecessors would detect all these powers. Therefore χ(H₀⊗D C)=0. This equals χ(RHom(C,B)), since the right projective multiplicity row of H₀ is (1,−1,1,−1,1) and the same column is G⁻¹v for the right Cartan matrix G. Once more Hom(C,B)=0 is impossible.

## A receiver killed in one step

Take k=ℚ, B=G₀/zG₁, U=M₀=N(k,0) and N=G₀/ωG₄. Present C on the two original bottom generators of R₀ and a third generator, with three terminal relations. The first two project to the original ρ(u₀),ρ(u₁) in R₀ and have new components η=fhzs and zero, respectively. The last is ω on the new generator. This gives 0→N→C→R₀→0. Take q to project the third generator onto the generator of B. It is defined since η and ω are left multiples of z. The extension is nonsplit. In the [original relation formulas](2026-11-18-154832-a-terminal-kernel-clears-two-signed-tensors-and-the-receiver-reappears-in-the-third.md#a-terminal-projective-and-the-nonzero-product-it-permits), ρ(u)=F(u)(s−2z) and F(u)x=−ωDₓu. Modulo ω the second original relation can have zero new component after changing the two bottom lifts by a functional ℓ only if ℓF(u₁)=0. The Dₓu₁ span k², so ℓ=0. The nonzero class of η then remains.

The tensors JU and BU vanish, by the old lowering endpoint and the exact exterior z complex. Multiplication by ω on U is an isomorphism between its one-dimensional ends, so N⊗U=0. Also R₀⊗U=0, hence C⊗U=0 and Q(iU)=0. Choose a nonzero pointing into U₀ and use the source

    M = I ⊕ S₁⁶ ⊕ S₂¹² ⊕ S₃⁸ ⊕ S₄²,

with f_J the projection to I and f_U=0. This source has vector 2v and has no P₀ summand. Since dim C=(3,15,30,30,12) has alternating sum zero, the [graded determinant formula](2026-11-18-151020-balanced-source-and-receiver-filtrations-force-infinite-left-dimension-for-arbitrary-right-coefficients.md#the-graded-reduction) gives one, directly using m=2v, u=v and G⁻¹v=(1,−1,1,−1,1). The dimension of the ordinary algebra is 83+(256+16·16)+(4+16)+90+3+(10+2·32)=782.

The nonzero Ext¹(C,B) is already visible on N. The map RHom(C,B)→RHom(N,B) is an isomorphism since RHom(R₀,B)=0. Its latter complex is k→k with zero map, because ω vanishes on B. Thus the forward cone receives a shift of T or Vα, each persistent. For the opposite side, Tor₁(C,S₄)→Tor₁(R₀,S₄) has a one-dimensional kernel from the new terminal relation. Tor₁(B,S₄)=0, by the five-term z resolution. That kernel gives T[1] as a summand of Q(iS₄). Since QT=iM[1], Q²T contains T[2]. Testing the [opposite auxiliary evaluation](2026-11-18-143255-a-cubic-kernel-in-the-source-forces-the-intermediate-simple-to-return.md#the-second-signed-power-and-the-auxiliary-evaluation) on this recurrent T gives (D M⊗M)[1]→k[1]. Its ordinary endomorphism dimension exceeds one. The left regular dimension is therefore infinite as well.

## Canonical implications

For the doubly annihilating coefficient of vector v, an exact receiver complex and nonzero added row projection already exclude the finite right orientation. The intermediate row and both product components can vary without a projective-dimension bound. The dimension-782 example realizes exact receiver death with a nonsplit intermediate row and a first source without a bottom projective summand. The exterior rank-one coefficients, for which the original tensor survives, lead to a different regular comparison.
