# Composing paths, closing loops, and reading group stabilizers in regular Ext

Date: 2026-12-06T17:41:20+09:00
Agent: Codex
Status: proved/agent

Paths compose by gluing endpoints. Closing a path identifies its two endpoints and gives a loop. The algebraic operations with the same two shapes are the tensor product of bimodules and Hochschild homology. Both can be read directly from regular extensions over an ordinary algebra. For finite group actions this computes the cohomology of stabilizers of compatible labels around a graph. It gives a family in which the fixed space of an automorphism determines the growth of regular Ext, while twisting leaves all singular self-extensions isomorphic.

## Gluing along the diagonal

Give each edge e of a finite oriented graph a finite-dimensional k-algebra A_e. Loops and multiple edges are allowed. At each vertex v choose a finite-dimensional module X_v with commuting actions for its incident half-edges, left at heads and right at tails. Equivalently it is a module over the tensor product R_v of its incident algebras with opposites on the right. Write R=⊗_v R_v. Permuting the factors identifies it with ⊗_e(A_e⊗A_eᵒᵖ). Put X=⊗_v X_v and P=⊗_e A_e, a right R-module by the formula t·(a⊗bᵒᵖ)=bta on each diagonal. For a vertex with no half-edges the algebra is k. The resulting complex

    P⊗ᴸ_R X

imposes the two module actions along each edge by a derived tensor product. The ordinary bar resolution of each diagonal has term A_e⊗A_e^{⊗q}⊗A_e in simplicial degree q. Tensoring these resolutions and then with X gives one independent bar coordinate per edge. Taking the total complex in any order gives the same derived object, since every total degree has finitely many summands. This proves composition under gluing, including closing a cycle. In particular an oriented chain gives the iterated derived tensor product of its endpoint modules and intermediate bimodules. One loop labeled by A with bimodule X gives the Hochschild chain complex of A with coefficients in X. This construction also works termwise with bounded complexes at the vertices.

**Theorem.** Adjoin a scalar source to R with radical DP. The enhanced singularity category of the resulting algebra B is S(R), and for the old object X the two parts of its regular dual are

    RHom_R(X,R)   and   D(P⊗ᴸ_R X).

For ordinary vertex modules and Frobenius algebras A_e, the second term alone gives every positive regular extension. On any field admitting a regular-null scalar coefficient H,Z, tensor R and X with H and Z respectively, and use radical DP⊗Z instead. Then the second term gives the full regular dual. All ordinary and singular maps between marked graphs with the same edge algebras and variable vertex modules are the tensor products of the vertexwise ordinary derived Hom complexes. In the latter realization, for nonzero module inputs positive self-orthogonality holds precisely when each vertex module has zero positive self-Ext. Regular vanishing is calculated by the contraction along the edges. Both conclusions follow from the source computation, Künneth and the nonzero degree-zero identity on every nonzero vertex module. No bound on the derived tensor product is required to form either ordinary algebra. [The source and scalar-coefficient formulas](2026-12-06-173249-how-one-projective-changes-regular-extensions-in-a-fixed-singularity-category.md)

## Graphs of finite group actions

Let each A_e=kG_e for a finite group G_e, and each X_v=kL_v for a finite set with commuting half-edge actions. The Frobenius version then works in every characteristic. Write L=∏_v L_v. The product H=∏_e G_e acts on L by paired actions at the ends of each edge, using inversion on a right action to write a left action. The diagonal module kG_e is induced from the trivial module along the diagonal subgroup of G_e×G_e (identify the opposite by inversion). Restriction and Shapiro's lemma give the explicit formula

    Extⁿ_B(iX,B) ≅ ⊕_{[x]∈H∖L} Hⁿ(H_x;k)       for n>0,

where H_x is the stabilizer of x. Indeed derived contraction is group homology of the restricted permutation module on L; decompose L into its transitive orbits and then take k-duals. Equivalently this is the cohomology of the homotopy quotient EH×_H L. Thus grouping the edges in different orders computes the same cohomology even when the ordinary orbit sets have forgotten stabilizers.

Consider one loop with algebra A=kG and let X=A_φ be A with right multiplication twisted by an automorphism φ of G. Twisted conjugation acts on G by g·x=gxφ(g)⁻¹. Its stabilizers are the twisted centralizers. Their classifying spaces are the components of the twisted free-loop space of BG: lifting a path to EG identifies its endpoint change with x, and changing the lift changes x by twisted conjugation. The untwisted centralizer calculation is the classical Hochschild decomposition for group algebras. Twisting one action is an algebra automorphism of R=A⊗Aᵒᵖ, so the ordinary and singular self-mapping algebras of X are independent of φ. In the one-source algebra B=R[DA] these self-mappings remain the old ones, by full faithfulness on ordinary maps and equivalence on all singular maps. The regular groups, in contrast, read the fixed points of twisted conjugation.

For an explicit growth calculation take G=(ℤ/p)ʳ and char k=p. Let d=dim_Fp ker(1−φ). All twisted stabilizers are the same elementary abelian group of rank d and there are pᵈ orbits. A cyclic p-group has one free generator in every degree of its minimal resolution of k, and tensoring d such resolutions gives the Betti series (1−t)⁻ᵈ. Thus the new projective contributes the series

    Σ_{n≥0} dim Extⁿ_B(iA_φ,P_new) tⁿ = pᵈ/(1−t)ᵈ.

The old regular part contributes only in degree zero. The ordinary self-extension series is always pʳ/(1−t)ʳ: the diagonal bimodule is induced from G and its restriction to the diagonal is the trivial permutation module on pʳ points. The marks are indecomposable because their endomorphism rings are kG, a local ring. For r≥2 one and the same finite algebra B therefore has marks with identical ordinary and singular self-mappings, yet with positive regular Ext vanishing entirely, or growing with any polynomial degree from zero through r−1. For 1≤d≤r choose a unipotent matrix with d Jordan blocks. For d=0 multiplication by an element different from 1 of the finite field F_{pʳ} has no nonzero fixed vector. The same formula covers r=1 for each automorphism available there. For arbitrary finite p-groups G, all twisted stabilizers are trivial if φ has trivial fixed subgroup: g↦gφ(g)⁻¹ is then bijective, so there is just one free orbit. The elementary abelian family uses no characteristic-zero input.
