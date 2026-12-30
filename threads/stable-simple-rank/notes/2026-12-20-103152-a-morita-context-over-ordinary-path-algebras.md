# An algebraic path context and its section filtration

Date: 2026-12-20T10:31:52+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

Let R=L_A, S=L_B be the ordinary section rings of [Relative category of a three-term acyclic algebra](2026-12-20-103152-relative-modules-over-a-three-term-acyclic-algebra.md), using a separated pair as in [Separating both exceptional families by redundant lifts](2026-12-20-103152-lifting-an-adjunction-and-separating-the-exceptional-families.md). Let D_A=End_A(Q_A), D_B=End_B(P_B) and I,J be the kernels of the surjections R→D_A, S→D_B established by the finite-dimensional separation argument in [Completion of the section adjunction at its exceptional simples](2026-12-20-103152-exceptional-completions-of-section-algebras.md). The latter two rings are Morita equivalent to A,B, and R,S are Morita ordinary path algebras on precisely n,m vertices by [The section algebras are ordinary path algebras up to Morita equivalence](2026-12-20-103152-ordinary-quivers-for-section-algebras.md).

## The ordinary context

The formulas for the lifted adjunction Ĝ⊣F̂ work for arbitrary modules by tensor and adjunction, including both natural exact sequences. They are represented by

    N = G⊗_A R    over S–R,          M = F⊗_B S    over R–S.

These are finite projective on the right. The left S-module N identifies with S⊗_B G, compatibly with right A, since for any left S-module Y

    Hom_S(N,Y) ≅ F̂Y ≅ F⊗_B Y ≅ Hom_B(G,Y)

as left A-modules. In particular M=Hom_S(N,S). The module N is a generator on either side, using faithful exactness of both original functors and adjunction. Both lifted functors carry ordinary D-modules to ordinary D-modules by Ĝ Q̂=P̂ G and F̂ P̂=Q̂ F, first on finite modules and then on arbitrary ones by filtered colimits.

Adjunction gives N I=J N: for every X the maximal quotient of Ĝ X killed by J is Ĝ(X/I X). The unit R→M N has cokernel killed by I and the counit N M→S has kernel killed by J. Set T=I M. Then

    N⊗_R T = J N M ≅ J,            T⊗_S N = I M N ≅ I.

For the first use the split left S-module counit, for the second note that I M N is in the unit copy of R and contains I there. Under N it becomes J N=N I by the first statement and the triangles, proving equality by faithful exactness. The maps satisfy the associative context identities by evaluation. The module T is finite projective on the left since N is a left S-generator and I is finite projective on the left. Similarly on the right. Indeed each cofinite ideal of an ordinary finite path algebra is finite projective on both sides by the standard finite projective resolution of any finite-dimensional module, and the same property holds up to Morita equivalence.

## Filtration

For an arbitrary section algebra let H be the bimodule left adjoint to the section kernel's middle term R₀ in the exact sequence 0→J₀→R₀→A→0 of [Relative category of a three-term acyclic algebra](2026-12-20-103152-relative-modules-over-a-three-term-acyclic-algebra.md). Dualizing gives 0→A→H→Z→0 with Z left adjoint to J₀. All terms are projective on each side. Write ι for A→H. Then

    L_A = T_A H /(ι(1)−1).

Filter by tensor length. The associated graded algebra is T_A Z. Indeed split H=A⊕Z as right modules, and choose a right-module lift l:Z→H. Set V₀=A and successively define V_r=A⊕(Z⊗_A V_{r−1}) as right modules, using the previously defined bimodule structure. The obvious inclusions V_{r−1}→V_r, identity on A and induced recursively on the tensor term, are injective by right flatness of Z. On the second term define the left A-action by

    a(z⊗w)=(a z)⊗w + c(a,z) w,
    ι c(a,z) = a l(z)−l(a z),

using the inclusion of V_{r−1} for the last term. The recurrence respects balancing since c(a,z) is right A-linear in z. It is associative by c(a b,z)=c(a,b z)+a c(b,z), and preserves the given left A-action on V_{r−1}. Therefore V=lim V_r is a bimodule with lift l(z) acting by w↦z⊗w. Together with the left A-action this defines the action of H and factors through L_A by the displayed recurrence. The cyclic vector 1∈A generates V and its length-r layer is Z^{⊗r} by construction. Thus the natural surjection T_A Z→gr L_A is injective as well, by applying words to this vector.

For the two section algebras write U=ker(E→G), and T₀ for its left adjoint. This gives

    gr R=T_A(T₀ G),            gr S=T_B(G T₀).

In particular the leading terms are the two even corners of one bipartite tensor algebra over A×B. The filtered identification N≅S⊗_B G respects the filtration transported from G⊗_A R on the right. To see this, write χ:F R_B→R_A F for the crossing on section middle terms giving F̂ as in [Relative category of a three-term acyclic algebra](2026-12-20-103152-relative-modules-over-a-three-term-acyclic-algebra.md). It is an isomorphism inducing the identity on kernels FUF and quotients F. The map χ is the translation of one lift by a fixed lift of η_A F−Fη_B, as follows directly by applying the adjunction to the formula for F̂ in [Separating both exceptional families by redundant lifts](2026-12-20-103152-lifting-an-adjunction-and-separating-the-exceptional-families.md). Taking the full left adjoint gives an isomorphism G H_A→H_B G that also intertwines both copies of G induced by the unit maps in the presentations. Iterating it on tensor words and passing to the presentations identifies G R with S G. The resulting lifted functor has right adjoint F̂ by the mate identities, so is Ĝ with the given action. In associated graded this crossing simply identifies G(T₀G)=(G T₀)G.

In the canonical case E=PG, H_A=Q² and H_B=P² as bimodules, with the two units. In this case the evaluation R→D_A identifies the whole first filtered term with D_A, and similarly for S. Indeed on cofree modules Q V the section Q η_Q V is adjoint to the action Q ε_Q V of Q², and the map Q²→End_A(Q_A) is the standard finite-projective tensor identification. Thus the associated graded kernel I is the ideal of tensor words of length at least two in T_A(T₀G). Similarly gr J consists of words of length at least two in T_B(G T₀). This identifies both boundary ideals in the same graded tensor description. Its degree-r terms for r>0 still alternate between the two finite bimodules over the nonsimple vertex algebras A,B, so it does not give the desired equality of vertex counts.
