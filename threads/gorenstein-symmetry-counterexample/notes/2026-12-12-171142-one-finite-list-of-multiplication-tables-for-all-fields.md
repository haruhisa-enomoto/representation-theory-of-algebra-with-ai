# One finite list of multiplication tables for all fields

Date: 2026-12-12T17:11:42+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

**Theorem.** There are integers n,r and a finite set of primes Σ with the following data. Write S=ℤ[1/N] for N the product of Σ, allowing N=1. There is an algebra R₀ finite free over S and for each p∈Σ an algebra Rₚ over 𝔽ₚ. Over a field k take

    R(k) = R₀ ⊗_S k                if char k is zero or outside Σ,
           Rₚ ⊗_{𝔽ₚ} k             if char k = p∈Σ.

All these are ordinary algebras satisfying

    dimₖ R(k) = r,              id(_R R) = n,             id(R_R) = ∞,

where R=R(k). In particular, one fixed finitely presented ℤ-algebra specializes to a counterexample over every field. The integral algebra in this assertion need not be finite as a ℤ-module. No numerical values of r,n or the primes are claimed.

The point is that infinitude of an injective dimension, usually an infinite collection of tests, here follows from a finite nonvanishing on a small part of the construction. The three-layer window can be very large, but the number of complexes tested there does not depend on any truncation bound for a regular resolution.

## Reduction of the finite tests

Take one accepted input of the [four finite tests](2026-12-12-170814-a-terminating-specification-by-four-finite-tests-on-the-three-layer-window.md) over ℚ. Keep its dg arrow data, its bimodule X, and finite homogeneous bases, including the bases of its components for the vertex pairs. The underlying paths in the three-layer window B are independent of the field. The differential, multiplication, bimodule actions, module axioms and chain identities are all finite matrix data. Clear the denominators by inverting a single integer. All these exact identities then hold over that localization of ℤ, since it embeds into ℚ.

Use the normalized directed bar to model X by a finite filtered bimodule with projective cells as in the test. The bar construction, evaluations, coevaluations and all link maps commute with specialization. More explicitly, the components are built from finite free modules over the base, products of paths, tensor products of finite matrices, finite direct sums, differentials and duality on the projective cells. Hom from an exterior vertex projective uses only the corresponding vertex evaluation and the dual of its coefficient. Thus one can form the very same complexes over each residue field and they calculate the required derived functors there.

For each matrix of a differential of each cone in F1, F2, R1, R2, preserve its rank. All larger minors vanish identically, and it suffices to invert the numerator of one nonzero maximal-rank minor for each positive rank. The dimensions of the cohomologies then remain fixed. In particular the **failed** reverse test still fails. This proves acceptance in all the remaining characteristics. The proof that acceptance implies strictness and the two regular dimensions applies directly over the residue field. It uses no assertion about reduction of an infinite resolution.

## Reduction through the last ordinary step

Use the finite realization of an accepted pair in the [same note](2026-12-12-170814-a-terminating-specification-by-four-finite-tests-on-the-three-layer-window.md#obtaining-an-ordinary-multiplication-table-in-finitely-many-operations). For clarity we describe why a single multiplication table works for all but finitely many primes.

Take the specific rational finite complexes realizing the duals, compositions and opposite functors using the directed bar replacements. Their formulas use the same finite operations as for X. Preserve the ranges of cohomological vanishing needed to choose the two shifts by preserving ranks, then use the same shifts and the same finite triangular dg algebra for the arrow category. Its directed bar computes the maps between its perfect objects after every remaining specialization as well. In particular the derived endomorphism algebra of the indicated silting object is represented by specialization of a single finite dg algebra.

At each step reducing the negative amplitude, retain bases of boundaries, representatives of a basis of cohomology, and complements to cycles for the finite complexes used. Inverting finitely many more integers suffices: choose the change-of-basis matrices over ℚ and retain them and their inverses over the localization. In these bases the differential is made of identity blocks and zeros. The maps used for the universal extension therefore still give a basis in the required degree. Matrix cones, the endomorphism complexes of the resulting projective cells and the step to the next algebra are defined over the same ring. There are finitely many such steps over ℚ and the depth at every step is unchanged after specialization. Finally take the chosen basis in cohomology degree zero with the induced multiplication. Its table belongs to the resulting S and specializes to the output of the construction. The unit and associativity identities hold over S by injection into ℚ.

We have obtained R₀ over S giving the two required finiteness conditions on every field in this part of the statement. To have a uniform upper bound on its finite side one may enlarge Σ once more. Over ℚ take a finite resolution of the right dual by finitely generated projectives. Write each projective as the image of an idempotent on a finite free module and write the differentials and augmentation in matrices. Retain the idempotent, linearity and differential identities by inverting denominators. Exactness as vector spaces can be retained by choosing a contracting homotopy of the augmented split vector-space complex and retaining its matrices, using the same idempotents on sources and targets. Since the dual over S commutes with all these base changes, the length of the chosen resolution bounds id(_R R) in these fields.

## Exceptional primes and common numerical invariants

For each p∈Σ take the [ordinary example](2026-12-12-164804-a-finite-dimensional-counterexample-to-gorenstein-symmetry-over-every-field.md) over 𝔽ₚ. There is a short variant of the coefficient choice over each such field. In the [construction with two tensor factors](2026-12-12-165623-finite-choices-of-coefficients-and-lengths-over-the-two-element-field.md#one-diagonal-idempotent-per-dependency-matrix), replace a matrix M over 𝔽ₚ by

    M = ∑_{a∈𝔽ₚ} a Iₐ,             Iₐ(y,x) = [M(y,x)=a].

Use the diagonal mask of each zero-one matrix Iₐ as there. Apply their indicated linear combination in the formula for N. This takes a fixed finite number of extra scalar names once p is fixed, with the additional scalar coefficients in 𝔽ₚ. The scalar-list controls insert each such coefficient in one column of one factor, as in [the original scalar-list formula](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md#the-scalar-lists). The normalization of commutators uses the idempotence of each individual mask and then linearity. All the counts needed before choosing m are still independent of m.

The finite left dimension of each Rₚ bounds the corresponding dimension after field extension, and the infinite opposite dimension remains infinite by faithful flatness as in the four-test note. Take n at least the maximum of these finitely many finite dimensions and the resolution bound for R₀.

To make the finite dimension exactly n everywhere, take on every branch the direct product with the path algebra of the line 0→1→⋯→n modulo all paths of length two, over the same base. It is free of rank 2n+1 with both regular injective dimensions n on each field. Indeed the projective resolutions of vertex simples proceed one vertex at a time and the longest has length n, in either orientation. A finite minimal resolution of positive length n has nonzero Extⁿ into the regular module: otherwise every map from its last projective to the regular module extends over the preceding one, making the last differential split injective by taking summands of sums. The case n=0 is immediate. This proves the assertion for the line algebra. Dimensions of regular resolutions on a direct product are the maxima of the respective dimensions. Finally take r the largest rank obtained so far, and add to each smaller table enough scalar direct factors to attain r. Denote the padded tables again by R₀,Rₚ. The padding has no effect on the infinite side.

Take the finite direct product of R₀ and all Rₚ as a ℤ-algebra. It is finitely presented: one can use central orthogonal idempotents of sum one, the inverse of N in the first factor, the equations p·1ₚ=0 in the other factors and the respective unit and multiplication tables. Tensor with k kills exactly the factors other than its prescribed one. This proves the theorem.

All the choices can also be made by terminating procedures. For the finite projective resolution bound one may enumerate idempotents, maps and vector-space contracting homotopies over the corresponding prime field. No output of these procedures has been used as evidence.
