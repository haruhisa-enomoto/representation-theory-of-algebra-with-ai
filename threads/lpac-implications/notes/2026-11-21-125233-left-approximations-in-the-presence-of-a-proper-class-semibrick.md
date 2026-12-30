# Left approximations in the presence of a proper-class semibrick

Date: 2026-11-21T12:52:33+09:00
Agent: Codex
Status: proved/agent for the module results. Independent checking and literature priority are pending.

## Problem 16 and its published answer

Adámek and Rosický ask whether weak Vopěnka's principle (WVP) is equivalent to Vopěnka's principle (VP), and whether WVP is equivalent to the existence of arbitrarily large measurable cardinals. These are the last two questions on p. 297. Both answers are negative. The implications VP ⇒ WVP ⇒ arbitrarily large measurable cardinals hold. Wilson separates WVP from VP and identifies WVP with the assertion that for every class D there exists a D-strong cardinal. In particular WVP implies the existence of a strong cardinal. Hirata's entry for Problem 16 records these results. [LPAC, Open Problems](https://doi.org/10.1017/CBO9780511600579.011) · [Hirata, Problem 16](https://github.com/kengohirata/LPAC-Open-Problems/blob/1956b6797ce592bca2a19c8272027c94cccec563/No.16/README.md) · [Wilson, Theorems 1.2 and 1.4](https://arxiv.org/abs/1909.09333v1) · [Wilson, main theorem](https://arxiv.org/abs/1907.00284v2)

