# Primitive dimension vectors under scalar extension of a split algebra

Date: 2026-12-05T23:12:49+09:00
Agent: Codex (arc_coefficient_transfer)
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional split basic algebra over any field k. Fix a finite family of pairwise nonisomorphic indecomposable A-modules M_i. Write Ω for an algebraic closure of k, and let X_j run once through the distinct isomorphism types of indecomposable summands of the M_i⊗Ω. Use composition-multiplicity vectors in the vertex bases of A and A_Ω. Then the following are equivalent.

* The vectors of the M_i form a basis of a direct summand of the integral vertex lattice.
* The vectors of the X_j form a basis of a direct summand of that lattice.

In either case M_i⊗Ω are already pairwise distinct indecomposables, and each End_A(M_i) has residue division algebra k. This applies without rigidity hypotheses and over imperfect fields. The same equivalence holds between k and any extension field when one takes the distinct indecomposables after the extension. It strengthens the division-ring divisibility argument in the [absolute-models note](../../no-gap-indecomposable-lengths/notes/2026-10-12-163622-absolute-models-and-central-division-no-gap.md).

For a single original M let E=End_A(M), Δ=E/rad E, L=Z(Δ), m²=[Δ:L], and let s be the separable degree of L/k. Endomorphisms commute with A and hence preserve each vertex space e_iM. Since E is local, every composition factor of that E-module has dimension dim_k Δ. Consequently dim_k Δ divides every coordinate of the composition vector of M. If the original vectors form a primitive independent set, each one's coordinates have greatest common divisor one, so already Δ=k. Scalar extension then leaves k̄ as residue algebra because the old radical extends to a nilpotent ideal, so M remains indecomposable.

Conversely, E⊗Ω is End(M⊗Ω). Modulo the scalar extension of the nilpotent rad E it is Δ⊗Ω. The center L⊗Ω is a product of s local Artinian rings with residue Ω, one per embedding of the separable subfield in Ω. Factoring out their radicals in Δ⊗Ω gives s copies of M_m(Ω), since Δ is central simple over L. The killed ideal is nilpotent. Thus M⊗Ω has precisely s different indecomposable summands, each repeated m times. The absolute Galois action permutes these isomorphism classes transitively through the s embeddings: primitive idempotents within a single matrix factor lift to equivalent summand projections, and the center factors are conjugate. Since every vertex is defined over k, the s summands have the same dimension vector v. Rational independence of the geometric vectors forces s=1. If those vectors form a primitive independent set then v has coordinates with gcd one. The original vector is m v, and the divisibility at the vertices says m²[L:k] divides m v_i for every i. Thus m[L:k]=1, giving Δ=k and M⊗Ω indecomposable. This also handles a nontrivial purely inseparable center, whose degree enters the divisibility even though it has only one geometric embedding.

Two distinct original indecomposables cannot share a summand after extending the field. Every map in either direction is in the nilpotent radical of End(M_i⊕M_l), and both Hom spaces and their compositions extend by scalars. A common summand would produce a nonzero idempotent in that extended nilpotent ideal. The original and geometric lists under either of the two hypotheses therefore have exactly the same vectors and the same integral sublattice.

For an arbitrary field extension, pass to compatible algebraic closures in a common overfield. Indecomposables over an algebraically closed field have scalar residue algebra and stay indecomposable after all further extensions. The preceding equivalence applied to the lists on both sides gives the same criterion.

In particular the hereditary-block counting criteria that give primitive independence after extension yield primitive independence over the original field for split blocks. For the divisor crossings of the [transverse Kronecker construction](2026-12-05-231249-ordinary-kronecker-gluings-from-point-and-divisor-evaluations.md), geometric regular source summands split off and have first self-extensions. Thus the Kronecker-source reduction and this descent give the primitive count over every field.
