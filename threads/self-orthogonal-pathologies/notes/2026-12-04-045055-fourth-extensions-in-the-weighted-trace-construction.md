# Fourth extensions in the weighted trace construction

Date: 2026-12-04T04:50:55+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

In the weighted trace construction of the infinite brick family, the ambient global dimension is at most three if and only if E⊗_B E=0, where B is the coefficient algebra of global dimension at most two and E=H²(Θ) is the highest cohomology of its inverse Serre bimodule. For all sufficiently fine subdivisions of the mapping torus in the construction, E⊗_B E is nonzero and the ambient global dimension is exactly four.

## A test for fourth Ext

Keep the notation of the [weighted trace construction](2026-12-04-022507-infinite-self-orthogonal-families-of-bricks.md#weighted-traces-in-a-triangular-dg-category). A module N over A=End(U′⊕V) has a source block X_N concentrated in degree zero and a target block Y_N with cohomology only in degrees 0 and 1. The diagram Z=(X,0) belongs to this module heart for every ordinary B-module X. Indeed evaluation on V gives X in degree zero, evaluation on U is zero, and the triangle Vᵐ→U′→U gives concentration in degree zero on U′. [Block amplitudes and the global bound](2026-12-04-023244-global-dimension-four-for-the-infinite-brick-family.md)

The diagram Hom triangle gives

    Ext⁴_A((X,0),N) ≅ Ext²_B(X,H¹Y_N) ⊕ Ext²_B(X,H¹Y_N).

In fact the vertex complexes have zero cohomology in degrees three and four for this source. The crossing mapping complex is the fiber of RHom_B(X,Y_N)²→D RHom_B(Y_N,X). The last term has zero cohomology in degrees two and three, so the degree-three crossing group is two copies of H³RHom_B(X,Y_N). Truncation of Y_N and the global dimension of B identify this with the displayed expression.

For N=V we have Y_V=F and H¹F=H²Θ=E by the cone defining F. Conversely H¹Y_N is always a quotient of a finite sum of copies of the target-side B-module E. Evaluation on U in the triangle defining U′ gives a surjection (H¹F)ᵐ→H¹Y_U′ since Y_U=B in degree zero. This proves the assertion on projective A-modules. A surjection from a projective to N induces a surjection on H¹ of the target blocks, because the kernel is an A-module and its target block has no H².

If E has injective dimension at most one on the target side, every such quotient has this property, since Ext²_B(X,−) is right exact. For two arbitrary A-modules M,N the degree-three crossing group is again two copies of Ext²_B(X_M,H¹Y_N), which vanish. Both vertex complexes vanish in degrees four and above by the block amplitudes, so Ext⁴_A(M,N)=0. If E has injective dimension two, taking N=V in the displayed formula gives a nonzero fourth extension.

For the algebra B, injective dimension at most one for E is equivalent to Ext²_B(DB,E)=0. Indeed every finite module embeds into a sum of copies of DB and Ext³ vanishes. On right B-modules the inverse Serre functor can be written either as RHom_B(DB,−) or as derived tensor with Θ. Its top cohomology on a module X is X⊗_B E, since Θ is represented by a two-sided projective complex in degrees 0,1,2 and tensor product preserves cokernels. Thus Ext²_B(DB,E) is precisely E⊗_B E. This gives the criterion.

## The local calculation on the mapping torus

Write K for the triangulated mapping torus, P for its face poset and C for its marked circle. Choose an open disk in the ordinary surface part of the cylinder, disjoint from C and from the end identifications. After sufficiently many barycentric subdivisions there is a vertex v whose closed star is contained in this disk. Use the B-module L that is constant of rank one on P and zero at the marking vertex and at the two added sinks. For a right B-module N write T(N)=Ext²_B(DB,N). At an old face σ its value is Ext²_B(I_σ,N), where I_σ is the indecomposable injective there.

For every face σ of the star of v contained in the disk, with no face on C, this Ext can be computed over P using the restriction of N. First remove the two free sinks. A target supported at these sinks has zero Ext in degrees at least two from any inflated old module. To see this, induce a projective resolution from the old vertices. Induction is exact because the crossing rows are projective, and the induced module surjects onto the old module with kernel projective at the sinks. The induced resolution has no maps to a target supported at the sinks. For a general target the submodule on the sinks and the quotient on the old vertices then give the degree-two comparison. Between two inflated old modules the same presentation preserves their derived Hom. The injective at the old face σ has zero entries at the sinks and at the mark, since no path goes from the mark to σ. Its restriction to P is the constant line on the faces of σ and zero elsewhere. Resolutions by old P-projectives are still projective after adding the source mark. These comparisons are natural in the faces in question.

For the constant line k on P we have

    Ext²_P(I_σ,k) ≅ H²(|K|, |K| minus |σ|; k).

Here Ext over P means Ext of finite diagrams on P. The constant diagram surjects onto I_σ, with kernel the extension by zero of the constant diagram on the upward-closed set of faces outside P_{≤σ}. Its projective bar resolution induces from that upward-closed set. Applying Hom to the constant line therefore gives the cochain triangle for the pair of order complexes. The second order complex is a deformation retract of |K| minus |σ|: in barycentric coordinates discard the weights on faces of σ and normalize the remaining positive total weight. This gives the asserted relative cohomology, naturally for inclusions of faces.

For a closed vertex, edge or triangle compactly contained in the oriented disk this group is k. Excision reduces to a disk containing that simplex, whose complement of the simplex has the homotopy type of a circle. For nested simplices the same small circle enclosing both represents the generator on the complementary side, so the maps on relative H² are isomorphisms with compatible orientation. Consequently T(L) restricts to a constant line on the star of v. The bar resolution for I_v over P computes its Ext into a diagram using just the chains beginning at v, since I_v is supported at that single vertex. Their last faces all belong to this star. We thus obtain

    T(T(L))(v) ≅ Ext²_P(I_v,k) ≅ k.

In tensor notation T(T(L))=L⊗_B E⊗_B E. This proves E⊗_B E≠0 and hence global dimension four for these choices. The calculation takes place inside the algebra carrying the brick family.

## Canonical implications

For SOP-001, sufficiently fine surface triangulations in the weighted trace example give global dimension exactly four. Any dimension-three example within the same gluing must instead have square-zero tensor square of its top inverse Serre bimodule. Whether global dimension three ever suffices for an oversized or infinite self-orthogonal family remains open.