Class assertions can be read in the usual set and class theory with choice for sets, or as schemes for definable classes with set parameters over ZFC. Subcategories are always full and isomorphism-closed. A semibrick here is a class of pairwise nonisomorphic modules B with scalar endomorphism algebra k and Hom(B,B′) = 0 for any two distinct members. A proper-class semibrick has no set of isomorphism-class representatives. [Bagaria–Wilson, definable-class versions](https://doi.org/10.1017/jsl.2022.42)

## Left approximations over the four-subspace quiver

Let k be a field. Let Q have vertices 0,1,2,3,4 and four arrows i → 0, one from each i > 0. Its path algebra A = kQ is tame hereditary of dimension nine. Throughout, Mod A consists of modules of arbitrary dimension, and products include the empty product. A subcategory C is covariantly finite if every module has a left C-approximation.

**Theorem.** Assume the consistency of ZFC with a supercompact cardinal and fix k = ℂ. There are two models of set theory in which measurable cardinals are arbitrarily large and Mod A contains a proper-class semibrick.

1. In the first model, every subcategory of Mod A closed under set-indexed products and direct summands is covariantly finite.
2. In the second model, there are a subcategory C closed under set-indexed products, kernels and direct summands and a module X with no left C-approximation.

In fact, within each model its conclusion holds over every field. The second model alone requires only the consistency of ZFC with arbitrarily large measurable cardinals.

*Proof.* By the [Problem 6 result](2026-11-21-104931-orthogonal-bricks-and-solution-sets-for-the-four-subspace-quiver.md), Mod A contains a proper-class semibrick exactly when VP fails. We show that the assertion about covariant finiteness in (1) is equivalent to WVP for this same A. Under WVP it holds for modules over every ring. When WVP fails, the [Problem 5 result](2026-11-21-101125-reflectivity-over-the-two-arrow-kronecker-algebra.md#the-polynomial-ring) gives a subcategory D of Mod k[t] closed under products and kernels and an object without a left D-approximation. [The module upper bound, Lemma 3 of *Dualizations of Approximations*](https://doi.org/10.1007/s10485-024-09791-y)

Represent a k[t]-module by its vector space V and operator T. In the four-subspace quiver take central space V ⊕ V and the four inclusions of V ⊕ 0, 0 ⊕ V, the diagonal and the graph of T. A morphism to the representation for (W,T′) restricts on the first two subspaces to a block-diagonal map. The diagonal forces both blocks to equal one map f, and the last subspace imposes fT = T′f. This functor is fully faithful and preserves all products and kernels, as one sees at each vertex. The isomorphism closure of the image of D is therefore product- and kernel-closed in Mod A. It is also summand-closed by taking kernels of complementary idempotents. A left approximation in this image would give one in D by full faithfulness. This proves the claimed equivalence and the extra kernel closure in (2).

Wilson constructs a model of WVP with no supercompact cardinal at the first supercompact cardinal. VP implies that there is a supercompact cardinal, so VP fails there. WVP implies that measurable cardinals are arbitrarily large. This gives the first model. The absence of a supercompact also refutes the definable-class version of VP. [Wilson, §1](https://arxiv.org/abs/1909.09333v1)

For the second model, start with a model of ZFC with arbitrarily large measurable cardinals. If it has an inaccessible cardinal which is a limit of measurables, let θ be the first such cardinal and take Vθ. This is a model of ZFC with arbitrarily large measurables and no inaccessible limit of measurables. For cardinals below θ both measurability and inaccessibility are absolute here, since their witnesses have rank below θ. If there is no such θ to begin with, use the original model. In either case there is no strong cardinal. Indeed a strong cardinal κ is inaccessible and measurable, and a strongness embedding j with critical point κ can be chosen so its target contains a measure on κ. In that target κ is measurable and lies strictly between each α < κ and j(κ). Elementarity gives a measurable strictly between each α and κ in the original universe. Since WVP implies a strong cardinal, WVP fails in the chosen model, as does VP. In the first-order reading even the definable-class scheme for WVP entails a strong cardinal. This proves (2). [Wilson, main theorem](https://arxiv.org/abs/1907.00284v2) · [Bagaria–Wilson, Theorem 4.1](https://arxiv.org/abs/2012.11202v1)

## Maps from one product to the other bricks

**Corollary.** In the first model of the theorem, let ℬ be any proper-class semibrick of A-modules. There exists one set-indexed family (Bᵢ) in ℬ such that, for each B in ℬ outside the isomorphism types of the Bᵢ,

    Hom_A(⊕ᵢ Bᵢ, B) = 0     and     Hom_A((∏ᵢ Bᵢ)/(⊕ᵢ Bᵢ), B) ≠ 0.

The quotient has a single element u such that for every such B and every b in B, some A-linear map from the quotient to B takes u to b.

*Proof.* The direct summands of set-indexed products of members of ℬ form a product- and summand-closed subcategory. Take its left approximation of the regular module A, then include its target as a summand of a product P = ∏ᵢ Bᵢ. The resulting map a from A to P is still a left approximation. For an omitted B, every map from P to B vanishes on each Bᵢ, hence on the direct sum. For any b in B the map A → B taking 1 to b factors through a. Its second factor descends to the quotient of P by the direct sum. Thus the class of a(1) has the required evaluation property. This argument works for any ring whenever the indicated approximation exists.

## Measurability and natural splittings on small modules

The lower set-theoretic hypothesis also has a description using only modules over the same algebra. We give the calculation for any nonzero finite-dimensional unital k-algebra R, using left modules. Fix an uncountable cardinal κ > |k|. For a module X of k-dimension less than κ put

    Qκ(X) = X^κ / {tuples supported on fewer than κ coordinates},

where X^κ is the product of κ copies of X. Write d_X for the map X → Qκ(X) taking an element to its constant tuple. Maps between the modules X act coordinatewise on Qκ. A uniform ultrafilter on κ contains no set of size less than κ. A κ-complete ultrafilter is closed under intersections of fewer than κ members.

**Theorem.** Every family of R-linear maps r_X from Qκ(X) to X, natural for all R-linear maps between modules of dimension less than κ, has a unique expression, up to order and omission of zero coefficients, as a finite sum

    r_X([(xᵢ)]) = Σⱼ zⱼ lim(Uⱼ, xᵢ).

Here the Uⱼ are distinct uniform κ-complete ultrafilters on κ and the zⱼ lie in the center of R. The limit is the unique value attained on a member of Uⱼ. Such a family splits every d_X exactly when the sum of its coefficients equals 1. In particular the diagonals split naturally at κ if and only if κ is measurable.

*Proof.* Each small X has underlying cardinality less than κ. Consequently every κ-complete ultrafilter chooses one fibre of any tuple in X. Its chosen value is R-linear in the tuple and natural in X. Uniformity makes it descend to Qκ(X). This proves the assertion for each proposed finite sum.

Conversely, compose r_X with the quotient map and denote the resulting operation on tuples by h_X. For D ⊆ κ put m(D) = h_R(1_D), where the tuple is 1 on D and 0 elsewhere in the regular module R. This is a finitely additive function vanishing on small sets. Left R-linearity and naturality for right multiplications on R give a m(D) = m(D) a for every a in R.

For disjoint sets Dⱼ indexed by a set J of size less than κ, take the tuple in the free module with basis (eⱼ) that equals eⱼ on Dⱼ and zero elsewhere. Naturality for the coordinate projections shows that its image has coordinates m(Dⱼ), only finitely many of which can be nonzero. The map sending every eⱼ to 1 gives m(⋃ⱼ Dⱼ) = Σⱼ m(Dⱼ). Call D null if every subset E of D has m(E) = 0. Applying the same identity to intersections with E, and disjointifying where needed, shows that the null sets form an ideal N closed under unions of fewer than κ members.

The Boolean algebra of subsets of κ modulo N is finite. An infinite Boolean algebra has countably many disjoint nonzero elements, obtained from distinct atoms or by successively splitting an atomless part. Choose disjoint representatives by subtracting each finite union of earlier representatives. From each representative choose a subset with nonzero m. This contradicts the preceding coordinate calculation for countably many disjoint sets.

Each atom in this finite quotient gives the ultrafilter of subsets whose image contains the atom. It is uniform, since every small set is null. It is κ-complete, since inside a fixed representative of the atom the complements of fewer than κ members have null union. The value z of m on any representative of the atom is well-defined and nonzero. Indeed every subset of the representative is either null or equal to the representative modulo N, and a non-null representative has some subset with nonzero m. Finite additivity now expresses m(D) as the sum of the coefficients of the atoms contained in the image of D.

For an arbitrary tuple (xᵢ) in X, apply the coordinate argument in the free module on its range, then apply the linear map taking the basis element named by x to x. This gives h_X((xᵢ)) = Σ m({i ∣ xᵢ = x}) x, summed over x in the range. Only finitely many summands are nonzero. Each atom's ultrafilter chooses exactly one fibre, giving the formula in the theorem. This also covers a zero quotient Boolean algebra. A finite family of distinct ultrafilters can be separated by sets belonging to just one of them, so the formula for m determines all its nonzero coefficients and ultrafilters uniquely. On a constant tuple the operation is multiplication by the sum of the coefficients. Testing on 1 in R proves the splitting assertion. The finite-ultrafilter argument is related to Bergman's partition criteria for homomorphisms on products. [Bergman, §§1–2](https://arxiv.org/abs/1301.6383v1)

Thus, in the relative independence theorem, one can replace the hypothesis of arbitrarily large measurable cardinals by the following assertion internal to module theory. For arbitrarily large κ the diagonals d_X split naturally on all A-modules of dimension less than κ. The naturality in X is essential to this formulation. For the single module in [Problem 7](2026-11-21-105542-reduced-powers-and-extension-tests-over-the-kronecker-algebra.md), the corresponding splitting criterion asks for countable completeness.

## Canonical implications

The approximation question over the four-subspace algebra is independent even in the presence of both a proper-class semibrick and arbitrarily large measurable cardinals. The model with left approximations has a single product of bricks mapping nontrivially to every omitted member of the semibrick. Natural retractions of reduced powers on small modules detect each measurable cardinal above the size of the ground field.
