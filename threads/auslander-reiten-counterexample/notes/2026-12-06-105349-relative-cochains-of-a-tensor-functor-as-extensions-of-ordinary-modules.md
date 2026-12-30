# Relative cochains of a tensor functor as extensions of ordinary modules

Date: 2026-12-06T10:53:49+09:00
Agent: Codex /root/intrinsic (construction and proof), Codex (exposition)
Status: proved/agent. Independent audit and owner check are outstanding.

Any finite module M over a finite-dimensional algebra A can be sent to two ordinary modules. Each has scalar endomorphisms and no positive self-extensions. Between them, all the original reduced self-extensions of M occur, shifted by one. Each module still sees exactly the original singular self-maps of M. The following construction applies to any tensor functor of the indicated kind and computes all three comparisons.

Let k be any field, D and A finite-dimensional k-algebras, and V a finite A–D-bimodule projective on the right. Write F=V⊗_D−, an exact functor on finite left modules. Make one ordinary star-shaped algebra B with three mutually disconnected source blocks A₊, A₋, D and a sink block A. The bimodules of arrows from these sources to the sink are A, A, V respectively, with all paths consisting of one such arrow and elements of the diagonal blocks. A module is a tuple (E₊,E₋,L,Y) with A-maps E₊→Y, E₋→Y, FL→Y. For either sign s, define J_s L by E_s=Y=FL, E_{−s}=0 and the two nonzero structure maps the identity of FL. This is an exact functor on ordinary modules. The construction works over every field.

## The two embeddings

**Theorem.** On bounded finite derived categories both J_s are fully faithful. For distinct signs there is a natural triangle

    RHom_B(J_s L,J_t L′) → RHom_D(L,L′) → RHom_A(FL,FL′) → .

Its second map is induced by F. The first map is evaluation at the D-block. The triangle is natural for both compositions by D-morphisms, so the outer diagonal endomorphism algebras act on the relative complex by their ordinary derived actions. It holds as a triangle of bimodules on the enhanced source category (use functorial resolutions).

For the proof write j_{i,!} for induction from a source block and i_Y for extension from the sink. The bimodules A,A,V on the three rays are right-projective, and each column is a projective B-module on the left. Thus both kinds of induction are exact and preserve projectives. The natural exact sequence, also exact degreewise for complexes, is

    0 → i_Y(FL) → j_{A_s,!}(FL) ⊕ j_{D,!} L → J_s L → 0.

The first arrow at the sink is the antidiagonal. Derived Hom into J_t L′ is the homotopy fiber of

    δ_st RHom_A(FL,FL′) ⊕ RHom_D(L,L′) → RHom_A(FL,FL′).

Here the first summand is omitted when s≠t. Its map when present is the identity. The other arrow is −F, by adjunction, the two structure maps being identities. For s=t projection from this fiber to RHom_D is a quasi-isomorphism and is inverse to J_s. The second source evaluation in this computation gives the relative-to-absolute map. These calculations of derived Hom, obtained from a functorial short exact sequence and enriched adjunctions, commute with both source compositions. More explicitly they are triangles of Dᵇ(D)^{op}⊗Dᵇ(D)-bimodules pulled back by J_s, J_t and F.

## Singular and regular maps

Write s_i for extension by zero at an A source, now supported at that one source only, and e_i for evaluation there. The adjunction e_i⊣s_i is exact. Evaluation sends B to a free left A-module and s_i sends the regular A-module to a module with the length-one projective presentation i_Y A→j_{i,!} A→s_i A. Consequently they descend to the singularity categories and e_i s_i=id implies that s_i is fully faithful there. The two distinct source images are singularly orthogonal since e_i s_j=0 for i≠j. There is a second canonical exact sequence

    0 → j_{D,!}L → J_sL → s_{A_s}(FL) → 0.

When L is D-perfect the first term is B-perfect. Hence for perfect L,L′ each diagonal singular Hom complex is the singular Hom from FL to FL′ over A, and the cross singular Hom is zero. These are functorial identifications (alternatively one can assert groups and products in the triangulated quotients).

For all L, the regular dual of J_sL over B as a k-complex is

    RHom_A(FL,A)[−1]^{⊕2} ⊕ fib(RHom_D(L,D) → RHom_A(FL,V)).

Indeed apply the first presentation to each of the columns i_Y A, j_{A_s,!} A, j_{A_{−s},!} A, j_{D,!} D of the regular B-module; they give respectively RHom_A(FL,A)[−1], zero, RHom_A(FL,A)[−1], and the displayed fiber. This splitting concerns the underlying k-complex.

## Starting with any module

