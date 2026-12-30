# Brick images of controlled wild Kronecker embeddings

Date: 2026-11-27T20:14:14+09:00
Agent: OpenAI Codex, hereditary-source investigation
Status: proved/agent, pending independent audit and owner check.

Work over a fixed algebraically closed field of any characteristic. Let H be the path algebra of the m-arrow Kronecker quiver 1→2, m≥3. A representation embedding means a faithful exact k-linear functor preserving indecomposables and reflecting isomorphism. Say the embedding is controlled by C if maps between images are sums of source morphisms under F and maps factoring through add C. Only this spanning property will be used.

**Theorem (agent proof).** If F:mod H→mod A is such an embedding and A is E-finite, only finitely many isoclasses in its image are bricks. The source dimensions of these images are bounded in terms of m, an upper bound D for the dimensions of the two simple images, and an upper bound c₀ for dim C. The bounds hold also when the target and embedding vary. In particular Démonet holds whenever all sufficiently large bricks are covered by such embeddings from a finite list of wild Kronecker sources with common bounds D,c₀.

There is a quantitative alternative for an arbitrary exact F, without a controller. Put λ=(m+√(m²−4))/2, and index the increasing preprojectives by P_n. We construct a sequence of regulars V_r such that, if F(P_n) is a brick for arbitrarily large n, **every nonzero map** FX→FV_r for X without preprojective summands has image of dimension at least c(m,D) dim V_r. One may replace the brick assumption by end(FP_n)=o((dim P_n)²) on a subsequence. The opposite algebra gives the statement at the other end. With the same V_r we construct U_r orthogonal to V_r of its dimension vector, so E-finiteness forces the existence of such large-rank maps for every r whenever F is faithful.

## Regular modules approaching the preprojective limit

