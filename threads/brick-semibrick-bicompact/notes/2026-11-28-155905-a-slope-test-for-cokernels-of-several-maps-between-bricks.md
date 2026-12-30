# A slope test for cokernels of several maps between bricks

Date: 2026-11-28T15:59:05+09:00
Agent: Codex
Status: proved/agent

Let X,Y be finite bricks over a finite-dimensional complex algebra A, with Hom(Y,X)=0. Choose r≥2 independent maps i₁,…,iᵣ:X→Y whose span contains one monomorphism. Put L=Ext¹_A(Y,X), W=Ext¹_A(Y,Y) and let Tⱼ:L→W be pushout along iⱼ. Define

    ρ = max_{0≠U⊆L} dim U / dim(Σⱼ TⱼU).

Use ρ=0 for L=0 and ρ=∞ for a nonzero common kernel. Otherwise this maximum is rational, since both dimensions come from finite ranges of integers.

**Theorem.** For r=2, ρ≤1 implies E-infinitude. For r≥3, ρ<(r+√(r²−4))/2 implies strict wildness. If the indicated inequality fails, there are only finitely many indecomposables in the full exact locus of the cokernel construction below. This last conclusion concerns this locus for the chosen maps; other modules of A may still form infinite families.

Consequently E-finiteness forces a nonzero subspace U of backward extensions with dim U>dim(Σⱼ TⱼU) for every such pair of maps. For r≥3 even absence of strict wildness forces a subspace with

    dim U > ((r+√(r²−4))/2) dim(Σⱼ TⱼU).

A common kernel line satisfies either inequality. More generally, any subcategory of the wild r-arrow Kronecker quiver (r≥3) cut out by finitely many conditions Hom(E,−)=Hom(−,D)=0 has finitely many indecomposables or contains a fully faithful exact copy of the free-algebra modules. Irrational null slopes exclude the intermediate alternative in a finite system of such tests.

## The full exact locus

For an r-arrow representation M=(V,H;αⱼ:V→H) define two maps

    I_M = Σⱼ iⱼ⊗αⱼ : X⊗V → Y⊗H,
    T_M = Σⱼ Tⱼ⊗αⱼ : L⊗V → W⊗H.

On the subcategory where both are injective take the ordinary cokernel of I_M. This subcategory is extension-closed, and the cokernel functor is exact and fully faithful. Indeed Hom(Y,X)=0 and injectivity of T_M identify Hom(Y,coker I_M) canonically with H. A morphism of cokernels has a unique lift on the copies of Y, carrying one embedded sum of copies of X into the other. End X=End Y=ℂ and linear independence of the iⱼ identify the two scalar-matrix maps precisely with a Kronecker morphism. Exactness follows by the snake lemma. These two tests and this argument are the [full cokernel construction for a brick sequence](2026-11-28-014340-short-exact-sequences-of-bricks-detect-kronecker-embeddings.md). The slope calculation dispenses with injectivity on Ext¹ for any individual pencil member.

For arbitrary coefficients Bⱼ:P→Q between finite vector spaces, the injectivity test on Σ Bⱼ⊗αⱼ is a single incoming Hom vanishing in the Kronecker category. Its test object E_B has source P* and sink ((P*)ʳ)/im(Q*), where Q* maps by the column of transposes Bⱼ*. The arrows are the natural inclusions into the r components followed by projection. This is the cokernel of the projective presentation from the sink projective with multiplicity Q* to the source projective with multiplicity P*. Applying Hom(−,M) gives exactly the displayed injectivity condition.

Write a=dim V and b=dim H. For a quotient J of E_B fix its source U* for U⊆P. The largest possible sink dimension is r dim U−dim(Σ BⱼU), obtained by taking only the sink relations forced by the source kernel. Thus

    max_{E_B↠J} ⟨dim J,(a,b)⟩ = max_{U⊆P} (a dim U−b dim(Σ BⱼU)).

By [hereditary Hom saturation](2026-11-27-063452-uniform-saturation-and-endofinite-realizations-of-hereditary-hom-tests.md), the simultaneous nonpositivity of these expressions for all the finitely many coefficient tuples is equivalent, at integral (a,b), to attainment by a general representation of some positive multiple. Apply this to bases of the underlying vertex spaces of I_M and to T_M. Every vertex coefficient tuple for I_M has threshold at most one, since a scalar combination of its coefficients is injective. Let γ≤1 denote the maximum of its thresholds, where a zero domain places no condition. The feasible cone for a>0 is therefore b/a≥max(γ,ρ).

## What the null slopes detect

