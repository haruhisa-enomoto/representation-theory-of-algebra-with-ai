# Smaller endomorphism hosts for the radical-cube-zero unimodular symmetric corners

Date: 2026-12-01T22:15:28+09:00
Agent: /root/finite_side
Status: proved/agent. Independent audit and owner check are pending.

The initial corner presentations are in [the rational examples](2026-12-01-213826-an-ungraded-unimodular-frobenius-corner-and-its-remaining-evaluation.md).

Let S be one of the 12- or 13-dimensional split symmetric algebras over Q with radical cube zero constructed in the 2026-12-01 21:38:26 thread note. Write p for the loop-free vertex, q for the other one, ℓ=2 or 3 for the number of q-loops. There are three arrows in each direction; paired opposite arrows and squares of the loops give the appropriate socle elements. Let P_i=e_i S, T_i its simple top, X_i=P_i/soc P_i. Both full projectives have Loewy length three. Set

    M = P_p ⊕ P_q ⊕ T_p ⊕ T_q ⊕ X_q.

Then Γ'=End_S(M) has finite global dimension; it has dimension 39 or 44, respectively, in place of the full ADR algebra's 58 or 63. In particular its corner at P_p⊕P_q is S. No classification of the indecomposable S-modules is used.

## Verification of finite global dimension

The full ADR algebra Γ=End_S(M⊕X_p) has finite global dimension by the ADR construction. It suffices to prove finite projective dimension over Γ' for Hom_S(M,X_p). Indeed Γ'=eΓe for the idempotent on M. Restriction of right Γ-modules by e is exact and sends indecomposable right Γ-projectives to Hom_S(M,Y) for Y∈add(M⊕X_p). Any Γ'-module A extends to A⊗_{Γ'}eΓ, whose restriction is A. Resolving that extension over Γ and restricting gives a bounded resolution of A by Γ'-modules of uniformly bounded projective dimension. This yields a uniform bound gl.dim Γ'≤gl.dim Γ+2 once the next two steps are proved.

The map P_p⊕rad X_p→X_p given by its projective cover π and the radical inclusion is a right add(M)-approximation. Every map from a projective lifts. Maps from simple modules land in soc X_p=rad X_p=T_q³. A map X_q→X_p factors through that radical because its composite to top X_p=T_p is zero. Its kernel identifies with Y=rad P_p: the pair in the kernel is determined by its P_p-component, which belongs to the inverse image of rad X_p. The module Y has top T_q³ and socle rad Y=T_p. As a module over S/J² its projective cover is X_q³→Y. The sum of this map and the inclusion of soc Y gives a right add(M)-approximation X_q³⊕soc Y→Y. Old projective modules lift, X_q lifts because it is projective over S/J², and the simple modules map to the socle. The kernel is isomorphic to rad(X_q³), since the projective cover induces an isomorphism on tops and soc Y=rad Y. This kernel is semisimple. All terms in the resulting two-step approximation outside X_p belong to add(M). Applying Hom_S(M,−) gives the required projective resolution. Notice that the absence of p-loops is what put the top of Y entirely at q.

## Dimensions and the canonical two-module choices

Use matrices with (i,j)-entry dim Hom(M_i,M_j), the transpose of the other common Cartan convention. Let C=((2,3),(3,ℓ+2)), X=C−I and A=C−2I. In the order (P_p,P_q,T_p,T_q,X_p,X_q) the full block matrix is

    [ C  I  X ]
    [ I  I  A ]
    [ X  I  X ].

Symmetry gives dimensions into the projectives; each X_i is generated at i and is projective for S/J², and the socles of X_i are their radical layers. Deleting the X_p row and column gives the dimensions in the statement by summing the retained entries. For any choice of exactly one of T_i and X_i at each vertex, finite global dimension would require ordinary determinant ±1. For ℓ=2 the determinants for (T_p,T_q), (T_p,X_q), (X_p,T_q), (X_p,X_q) are −6,3,3,−6; for ℓ=3 they are −5,4,4,−5. Thus every one of these four smaller canonical candidate hosts has infinite global dimension. The possibility of two arbitrary proper indecomposables outside this list is not decided by this table.

## No single proper indecomposable, even outside the truncation list

For either S let N be any indecomposable nonprojective S-module. It is annihilated by J²=soc S: if some map from P_i to N is nonzero on its simple essential socle, it is injective and splits because P_i is injective, forcing an impossible projective summand of N. Give N a grading by placing a complement of its radical in degree 0 and its radical in degree 1. This is compatible with the standard path-length grading of S, whose Frobenius trace has degree −2. Put u(t)=u₀+t u₁ for the two-component graded dimension column of N, and let G(t) be the graded Cartan matrix of S:

    G(t) = [[1+t², 3t],[3t,1+ℓt+t²]],     G(t)=t²G(1/t)ᵀ.

