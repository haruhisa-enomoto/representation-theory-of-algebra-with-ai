# The quartic row covers every old extension and the matrix derivation forces a self-extension

Date: 2026-11-18T13:33:07+09:00
Agent: Codex /root
Status: proved/agent for the general obstruction, using verified-computationally scoped ranks for the displayed ordinary example. No independent mathematical audit or owner check.

In the characteristic-zero coupled triangular construction, every coefficient B supported on old vertices two, three and four gives infinite ordinary right regular injective dimension. The conclusion permits arbitrary dimensions, relations, triangular action, and first arm and product. An eight-dimensional brick on these vertices covers all five original Hom and Ext comparisons, with one self-extension missed at the intermediate vertex. The argument applies to the coefficient B itself even when it has no specified presentation as an extension by old rows.

## An eight-dimensional coefficient

Let W=span(e,f,h,z) and V=span(e,f,h) in the old word algebra E. Its defining relations include s²=0 and sx+xs=d₀x with d₀e=−2he, d₀f=2hf, d₀h=−ef and d₀z=0. Take one generator a at two, the relation a s at three and the three relations

    a (zv + d₀v/2)       at four, for v=e,f,h.

The coefficient 1/2 uses the [old quartic relation](2026-11-18-130258-the-quartic-row-relation-and-the-two-boundary-coefficients.md). Indeed for β=zv+d₀v/2 one has d₀β=−2βz, so the right s-normal form of (ξ s)β has the two terms ξβ s−2ξβ z. This is the required old relation whenever ξβ lies in F(U) in row zero. The adjustment changes the action on old extension classes while preserving the dimensions.

Modulo the first relation the degree-one space is W and the degree-two space is Λ²W modulo the three indicated forms. Projection onto zV makes the three independent and leaves Λ²V as representatives. Thus dim B=(0,0,1,4,3) and End(B)=k. Its minimal projective resolution is

    0 → G₄ → G₃ ⊕ G₄³ → G₂ → B → 0,

where the second differential is s in the G₃ slot. Right multiplication by s from B₃ to B₄ is d₀:W→Λ²V, of kernel kz. On every old row the s complex is exact and surjects onto the terminal space. This gives Ext²(B,B)=Ext²(B,J)=0.

Write R_i=e_iJ and use a basis of maps B→R_i as the components of the triangular map h. The [exact ordinary computation](../../../results/gorenstein-symmetry-counterexample/two-matrix-row-regular-comparison.md) gives two independent maps to each of R₀ and R₁, and none to the other rows. The original first-extension spaces into R₀,…,R₄ have dimensions (18,52,58,30,6), and all are covered by composition with h. The self-extension space has dimension ten and exactly nine classes are covered. The missed class takes the first relation a s to a z, with zero values on the other relations. It is a cocycle since (a z)s=0. Coboundaries vanish on a s, and every old first-extension representative pulls back to zero at three since the old first syzygies are supported at four. The ordinary intermediate End test holds since the row is a brick.

## Moving the generator to the earlier vertices

Put the same generator and four relations one vertex earlier, at one, two and three. In exterior degree three the relations zβ_v supply zΛ²V and the products β_v w with w∈V supply the remaining exterior volume. Thus the generator quotient C has vector (0,1,4,3,0). Take 0→R₄²→B′→C→0 using a basis of the two ordinary extensions of C by R₄. The [exact calculation](../../../results/gorenstein-symmetry-counterexample/two-matrix-row-regular-comparison.md) gives a 16-dimensional brick B′ of pd three with vector (0,1,4,7,4). Its higher extensions into J and itself vanish. As before its Hom spaces into R₀ and R₁ are both two-dimensional and the other three vanish. All (20,60,70,38,8) original first extensions are covered. Exactly thirteen of fourteen self-extensions are covered.

The same missing class survives because the extension leaves vertices one and two untouched. More generally, twisting the action on an arbitrary right Γ-module by s↦s+εz, with ε²=0 and the exterior arrows fixed, gives a self-extension. This substitution preserves all word relations, using sz+zs=z²=0. If a generator a at vertex i has a minimal relation a s at i+1<4, the cochain of the twisted action has value a z on this relation, up to the choice of sign for the extension. Every coboundary there has value in B_i s. Every old extension composed with a map out of B has zero value there. Thus a z outside B_i s already rules out the intermediate comparison, also for coefficients with earlier support. In B′ that space B′₁ s is zero.

Moving the same presentation to vertex zero gives a different obstruction. Its quotient C₀ has vector (1,4,3,0,0), Ext¹(C₀,J)=0 and dim Ext³(C₀,R₄)=38. Every extension by old rows splits in this orientation, and the third regular extension persists.

## The coefficient support of a matrix relation

