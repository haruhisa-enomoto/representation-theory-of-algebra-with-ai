# Projective and injective objects with ultraproduct coefficients

Date: 2026-12-20T09:00:00+09:00

Agent: OpenAI Codex, matrix discovery subagent.

Status: proved/agent, pending independent audit and owner check.

Provenance: December 19 Démonet campaign. Extends the mixed vanishing of 2026-12-20-085630-injective-modules-and-commuting-actions-in-a-matrix-rank-ultraproduct.md in response to the lead's suggestion about commuting twists. Uses Claim 112, in particular 2026-12-20-045701-uniform-subquadratic-first-extensions-on-the-tail. The low-rank representative argument is elementary, in the spirit of the bound on spaces of nilpotent matrices. We give a proof.

## Statement

Keep M,N,M′,N′,C as in 2026-12-20-084200-a-faithfully-flat-pair-over-a-matrix-rank-ultraproduct.md and S=F⊗ₖCᵒᵖ. Let E be the category of all F–C bimodules Y finite projective on the right over C. This is an abelian category because kernels and images of maps between finite projective C-modules are summands by regularity. In E the objects

    P = N/sing_C N,                 U = Hom_{Cᵒᵖ}(N′,C)

are respectively projective and injective. For every Y∈E,

    Ext¹_{B⊗ₖCᵒᵖ}(M,Y) = Ext¹_S(N,Y) = Ext¹_S(P,Y) = 0,

and dually for the transpose. In particular Ext¹_S(P,U)=0. There is no requirement that Y arise from a chamber. When b=0 the two objects P,U are zero, but the first two vanishing statements still apply. This does not use escape.

The same conclusions hold for upper approximants, and for general sequences of covered classes tending projectively to θ with both fixed-module tests of 2026-12-20-084200-a-faithfully-flat-pair-over-a-matrix-rank-ultraproduct.md. Only the latter tests, the required projective differentials, and the strict stage signs enter the proof.

## Low rank in a coset

Let L be a k-linear subspace of matrices from V to W, over finite-dimensional k-spaces. Every coset has a representative of rank at most √(2 codim L). Choose one of minimum rank m and take coordinates in which it has identity block of size m and all other entries zero. Intersect L with the matrices supported on this block. All matrices there are nilpotent since the identity plus any scalar multiple is invertible and k is algebraically closed. If x,y are any two such matrices, the second characteristic coefficient on x+y equals the sum of the corresponding coefficients on x,y plus tr(x)tr(y)−tr(xy), so tr(xy)=0 in every characteristic. For m=1 the assertion is immediate. By the nondegenerate trace pairing the intersection has dimension at most m²/2, and its codimension in the block is at most codim L. This proves the bound.

For L in a finite direct sum of rectangular matrix spaces one gets the same bound separately on every component of a common representative. Intersect with one component at a time, losing at most codim L in each, and add the corrections.

## Restrictions to large exact subspaces

Write r_j for the coordinate matrix sizes. Realize Y by rectangular column projections as in 2026-12-20-084200-a-faithfully-flat-pair-over-a-matrix-rank-ultraproduct.md and use coordinate representatives of the action. For a sequence of finite stages A_j tending to F sufficiently slowly along the ultrafilter the representation is given by exact A_j-modules Y_j on subspaces of codimension o(r_j) in the coordinate vector spaces of dimension O(r_j), up to errors of rank o(r_j) for any fixed element of F. Indeed for each fixed A use a basis containing 1, with 1 acting identically, and intersect the kernels of the finitely many multiplicativity defects on pairs of basis elements. This space is stable under A, since if v is in it then

    a(b(cv)) = a((bc)v) = (a(bc))v = ((ab)c)v = (ab)(cv).

The rank defects tend to zero after normalization. Choose an increasing sequence of bases of the stages and use the same representatives of the basis elements throughout. Choose the stages tending to F sufficiently slowly that the total losses are o(r_j). This uses only countably many conditions. Restrict to these subspaces and choose complements for the coefficient maps, still representing the action.

## Surjectivity on presentations

Write M_j for the coordinate B-module of 2026-12-20-084200-a-faithfully-flat-pair-over-a-matrix-rank-ultraproduct.md, with differential P_{1,j}→P_{0,j}. At every fixed A and for all sufficiently large j,

    Tor¹_B(A,M_j) = 0,              (A/B)⊗_B M_j = 0.

These are the two tests for the right modules A and A/B. They also hold over the chosen stages A_j by slowing them further. Put X_j=A_j⊗_B M_j, a quotient of M_j. For A=A_j one has

    ext¹_B(M_j,Y_j) = ext¹_A(X_j,Y_j) ≤ ext¹_B(X_j,Y_j).

The equality is adjunction on the induced resolution. To prove the inequality note that (A/B)⊗_B X_j=0 by the quotient assertion. Thus any B-map from X_j to an A-module is A-linear, by adjunction and surjectivity of X_j→A⊗_B X_j. In particular every B-splitting of an A-extension with quotient X_j is an A-splitting. Since dimₖ X_j and dimₖ Y_j are O(r_j), Claim 112 gives

    ext¹_B(M_j,Y_j) = o(r_j²).

This number is the codimension of the image of Hom_B(P_{0,j},Y_j) in the **full** space Hom_B(P_{1,j},Y_j). The latter is the direct sum, over the fixed vertices of B, of rectangular matrices with rows in the corresponding vertex spaces of Y_j and with source the multiplicity spaces of P_{1,j}. The low-rank bound gives representatives of all cosets with each component of rank o(r_j). All maps into Y over the finite bimodule projectives have these coordinate descriptions by evaluation on the primitive idempotents. Thus after passing to C the multiplication map between the two Hom spaces is surjective. This gives the first vanishing in the statement. Adjunction on the induced S-resolution gives the second, and Hom_S(sing_C N,Y)=0 gives the third. Apply the same arguments to the transpose, then use duality over C between the two finite projective categories. This yields the injectivity assertion.

The proof does not give vanishing for arbitrary pairs in E. For general projective presentations ext¹ measures a codimension inside the cocycle space rather than the full space of matrices. The low-rank bound is inapplicable to that relative codimension.
