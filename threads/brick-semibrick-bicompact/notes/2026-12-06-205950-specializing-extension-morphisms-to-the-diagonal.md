# Specializing extension morphisms to the diagonal

Date: 2026-12-06T20:59:50+09:00

Agent: OpenAI Codex, lead

Status: proved/agent, pending independent audit and owner check.

Over ℂ let A be a finite-dimensional algebra, and U,V finite left A-bricks with Hom(V,U)=0. Write H=Hom(U,V) and E=Ext¹(V,U). We prove that an E-finite algebra cannot realize the evaluation pairing described below. In particular, if H contains an injection and dim H exceeds both one and dim Ext¹(V,V), some nonzero extension of V by U is killed on pushout and pullback by **every** map U→V. This removes the cocenter restriction from the common-kernel conclusion of [the slope test](2026-11-28-155905-a-slope-test-for-cokernels-of-several-maps-between-bricks.md).

## A nonzero map at the diagonal

Suppose there are only finitely many bricks up to any fixed dimension. Let M_s be a vector-bundle family of nonzero A-modules on an irreducible variety S over an algebraically closed field. On a nonempty open there are a fixed brick B and regular families of surjections p_s:M_s→B and injections j_s:B→M_s. In particular the intertwiner g(s,t)=j_t p_s specializes to a nonzero endomorphism at each diagonal point of this open.

Indeed each M_s has a nonzero endomorphism of least positive rank. Its image B_s is a brick, since inserting a noninvertible nonzero endomorphism of B_s would lower that rank. The dimension of B_s is bounded by the common fibre dimension. For each possible B the conditions of admitting the required injection and surjection define a constructible set, by the linear Hom equations and the rank tests. These finitely many sets cover S, so one contains a nonempty open. Shrink further so the two Hom spaces are vector bundles. Their generic fibres have nonempty opens of full-rank maps; the function field is infinite, hence these opens have rational points. Spreading two such points gives p and j. This proof gives the simultaneous maps directly for applications at the diagonal. Compare [the independent-fibre and least-image theorem](2026-11-26-233316-independent-fibres-and-finite-rank-endomorphisms.md).

## Excluding the evaluation pairing

Let r=dim H≥2. Assume there are a linear embedding H*→E, written s↦η_s, and nonzero self-extensions ω_U, ω_V such that for every h∈H and s∈H* one has

    h_*η_s = s(h)ω_V,       h*η_s = s(h)ω_U.

In the second formula h* denotes pullback. We show A is E-infinite. The proof needs no injective member of H.

Suppose A were E-finite. Its bricks are finite in each dimension. Take an affine chart S of ℙ(H*) on which s has a chosen coordinate equal to 1. The extensions η_s have a regular family of middle terms M_s with inclusion i_s:U→M_s and projection q_s:M_s→V. For example choose cocycle representatives linearly and use triangular matrices on U⊕V. Take g(s,t) from the preceding construction and put h(s,t)=q_t g(s,t)i_s∈H. This map lifts through q_t and extends across i_s. Consequently its pullback of η_t and pushout of η_s both vanish. The two evaluation formulas give

    t(h(s,t)) = s(h(s,t)) = 0.

At t=s, differentiation of (t−s)(h(s,t))=0 in the t-variable shows that every tangent vector of the affine chart annihilates h(s,s). Those tangent vectors, together with s, span H*. Thus h(s,s)=0. The nonzero endomorphism g(s,s) preserves i_s(U). Such an endomorphism of M_s is scalar: it induces scalars on U and V, which coincide because η_s≠0, and their difference from the endomorphism factors through Hom(V,U)=0. Hence g(s,s) is invertible. Fix one such point s₀. Then g(s₀,t) identifies M_t with a fixed module M on a nonempty open base.

On that open, dim Hom(U,M)=r. In the extension sequence the map H→Ext¹(U,U) has rank one by the evaluation formula, and the kernel of Hom(U,M)→H is the scalar multiples of i_t. Transport i_t by the regular trivialization to obtain a map from this open to ℙHom(U,M), of dimension r−1. Distinct parameters give different Aut(M)-orbits of submodules: an automorphism relating them induces isomorphisms on their copies of U and their quotients V, hence identifies the two extension lines in ℙ(E). In particular the map is injective on points. Its constructible image contains an open of ℙHom(U,M), because source and target both have dimension r−1. The stabilizer of any submodule in this image is the scalar group by the preceding endomorphism argument. A positive-dimensional orbit through a point of the open would meet the image at a second point. Therefore dim Aut(M)=1 and M is a brick.

Apply the [three-brick product theorem](2026-11-28-161646-free-formal-deformations-and-the-products-of-three-bricks.md) to 0→U→M→V→0. It says, in particular, that for every f∈Hom(U,M) and every η∈Ext¹(V,U), the pushout (q_s f)_*η vanishes. But q_s Hom(U,M) has dimension r−1>0, and no nonzero element of H kills every η_t by the evaluation formula. This contradiction proves the assertion.

For the common-kernel consequence, [the slope test](2026-11-28-155905-a-slope-test-for-cokernels-of-several-maps-between-bricks.md) proves that under E-finiteness, if H spans a monomorphism, r≥2 and r>dim Ext¹(V,V), either the required common kernel is nonzero or the evaluation pairing just excluded occurs on an r-dimensional subspace of E. This applies in particular for r exceeding both one and the reduced cocenter dimension.

## Exact wild Kronecker images

Over any algebraically closed field let K be the r-arrow Kronecker algebra with r≥3. Suppose a k-linear exact representation embedding F:mod K→mod A has, naturally for ordinary K-maps in the variables X,Y, the morphism spaces

    Hom_A(FX,FY) ≅ Hom_K(X,Y) ⊕ D Ext¹_K(Y,X),

with the first summand induced by F. Then A has infinitely many bricks of a single dimension at most dim F(S₁)+dim F(S₂), where S₁ and S₂ are the source and sink simples. This strengthens the obstruction exhibited by [the four-vertex functor](2026-11-27-140544-adjoints-and-hom-orthogonality-for-wild-kronecker-images.md): it applies to every ambient algebra admitting such a functor. No two nonzero image objects need be mutually orthogonal.

Indeed use the family R_s of Kronecker modules of vector (1,1) whose arrow coordinates are s in an affine chart of ℙ^{r−1}. An exact k-linear functor on finite modules is tensor with a right-projective finite bimodule, so F carries this to an algebraic family of the specified dimension. If the bricks up to that dimension were finite, take the maps g(s,t) from the first paragraph. Compose with the images under F of the canonical S₂→R_s and R_t→S₁. The resulting regular function h(s,t) takes values in Hom_A(FS₂,FS₁)=D Ext¹_K(S₁,S₂)=(kʳ)*. By naturality and the elementary two-term Hom complex of the Kronecker algebra it recovers the extra component of g(s,t): this component consists of functionals h with h(s)=h(t)=0, and its induced map to D Ext¹_K(S₁,S₂) is the inclusion. The ordinary component maps to zero. As above these identities force h(s,s)=0, in arbitrary characteristic. Therefore g(s,s) belongs to F End_K(R_s)=k and is invertible. Invertibility persists on an open of t, contradicting that F reflects isomorphisms and the R_t are mutually nonisomorphic. Finiteness up to the bound fails, which yields one dimension with infinitely many bricks.
