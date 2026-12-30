# Projective and injective pairs from complexes with two cohomology groups

Date: 2026-12-05T19:51:36+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let R be a finite-dimensional k-algebra of global dimension at most two. Write D for its bounded derived category of finite left modules. Suppose H₁,…,Hᵣ are nonzero objects with cohomology only in degrees −1 and 0. Assume

    Hom_D(H_i,H_j[p])=0 for every i,j and p>0,
    Hom_D(H_i,H_j)=0 for i≠j,       End_D(H_i)=k.

Let N₁,…,N_s be mutually self-orthogonal, pairwise nonisomorphic indecomposable ordinary R-modules satisfying

    Hom_D(H_i,N_t[p])=0 for p>0,    Hom_D(N_t,H_i[q])=0 for q≥0.

There is a finite-dimensional algebra A of global dimension at most three, with n(R)+r simple types, carrying 2r+s pairwise nonisomorphic, mutually self-orthogonal ordinary modules. The construction adds a projective and an injective for every H_i. In particular r+s>n(R) would give strict excess. The new projective and injective have the same ordinary Grothendieck class if and only if [H_i]=0. The construction allows any field.

## The simultaneous scalar vertices

Put U_i=H⁻¹(H_i) and V_i=H⁰(H_i). The truncation triangle U_i[1]→H_i→V_i→U_i[2] defines η_i∈Ext²_R(V_i,U_i). There is a natural isomorphism Hom_D(H_i,H_j[3])≅Ext²_R(U_i,V_j). Indeed in the hyper-Ext sequence the highest total degree is three and only the map from cohomological degree −1 to degree 0 contributes to it. Every possible differential misses that term by the global-dimension-two bound. In particular Ext²_R(U_i,V_j)=0 for all i,j.

Take one square-zero extension B of R by ⊕_i Homₖ(V_i,U_i) with cocycle representing the tuple (−η_i)_i. In the scalar extension construction replace the lower corner k by kʳ, using column i for U_i and row i for DV_i. The upper-right times lower-left product sums the rank-one pairings in the matching components. The opposite product is zero. The same bimodule identities give associativity, and the new simples S_i are pairwise distinct. For the new idempotents e_i write P_i=Ae_i, I_i=D(e_iA). The multiplications Ae_i⊗e_iA inject with independent images whose direct sum is the kernel of the quotient onto R. It is projective on both sides. Derived inflation from R is fully faithful, and the exact sequences U_i→P_i→S_i and S_i→I_i→V_i splice to the chosen η_i after inflation. This is the componentwise bar calculation of the [one-vertex construction](2026-12-05-192210-a-scalar-vertex-for-a-prescribed-second-extension.md).

For old simples the extensions between them are unchanged. With one new argument, dimension shifting by the displayed sequences bounds their Ext in degrees greater than three. With two new arguments and p≥3 it gives Extᵖ_A(S_i,S_j)=Ext^{p−2}_R(U_i,V_j). The preceding vanishing proves gl.dim A≤3.

## Extensions between the projectives and injectives

The evaluation P_i→I_i through S_i has cone the inflated H_i, by its spliced two-extension. It gives both an exact triangle P_i→I_i→H_i and the corresponding triangle H_i[−1]→P_i→I_i. Every derived Hom from P_i to an inflated object vanishes in all degrees because its e_i-component is zero. Similarly every derived Hom from an inflated object to I_j vanishes. Applying these two facts to the triangles gives

    RHom_A(I_i,N) ≅ RHom_R(H_i,N),
    RHom_A(N,P_j) ≅ RHom_R(N,H_j)[−1]

for every old object N. In particular RHom_A(I_i,H_j)≅RHom_R(H_i,H_j). Now apply RHom_A(I_i,−) to the triangle with P_j in the middle. Since Hom_A(I_i,I_j) is k for i=j and zero otherwise, we obtain

    RHom_R(H_i,H_j)[−1] → RHom_A(I_i,P_j)
       → k δᵢⱼ → RHom_R(H_i,H_j).

On the diagonal the last arrow sends 1 to the identity of H_i: it is obtained by composing with I_i→H_i, and this map corresponds to the identity under the adjunction just used. This proves the vanishing of Extᵖ_A(I_i,P_j) in all positive degrees. In particular the extent of the assumptions on ordinary degree-zero Hom is exact for these pairs. The other positive groups involving only the P_i and I_j vanish by projectivity or injectivity. The old modules are covered by the two displayed comparisons and the assumptions on N_t.

Each P_i and I_i is indecomposable with scalar endomorphisms. Its nonzero scalar coordinate distinguishes it from old members or a member with a different i. Every map P_i→I_i is a multiple of the evaluation. Because its cone H_i is nonzero this map cannot be an isomorphism. Finally [I_i]−[P_i] is the inflation of [V_i]−[U_i]=[H_i], and inflation identifies the old simples with a subset of the simple basis of K₀(A). This proves the class assertion. The construction gives an ordinary self-orthogonal pair from any one admissible H. A single equal-class pair would establish dependence, while strict excess requires the displayed cardinality inequality or a further construction.