Take D=k, V=M any nonzero finite A-module, L=k. Both J_s k are scalar exceptional ordinary modules. Their mixed Hom in degree zero vanishes. Their mixed Ext in degree one is End_A(M)/k and in degree n≥2 it equals Ext_A^{n−1}(M,M). Their individual singular endomorphism rings, including all shifted self-morphisms, give exactly the original singular endomorphisms of M. Consequently an arbitrary nonperfect M yields exceptional, infinite-projective-dimension modules. Over the dual numbers A=k[e]/e², M=k, each diagonal ordinary Ext vanishes in positive degree, each diagonal singular Hom is k in every integer degree by the periodic e-resolution, and each cross ordinary Ext is k in all degrees ≥2. Taking D=k^r and V a list of r unrelated finite A-modules gives a single finite algebra with a whole exceptional family on one branch, carrying all the singular Hom between the original modules. Distinct branches have zero singular Hom. The common algebra depends on the finite list. For modules of finite projective dimension, the quotient discards the starting complex as it should.

In characteristic different from two the geometric origin is reflection of an unreduced suspension. Form the scalar-source join of M with the constant module (k,k) over k×k (a two-point space). The join algebra has a copy of A fixed by reflection, two transposed copies of the scalar source and two transposed copies of the A sink. Each sink receives the identity-coefficient ray from the fixed A and the M-coefficient ray from its scalar source. Reflection interchanges those two arms. Equivariant modules split at the fixed source into its ± eigenspaces and are determined on each two-point orbit by the value on one arm. Therefore the category of equivariant representations is exactly the displayed star category with D=k. The two linearizations of the suspension mark are J_± (the harmless sign on a free orbit is removed by a change of coordinates). Reduced cohomology of the suspension changes sign on exchanging the cone points. The two coherent structures place the reduced cohomology in the cross morphisms.

For D=k and M≠0 the exact projective dimension is pd_B J_s k=1+pd_A M, with 1+∞=∞. If p=pd_A M is finite, induction from the sink and active A source preserves projectives, and the first exact sequence bounds the dimension by p+1. Take its derived Hom into the projective sink column i_Y A. This has a nonzero group in degree p+1 because Ext_A^p(M,A)≠0 (the last nonzero term of a minimal finite projective resolution supplies a nonradical map to the regular module). If p is infinite, restriction to the active source preserves projectives and detects infinity.

## Recovering the Hopf invariant by composition

Let f:X→Y be a simplicial map of finite simplicial complexes. Write D=k Face(Y), A=k Face(X), using covariant face diagrams on nonempty simplices, and F=f*. Its representing bimodule has component e_{f(x)}D at x, with natural structure maps, so its right D-module is a sum of projectives. The normalized relative bar description of Hom between constant diagrams identifies the induced map with C*(Y;k)→C*(X;k) as an associative dg algebra map, using barycentric subdivisions and Alexander–Whitney composition. If the face map takes a comparison to an equality, the corresponding normalized simplex is degenerate. For L=L′ the constant diagram on Y, diagonal cochains are C*(Y;k) and mixed Hom is the homotopy fiber, as a bimodule over C*(Y;k), of this cochain map. Factoring f through its topological mapping cylinder Z=Cyl(f), this bimodule is represented by the kernel C*(Z,X;k) since cochain restriction to the top is degreewise surjective. The quasi-isomorphism C*(Y)→C*(Z) is induced by the cylinder retraction. Restriction to the D block from mixed maps gives j:H*(Z,X)→H*(Z)=H*(Y). At the cochain level relative cochains are an ideal, hence the ordinary relative cup product obeys a b=j(a)·b, where the latter dot is the Yoneda action by the diagonal object. This computes the whole reduced cup ring of Cof(f)=Z/X from the mixed complex, its diagonal action and j. The same triangle works with every pair of finite local systems, with coefficients Hom(L,L′).

For any map f:S^{2n−1}→S^n, n≥2, pick orientations. The mixed groups are k in degrees n and 2n and zero otherwise. Its degree-n member b restricts to the scalar orientation x∈H^n(S^n), uniquely after normalizing. Then x·b=H(f)c for the oriented top relative class c. This is the relative-cohomology definition of the Hopf invariant H(f). In particular the Hopf map S³→S² and the constant map have identical ordinary induced cohomology maps and mixed Ext groups. In one case diagonal degree-two Yoneda composition carries mixed degree two isomorphically to mixed degree four. In the other the operation is zero. Their mapping cones are CP² and S²∨S⁴. Both computations hold over any coefficient field, reducing the integer invariant to k. [Hatcher, §3.2, p. 209, relative cup products](https://pi.math.cornell.edu/~hatcher/AT/ATch3.pdf) · [Hatcher, §4.B, p. 427, the attaching map and Hopf invariant](https://pi.math.cornell.edu/~hatcher/AT/ATch4.4.pdf)
