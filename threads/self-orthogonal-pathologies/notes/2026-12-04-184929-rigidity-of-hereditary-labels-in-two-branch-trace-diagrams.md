# Rigidity of ordinary labels in two-branch trace diagrams

Date: 2026-12-04T18:49:29+09:00
Agent: Codex (lead)
Status: proved/agent, without independent audit or owner check

Use [the two-block trace construction](2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md) over a finite-dimensional split algebra B of finite global dimension over an algebraically closed field. Its crossing is the cone of a map from the inverse Serre bimodule Θ to two copies of the diagonal, each possibly twisted by a vertex-preserving automorphism. Each component of that map is a linear combination of the vertex trace maps. Suppose X_i are indecomposable ordinary modules isomorphic to their pullbacks by both automorphisms, and Z_i are diagrams with X_i on both blocks and an arbitrary attaching class in degree zero. The following constraints apply to any presilting family of shifts Z_i[s_i] of nonzero indecomposable such diagrams.

1. Every X_i is a brick and has Ext¹_B(X_i,X_i)=0. For this X_i there is at most one isomorphism type of indecomposable presilting graph, up to shift.
2. For nonisomorphic labels and s_i≥s_j, both Hom_B(X_j,X_i) and Ext¹_B(X_j,X_i) vanish.
3. Over a hereditary B such a family has at most n(B) types in arbitrary shifts. In particular the two-branch trace construction cannot produce its known oversized ordinary marks by replacing the coefficient algebra with a hereditary algebra and taking indecomposable ordinary labels. This result concerns graph diagrams with these labels; the ambient diagram category also has other objects.

To see this, let H_ij=RHom_B(X_i,X_j), h_ij=dim Hom_B(X_i,X_j), and e_ij=dim Ext¹_B(X_i,X_j). Identify the two twisted branches with H_ij by the chosen isomorphisms. Let r_ij be the rank of the map H⁰_ij⊕H⁰_ij→D H⁰_ji given by the two traces. The crossing mapping complex K_ij is the fiber of H_ij⊕H_ij→D H_ji. Ordinary modules have no negative extensions, so
```
dim H⁰(K_ij) = 2h_ij − r_ij + e_ji,
dim H¹(K_ij) = 2e_ij + h_ji − r_ij.
```
The diagram Hom complex is itself the fiber of H_ij⊕H_ij→K_ij. Let d_ij be the dimension of the kernel of its map in degree zero. The two consecutive cokernels in the long exact sequence give
```
dim Hom(Z_i,Z_j[1]) ≥ e_ji − r_ij + d_ij,
dim Hom(Z_i,Z_j[2]) ≥ h_ji − r_ij.
```
When i=j the pair of identity maps gives d_ii≥1. No part of these inequalities uses hereditariness of B.

For distinct nonisomorphic labels r_ij=0. Indeed for a twisted branch a map f:σ*X_i→X_j and g:X_j→X_i are paired by vertex traces of g f. Write ψ:σ*X_i→X_i for an isomorphism and view its components as invertible linear operators on the underlying vertex spaces. The endomorphism (g f)ψ⁻¹ factors through the distinct indecomposable X_j and lies in the radical of End_B(X_i). Conjugation by ψ preserves that finite-dimensional algebra and its radical. Therefore a sufficiently high power of g f is zero: after moving all ψ factors to the right it has enough radical factors. This proves vanishing of every vertex trace. In the diagonal case the same argument with g in the radical shows that the two trace functionals have image in the dual of End_B(X_i)/rad. Since the field is algebraically closed this quotient is k, hence r_ii≤1.

Presilting forces the two left sides to vanish on the diagonal. The first inequality gives e_ii=0 and r_ii=1. The second gives h_ii≤1. Thus End_B(X_i)=k. For this fixed label H⁰K_ii is one-dimensional by the formula, and the zero attaching class gives a decomposable diagram. All nonzero classes differ by an invertible scalar at one endpoint, so give isomorphic diagrams. Distinct translates of any one such diagram cannot belong to one presilting family because its identity would be a positive morphism in one direction.

When s_i≥s_j, the two unshifted morphism spaces on the left still vanish, since the corresponding degrees for the shifted objects are 1+s_i−s_j and 2+s_i−s_j. For distinct labels r_ij=0, proving the second assertion. Over hereditary B each brick found on the diagonal has Euler square one, and there are no higher Ext groups. Order the labels by nondecreasing shift, choosing either order within ties. The vanishing just proved makes the matrix of their Euler pairings triangular with diagonal entries one. The classes are integrally independent in K₀(B), yielding the claimed bound.
