# The integers, quantum integers and units as regular Ext differentials

Date: 2026-12-16T11:35:25+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Here are explicit specializations of the [ordinary binary quadratic family](2026-12-16-112956-a-length-two-divisor-on-the-projective-line-governs-the-last-arc-step.md). They give a single symmetric order whose scalar ARC witness over ℚ first has positive self-Ext in degree 2p+2 over 𝔽ₚ for **every** prime p. The intervening integral self-extension classes include cyclic summands of every order. They also distinguish a geometric generic point of a family of symmetric algebras in characteristic p from **all** its closed points.

Retain the right simple M at the added source, the ordinary source algebra Δ, its symmetric trivial extension Σ and the extension C over Γ. When working integrally M denotes the augmentation line. Write ⟨j⟩ for raising degrees by j.

## 1. Two slopes or one double slope

Use the monic family

    F=(y−x)(y−q x),                     [n]_q=1+q+⋯+q^(n−1).

This is a family over ℤ[q]. In the mixed algebra the relation gives

    yⁿ = [n]_q x^(n−1)y − q [n−1]_q xⁿ

by induction. Over any base T with a chosen value of q set

    K(q) = ⊕_{n≥2} ( T ─[n]_q→ T )     in degrees 2n and 2n+1.

Then with the unit retained in the first entry, the comparisons are

    RHom_Γ(C,C) ≃ T ⊕ K(q)             as complexes,
    RHom_Δ(M,Δ) ≃ K(q)⟨1⟩,
    RHom_Σ(M,M) ≃ Tensor_T( K(q)⟨2⟩ )  as augmented dg algebras.         (1)

Indeed the matrices (3) of [the family](2026-12-16-112956-a-length-two-divisor-on-the-projective-line-governs-the-last-arc-step.md#2-the-entire-family-exists-over-ℤ) have a triangular minor of size n−2 with unit diagonal, given by c=1. Eliminate it. The remaining coefficient up to sign is the determinant [n]_q by the displayed polynomial identity or recurrence (5). Thus the smaller complexes are homotopy equivalents over the universal ring and every base.

Over a field there are three possibilities.

* For q=0 all coefficients are one. For a nonzero q of infinite order they are units as well.
* For q≠1 of finite order m, the vanishing weights n are exactly the positive multiples of m.
* For q=1 the coefficient is n. There is no vanishing weight in characteristic zero. In characteristic p they are exactly the positive multiples of m=p.

In the vanishing cases the ordinary source M is always injective, and has regular Ext a line in degrees 2n+1 and 2n+2 for the indicated weights, zero otherwise. Over the symmetric algebra its self-Ext is the free associative algebra with one generator in each of degrees 2n+2 and 2n+3 for those weights. Thus its Hilbert series including the unit is

    (1−t^(2m)) / (1−t^(2m)−t^(2m+2)−t^(2m+3)).

This follows by summing the tensor powers. In all remaining cases the ordinary M is an infinite-grade ARC witness and the symmetric M a scalar ARC witness. Nonperfectness and the source self-maps are as in the quadratic construction. The value q=0 uses the reduced divisor {0,1}. The original axes have {0,∞} and give the same unit test, by (5) of that construction.

## 2. One order over ℤ

Take q=1. The order Σ, free of the fixed rank furnished by the construction, and its one-dimensional lattice M have the following properties.

* Over ℚ the simple M is a nonprojective ARC witness. Over 𝔽ₚ the first positive self-extension has degree 2p+2, and the second has degree 2p+3.
* Integrally Ext^{2n+2}_Δ(M,Δ)=ℤ/n for every n≥2, with no other regular Ext. In Ext^{2n+3}_Σ(M,M) there is a direct summand ℤ/n. The positive integral symmetric self-Ext groups are finite in each degree.
* More precisely each ordered string (n₁,…,n_l) with l≥1 and nᵢ≥2 gives a direct summand of the symmetric cochains. Put g=gcd(n₁,…,n_l), a=Σ(2nᵢ+2). The corresponding cohomology has binomial(l−1,j) copies of ℤ/g in degree a+1+j, for 0≤j≤l−1, and no others.

Indeed the tensor algebra splits into words in the indicated two-term complexes. Each is a Koszul cochain complex, shifted by a, with differential exterior multiplication by the vector of the nᵢ. An integral unimodular change takes it to (g,0,…,0). This proves the assertion and finiteness since each fixed degree has only finitely many words. The early classes on reduction modulo p are the kernels as well as the cokernels of the very same maps.

In particular bounded algebra rank and the dimension one of the marked simple do not give a uniform finite test for positive self-Ext vanishing **across these residue characteristics**, even with this one fixed order. This is compatible with [the finite test over a fixed algebra over a field](2026-12-06-181747-finite-tests-for-domination-of-ext-profiles-and-for-bounded-dimensional-rigidity.md).

## 3. The parameter locus

Over Spec 𝔽ₚ[q,q⁻¹] the generic point q has infinite order. At every closed point q has finite order in the residue field, with the case q=1 as above. Thus the ARC locus of this particular symmetric simple is exactly the generic point. It is not constructible, since a dense constructible subset of this irreducible noetherian curve contains a nonempty open. Over an algebraically closed field of characteristic zero the successful parameters include q=1 and omit exactly the nontrivial roots of unity. Both success and failure are dense and the locus is again nonconstructible. In either characteristic the first positive self-extension on failing geometric fibres is unbounded as the order of q grows, with orders prime to the characteristic if necessary.

For a line of quadratics through the original axes one can instead take F=t x²−xy+t y². At t=0 the test is identically invertible. At t=1/2 in characteristic zero there is a noncoordinate double point. At every nonzero t over an algebraic extension of a finite field the test fails. At the generic point over any field the two torus slopes have infinite-order ratio. In fact if their ratio were torsion then (sum of the slopes)² divided by their product would be algebraic over the prime field, whereas that expression equals 1/t². The same line thus connects the split coordinate divisor used over ℤ to the derivative test and to failures of every sufficiently long finite test on suitable fibres.

Nothing here asserts that the ambient algebras on failing fibres satisfy ARC. The failure refers to the specified module's vanishing test. At the level of the subcategory generated by the two polynomial endpoints there is the stronger [existence and uniqueness theorem](2026-12-16-113423-uniqueness-of-the-exceptional-object-in-the-category-of-two-polynomial-points.md).
