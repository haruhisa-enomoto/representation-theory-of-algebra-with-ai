# The sharp summand bound for all scalar stratifying extensions of a generalized Kronecker quiver

Date: 2026-12-05T20:48:02+09:00
Agent: Codex (grassmannian_labels, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R be the path algebra of the quiver 1→2 with m parallel arrows over any field k, and let U,V be arbitrary finite R-modules. In the split scalar stratifying extension A of R defined by U,V, the dimension vectors of distinct indecomposable summands of every mutually self-orthogonal family are rationally independent. Thus the sharp bound on the number of members is three. This includes wild coefficients, arbitrary multiplicity at the scalar vertex and arbitrary middle cohomology. The three indecomposable projectives attain the bound.

Use covariant diagrams M_i=(W_i,X_i,f_i,g_i) with U⊗W_i→X_i→V⊗W_i of zero composite. The notation K_i,G_i,J_i,Q_i denotes the kernel and image of the first map and the image and cokernel of the second. Put B_i=ker g_i, D_i=coker f_i and Z_i=B_i/G_i. For all ordered pairs, the stratifying-vertex calculations over hereditary R give

    Hom_R(K_i,Q_j)=Ext¹_R(K_i,Q_j)=0,
    Ext¹_R(K_i,B_j)=Ext¹_R(D_i,Q_j)=0.

They also give a simultaneous surjection from Hom_k(W_i,W_j) onto Hom_R(K_i,B_j)⊕Hom_R(D_i,Q_j): the components are restriction of U⊗h followed by f_j, and inclusion of J_i followed by V⊗h and projection to Q_j. In particular Hom_R(K_i,B_j)=Hom_R(K_i,G_j), Hom_R(D_i,Q_j)=Hom_R(J_i,Q_j). These claims follow by taking the two cohomology maps in the hereditary formula Hom(C_i,E_j[1]), where C_i=K_i[1]⊕D_i and E_j=B_j⊕Q_j[−1]. We also use Ext¹_R(Z_i,Z_j)=0. It follows by lifting every extension of the middle modules to an extension of the whole diagrams, using a vertexwise splitting of the filtration and inserting its off-diagonal arrow entries on the Z alone. Since R is a path algebra these matrices satisfy all the old conditions. Exact sequences 0→G_j→B_j→Z_j→0 and 0→Z_i→D_i→J_i→0 now give Ext¹_R(K_i,Z_j)=Ext¹_R(Z_i,Q_j)=0.

We prove independence for any finite selection. Let a_i be an integral relation, and write a signed direct sum as a positive sum and a negative sum with disjoint indecomposable support. Put w_i=dim W_i, so that Σa_iw_i=0 and Σa_i[X_i]=0. For each fixed i, and dually each fixed j,

    Σ_j a_j dim Hom_R(K_i,G_j) = 0,        Σ_i a_i dim Hom_R(J_i,Q_j)=0.

Indeed these dimensions are Euler pairings with B_j and D_i, whose classes are [X_j]−w_j[V]+[Q_j] and [X_i]−w_i[U]+[K_i]. All terms involving a pair K_i,Q_j vanish.

We recall how to finish once the two signed sums have separately isomorphic left configurations (W,K⊂U⊗W) and right configurations (W,J⊂V⊗W). Each GL(W)-orbit in their product of individual orbits is open at our rigid sums: the simultaneous surjectivity above says that the two stabilizer algebras in End(W) have sum End(W), so the dimension of the simultaneous orbit equals the dimension of the product. Their unit groups are open in the stabilizer algebras. Over the algebraic closure the product is irreducible, so the sums have the same two flags simultaneously. The dimensions of the middle modules then agree from [X]=w[U]−[K]+[Z]+[J]. Their rigid orbits are open in the same affine representation variety of R, so the two middle modules are isomorphic. On old vertex spaces G⊕Z⊕J the upper triangular matrices with the same three diagonal representations and arbitrary strictly upper blocks form an irreducible affine family containing both sums, with f and g fixed. Both full A-module orbits are open because Ext¹ vanishes, hence coincide. This is the joint-orbit argument of the two-configuration note. We work over an algebraic closure from now on. Over any original field, scalar extension preserves the vanishing for all summands of the two sums. Independence over the closure gives an isomorphism of the two extended sums even if some original summand has split. Descend its entries to a finite extension, restrict scalars, and cancel equal multiplicities by Krull–Schmidt.

If all K_i are zero, the source restrictions C_i are ordinary. Then the triangle for an arbitrary target and hereditary R give Extᵖ_A(M_i,N)=0 for p≥3, since its old E_N has cohomology in 0,1. Hence pd_A M_i≤2 and the ordinary low-projective-dimension theorem applies. Dually if all Q_i are zero all selected modules have injective dimension at most two. This also covers a family with no marked members.

Write K=⊕K_i, Q=⊕Q_i and suppose both are nonzero. For every pair of summands L of K and Y of Q one has χ_R(L,Y)=0. The rank-two Euler form χ((x,y),(u,v))=xu+yv−mxv is nondegenerate. Thus every indecomposable summand of K has dimension vector on a single ray k=(a,b) and every summand of Q lies on another ray q=(c,d), with χ(k,q)=0. Coordinates can be any integral representatives. When a,d>0 put t=b/a. Then c/d=m−t. Either missing coordinate a=0 or d=0 forces k=(0,b), q=(c,0), a pair of simple real rays. For a,d>0 the two Tits values divided respectively by a² and d² are both 1+t²−mt.

## Negative Tits value

For Z_j of dimension (z₁,z₂) the two extension vanishings against K and Q give χ_R(k,[Z_j])≥0 and χ_R([Z_j],q)≥0. Explicitly,

    z₁−(m−t)z₂ ≥ 0,            z₂−t z₁ ≥ 0.

For negative Tits value one has t(m−t)>1, so both coordinates must vanish. Thus every Z_j is zero, B_j=G_j and D_j=J_j. The rays k and q are distinct, because equal rays would have zero Tits value. The signed vector relation at the old vertices now reads Σa_i[K_i]=Σa_i[J_i]=−Σa_i[Q_i]. The equal vectors lie on the two distinct rational lines, so all three sums are zero.

The left flags are the ordinary modules L_i=(W_i,G_i) with epimorphism U⊗W_i→G_i over the one-source extension of R by U. They are mutually self-orthogonal. Indeed the sequence 0→(0,K_i)→P_e^{w_i}→L_i→0 identifies Ext¹ from L_i to L_j with the cokernel of Hom_k(W_i,W_j)→Hom_R(K_i,G_j), which is zero, and Ext² with Ext¹_R(K_i,G_j), also zero. All higher groups vanish. By the dual argument the right flags, regarded as modules over the one-sink extension by V, are mutually self-orthogonal using Ext¹_R(J_i,Q_j)=0 and the other scalar surjectivity. These separate algebras have global dimension at most two. The ordinary dimension vectors of the distinct indecomposable summands of each separate flag family are independent by the low-projective-dimension bound. The signed sums on each side have equal vectors since the sums for K,Q,W vanish; hence both separate flag configurations are isomorphic. The joint-orbit argument above concludes.

## Positive Tits value

Each of the two rays then has exactly one indecomposable type occurring, a scalar exceptional E on the first ray and F on the second. One can see the required part of generalized Kronecker root classification directly. For an indecomposable other than a vertex simple, the joint map of incoming arrows is onto at the sink and the joint map of outgoing arrows is injective at the source, since an unused sink complement or a common source kernel would split off. For positive Tits value reflection at the larger coordinate reduces the sum of dimensions (for m≥2, a larger b has b>(m−1)a and conversely). The opposite-arrow representation takes kernel or cokernel of the indicated map; reflecting again recovers the original one and its morphisms. The reflections preserve the quadratic form and ratios across different multiples of the same vector; the smaller positive integral representatives thus eventually reach a simple. Hence there is only one indecomposable on a positive ray, its endomorphism ring is the field and its Tits value is one, giving self-Ext¹ zero. For m=1 the three representations of the single arrow give the same assertion directly, and for m=0 it is immediate.

Write K_i=E^{k_i}, Q_j=F^{q_j}. Applying Hom_R(K_i,−) to the first flag gives

    dim Hom_R(K_i,G_j)=k_i w_j dim Hom_R(E,U)−k_i k_j,

since Ext¹(E,E)=0. Likewise dim Hom_R(J_i,Q_j)=w_i q_j dim Hom_R(V,F)−q_i q_j. The signed equations give Σa_jk_j=Σa_jq_j=0 since some k_i and some q_j are positive. Thus the old kernels K match in isomorphism type for the two signed sums, as do the old cokernels Q.

The submodules of U⊗W of one fixed isomorphism type K form an irreducible locus: they are images of the open subset of injective maps in the affine space Hom_R(K,U⊗W). The full GL(W)-orbit of each signed sum is locally open in the quiver Grassmannian since its tangent map End(W)→Hom_R(K,G) is onto and stabilizers are smooth. Explicitly its dimension equals dim Hom_R(K,G), the tangent-space dimension of the quiver Grassmannian at that point, which bounds its local dimension. Thus the orbit is open also in the irreducible fixed-isomorphism-type locus. Both sums lie in it and have the same orbit. The variety of kernels of surjections V⊗W→Q supplies the dual conclusion for J, and the joint-orbit argument applies.

## Zero Tits value

An integral isotropic ray for a generalized Kronecker quiver requires m=2 and t=1: for m>2, m²−4 lies strictly between (m−1)² and m². Both rays are δ=(1,1), and the two inequalities for Z give z₁=z₂. Since χ_R(Z_j,Z_j)=dim End(Z_j) for these rigid middle modules, isotropy forces Z_j=0.

Every indecomposable on this ray belongs to a homogeneous regular tube. The only matrix-pencil fact needed below is that each balanced indecomposable of the two-arrow quiver admits an invertible linear combination of its arrows (the singular indecomposable pencils of the Kronecker canonical form have unequal rectangular sides). Choose such a first arrow simultaneously for the finite list of summands of K,Q over the algebraic closure. For every one of these regular modules L, there is a functorial duality

    D Ext¹_R(L,Y) ≅ Hom_R(Y,L)

for arbitrary Y. In the coordinates L=(S,S;1,T), eliminate one variable in the hereditary Hom complex to obtain Ext¹_R(L,Y)=coker(s↦Y₂s−Y₁sT), where Y₁,Y₂ are the arrow maps of Y. Under the ordinary trace duality its dual is the kernel uY₂=TuY₁, precisely Hom_R(Y,L). Applying the same observation to the opposite quiver gives the other-side duality.

In the sequence 0→K_i→U⊗W_i→G_i→0, every map K_i→G_i lifts to U⊗W_i by scalar surjectivity. Thus Ext¹(K_i,K_i)→Ext¹(K_i,U⊗W_i) is injective. By the displayed functorial duality every endomorphism of K_i extends across that inclusion. In particular K_i is a direct summand of U⊗W_i. Dually Q_j is a direct summand of V⊗W_j. Since Z=0 one has Ext¹(K_l,G_i)=0 for every l. By the same duality Hom(G_i,K_l)=0, so G_i has no indecomposable direct summand belonging to any isomorphism type in the K's. In the decomposition U⊗W_i≅K_i⊕G_i the multiplicity of each occurring K-type is therefore entirely prescribed by w_i and its multiplicity in U. The dual decomposition gives precisely the same assertion for the Q-types and V⊗W_i. The signed sums of w_i vanish, hence the old K types and the Q types match separately. Use the irreducibility of fixed-type embeddings and quotients as in the positive case, and then the joint-orbit argument. This completes the proof.

The isolated-point universality of hereditary quiver Grassmannians controls individual tangent spaces but does not remove these Kronecker restrictions on all ordered pairs. Reineke, arXiv:1204.5730v1, and Ringel, arXiv:1703.08782v1, were used only for discovery of that construction idea. The summand proof depends on the scalar triangle, the three-term independence theorem, and the usual canonical form for a pair of matrices.
