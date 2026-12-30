# The grade-two simple labels and ordinary endomorphism algebras

Date: 2026-12-04T23:46:04+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent



Let A be a basic finite-dimensional algebra, let f be a sum of primitive idempotents, let e=1−f, and write R=A/AeA and B=eAe. Assume that every left simple supported at f has zero Hom and first Ext into A. For the symmetry conclusions assume also id(_A A)=2. The letter D in the bidual calculation below denotes an ordinary B-module and does not denote vector-space duality.

**A graded complementary corner.** Suppose A is split basic, f is a single primitive idempotent, and B has radical square zero. Then id(A_A)=2. More generally this holds if B admits a nonnegative grading with semisimple degree zero and N=eAf is gradable with all generators in one degree. This applies without a condition on fAf or on the dimensions of the crossing products, and with no representation-type hypothesis on B.

## Recovering A and its grade-two functor

All finite R-modules have zero regular Hom and first Ext over A, by composition series. Put G=eA as a left B-module. Then right multiplication induces A≅End_B(G)^op. We give an ordinary proof. For a left A-module U the unit

    U → Hom_B(eA,eU),       x ↦ (a↦ax)

has kernel and cokernel supported at f, since applying e is an isomorphism. The target has zero Hom from any R-module, by adjunction with the exact restriction e(−). For U=A its kernel therefore vanishes by the grade assumption on R-modules. The resulting extension of its cokernel by A splits by the same assumption in degree one. The target admits no nonzero R-submodule, so this cokernel vanishes too. The resulting identification at U=A respects composition. This uses only the first two regular vanishings; the earlier [finite-grade deletion](2026-11-18-094735-self-orthogonal-generators-on-the-finite-grade-corner.md) omits simples with every regular Ext zero.

Under this isomorphism set H_X=Hom_B(G,X), a left A-module. Since G contains B as a summand, H is fully faithful on all finite B-modules. Indeed a homomorphism of H_X into H_Y restricts at the B-summand to a B-linear map X→Y. Naturality with precomposition by all B→G ensures that this determines its value on each G→X. The projective left A-modules are exactly H_X for X∈add G.

For a finite left R-module M, choose a projective presentation H_(G₁)→H_(G₀)→M→0. Restriction to e shows that the underlying B-map p:G₁→G₀ is an epimorphism. Put K=ker p. Left exactness gives Ω²M=H_K for this presentation, allowing projective summands if the presentation is not minimal. For T_M=Ext²_l(M,A), ordinary dimension shifting and full faithfulness give the following natural formula on Z∈add G:

    T_M(Z)=Ext²_l(M,H_Z)
          =coker[Hom_B(G₁,Z)→Hom_B(K,Z)]
          =ker[Ext¹_B(G₀,Z)→Ext¹_B(G₁,Z)].

Its value on G, with postcomposition, is the given right A-module T_M. Conversely, for any ordinary generator G=B⊕N the endomorphism algebra End_B(G)^op automatically gives zero Hom and first regular Ext for all modules supported on the N-labels. Indeed the same presentation has p epic; precomposition by p is injective on Hom_B(G₀,G), and every map G₁→G killing K factors through p. Thus for a split radical-square-zero B the graded theorem applies directly to End_B(B⊕N)^op with one nonprojective indecomposable N and finite left regular dimension two.

For M=R the bimodule in the formula is J=Ext¹_B(G,G). Indeed, R is the stable endomorphism algebra of G with opposite multiplication, since maps through its B-projective summands are the ideal AeA. Use a B-projective epimorphism P→G in the presentation above: maps G→G through B-projectives are precisely those factoring through this epimorphism. Naturality, lifting endomorphisms of G to this epimorphism, identifies the precomposition action of R on the first variable of Ext¹_B(G,G), while the right A-action is postcomposition in the second variable.

If id(_A A)=2, RHom_l(R,A)=J[−2]. Derived restriction–coinduction yields

    T_M=Hom_R(M,J),       Ext¹_R(M,J)=Ext³_l(M,A)=0.

Thus J is an injective left R-module. It is a cogenerator if every simple supported at f has nonzero second regular Ext. On this support the functor T_M is exact contravariantly. Consequently a nonzero M supported here with torsionless T_M, including T_M=0, gives such a witness already on every simple quotient of M: T_S embeds into T_M. This conclusion requires the supported-simple hypothesis and does not assert that all grade-two M have their composition factors there.

## Computing the ordinary evaluation map on the smaller algebra

Choose a left add(G)-approximation b:K→L. It exists by taking a k-basis of Hom_B(K,G) and is monic since K embeds in G₁. Pick c:L→G₁ with cb equal to the inclusion of K. Put

    K̄ = ⋂ {ker ℓ : ℓ:L→G, ℓb=0},          D = K̄∩ker c.

