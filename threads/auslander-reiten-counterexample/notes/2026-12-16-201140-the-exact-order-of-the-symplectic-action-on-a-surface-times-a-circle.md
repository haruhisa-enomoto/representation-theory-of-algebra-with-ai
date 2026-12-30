# The exterior action distinguishes a surface times a circle even when the sequence collapses

Date: 2026-12-16T20:11:40+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Consider the [extended cup differential](2026-12-16-190818-the-periodic-lattice-normal-form-identifies-the-universal-coefficient-filtration.md) for an integral cubic a. The exterior algebra acts by multiplication in the exterior multiplication version, or equivalently by contractions on the Koszul version. In the [fully twisted to untwisted comparison](2026-12-16-200933-the-homology-action-and-the-residual-lattice-action-on-extended-cup-homology.md#2-the-exterior-action-on-untwisted-groups) this is the action of Λ(H₁/torsion) on Heegaard Floer infinity for torsion spinᶜ structures, with the canonical orientation convention. We will use the even degree part, insensitive to the uniform sign on the degree-one action. The following argument is an exterior calculation independent of that comparison.

Let β=∂_λ a be the two-form obtained by inserting an integral lattice vector λ. Let 2g be its rational rank and 2g_p its rank mod p. Define the squarefree integer

    N(β) = ∏ { p prime : g≥2p−1 and g_p≥p−1 }.                            (1)

The empty product is 1. Then on extended cup homology the action of β has additive order **dividing N(β)**. On ordinary cup homology it is zero. The bound is attained for every β on adjoining a new letter x and taking a=x β, λ dual to x. On this family the ordinary and extended homologies agree as Laurent modules and the spectral sequence collapses integrally.

Over a field of characteristic p the analogous action on extended cup homology vanishes whenever g_p<2p−1. For a=x β it is nonzero precisely when g_p≥2p−1. Thus on this family the whole modules with their exterior action are isomorphic over 𝔽_p precisely below that threshold. Over ℤ they are isomorphic precisely when N(β)=1. In particular on a genus g closed oriented surface times a circle the integral order of the symplectic two-form action is the product of the primes p with 2p−1≤g, and the mod-two exterior modules already differ for g=3.

For context, the ordinary and exponential contractions on surface products occur in [Jabuka and Mark](https://arxiv.org/abs/math/0502328v4), `references/items/arxiv/math-0502328v4/source/SurfaceCrossCircle.tex` lines 1111–1114. The integral agreement as Laurent modules and a **mapping class group** distinction in genus four over 𝔽₂ are treated in [Faulkner Valiente and Miller Eismeier](https://arxiv.org/abs/2507.00844v1), `references/items/arxiv/2507.00844v1/source/introduction.tex` lines 81–111 and `Surface-calc.tex` lines 85–90. Here the distinguishing action comes from first homology. We do not compute the mapping class group action.

## 1. A universal annihilator

For multiplication by a itself the commutator with ∂_λ is multiplication by β, giving the ordinary assertion. On extended cup homology

    H(β) = 1 − exp(−β)

acts as zero, suppressing the even variable u as in [the monodromy calculation](2026-12-16-200834-the-monodromy-of-one-lattice-direction-is-the-exterior-exponential.md). Indeed take the subgroup to be the whole lattice in [the residual action](2026-12-16-200933-the-homology-action-and-the-residual-lattice-action-on-extended-cup-homology.md#3-a-residual-action-by-exterior-exponentials). Each λ acts as the identity. This argument uses the lattice models alone. The same ideal arises with the other global sign since 1−exp(β) is a unit multiple of H(β). All ideal calculations below retain the grading by restoring u with the two-form. The operator β and its product with an invertible periodic variable have the same additive order.

Choose independent pairs of exterior letters y_i,z_i by integral alternating normal form, so

    β=Σ_{i=1}^g t_i,                 t_i=d_i y_i z_i,      d_i≠0.

The given rank mod p counts twice the d_i that are units at p. Extra exterior letters are immaterial. The triangular automorphism φ taking

    y_i ↦ y_i ∏_{j<i}(1−t_j)

and fixing all other letters sends β to H(β), by telescoping. Thus the order of β in the exterior quotient by H(β) equals the order modulo (β) of

    φ⁻¹(β) = −log(1−β) = Σ_{j=1}^g (j−1)! γ_j(β).                         (2)

The inverse formula follows over ℚ and is integral by the displayed expansion. It therefore persists over any field. The ideal (β) is homogeneous, so we can test the terms separately.

## 2. The exact order in the quotient

We have j γ_j(β)=β γ_{j−1}(β). Thus the term of (2) at j is killed modulo (β) by j/gcd(j,(j−1)!). For j≥2 this is 1 except for primes j=p, when it is p, and j=4, when it is 2. Indeed for a composite with two unequal proper factors their product occurs in the factorial, and for a square m² with m≥3 the two factors m and 2m occur. At j=4 the only possible prime is already counted at j=2 whenever g≥4 and some d_i is odd. If all d_i are even the multiplier (3!/4)γ₃(β) is integral.

Fix j=p and work over ℤ localized at p. If fewer than p−1 of the d_i are units then γ_{p−1}(β)/p is integral there, so γ_p(β) is in (β). If g<2p−1 this ideal membership always holds. Indeed it is immediate for g<p. Otherwise apply the subset calculation of [the exterior conjugation argument](2026-12-16-200613-exterior-conjugation-and-the-multiplicity-of-one-dimensional-bands.md#2-a-linear-calculation-with-weights) separately to each p-fold product of t_i. That argument uses only square-zero commuting letters and division by integers 1,…,p−1.

Suppose g≥2p−1 and at least p−1 of the d_i are units. In the rational exterior algebra, the equation β w=γ_p(β) on products of whole pairs has unique solution

    w = γ_{p−1}(β)/p.

Here we may discard other monomials in w, since a monomial with an incomplete pair can never contribute to a whole-pair output. To check uniqueness use t_i as the rational variables on this subspace. On subsets of size h=p−1 the operation adding one index has zero kernel in characteristic zero. Indeed with the subset basis orthonormal let D be deletion, U addition. Then D is the transpose of U and D U−U D=(g−2h) id, so the squared norm of U w is at least (g−2h) times the squared norm of w. The unique solution has a nonintegral coefficient in the original unscaled basis, by choosing p−1 unit entries. Hence the p-th term has order exactly p in the quotient localized at p. Together these calculations give (1) as the exact order in the integral quotient and prove the bound on the action.

Over a field of characteristic p, use the nonzero pairs only. In (2) only the term j=p can contribute modulo the ideal, by divisibility by j for j<p and the factorial for j>p. The same subset argument gives zero for g_p≤2p−2. For g_p≥2p−1 project to 2p−1 nonzero pairs, scale to unit coefficients and use the [subset functional](2026-12-16-184816-the-trace-of-three-matrices-gives-a-nonzero-higher-cup-differential-at-every-prime.md#4-a-functional-detecting-5), without its extra exterior letter. It gives nonzero on γ_p(β) modulo (β).

## 3. Sharpness and the product example

For a=x β in the indicated paired coordinates the extended multiplier is x H(β), directly by the one-letter rule. The triangular automorphism φ gives a filtered isomorphism from the ordinary complex, inducing the identity on associated graded. On the summand of the homology represented by multiples of x one has exactly the quotient by H(β) of the exterior algebra on the other letters, shifted by x. The class of x realizes the full order found in §2. This proves sharpness and nonisomorphism as exterior modules whenever the action is nonzero.

If the action vanishes by the given criterion, (2) belongs to (β) and begins with β. Its higher homogeneous terms can be divided by β separately, so φ⁻¹(β) is a unit times β. Applying φ shows that H(β) and β are associates. The two differentials then have identical kernels and images, giving isomorphic exterior modules. These arguments also hold after inverting primes or working over a field as specified above.

For Σ_g×S¹ the triple product is exactly x β with x dual to the circle coordinate and β unimodular symplectic on the surface coordinates. Use the exterior action comparison cited at the beginning. Thus g_p=g for all p. For elementary divisors (1,2,2) the action on integral homology has order two, yet the action on homology with coefficients in 𝔽₂ is zero. In this case reducing the integral action itself also gives zero on the tensor summand of the universal coefficient sequence.