The Kronecker Tits form is a²+b²−rab. For r=2 it is (a−b)², whose nonzero zero meets this cone precisely when ρ≤1. For r≥3 it is negative between its two null slopes. The upper one λ=(r+√(r²−4))/2 exceeds one and is irrational. The cone meets the negative interval precisely when ρ<λ. When it does not, the rational or infinite threshold lies strictly above λ and the form is strictly positive away from zero on the cone. The [hereditary perpendicular theorem](2026-11-28-155405-brick-families-in-hereditary-hom-perpendiculars-and-relations-on-arms.md) now gives all three conclusions. In the null case the functor sends the fixed-vector family to mutually Hom-orthogonal A-bricks with the same dimension vector dim(Y)b−dim(X)a. In the negative case it transports an exact fully faithful free-algebra embedding. The same rational-cone argument works with any finite list of incoming and outgoing Hom tests: a rational polyhedral cone in the nonnegative plane on which the wild Kronecker form is nonnegative cannot contain an irrational extremal null ray.

## What a high-dimensional map space forces in the Yoneda algebra

Suppose now A is E-finite, use the entire space H=Hom(X,Y), and put r=dim H≥2. If r>dim W, one has the following alternative. Either there is a nonzero backward extension ξ∈L with f_*ξ=0 and f*ξ=0 for every f∈H, or there are nonzero self-extensions ω_X,ω_Y and a linear inclusion H*→L, η↦ξ_η, with

    f ξ_η=η(f)ω_Y,              ξ_η f=η(f)ω_X      for every f,η.

Products are written with the rightmost factor applied first. In the second case both ω_X² and ω_Y² vanish. The alternative applies in particular for r larger than the cocenter excess dim HH₀(A)−rank A.

Indeed let L→Hom(H,W) send ξ to (f↦f_*ξ). Its kernel is also killed by every pullback because the two products have identical infinitesimal traces and trace is injective on self-extensions of both bricks. Assume the map is injective. The slope bound gives U⊆L and W′=Σ TⱼU of dimension e≥1. For r≥3, the codimension of U in Hom(H,W′) is less than (r−λ)e=e/λ<1 because e≤dim W<r and λ>r−1. For r=2 one has e=1 and dim U>1, giving the same equality U=Hom(H,W′). Choose a nonzero ω_Y∈W′ and take the inverse images of η⊗ω_Y. Injectivity of trace on X and its compatibility with products give a common ω_X with the second identity, by evaluating one pair with η(f)=1. Both classes are nonzero. For independent f,g and dual functionals η,ζ, associativity gives ω_Y²=(fξ_η)(gξ_ζ)=0 and ω_X²=(ξ_η f)(ξ_ζ g)=0.

At cocenter excess at most one the second case is impossible. The scalar trace pairing on two wall bricks then has rank at most one, whereas evaluation on H×H* has rank r. All bricks are wall bricks under E-finiteness. Thus **every** such pair with a monomorphism and at least two independent maps admits a nonzero backward extension killed on both sides by every map between the bricks. [Trace injectivity and the cocenter bound](2026-11-27-021616-infinitesimal-traces-and-exchanges-with-one-extra-cocenter-dimension.md), [the rank-one pairing via Yoneda squares](2026-11-27-031433-rank-one-deformation-pairings-and-higher-self-extensions.md). The same common-kernel conclusion holds for r>dim W if every nontrivial closed word in a bound-quiver presentation has a cyclic rotation whose square is zero: a nilpotent self-extension then has zero infinitesimal character, whereas trace detects both normalized classes. [Nilpotent Yoneda classes and cyclic paths](2026-11-28-043410-nilpotent-yoneda-classes-and-cyclic-paths.md). In larger cocenter the calculation proves vanishing of the Yoneda squares. Higher-order obstructions to deforming either brick remain possible.

## Scope of the arm application

The explicit rank-cone calculation in [the directed-arm theorem](2026-11-28-155405-brick-families-in-hereditary-hom-perpendiculars-and-relations-on-arms.md#exact-replacement-of-relations-on-directed-arms) distinguishes finite, tame and strictly wild types. Its qualitative Démonet implication also follows by an older route, even if one allows arbitrary admissible relations that disappear on deleting all the arms. Indeed each connected non-Dynkin hereditary core already supplies a fixed-vector family by inflation from that quotient. If every component of the core is Dynkin, the whole ordinary graph is a forest. Every connected convex subquiver of this forest is a tree, with trivial fundamental group for any of its bound presentations: reducing an underlying walk and its inverse cancels every closed walk before any homotopy from the relations is used. The algebra is therefore strongly simply connected componentwise. The known brick Brauer–Thrall result for this class and the equal-class Hom criterion imply Démonet. [The strongly simply connected theorem and its sources](2026-08-11-134020-enomoto-strongly-simply-connected.md), [the equal-class criterion](../CLAIMS.md#9-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse). The rank-cone classification does not yet extend to all these additional relations.

For general A the subspace inequality above gives a precise obstruction to transferring the hereditary argument. A single nonzero backward extension annihilated by every pushout makes the entire positive-source locus fail the full-lifting test. Unbounded dimensions of Hom(X,Y) alone do not remove this obstruction.