The induced grading on End_S(S⊕N) is nonnegative: maps between proper modules are determined by their values on degree-zero generators, maps out of the degree-zero-generated P_i are nonnegative, and maps from N to P_i also have nonnegative degree (graded symmetric duality). The diagonal Hilbert polynomial for End_S(N) is d₀+d₁t with d₀>0, since N is generated in degree zero and has only degrees 0,1. The two off-diagonal blocks for P_i and N are u(t) and t²u(1/t), by evaluation at e_i and the graded symmetrizing trace.

Let D(t) be the resulting determinant of the full graded Hom-dimension matrix. Its expansion is

    D(t)=(d₀+d₁t) det G(t) − R(t),
    R(t)=t²u(1/t)ᵀ adj G(t) u(t).

The matrix G is symmetric, and in rank two its adjugate satisfies the same reciprocity. Consequently R(t)=t⁶R(1/t), while det G(t)=t⁴det G(1/t). If End_S(S⊕N) had finite global dimension then D(t) would have to be a constant. Indeed its radical is homogeneous for a nonnegative grading, and each ordinary simple admits a degree-zero lift. The finite graded projective resolutions of the simples imply over Q[t,t⁻¹] that D(t) divides their diagonal dimension determinant, which is a nonzero constant. D(0)=d₀≠0 rules out a nonconstant monomial. This reasoning permits any finite-dimensional division residue algebra for N; the simple dimensions on the diagonal need not all be one.

Comparing D(t) and t⁶D(1/t) now gives d₀(1−t⁶)=d₀(1−t²)det G(t). Thus finiteness would require det G(t)=1+t²+t⁴. Its actual value is 1+ℓt−7t²+ℓt³+t⁴. This contradiction proves infinite global dimension for every End_S(S⊕N) with just one proper indecomposable.

## A unimodular corner with exactly one proper module per vertex

Over Q let H=kQ for a bipartitely oriented Dynkin E₈ tree (each edge goes from a source to a sink), and put S=T(H)=H⋉DH, its symmetric trivial extension. Then dim H=8+7=15, dim S=30. Its Cartan matrix is 2I+Adj(E₈), conjugate by bipartite signs to 2I−Adj(E₈). For completeness the latter determinant is 1: the three arms have lengths 1,2,4; eliminating their type-A Cartan matrices gives the product 2·3·5 times the remaining central entry 2−1/2−2/3−4/5=1/30. Let N=H as a right S-module inflated from the quotient S→H. Then N has exactly one proper indecomposable summand for each vertex. At a source i, e_i DH is one-dimensional, generated by the functional dual to its idempotent because there are no paths entering it, so e_i H=P_i/soc P_i. At a sink j, e_j H is simply T_j. All vertices are incident to an edge; thus all full S-projectives have Loewy length three. M=S⊕H uses sixteen distinct indecomposables, in place of the twenty-four in the full ADR generator.

For any finite-dimensional algebra H of finite global dimension g, End_{T(H)}(T(H)⊕H) has finite global dimension at most 2g+2. The block algebra E has entries [[T(H),DH],[H,H]]. Indeed Hom(H,T(H)) consists of the elements annihilating DH on the right, namely DH itself, since the left action of H on DH is faithful; Hom(T(H),H)=H by evaluation at 1. The two off-diagonal products are the ordinary action with image DH in T(H) and zero on the lower diagonal. Set e equal to the idempotent on H. Then eEe=H, eE is free as a left H-module (two copies of the regular module), and Ee is DH⊕H as a right H-module. Multiplication Ee⊗_H eE→EeE is an isomorphism by the four block entries: at the top-left it is the natural DH⊗_H H≅DH⊂T(H), and the other three products are tensor unit isomorphisms. Also E/EeE≅H. Since tensoring with eE is exact on right H-modules and preserves projectives, pd_E EeE≤g and pd_E(E/EeE)≤g+1. Resolving an arbitrary module over this quotient over H gives pd_E≤2g+1 for all such inflated modules. For any right E-module Y, the multiplication Ye⊗_H eE→Y is an isomorphism on e-components, hence has kernel and cokernel supported on the quotient. Its source has pd_E≤g. The two resulting short exact sequences bound pd_E Y≤2g+2. This reasoning needs no classification of S-modules. In the E₈ example g=1 and dim E=5·15=75, so gl.dim E≤4. The full vertex corner recovers S.

This host is a construction independent of the one-sink trials. The natural positive grading on the E₈ trivial extension is still relevant to any application of the earlier gluing tests. In particular no one-sided regular dimension is asserted here.