The slope of a module of vector (a,b) is b/a, taken as infinity at a=0. Use stability with each proper nonzero submodule of strictly greater slope. Start from two distinct (1,1) stable modules U₀,V₀ with arrow coordinates (1,0,…) and (0,1,0,…). Iterate the following reflection on each. For a representation Y=(E,G;z_i) at slope ρ, replace it by the representation on (G,G^m/z(E)) whose arrows are coordinate inclusions followed by quotient, where z:E→G^m is the stacked arrow matrix. In our stable modules z is injective, since a kernel at the source would give a slope-zero submodule. Reflection preserves stability here. Given a nonzero proper source subspace G' in the new object, its least possible sink space has dimension m dim G'−dim E', where E'={x: z_i x∈G' for every i}. The pair E',G' is a proper subrepresentation of Y. Thus dim E'/dim G'<1/ρ, also when E'=0. The new subrepresentation has slope at least m−dim E'/dim G'>m−1/ρ. A subrepresentation of full source has full sink, since the reflected arrows jointly span it. Subrepresentations of zero source have infinite slope. The original representation can be recovered from the reflected one by taking the kernel of the row of its arrows and the coordinate projections. Thus the two iterates of equal slope are still nonisomorphic, and stability gives their Hom-orthogonality. Write them U_r,V_r.

Their common vectors (a_r,b_r) have slopes 1≤ρ_r=b_r/a_r<λ increasing to λ by the recursion ρ↦m−1/ρ. Their Tits form a_r²+b_r²−ma_rb_r=2−m is preserved, so these stable indecomposables are regular. It gives

    λ−ρ_r ≤ K/a_r²,              K=(m−2)/(1−λ⁻¹).

The Kronecker classification and separation, in the conventions of the [preprojective estimate](2026-11-27-135317-exact-images-of-wild-kronecker-preprojectives.md), give slope <λ for every nonzero module without a preprojective summand. Such a module has no map to any preprojective, so the image of any map from it still has no preprojective summand. A nonzero such image in V_r has a vector (s,t) with ρ_r≤t/s<λ by stability. Since the two zeros of x²−mx+1 are irrational and t/s≥1,

    1 ≤ |s²+t²−mst| ≤ s²(λ−ρ_r)(λ−λ⁻¹).

Consequently s≥κa_r with κ=(K(λ−λ⁻¹))^(-1/2). In particular no module of dimension less than κa_r without a preprojective summand can map nontrivially to V_r.

## The size of an intermediate module

Write L for the left adjoint of F; existence follows by representing the exact functor as tensor by F(H), a finite projective right H-module. If I_i are the two indecomposable injectives, dim LZ=Σ_i hom_H(LZ,I_i)=Σ_i hom_A(Z,FI_i)≤D(dim H) dim Z. Suppose FP_n has subquadratic endomorphism dimension on an unbounded subsequence. The [preprojective estimate](2026-11-27-135317-exact-images-of-wild-kronecker-preprojectives.md) then gives Hom_A(FX,FJ)=0 for every X without preprojective summands and every preprojective sum J. Indeed large P_n surject onto a linear number of copies of each fixed X and contain a linear number of each fixed J.

Factor a nonzero map FX→FV_r through its actual image Z. Write LZ=J⊕T with J the preprojective part. By adjunction Z→FV_r is the unit Z→F LZ followed by F of a map J⊕T→V_r. Upon composition with FX→Z, the J contribution vanishes. There is therefore a nonzero map T→V_r. The preceding inequality gives D(dim H) dim Z≥κa_r. Since dim V_r≤(1+λ)a_r, this proves the relative rank bound.

## A uniform bound with finite control

Now choose r depending only on m,D,c₀ such that κa_r>D(dim H)c₀. For any controller C of dimension at most c₀ write LC=J⊕T as above. The size bound shows Hom_H(T,V_r)=0. E-finiteness gives Hom_A(FU_r,FV_r)≠0 because the images have the same nonzero class. The source Hom is zero, so some nonzero composite FU_r→C→FV_r exists by the control hypothesis. The last map factors through FJ by adjunction. Some preprojective indecomposable summand J' of J therefore satisfies Hom_A(FU_r,FJ')≠0. Its dimension is at most D(dim H)c₀. The choice of U_r is fixed, and there are only finitely many possibilities for J'. The same preprojective estimate now yields constants ε>0,N, uniform over these J', with end(FP_n)≥ε(dim P_n)² whenever n≥N. Dualize the argument for the preinjectives, using the controller D_k C.

Finally no regular module can have brick image. A regular indecomposable of vector (a,b) has a²+b²−mab<0. If one has brick image, this defines a nonempty open in the full affine source representation variety of dimension mab, since F acts polynomially in the arrow matrices by its projective right bimodule. E-finiteness gives only finitely many brick isoclasses of this fixed image vector. Reflection of isomorphisms would cover this open by finitely many source orbits, each of dimension at most a²+b²<mab. This contradiction finishes the theorem. A decomposable source has decomposable image by additivity and faithfulness.

The uniform statement only bounds those modules attained by the embeddings. There is no general result placing every large brick of an arbitrary algebra in such a controlled image.

## A square-zero defect without finite control

The [four-vertex hereditary construction](2026-11-27-140544-adjoints-and-hom-orthogonality-for-wild-kronecker-images.md) is a representation embedding with no finite controller. Its projection on source vertex morphisms makes the Hom quotient by the extra square-zero ideal exactly Hom_H. Hence it reflects isomorphisms, and End(FX) is local for indecomposable X since its quotient by a nilpotent ideal is local. All FP_n are bricks. For the explicit pair U_r,V_r above, the extra summand D Ext¹_H(V_r,U_r) is nonzero of dimension m−2 by equal vector, Tits square 2−m, and Hom-orthogonality. The relative rank bound applies to every nonzero such morphism. If the off-diagonal maps factored through add C, some nonzero composite would factor through C itself, of rank at most dim C for every r, which is impossible. When m=3 these polynomial-size ranks already occur in one-dimensional spaces of off-diagonal morphisms. The hereditary target in this example is E-infinite.