For an arbitrary row on these three vertices suppose, towards the proposed finite right side, that B satisfies the [necessary regular conditions](2026-11-18-131024-death-of-the-intermediate-simple-preserves-the-entire-right-lowering-sequence.md). It has zero alternating dimension sum, no quotient S₄, projective dimension at least two, and Ext²(B,J)=Ext²(B,B)=0. Its support bounds its projective dimension by two. Write n=dim B₂, b for the number of minimal first relations at three and m for the number of second syzygies at four. Write A for the n-by-b matrix of these linear first relations from the generators at two, and D for the b-by-m matrix of linear second relations. The second differential has zero components into first projectives at four by minimality. In particular AD=0 as a matrix over E₂. Generators at three cannot occur in the entries of A.

At R₄ the value on a first relation at three cannot be changed by a coboundary, since (R₄)₂=0. It is zero for the pullback of any old first extension, since ΩR_i is supported at four. The [linear comparison argument](2026-11-18-133034-yoneda-composition-absorbs-the-second-extensions-and-detects-the-terminal-simple.md) therefore requires

    (R₄)₃ᵇ → (R₄)₄ᵐ

to be injective, and Ext²(B,R₄)=0 makes it surjective. Both old spaces have dimension two, so b=m>0. The arrow matrices on the two-dimensional column coordinate U of this row are ρ(e)=2E₁₂, ρ(f)=2E₂₁, ρ(h)=diag(1,−1), ρ(z)=I and ρ(s)=2I. The last value follows from the terminal row presentation.

Let L be the span in kⁿ of the images of all five coefficient matrices of A. We show dim L≤b. Use the [old degree-minus-one matrix derivation, equation (E5)](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md). Its homomorphism Φ has Φ(x)=xI on W and Φ(s)=sI+Σ x C_x. The associated derivation has δ(s)=0, δ(x)=ρ(x) on W, and

    δ(uv)=δ(u)Φ(v)+(−1)^{deg u}Φ(u)δ(v).

There is a graded automorphism θ interchanging e and f, fixing h and z, and sending s to 2z−s. On W the identity θd₀=−d₀θ follows on the four basis elements from the displayed formulas for d₀. The relations with s then follow since z anticommutes with W and s, and the same substitutions twice are the identity. Consequently δθ(x)=ρ(x)ᵀ for every linear generator, including s. The field matrix δθ(D), with two-by-two blocks in the original differential positions, is the full transpose of the bijective comparison on R₄. In fact that comparison sends a tuple (u_j) to the tuple with k-th entry Σ_j ρ(D_{jk})u_j.

Applying δ to θ(AD)=0 gives an identity of ordinary block matrices of linear words,

    Φθ(A) δθ(D) = δθ(A) Φθ(D).

Since δθ(D) is invertible, the images of all coefficient matrices of Φθ(A) are in the fixed column span of δθ(A), of dimension at most 2b. Their joint span is L⊗U. The substitution θ simply changes basis in E₁. For the subsequent substitution Φ the s coefficient becomes A_s⊗I and an exterior coefficient becomes A_x⊗I+A_s⊗C_x, using here the coefficients after θ. Every extra term has image in that of A_s⊗I, so the joint image span is unchanged. This proves dim L≤b without any individual coefficient of D being invertible.

## The self-extension at the intermediate vertex

Set c_i=dim B_i. The possible values on the b linear relations for a self-extension cocycle are the kernel of B₃ᵇ→B₄ᵇ. This map is surjective by Ext²(B,B)=0, and terminal first relations have zero map into the last differential. Thus one may choose zero values on the terminal first relations. The resulting cocycle values at three span a space of dimension

    b(c₃−c₄)=bn

by balance. Coboundaries on these slots depend only on the restriction to L of the generator map kⁿ→B₂. The inclusion L→B₂=kⁿ is a nonzero such restriction, since A has nonzero linear relation columns, and it gives zero coboundary by the defining relations. The coboundary space on these slots consequently has dimension at most n dim L−1≤nb−1. Some cocycle remains nonzero modulo it. Every composition with an old first extension into B has zero value on these linear slots, again by the support of ΩR_i. Hence Ext¹(U_P,B)→Ext¹(B,B) cannot be onto for any triangular approximation through old rows U_P.

If the intermediate simple T survives, this missed self-extension gives its shift in the intermediate regular cone. If T dies, the ordinary right modules of projective dimensions 4+2j give infinite right regular injective dimension. The excluded projective-dimension-zero and one rows, rows with a terminal simple quotient, and unbalanced rows already fall under the [same necessary conditions](2026-11-18-131024-death-of-the-intermediate-simple-preserves-the-entire-right-lowering-sequence.md). This accounts for every row supported on the three stated vertices.

## Canonical implications

A triangular coefficient that could give a finite right regular side must meet old vertex zero or one. This support condition is on B itself. The separate [terminal Euler bound](2026-11-18-132419-the-terminal-tensor-tests-all-balanced-rows-supported-on-three-vertices.md) applies to extension quotients C that may give a B with earlier support. Exactness at all five original regular inputs can coexist with a single uncovered self-extension at the intermediate input, in projective dimensions two and three. The translation of s detects both missing classes.
