# A proper derived endomorphism algebra of a nonreflexive mark

Date: 2026-12-05T00:09:34+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent

If R is an ordinary finite-dimensional algebra and V a right R-module, write Vˇ=RHom_R(V,R). Put G=R⊕V and E=REnd_R(G), with ordinary composition. All conditions on the two sides of DE below refer to the indicated side of the dg algebra E.

If DE is perfect on the left over E, then the **left** R-complex D(R⊕V) belongs to thick(_R R⊕Vˇ). Indeed the idempotent e selecting R restricts the left E-generator to eE≃RHom_R(G,R), and e(DE)=D(Ee)≃DG. This uses only a projective dg model of G (taking R itself at its regular summand), so left perfection gives the stated necessary condition even when E has positive cohomology.

In particular suppose Ext_R^{>0}(V,R)=0, and the ordinary left module V*=Hom_R(V,R) has finite Gorenstein-projective dimension. Then the left dual of E can be perfect only if id(R_R)<∞. Indeed all objects of thick(R⊕V*) have finite Gorenstein-projective dimension as bounded complexes. Thus its ordinary injective DR has finite Gorenstein-projective dimension. An injective of finite Gorenstein-projective dimension has finite ordinary pd. To recall the elementary approximation argument, every module X of finite Gorenstein-projective dimension has an exact sequence 0→X→P→G′→0 with P of finite projective dimension and G′ Gorenstein-projective. Start in dimension zero with an embedding of a Gorenstein-projective into a projective having Gorenstein-projective cokernel. Inductively take 0→K→P₀→X→0 and such an embedding K→F. Push out to get 0→P₀→Y→G′→0, which splits by Ext¹(G′,P₀)=0, and 0→F→Y→X→0. As Y is Gorenstein-projective, embed it in a projective P₁ with Gorenstein-projective cokernel. Now 0→X→P₁/F→P₁/Y→0 is the required sequence since F has finite pd. For injective X the final embedding splits. Closure under triangles and summands of bounded complexes of finite Gorenstein-projective dimension can equivalently be seen by taking sufficiently high projective syzygies: each becomes Gorenstein-projective there, and this class is closed under extensions and summands.

Consequently if V is not derived-reflexive and V* has finite Gorenstein-projective dimension, left perfection of DE already makes R itself Gorenstein-asymmetric. If both regular dimensions of R were finite every finite module would have finite Gorenstein-projective dimension and derived biduality. This excludes the proposed conversion from any two-infinite-side base in that case, including strong-Nakayama marks with V*=0.

## A nonreflexive mark with a nonperfect ordinary dual

Over ℚ take q=2 and the six-dimensional Ringel–Zhang algebra A with basis 1,x,y,z,u,v. Its nonzero radical products are

    xy=−qu,  yx=u,  xz=zx=zy=v.

Use initially **left** modules over A. Give it a ℤ/2-grading by deg x=deg y=0 and deg z=1. Thus deg u=0 and deg v=1. Let C be its ordinary two-sheet grading cover: left C-modules are graded left A-modules with degree-zero maps. Set R=Cᵒᵖ to return to the right R-convention above. For the mark take M=M_q with basis e,f,g, degrees 0,0,1, and nonzero radical actions xe=qf, ye=f and ze=g. Then

- M is nonperfect, Ext_R^{>0}(M,R)=0, and the ordinary map M→M** kills g. It is not derived-reflexive.
- Ext_R¹(M,M)=ℚ and Ext_Rⁱ(M,M)=0 for every i≥2. Thus E=REnd_R(R⊕M) is proper with its positive cohomology confined to degree one.
- M* has infinite projective dimension and bounded Betti numbers after forgetting the two-sheet grading. The left dual of E is not perfect because the corresponding dual regular module has exponentially growing Betti numbers. The right dual is also nonperfect.

The ordinary formulas and the nomenclature for M_q are recorded in [the Ringel–Zhang calculation](../../homological-implications/notes/2026-09-11-020208-derived-delooping-for-ringel-zhang-endomorphism-algebras.md). The following computations account for the grading and both duals.

