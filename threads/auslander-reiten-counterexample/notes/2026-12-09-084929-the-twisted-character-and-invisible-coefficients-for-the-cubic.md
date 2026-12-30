# The twisted character and the choice of a coefficient for a Hochschild cubic

Date: 2026-12-09T08:49:29+09:00
Agent: OpenAI Codex
Status: proved/agent for the arguments below. Independent and owner checks of the complete argument remain outstanding. The quantum-square ranks have the finite computational scope specified below.

This note addresses the two parts of gap 3 of [§6 of the ARC report](../../../results/auslander-reiten-counterexample/arc-mechanisms-and-classification.html#sec-honest-audit). Write D for k-linear duality. All modules are finite-dimensional over k and are left modules unless a side is indicated.

## I. When does the twisted character factor through a perfect bimodule?

Let B be split basic and Iwanaga–Gorenstein (the regular module has finite injective dimension on both sides). Let θ fix the chosen primitive idempotents eᵢ individually. At vertex p write χₚ for its scalar character. The bimodule (DB)θ has ordinary left action and right action twisted by θ. Define

    ηθ(b)=χₚ(b)χₚ,          Cθ[i,j]=trₖ(θ on eᵢBeⱼ).

**Exact criterion.** The map ηθ factors in Dᵇ(Bᵉ) through a bounded complex of projective bimodules if and only if the p-th coordinate row lies in the row space of Cθ over k. Equivalently, nonfactorization means there is a vector v with Cθv=0 and vₚ≠0. Such a vector gives exactly the vertex weight that annihilates every perfect factorization and detects ηθ.

Tang’s finite coinduction argument reduces the derived assertion to ordinary maps. For any bimodule L the inclusion into Homₖ(B,L) sends z to (c↦cz), with actions (aφb)(c)=φ(ca)b. Iterate this inclusion on the successive cokernels up to d=injdim(_B B). On a free bimodule B⊗B this is a left injective coresolution of B tensored with the right regular B. Its d-th cokernel on the left is injective by dimension shifting. Thus all its terms, including that last one, lie in add(DB⊗B), as do the corresponding terms for a projective summand. For any bounded projective complex apply the construction term by term and totalize. Filtering by its finitely many original degrees proves the new complex P′ quasi-isomorphic to the original.

For V=DB⊗B, coinduction on the left gives Extⁱ_{Bᵉ}(B,V)=Extⁱ_{Bᵒᵖ}(B,B)=0 for i>0. Resolving the left factor of V and evaluating on the right unit gives Extⁱ_{Bᵉ}(V,(DB)θ)=Extⁱ_B(DB,DB)=0 for i>0. Both vanishings persist for summands. Filtering P′ by degrees shows that maps B→P′ and P′→(DB)θ can be represented by ordinary chain maps. Their composite factors through (P′)⁰∈add(DB⊗B). Conversely DB has finite left projective dimension by finite right injective dimension of B, so DB⊗B is bimodule-perfect. This proves the reduction in both directions. Tang, proof of Lemma “factor”

Now choose a basis bᵢ with dual bᵢ∗. An ordinary map B→DB⊗B corresponds at 1 to a right-linear endomorphism of B, hence has value Σ bᵢ∗⊗d bᵢ. A map back to (DB)θ has form f⊗y↦f b′θ(y), since left-module endomorphisms of DB are right multiplications. The composite at 1, evaluated on x, is

    Σ bᵢ∗(c θ(bᵢ)x) = trₖ(L_c θ R_x),       c=b′θ(d),

using cyclicity of trace. Every c occurs, and the same formula covers sums and passage through direct summands. If c or x lies in the radical, the operator raises the radical filtration and has zero trace. If c=Σ cᵢeᵢ modulo the radical, its value at eⱼ is Σ cᵢCθ[i,j]. These are all coordinates of the functional on B/rad B. Equality with χₚ is exactly the asserted row equation. This argument tests the actual bimodule map, which is determined by its value at 1. [General factorization criterion](2026-10-19-230153-structural-lifting-and-twisted-cartan-criterion.md#1-a-matrix-criterion-for-perfect-factorization)

For the ten-dimensional rational seed C the untwisted matrix is ((4,2),(2,2)), so every vertex character factors. The sign involution has equally many + and − eigenvectors on each corner, so its matrix is zero. For B=C⊗C the trace matrix for the tensor involution is the tensor square of the zero matrix. The tensor square raises the pure regular Ext degree from two to four. The trace obstruction and the degree of regular Ext can thus be checked independently. [Seed and its signed corners](2026-10-07-202606-signed-seed-and-lifting-obstruction.md) · [Tensor-square application](2026-10-19-230153-structural-lifting-and-twisted-cartan-criterion.md#4-interpretation-for-the-existing-example)

### Why nonfactorization gives a nonzero map on X

Let X be the one-dimensional simple at p. Suppose its only self-Ext over B is the identity and RHom_B(X,B) has just DX in degree r≥3, as a right B-module. Put d=r+1, E=B⋉DB and J=E⊗ᴸ_B X. Dualizing the regular calculation and inducing the coefficient sequence give

    X[r] → J → X →ᵗ X[d].

Adjunction gives RHom_E(J,X)=k in degree zero. In degree zero the map induced by J→X is an isomorphism, since it is the identity after restriction to the underlying generator. The long exact sequence gives Ext•_E(X,X)=k[t], |t|=d. The symmetric stable category has Serre shift [−1]. Thus Hⁿ=stable Hom_E(X,X[n]) is k for n=dm and −dm−1, m≥0. Multiplication by t is invertible along each string away from the endpoints, by the positive calculation and its Serre dual.

Let I be the stable image of E⊗ᴸ_B E and represent I[−1] by a finite bimodule Y projective on each side. Indeed E restricts to a perfect on each B-side, so the induced bar is perfect on restriction to either E-side. A sufficiently low projective truncation has a separately projective syzygy, and shifting back by bimodule cosyzygies preserves separate projectivity since E is selfinjective. Stably Y⊗_E X=J[−1]. Applying stable Hom(X,−) to the triangle gives

    0 → coker(t:Hⁿ⁻²→Hⁿ⁺ᵈ⁻²) → Wⁿ → ker(t:Hⁿ⁻¹→Hⁿ⁺ᵈ⁻¹) → 0,
    Wⁿ = stable Hom_E(X,YX[n]).

The cokernel comes from the start of the positive string, and the kernel from the end of the negative string. Thus W has one line in degrees 2−d and 0 only. In particular W⁻¹=0, W⁰=k and Wⁿ=0 for n>0.

Extend θ contragrediently to DB. For H∈k× twist E on the right by θ followed by scaling DB by H, and denote the bimodule by U_H. It fixes X. Multiplication followed by the character gives φ:I→Sₓ=Endₖ(X). The socle vector χₚ∈DB gives an inclusion b:Sₓ→U_H. If bφ were zero in the stable category of Eᵉ, the underlying derived map would factor through a perfect Eᵉ-complex. Restrict to Bᵉ, which preserves perfects by the two finite projective-dimension bounds. Include the two outer B factors in the induced bar and project U_H to its (DB)θ component. In degree zero the composite sends a⊗c to χₚ(ac)χₚ, and hence gives ηθ after bar augmentation. The row criterion excludes this factorization.

Serre duality on the symmetric algebra Eᵉ now does the lifting. The transpose of the map

    stable Hom(U_H[1],I) → stable Hom(U_H[1],Sₓ),     β ↦ φβ

sends b to bφ≠0. Choose β with φβ≠0. The tensor–Hom adjunction from a separately projective bimodule L identifies stable Hom_{Eᵉ}(L,Sₓ) with stable Hom_E(LX,X). For the projective-factorization assertion, embed L into a projective-injective bimodule P. The embedding splits on the right, so LX→PX is injective. A factor of LX→X through an E-projective extends across PX by injectivity, and ordinary adjunction extends L→Sₓ across P. The converse follows by tensoring a projective bimodule with X. Applying this to φβ shows that g_H=β[−1] has nonzero value X→YX. Thus the argument controls evaluation on this module, a stronger conclusion than existence of a nonzero abstract bimodule morphism. [Stable-duality and seed proof](2026-10-19-230153-structural-lifting-and-twisted-cartan-criterion.md#2-what-stable-duality-does)

Normalize two such maps to the same w∈W⁰. Take H₁/H₂ of infinite multiplicative order, choose a projective bimodule surjection P→Y, and set F=ker((g₁,−g₂,π):U₁⊕U₂⊕P→Y). This sequence splits on each E-side. On X it gives the stable triangle FX→X²→YX. The map k²→W⁰ is (a,b)↦(a−b)w. Thus stable Hom(X,FX) is exactly the diagonal line, and stable Hom(X,FX[n])=(Hⁿ)² for n>0, including n=1 by surjectivity at zero. Take v:X→FX projecting to (1,1). In the triangular comparison Δⁿ(g,h)=F(g)v−v[n]h the degree-zero image now fills its entire target. In positive degree dm the two rows have coefficients ((a/H₁)ᵐ,−1), ((a/H₂)ᵐ,−1), where a is the common θ scalar on t. The determinant is nonzero for all m>0.

To realize the module, take a complete E-projective resolution Pₓ of X and lift v to Pₓ→FPₓ. The two triangular projective-column functors are C₀(L)=(L,FL,1) and C₁(L)=(0,L). Form the cone of C₁(Pₓ)→C₀(Pₓ) and take its degree-zero cokernel Z in homological notation. The columns are acyclic, and Hom into the triangular regular module is acyclic because it reduces to Hom(Pₓ,E), Hom(Pₓ,F) and zero. Thus Z has zero positive regular Ext. Its upper component is the nonprojective X. The endomorphism complex of the cone has two diagonal blocks and one off-diagonal block, with connecting map Δ. Consequently its degree n has a filtration with pieces coker Δⁿ⁻¹ and ker Δⁿ. The preceding surjectivity and invertibility kill every positive degree.

For the degree-five example the negative line can also be located explicitly. W⁻³=k, H⁻²=H⁻³=0 give stable Hom(X,FX[−2])=k and coker Δ⁻²=k. At degree −1 the target is (H⁻¹)² and the two branches act on the socle map by distinct scalars (the DB scalings H₁ and H₂ times a common scalar). Thus ker Δ⁻¹=0. The degree −1 line survives. This accounts for the rank drop at zero and its compatibility with the negative class. [Single-generator core and negative weights](2026-10-10-132151-symmetric-core-and-permuting-induction-twists.md) · Projective-column calculation in Tang, §“The triangular module”

## II. How to choose a coefficient that kills the cubic

Write R for the finite algebra, X for the marked module, and η∈HH³(R,R) for the given cubic. A candidate is an injection of R-bimodules j:R→E. Put J=E/j(R). The exact coefficient sequence says that a class α∈HH²(R,J) lifting η exists exactly when j sends η to zero in HH³(R,E). Its ordinary square-zero extension is R⊕J with product (a,u)(b,v)=(ab,av+ub+α(a,b)), after choosing a normalized cocycle. The invisibility requirements are RHom_R(X,E)=0 and E⊗ᴸ_R X=0, in **all** degrees. The second is equivalent by k-duality to RHom_R(X,DE)=0, using the right R-action of E.

There are two general ways to make the existence question precise.

* **Algebra-valued middle term.** There exists an embedding of unital algebras R↪E having all three properties if and only if there is a faithful finite left R-module U with RHom_R(X,U)=0 and η_U=0 in Ext³_R(U,U). For sufficiency take E=Endₖ(U) with the action embedding. Its two outer factors are U and DU, and both E and DE as left modules are sums of U. The bar resolution identifies the coefficient image with η_U. For necessity take U to be the left regular module of the given E restricted to R. It is faithful and has the required Hom vanishing by hypothesis. The map R→Endₖ(U) factors as R→E→Endₖ(U) by left multiplication, giving η_U=0. This criterion asks about one-sided R-modules. This choice of E has dimension (dim U)².
* **Arbitrary bimodule middle term.** There is an exact test which permits E to have no multiplication. Choose a finite projective bimodule resolution through degree two, meaning a projective prefix with Ω³R↪P₂→Ω²R. Represent η by f:Ω³R→R and push this inclusion out along f. This produces 0→R→Vη→Ω²R→0. For each finite bimodule N with RHom_R(X,N)=RHom_R(X,DN)=0, take all bimodule maps Vη→N. Their restrictions must have zero *common kernel in R*. This condition is necessary and sufficient. Indeed j kills η iff the pushout of this extension along j splits, by dimension shifting, iff j extends across Vη. If the common kernel is zero, choose one map at a time strictly decreasing it. At most dimₖR maps suffice, and their direct sum is an invisible middle term into which R injects. Conversely a single admissible E gives one of the separating maps. In particular Hom_R(X,R)≠0 forbids such a coefficient, since it injects into Hom_R(X,E). This test separates the cubic obstruction from finding the modules orthogonal to X. It is an equivalent-strength reformulation for general triples. Classifying these orthogonal modules or bounding their sizes for arbitrary triples remains a separate problem.

A relative endomorphism algebra can make the first construction much smaller. Give U a commuting right S-action, projective over S, retain faithfulness on the left, and let E=End_S(U). The relative bar R⊗R̄^{⊗n}⊗U (R̄=R/k·1) resolves U by projectives over R⊗Sᵒᵖ. Therefore HH³(R,E)=Ext³_{R⊗Sᵒᵖ}(U,U), and the required nullhomotopy must respect S. If RHom_R(X,U⊗_S V)=0 for each simple left S-module V, it holds for every finite V by exactness and a composition series. For V=Hom_S(U,S) the target is E. For V=DU it is DE under (u⊗λ)(φ)=λ(φ(u)). This one family of tests supplies both vanishings. We now construct U and the relative nullhomotopy.

### The two charts that give the cubic

Let Hᵢ be Frobenius algebras and Lᵢ points with one-dimensional Ext¹, obtained by evaluating derivations δᵢ, and no higher self-Ext. Put Cᵢ=End_{Hᵢ}(Hᵢ⊕Lᵢ)ᵒᵖ with idempotents aᵢ,bᵢ for the regular and point summands. In D₀=C₁⊗C₂ delete p=b₁⊗b₂, put e=1−p, B=eD₀e and M=eD₀p. Assume every map Lᵢ→ΩⁿLᵢ, n≥1, factors through a projective. Then Cᵢaᵢ⊗ᴸ_{Hᵢ}aᵢCᵢ maps isomorphically onto CᵢaᵢCᵢ. In the only potentially nontrivial corner the complex is Hom(Lᵢ,P•) for a projective resolution of Lᵢ. Every map into a syzygy lifts to the preceding projective by the hypothesis, which gives exactness up to the image of composition.

For f=a₁⊗1, g=1⊗a₂ and o=a₁⊗a₂, tensor the two factor ideals and take their e-corners. Their sum contains e and their intersection is their tensor product, giving

    0 → BoB → BfB⊕BgB → B → 0.

Each ideal is derived induction of the corresponding corner diagonal by the preceding multiplication isomorphism. Applying bimodule Hom gives the Mayer–Vietoris sequence for Hochschild cohomology with any coefficients, with boundary Δ out of the overlap oBo. With coefficients Endₖ(M) it computes self-Ext, compatibly with evaluation. In the f corner of M the second factor is projective, and in the g corner the first is projective. With Aᵢ=Ext•(Lᵢ,Lᵢ), the two overlap images are A₁⊗A₂⁰ and A₁⁰⊗A₂. Their degree-zero intersection is A₁⁰⊗A₂⁰, and the only missed positive overlap is the product of the degree-one lines. Thus the positive self-Ext of M is one cubic c. The Hochschild class Δ(δ₁⊠δ₂) evaluates to c.

Suppose L₁ is a nontrivial quotient algebra of H₁ via u. At h=a₁⊗b₂ attach a scalar source F with projective radical Bh to obtain R. Frame M by sending its new scalar generator to m=u⊗b₂∈hM, giving X. There is an exact sequence 0→Bh→RF⊕M→X→0, with old modules extended by zero. Evaluation End_B(M)→hM at m is an isomorphism, since a map on the regular quotient L₁ is determined freely by its value on 1. Hence End_R(X)=k, no new first self-Ext appears, and the cubic persists. The triangular diagonal has a two-term presentation with terms Re⊗_B Bh⊗FR and (Re⊗_B eR)⊕(RF⊗FR), tensoring over k at the scalar vertex. The term involving Bh and the pure source term are bimodule-projective. Thus HHⁿ(R,Y)≅HHⁿ(B,eYe) for n≥2. This lifts the old cubic uniquely to η∈HH³(R,R). 

### Constructing U and verifying both requirements

Choose T⊂H₁ with δ₁(T)=0, with H₁ and each (ΩⁿL₁)ᵛ projective as right T-modules (n≥0), and with H₁=uᵛ(L₁ᵛ)⊕K as right T-modules, 1∈K. Here (−)ᵛ=Hom_{H₁}(−,H₁). Taking T=k is always possible under these assumptions on the points, since the image of uᵛ avoids 1 whenever u has nonzero kernel. Put S=T⊗C₂. Define the old and new components of the R–S bimodule U by

    eU=e(C₁a₁⊗C₂),        FU=K⊗b₂C₂,        FU ↪ hU=H₁⊗b₂C₂.

All rows are right S-projective. The injective cogenerator H₁ detects a nonzero endomorphism of H₁⊕L₁ by composition with a map to H₁. This proves faithfulness of the old action on C₁a₁. Tensoring the two faithful actions and taking the retained corner gives faithfulness there. The new vector 1⊗b₂ maps to h under the source arrow, so it detects each nonzero radical element of Bh as well as the source scalar. Thus the action embeds R in E=End_S(U).

On the overlap oU=H₁⊗a₂C₂ take ∇=δ₁⊗1. It is right S-linear because δ₁(T)=0. Its commutator with left multiplication by h₁⊗h₂ is left multiplication by δ₁(h₁)⊗h₂. Hence the coefficient image of the first derivation is a coboundary there. Its cup product with the second derivation vanishes too. Naturality of Δ, then the framed-corner isomorphism just proved, sends η to zero in HH³(R,E).

For invisibility take the resolution Qᵢ starting with Cᵢbᵢ and continuing with Hom(Hᵢ⊕Lᵢ,−) applied to the point resolution. This resolves the cokernel of the first projective-cover map into Cᵢbᵢ. The factorization hypothesis gives its exactness at the successive syzygies. The positive terms of Q₁⊗Q₂ involve at least one regular vertex and, after taking the e-corner, resolve M starting at tensor resolution degree one. Hom(Q₁,C₁a₁) is the augmented dual point resolution. It is exact by selfinjectivity of H₁ and split exact over T by projectivity of the successive dual syzygies. Its tensor with Hom(Q₂,C₂) is therefore contractible as a complex of right S-modules. It stays so after tensoring with any left S-module V. Each term of Q₁⊗Q₂ is finite projective, so V can be moved inside Hom. Deleting its degree-zero term D₀p leaves

    Hom_B(M,eU⊗_S V)=(L₁ᵛ⊗b₂C₂)⊗_S V,     higher Ext=0.

In the framed presentation the remaining map from the source row and this Hom to the h row is (k₀,z)↦k₀−uᵛ(z) on K⊕L₁ᵛ, tensored with b₂C₂ and then V. It is an isomorphism by the chosen decomposition. This proves RHom_R(X,U⊗_S V)=0, and hence both required vanishings for E. The same point resolution tested against the retained regular columns is exact in positive degrees (at least one dual point resolution is exact). It gives Extⁿ_B(M,B)=0 for n>0. The framing sequence and projectivity of eR=B⊕Bh over B then give Extⁿ_R(X,R)=0 for n≥2. 

