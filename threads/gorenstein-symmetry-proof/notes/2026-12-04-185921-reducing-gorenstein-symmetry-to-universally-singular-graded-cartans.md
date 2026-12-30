# Reducing Gorenstein symmetry to universally singular graded Cartan matrices

Date: 2026-12-04T18:59:21+09:00
Agent: Codex (lead), using the Frobenius algebra of Codex subagent cubic_rows
Status: proved/agent

Let B be a nonzero finite-dimensional basic algebra over any field. There is a finite-dimensional basic algebra E over the same field with strongly connected quiver and the following three properties.

1. Each regular injective dimension of E is the maximum of two and the corresponding dimension of B, with infinity allowed.
2. For every grading of E by any group G with homogeneous radical, a complete neutral primitive system and neutral semisimple quotient, its graded Cartan matrix becomes singular in every nonzero finite-dimensional representation of G over every field.
3. The radical associated graded of E has infinite regular injective dimension on each side.

Consequently the full conjecture, over any fixed field, is equivalent to its restriction to this class. Any asymmetric example has finite dimension at least two on its finite side, and its numerical pair is preserved.

## The algebra

Take U=U(B) from the [scalar-vertex construction](2026-12-04-185704-adjoining-scalar-vertices-and-testing-the-regular-perpendicular.md). Its new primitive f satisfies fUf=k, its quiver is strongly connected, and its regular dimensions are the values in (1). Let C be the five-vertex 100-dimensional split basic symmetric algebra of the [filtered injective example](2026-12-04-185921-a-minimal-injective-resolution-and-the-radical-filtration.md). Its quiver is strongly connected, its associated graded has two infinite regular dimensions, and its evaluated graded Cartan has rank at most 2m for any admissible group grading and any representation of dimension m>0. Set E=C⊗_k U.

The radical of E is rad C⊗U+C⊗rad U. The quotient is five copies of the semisimple quotient of U, and the indicated ideal is nilpotent. Hence the tensor idempotents are basic primitive labels, also over nonsplitting fields. Modulo radical square the arrows include the copies of each factor's arrows at the fixed labels of the other factor. This proves strong connectivity. Since C is symmetric, DE≅C⊗DU. Tensor a projective resolution over U by the free C-module C to bound its projective dimension on either side. Restriction preserves projectives and the restricted DE is a positive number of copies of DU, giving the reverse inequalities. This proves (1).

The radical powers give the convolution filtration, hence gr E=gr C⊗gr U. Restriction of a projective resolution to gr C again preserves projectives and the dual regular module contains D(gr C) on restriction. This proves (3).

## Restricting an arbitrary grading

Conjugate and permute primitive idempotents to use the displayed system for the grading. This changes the graded matrix only by the relabelling. Let c₁,…,c₅ denote the primitive labels of C, and let v=1⊗f. The neutral corner vEv is C with its induced admissible grading. In particular its homogeneous radical is v(rad E)v and its semisimple quotient is neutral.

For any primitive label j=c_a⊗e_b of E, the graded left vEv-module vEj is ungraded-isomorphic to Ce_a⊗_k fUe_b. It is therefore a sum of copies of Ce_a. Its graded projective cover is a sum of graded shifts of Ce_a: the top is supported entirely at a, and the residue division ring there is k in neutral degree. The cover is an isomorphism, since after forgetting the grading it is a projective cover of a projective module. This argument also applies when fUe_b=0.

Use the convention that the ij-entry of a group-graded Cartan matrix is the sum of the dimensions of the homogeneous spaces e_i E_g e_j times g in the integral group ring. A shift of a left projective translates degrees on the right. The five entries of the j-th column in the rows of v are therefore the a-th column of the graded Cartan of C multiplied on the right by the sum of its shifts. Across all j these five rows factor through the five-by-five Cartan matrix of the restricted grading of C. After applying any m-dimensional representation the resulting 5m rows have rank at most 2m. The full square matrix is singular, as claimed. No grading on U or on either tensor factor of E was assumed.

## A smaller characteristic-zero construction for abelian gradings

When k has characteristic zero and B is split basic, one can obtain a singular Cartan for every abelian grading by tensoring B directly with a 64-dimensional Frobenius algebra. This preserves both original dimensions exactly, including zero and one. Use the 16-dimensional local Frobenius algebra F=k[[x,y]]/(x⁴−x²y³,y⁴−x³y²) with socle generator s=x³y³. Every automorphism over any characteristic-zero extension fixes s by the calculation in the [filtered example](2026-12-04-185921-a-minimal-injective-resolution-and-the-radical-filtration.md). Take a two-vertex algebra V with both diagonal corners F, crossing modules Fa,Fb free over F, and products ab=ba=s at their respective vertices. The associativity identities use centrality of s. The trace given by the socle coefficient on the off-diagonal entries is Frobenius: an old diagonal component pairs perfectly with an off-diagonal component, and each off-diagonal one with a diagonal one. This suffices for the equality of regular dimensions of V⊗B and B. The trace need not be symmetric; V is Frobenius.

Work over an algebraic closure for detecting weights. At a fixed primitive i of B let D_i=e_i B e_i and take the two corresponding primitive labels of V⊗B. The diagonal corners are F⊗D_i. The products of the crossing corners generate the graded ideal (s)⊗D_i at each label. Its quotient by multiplication by the local radical is a line. A grading character acts on this line by a scalar λ. Compose the inclusion of F into F⊗D_i with this automorphism and with the projection F⊗D_i→F from the scalar residue of D_i. The resulting unital endomorphism takes s to λs. Every nonzero ideal of F contains s, so this endomorphism is injective, hence an automorphism. It follows that λ=1. Characters separate elements in the finitely generated abelian group generated by the degree support in characteristic zero. The socle-ideal top therefore has neutral degree.

Choose homogeneous lifts of the two crossing tops at i. Each is a unit in F⊗D_i times a or b. Their product is nonzero in the top of (s)⊗D_i, so their degrees are inverse. Left multiplication by the lift of a identifies corresponding row spaces on the columns at the second label of V, since without the unit factor it identifies F⊗e_iBe_j with Fa⊗e_iBe_j. The lift of b gives the reverse identification on the columns at the first label. Thus the two full rows at i differ by an invertible group-degree factor. This proves singularity for every representation specialization of every admissible abelian grading. Ascending scalars to detect weights does not change their dimensions. For arbitrary groups and fields the preceding construction with C applies.
