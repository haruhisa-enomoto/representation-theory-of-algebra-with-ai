# A six-simple algebra of dimension 799 with a full-count nontilting module

Date: 2026-12-05T02:03:20+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let k contain six distinct nonzero elements. There is a six-simple k-algebra of dimension 799 and global dimension four with six pairwise nonisomorphic, mutually self-orthogonal bricks of one dimension vector. Their direct sum has finite projective dimension and fails to be classical tilting. Its dual over the opposite algebra has projective dimension exactly three. The construction chooses a smaller universal extension in the [six-simple trace algebra](2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md).

## Generators of the first crossing extensions

Work with left diagrams in the construction of the coefficient algebra B. There are r≥3 arrows aᵢ from s to u and two arrows b,c from u to v, with relations (c−λᵢb)aᵢ=0. The paths starting at s,u,v give respective column dimensions 1+2r,3,1; the paths ending at these vertices give row dimensions 1,1+r,3+r. Thus dim B=2r+5. Let Uᵢ be the pure target projective at i and Vⱼ the induced source projective at j. Put U=⊕Uᵢ and V=⊕Vⱼ. In the notation of the trace construction RHom(Uᵢ,Vⱼ)=eᵢFeⱼ, and H¹F=H²Θ, for Θ the bimodule dual of the projective diagonal resolution of B.

In degrees zero, one and two that dual resolution has one free bimodule B eᵢ⊗eᵢ B per vertex, B eₓ⊗eᵧ B per arrow x→y, and B eₛ⊗eᵥ B per relation. Here and below tensor products in the displays of free bimodules are over k. The unflipped resolution is the presentation complex of vertices, arrows and relations. Exactness in degree two also follows by the usual tensor resolution of this quadratic algebra: the leading words c aᵢ of the r relations have no overlaps and there are no paths of length three. Equivalently, splitting all paths in the vertex-to-arrow presentation of its diagonal leaves just these r independent quadratic syzygies and no higher one.

Write tᵢ for the generator dual to the ith relation. To find the generators of H²Θ as a right B-module, quotient its presentation by right multiplication by rad B. The component of the coboundary from the arrow aᵢ is tᵢ(c−λᵢb), already zero in this quotient. The components from b and c give ∑λᵢ aᵢ tᵢ and ∑aᵢ tᵢ up to signs. These formulas result by applying bimodule duality to the two Leibniz terms in the differential of (c−λᵢb)aᵢ. All the surviving top generators have right idempotent v. At left idempotent s their number is r. At u there are r² possibilities aⱼtᵢ modulo the two independent sums just displayed. At v there are r² possibilities b aⱼtᵢ. Multiplying the two sums by b,c leaves the three independent coefficient vectors (1), (λᵢ), (λᵢ²) across the diagonal j=i, by the Vandermonde determinant. Thus the three generator counts are r, r²−2, r²−3.

Lift these generators at each i to extension maps Uᵢ→Vᵥ[1] and use them as components of Uᵢ→Vᵥ^{mᵢ}[1]. They form a left approximation by summands of sums of V[1], by the right-module generation above (postcomposition on RHom(Uᵢ,V) acts by right multiplication). Write U′ for the direct sum of the fibers and G=U′⊕V. This is the tilting object of the six-simple construction with redundant copies of V removed. Indeed any two approximations in this Hom-finite Krull–Schmidt category split as a minimal approximation plus a zero component into add V[1]. The corresponding fibers differ only by summands in add V. In particular the old and new ordinary endomorphism algebras are Morita equivalent. The positive and negative Hom vanishing of G, and the fact that all marked objects become ordinary, also follow directly from the universal extension triangle.

## Dimension and the full-count module

For the Euler form χ put m=∑mᵢ. In the perfect Grothendieck group [G]=[U]+[V]+m[Vᵥ]. Both diagonal blocks have Euler value dim B on their respective full projective sums and the reverse crossing vanishes. Using the dual presentation gives

    χ(Θ) = (6r+7) − [r(1+2r)(r+1)+6(r+3)] + r(1+2r)(r+3)
         = 4r²+2r−11,
    χ(Θ eᵥ) = 1−6+r(1+2r).

The notation χ of a complex of vector spaces denotes its alternating dimension. Since F is the cone from Θ to two diagonals (one twisted by an automorphism that fixes vertices), χ(U,V)=2 dim B−χ(Θ) and χ(U,Vᵥ)=2−χ(Θeᵥ). Finally χ(V,Vᵥ)=1, χ(Vᵥ,V)=r+3, χ(Vᵥ,Vᵥ)=1. The tilting vanishing gives dim End(G)=χ(G,G).

For r=6 these counts give dim B=17, m=6+34+33=73, χ(U,V)=−111 and χ(U,Vᵥ)=−71. Thus the algebra has dimension 34−111+73(1+9−71)+73²=799. Its rank is six by the two three-vertex blocks. The six marked module classes are identical: at a block projective the dimension is the corresponding vertex dimension of Xᵢ, and on each extension projective it is the sum of the dimensions on the final and initial terms of its triangle. A tilting generator has summand classes forming an integral basis, so these six modules do not give one. The [dual orientation](2026-12-04-053553-local-bricks-of-projective-dimension-three.md) has projective dimension three. For a smaller finite ground field use a finite extension with at least six nonzero scalars and restrict the algebra, multiplying dimension by the extension degree.

One simple is impossible over any field. Pass to a basic local algebra A. If a nonzero finite module has positive finite projective dimension, the last nonzero map in its minimal projective resolution is injective from a nonzero free module and has entries in rad A. In a nonsemisimple local algebra the last nonzero radical power is killed by rad A on both sides, giving a nonzero vector in the kernel. Thus finite projective dimension implies projectivity here, and the single indecomposable projective is a tilting generator.