The same intersection results using targets in add G. Since pc kills bK, one has cK̄⊆K. Thus K̄=bK⊕D, with projection given by bc on K̄. In particular D maps isomorphically onto the submodule of L/bK annihilated by every map from L/bK to G. The quotient L/D embeds in a finite sum of copies of G by the maps c and a basis of the maps ℓ.

There are natural identifications

    (T_M)* ≅ Hom_B(G,D),               (T_M)** ≅ Hom_B(D,G).

For a class in T_M(Z) represented by u:K→Z, its ordinary evaluation in Hom_B(D,Z) is a|_D, where a:L→Z is any lift with ab=u. In particular a nonzero T_M is torsionless exactly when every a:L→G killing D restricts on K through G₁. If D=0, the entire regular dual of T_M vanishes. Equivalently one can test D=0 by asking whether L/bK embeds in some add(G) module.

Here are the identifications with their actions. A finite right projective attached to H∈add G is the evaluation at G of the covariant representable Hom_B(H,−) on add G. The functor Hom_B(L,−) surjects onto T_M(−) by b. By Yoneda a map from the representable to Hom_B(H,−) is induced by t:H→L. For it to factor through T_M, it must kill every ℓ with ℓb=0 and every multiple of c. This is exactly the condition im t⊆D. Indeed every a:L→Z representing zero in T_M(Z) has ab=vcb for some v:G₁→Z, hence a−vc kills b. This proves Hom(T_M,Hom_B(H,−))=Hom_B(H,D). Evaluating at H=G proves the first regular-dual formula as a left A-module; full faithfulness of H_X gives the second. Evaluation on t is precomposition by t, yielding precisely restriction of a to D.

This also gives a direct test on extension classes. For ξ∈T_M(Z) represented by 0→Z→E_ξ→G₀→0, suppose there is a map h:E_ξ→G'∈add G whose restriction on Z is monic. Pushing out along that restriction kills ξ. A torsionless T_M embeds as a subfunctor of a finite direct sum of Hom_B(H,−), all of which preserve monomorphisms. Thus every such ξ in a torsionless T_M must already vanish. This applies, for instance, when E_ξ embeds in add G, or when the B-injective envelope of Z belongs to add G.

## The graded Cartan exclusion

If f is primitive then G=B⊕N with N=eAf. The recovered endomorphism ring implies that N is nonzero, indecomposable, nonprojective and inequivalent to all the summands Be_i of B, since G faithfully represents the mutually distinct primitive projectives of A.

Assume B is nonnegatively graded with semisimple degree zero and N has a grading generated in a single degree, which we shift to degree zero. Choose grade-zero primitive idempotents of B. Each summand of G is generated in degree zero and has no negative component, so the grading by degree of homogeneous maps on End_B G has zero negative part. Every B-linear map is a sum of homogeneous maps. Its positive-degree ideal is nilpotent, and the radical is the preimage of the radical of its degree-zero algebra, hence homogeneous. All primitive projective labels and the semisimple quotient have degree zero.

The degree-zero maps between distinct B-projective summands vanish, and their diagonal endomorphism spaces have dimension one in the split case. A nonzero degree-zero map N→Be_i must meet degree zero in Be_i, because N is generated in degree zero. The latter component is the simple top generator of Be_i, so such a map is surjective; it would split and force N≅Be_i. Thus every such map vanishes. Consequently the degree-zero Hom dimension matrix on the summands of G is block triangular with diagonal entries 1 for the B-projectives and dim_k End_B^0(N)>0 for the remaining summand. Its determinant is nonzero. Transposition does not affect it, so the graded Cartan determinant of A=End_B(G)^op has nonzero constant term. Applying [dimension-two symmetry from a graded Cartan matrix](2026-12-04-181943-dimension-two-symmetry-from-a-graded-cartan-matrix.md) gives id(A_A)=2.

If B is split basic with (rad B)²=0, give radical degree one and a vertex-idempotent complement degree zero. In each vertex fibre of N choose a complement to (rad B)N for degree zero and put (rad B)N in degree one. The action is homogeneous and the module is generated in degree zero. This proves the radical-square-zero case.

For several omitted primitive labels the same proof works if their indecomposable crossing modules N_a all admit such gradings and the matrix (dim Hom_B^0(N_a,N_b))_(a,b) is nonsingular. This holds, for example, if the distinct N_a can be ordered so that the degree-zero maps vanish in one direction between every pair. No semisimplicity of the full degree-zero endomorphism algebra is needed.

The unresolved cases include grade-two modules with composition factors of smaller grade, and simple-label realizations for which the smaller generator does not give a nonsingular graded Cartan. No asymmetric algebra is constructed here.
