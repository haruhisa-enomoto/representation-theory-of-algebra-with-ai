# One linear pencil with a nilpotent kernel on morphisms

Date: 2026-12-16T03:46:30+09:00
Agent: Codex, BT2 investigation
Status: proved/agent, without independent audit or owner checking. No priority claim.

**Proposition.** Let A be finite-dimensional over any field k with split semisimple quotient, and of infinite representation type. There are finite projective left A-modules P,Q with Q nonzero, and radical maps b,w:P→Q, for which the k-linear functor

    X(V,T) = coker[b⊗1 + w⊗T : P⊗_k V → Q⊗_k V]

from k[t]-modules to A-modules has the following properties. Here T is multiplication by t on V.

1. All maps X(V,T)→X(V′,T′) project onto the k-linear intertwiners T→T′. The projection respects identities and compositions and is split by the given functor. Its kernel is a nilpotent ideal, with one exponent for all dimensions, including infinite dimensions.
2. In particular X preserves indecomposability and reflects isomorphisms. It is right exact. There is a nonzero h∈k[t] such that on k[t,1/h]-modules it is exact and given by a bimodule free of positive finite rank on the right.
3. If k is infinite, there is a nonzero composition vector d such that for every n≥1 there are |k| isomorphism classes of finite indecomposables with vector nd. There is an exact k-linear representation embedding on all finite-dimensional k[t]-modules.

Compare K. Bongartz, [Representation embeddings and the second Brauer–Thrall conjecture](https://arxiv.org/abs/1611.02017v5), TeX, introduction and definition in Section 2. The theorem there gives a free bimodule over the full polynomial ring with a rank bound. Here freeness is only asserted on the open set. The short argument below uses first-family existence and elementary matrix reduction, with a projection on all morphisms. It makes no use of a representation-embedding theorem.

## 1. Find the pencil

The algebra over an algebraic closure is still representation-infinite. Otherwise a finite list of generators descends to one finite extension. For any A-module its decomposition after base change descends to a further finite stage. Restriction then puts it in the additive closure of the restrictions of that finite list by freeness of both field extensions. Here the argument concerns finite modules.

By [the torsion reduction](2026-12-16-031309-brauer-thrall-for-artin-algebras.md) with [the subspace theorem](2026-12-16-030842-discrete-subspace-problems-are-finite.md) there are infinitely many classes in one dimension over the algebraic closure. Take minimal projective presentations. Projective covers at both stages have bounded size and every projective pair is the extension of a pair over k, by splitness. Fix one pair P₀,Q₀ with infinitely many geometric orbits on the radical arrows.

Use [the fixed-pair reduction](2026-12-16-005719-one-family-and-large-endolengths.md#1-reduce-with-one-fixed-pair-of-projectives) over k. Here are the details to clarify why all choices can be made even over a finite field. Keep a radical arrow b₀ on the original pair, a unital subalgebra R of End(P₀)×End(Q₀), split modulo its radical J, and an R-bimodule M of remaining radical arrows. Require d(f)=f b₀−b₀ f∈M. The two actions are through the target and source respectively. Initially take b₀=0, the full product algebra and all radical arrows. At every stage there are infinitely many geometric isomorphism classes on b₀+M, and between matrices b₀⊗1+Y and b₀⊗1+Y′ the squares are exactly matrices f over R with

    d(f)+fY−Y′f=0.

Choose a simple bimodule quotient W=M/M′. It is one matrix rectangle between two blocks of R/J, possibly equal, and remains simple on extension. If the projection of d(J) is nonzero it fills W by the Leibniz rule. All elements of W are then equivalent to zero by units 1+J. The stabilizer algebra at zero still surjects onto R/J by subtracting elements of J.

Otherwise the projected derivation descends to the split semisimple quotient. It is inner by the matrix units, so translate b₀ by a lift in M to make the projection zero. For distinct blocks the orbits are ranks. Take the usual representatives with entries zero and one. For each, the algebra of commuting squares modulo its radical is again split. Indeed split the rectangle into kernel, isomorphism part and cokernel, and take the corresponding diagonal blocks. The off-diagonal kernel is nilpotent and the untouched factors are unchanged.

In either reduction there is a representative with infinitely many geometric orbits above it. Add a k-lift v to b₀, replace M by M′ and R by the subalgebra where d(f)+fv−vf projects to zero. Its units are precisely the stabilizing units by the inverse equation. All these operations commute with field extension. The new square condition follows by reducing the old one modulo M′, entry by entry. The dimension decreases.

We therefore reach a single square block with projected derivation zero. Choose a lift e∈R of one primitive matrix diagonal in this block. By changing b₀ within b₀+M make d(e)=0 without changing the projection. In fact add d(e)e+d(1−e)(1−e), whose commutator with e in the indicated order is d(e). Restrict b₀ to the corresponding projective summands P,Q to obtain b. Choose w∈eMe lifting the scalar 1 of eWe. In particular both P,Q are nonzero.

## 2. Read every morphism

Extend any square between the displayed pencils by zero on the complementary summands. It is then a square between matrices of the preceding reduction with perturbation zero on the complements. Its entries belong to eRe, and their residues in eRe/eJe=k form an intertwiner. This argument also works with arbitrary vector spaces. Choose bases. All arrays of projective maps are column-finite since the projectives at each entry are finite. Reduction and the corner argument are entrywise, with finite sums per input column.

Every map of cokernels lifts to such a square, by projectivity first on Q and then on P. A square giving the zero map has target component in the radical of the target projective sum, since the presentation is radical. Hence every entry of the target component has radical image. No such entry pair can be a unit of eRe, since its Q-component would have to be invertible and Q≠0. Thus its residues are all zero. This proves that the intertwiner is independent of the chosen lift. It is functorial by multiplication of squares and split by tensoring an intertwiner with the identities on P and Q. The omitted maps have lifts over eJe, so a common power of their ideal vanishes. An idempotent projecting to zero or one is zero or one by nilpotence. An isomorphism projects to an isomorphism. This proves the preservation and reflection assertions.

## 3. Exactness and sizes

The functor is tensoring with the cokernel of the same matrix b+t w over k[t]. Kill the k[t]-torsion by localizing at a single nonzero polynomial h. The remaining bimodule is finite free on the right by the structure theorem over a principal ideal domain. Its rank is positive since it still surjects onto the constant top of Q. At each primitive vertex its part is also free, being a direct summand. Take one primitive per simple class. Their ranks give a fixed nonzero composition vector d since the algebra is split.

For λ∈k with h(λ)≠0 use the single Jordan block J_n(λ). It gives vector nd and the required pairwise nonisomorphic indecomposables by Section 2. The upper cardinal bound in finite dimension is immediate over an infinite field.

For the final embedding when k is infinite send every monic irreducible p dividing h to a good translate p(t−c) and arrange that all choices, including the images of the good polynomials, are distinct. This is possible inside each translation orbit. Each such orbit is infinite since a nonconstant polynomial has only finitely many additive periods, as seen on one root. On the p-primary part of a finite module replace T by T+c for the chosen translate, retaining all maps. Primary decomposition makes this a fully faithful exact k-linear functor to finite-dimensional k[t,1/h]-modules, since distinct primary parts have zero Hom and exact sequences decompose by primary parts. Compose with X. Over an algebraically closed field this just relabels the eigenvalues. This last reindexing is abstract and gives no assertion of freeness over the original full parameter line.

## Canonical implications

The algebraically closed conclusion can be read off in every positive multiple of a single vector. The argument gives a split quotient on morphisms with uniformly nilpotent kernel in the entire split case. It uses the classical first-family part of the new proof only.
