# Self-orthogonal families of external tensor products

Date: 2026-12-04T04:09:56+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let A₁,…,Aₛ be nonzero finite-dimensional algebras of finite global dimension over an algebraically closed field, with s finite. Their tensor product admits an infinite mutually self-orthogonal family of distinct indecomposable external tensor products if and only if at least one factor admits an infinite mutually self-orthogonal family. Likewise, there are arbitrarily large finite compatible sets of distinct indecomposable external tensor products if and only if so(Aₐ)=∞ for at least one factor Aₐ.

In particular the tensor product of three nonsemisimple finite-dimensional hereditary algebras has global dimension three, but cannot realize the infinite family sought in SOP-001 using external tensor products. A putative counterexample to the implication in SOP-035 consisting of arbitrarily large sets of external products, over a tensor-product algebra with no infinite self-orthogonal family, would already yield a counterexample to that implication in one factor.

## A consequence of the Euler form and Ramsey's theorem

For a finite module X write Hom*(X,Y) for the direct sum of its Ext groups into Y in all nonnegative degrees, including ordinary Hom. Over an algebra A of finite global dimension the signed sum of these dimensions is the Euler pairing on K₀(mod A). In particular, if X₁,…,Xᵣ are nonzero self-orthogonal indecomposables and Hom*(Xᵢ,Xⱼ)=0 for every i<j, their Euler matrix is triangular with strictly positive diagonal. Thus r≤n(A). The same conclusion holds when the vanishing is in the opposite direction. This reasoning allows repetitions in a proposed sequence: a repeated object automatically prevents the indicated vanishing.

For products Pᵢ=Xᵢ₁⊗⋯⊗Xᵢₛ, the Künneth formula computes Hom* by tensoring the graded vector spaces for the factors, with degrees added. Over the specified field the external tensor product of indecomposables is indecomposable: its endomorphism algebra is the tensor of local algebras with residue k, again local since the sum of the tensor-factor radicals is nilpotent with quotient k. The factors are uniquely determined up to isomorphism, as restriction to each factor gives positive multiples of the corresponding indecomposable. Self-orthogonality of Pᵢ forces each Xᵢₐ to be self-orthogonal by tensoring with identities on the other factors.

Take a sequence of distinct pairwise compatible Pᵢ. For each i<j record the two truth values of Hom*(Xᵢₐ,Xⱼₐ)≠0 and Hom*(Xⱼₐ,Xᵢₐ)≠0 in every factor a. This gives at most 4ˢ colors on pairs. On a homogeneous subsequence of size greater than every n(Aₐ), all of the truth values must be true, by the triangular Euler test. On such a subsequence every factor family has zero positive mutual Ext. Indeed any nonzero positive extension in one direction could be tensored with a nonzero homogeneous class in that same direction in each of the other factors. The resulting nonzero positive extension would contradict compatibility of the products.

For an infinite sequence, infinite Ramsey gives an infinite homogeneous subsequence. At least one of its factor families contains infinitely many different indecomposables, since otherwise only finitely many distinct products could occur. For the finite assertion assume all bounds bₐ=so(Aₐ) are finite. Choose L larger than maxₐ n(Aₐ) and larger than ∏ₐbₐ. The finite Ramsey number for a monochromatic L-set in 4ˢ colors is finite. A compatible list at least that large would give a homogeneous L-set, on which factor a has at most bₐ distinct types. There are at most ∏ₐbₐ distinct products on that set, a contradiction. Finally, for both converses take a compatible family in one factor and a fixed indecomposable projective in each remaining factor. Künneth preserves its vanishing, and restriction distinguishes its members.

## Canonical implications

For SOP-001 and SOP-035, external tensor products over factors of finite global dimension can give an infinite self-orthogonal family or unbounded finite families only when a factor already does so. The result allows arbitrary modules over each factor. It leaves open the behavior of indecomposables over the tensor product that do not decompose as external products.