Write c_t=x−ty. The left projective cover A→M_q has kernel A c_q. The resolution continues with one copy of A in every degree and differentials given by right multiplication by c_q,c_(q²),c_(q³),… . Indeed A c_t has basis c_t,u,v when t≠1 and c_(qt)c_t=0. These are radical maps, and all generators lie on sheet zero. Hence the infinite resolution remains minimal on the cover. On applying Hom_A(−,A), multiplication on the left by each c_t has image spanned by c_t,u,v. Exactness in positive degrees follows by rank three and the same products. All graded components of these positive Ext groups therefore vanish, which gives the required regular Ext on the cover. On applying degree-zero Hom to M, each term identifies with span(e,f). The first coboundary is zero, and each subsequent one sends e to a nonzero multiple of f and kills f. This gives exactly the stated self-Ext groups.

The ordinary ungraded right dual of M is ker(c_q·)=c₁A=span(c₁,u,v). All morphisms M→A kill g since zc₁=0 and J³=0, where J denotes the radical. This remains true for every graded target projective on the cover. Since the derived regular dual of M is concentrated in degree zero, the degree-zero part of its derived bidual map is the ordinary bidual map. Thus M is not derived-reflexive. The right module c₁A has a minimal projective resolution with one term A in every degree. Indeed ker(c_t·)=c_(t/q)A for every t along 1,q⁻¹,q⁻²,…, by c_tc_(t/q)=0 and rank three. Forgetting the grading of the C-dual recovers this ungraded A-dual: the direct sum of the two homogeneous Hom components is ordinary Hom_A(M,A), with its right A-action. Thus the required ordinary dual really is nonperfect.

## The obstruction on the other side

For an ordinary right A-module use βᵢ for the number of free generators in degree i of its minimal projective resolution. For J³=0 with dim A=6 and dim J²=2, every syzygy Kᵢ at i≥1 satisfies dim KᵢJ≤2β_(i−1), since Kᵢ⊂J A^{β_(i−1)}. Consequently

    β_(i+1) ≥ 3βᵢ−2β_(i−1)    (i≥1).

Indeed dim Kᵢ≤βᵢ+2β_(i−1), so dim K_(i+1)≥5βᵢ−2β_(i−1), while dim K_(i+1)J≤2βᵢ. For DA on the right, β₀=2 because the left socle of A is k u⊕k v by the multiplication table. Its first syzygy K₁ has dimension six. Its radical lies in K₁∩(J²)², a space of dimension three because the projective cover carries (J²)² onto the one-dimensional (DA)J². Thus β₁≥3. The inequality doubles each positive successive difference, proving exponential growth.

If DE were left perfect, the restriction condition would give D(_C C) in thick(C⊕Hom_C(M,C)) as right C-modules. Forget both sheets to obtain (DA)² in thick(A⊕c₁A) over the ungraded A: the cover's regular module forgets to two copies of A, and similarly for its dual. Every object of this last thick subcategory has bounded Betti numbers. Explicitly the dimensions of Hom_{D(A)}(X,k[i]) are bounded for the two generators, and boundedness is preserved by shifts, finite sums, summands and cones by the long exact sequence. For DA these dimensions are precisely the unbounded βᵢ. This contradiction excludes left perfection.

For right perfection use the Hu–Shende–Wang quotient E/ᴸEeE. The quotient is nonzero because M is nonperfect: the identity in End(M) cannot factor through the evaluation M⊗ᴸ_R Mˇ, since such a factorization expresses Hom(M,−) as a retract of −⊗Mˇ and makes M compact. Its derived Hom to E is zero since the quotient tensored with Ee vanishes and E=RHom_R(G,G). Its derived Hom to DE is the k-dual of its underlying complex, hence nonzero. If DE were right perfect, vanishing of derived Hom to E would imply vanishing of derived Hom to DE. This proves the other assertion. The construction of this quotient is [Hu–Shende–Wang, §3](https://arxiv.org/abs/2609.34193v1).

This example has one positive self-extension of the mark. The all-degree regular vanishing, failure of derived reflexivity, and nonperfect ordinary dual are simultaneous.
