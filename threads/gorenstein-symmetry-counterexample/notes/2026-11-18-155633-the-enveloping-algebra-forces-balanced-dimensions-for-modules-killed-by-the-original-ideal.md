# Modules killed by a power of the original ideal have balanced dimension vectors

Date: 2026-11-18T15:56:33+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Let Γ and J be the [five-vertex algebra and its square-zero bimodule](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) over a field k of characteristic zero. If a finite left Γ-module U satisfies Jⁿ⊗^L U=0 for some n, with a derived tensor power, its dimension vector is a multiple of v=(1,4,6,4,1). The reflected assertion holds on the right. Every nonnegative multiple is attained, since the trivial Lie module M₀ has vector v and J⊗^L M₀=0.

## The exterior and Lie tests

Extend scalars to an algebraic closure. Write W=span(e,f,h,z) for the exterior letters and x=ae+bf+ch+tz. The right point Yₓ=G₀/xG₁ has projective resolution with successive differentials x. On the quadric p(a,b,c,t)=t²−c²−4ab=0, every nonzero x has rank-one coefficient matrix. Then Yₓ⊗^L J has Yₓ as homology in degrees zero and one only, by the [exterior point calculation](2026-11-18-151753-the-rank-one-exterior-quadric-excludes-every-joint-row-in-the-balanced-filtration-construction.md#returning-points-on-the-entire-projective-quadric). For any bounded complex Z with Yₓ⊗^L Z nonzero, its lowest nonzero homology survives after inserting J. Indeed the truncation triangle has subobject (Yₓ⊗^L Z)[1] and quotient Yₓ⊗^L Z. Iterating proves that multiplication by x on the five spaces of U is exact at every nonzero point of the quadric.

For j≥0 let Lⱼ=N(Vⱼ,j+2) be the left Lie module of highest weight j and indicated central scalar, and put Hⱼ=D Lⱼ. The [right lowering formulas](2026-11-18-123819-a-killed-product-kernel-preserves-both-unbounded-finite-projective-dimension-families.md#the-two-old-weight-sequences) exhibit Hⱼ as an unshifted summand of Hⱼ₊ₙ⊗^L Jⁿ. Consequently Hⱼ⊗^L U=0 for every j. The rest of the proof uses just these two sets of exact complexes.

## A deformation of the exterior complex

Take the homogenized enveloping algebra A of sl₂⊕kt, with generators E,F,H,Z and central parameter h₀, all of degree one. Its relations are [H,E]=2h₀E, [H,F]=−2h₀F, [E,F]=h₀H and Z central. The Poincaré–Birkhoff–Witt basis makes A free over k[h₀] and gives A/h₀A=S=k[E,F,H,Z]. The quadratic element

    P = Z² − H² − 2h₀H − 4FE

is central by the three commutator relations. Its image in S is p. Thus k[h₀,P] is a polynomial ring. For PBW see [Pavel Etingof, Lecture 13](https://ocw.mit.edu/courses/18-745-lie-groups-and-lie-algebras-i-fall-2020/resources/mit18_745_f20_lec13_pdf/).

Use a complex of graded free right A-modules with term Uᵢ⊗A(−i) in homological degree i, for 0≤i≤4. Its differential sends u⊗a to

    eu⊗Ea + fu⊗Fa + hu⊗Ha + zu⊗Za + su⊗h₀a.

Here h and s on u are arrows of Γ. The square is zero. The commutators accompanying ef,he,hf cancel the terms from sh+hs=−ef, se+es=−2he and sf+fs=2hf. The exterior relations, s²=0 and sz+zs=0 remove the remaining terms.

Let Aᵢ be its graded homology and Fᵢ the homology after setting h₀=0. The fiber differential of the latter complex at (a,b,c,t) is x. Exactness away from the origin on p=0 implies that Fᵢ/pFᵢ is finite dimensional. Indeed a bounded complex of finite free modules exact over a residue field is split exact locally there, by successively splitting the surjections. The support of the finite S-module Fᵢ/pFᵢ is therefore contained in the origin. Lifting homogeneous generators in ascending degree makes Fᵢ finite over k[p]. The reduction sequence embeds Aᵢ/h₀Aᵢ in Fᵢ, so it too is finite over k[p]. A second graded lift makes Aᵢ finite over k[h₀,P].

## Excluding generic homology at nonzero deformation parameter

At h₀=1 the algebra is U(sl₂)⊗k[Z]. Write Nᵢ for the homology of the specialized free complex. Multiplication by h₀−1 is injective on every graded Aᵢ, by taking the lowest degree of a nonzero element. Hence Nᵢ=Aᵢ/(h₀−1)Aᵢ, a finite k[P]-module. Put C=H²+2H+4FE, so P=Z²−C on this specialization.

The sl₂ action on Nᵢ is locally finite with finitely many possible highest weights. To verify this, its k[P]-torsion submodule is finite dimensional, and its torsion-free quotient embeds in a finite-dimensional sl₂-module over k(P). For a finite-dimensional module over a characteristic-zero field, sufficiently high powers of E,F and a polynomial in H with integral roots annihilate the module. This can be checked after extending the field, by the highest-weight classification. Combining the annihilating polynomials on the quotient and on the finite torsion submodule gives such bounds on Nᵢ itself. The ordered words FᵃHᵇEᶜ then span a finite-dimensional space of operators on Nᵢ. Every finite set of k[P]-generators therefore lies in a finite-dimensional sl₂-submodule. Translates by P give all of Nᵢ and retain the same weights. We use complete reducibility and the highest-weight description in characteristic zero, as in [Etingof, Theorem 11.16](https://ocw.mit.edu/courses/18-745-lie-groups-and-lie-algebras-i-fall-2020/mit18_745_f20_lec11.pdf). The weight-space argument and integer coefficients in that proof also apply after algebraic extension of the characteristic-zero function field.

The isotypic summands are preserved by Z. The Casimir C acts on type j by j(j+2), also for right modules under the usual conversion from right to left. Thus each summand is finite over k[Z], since there P=Z²−j(j+2). If any Nᵢ has positive rank over k[P], some isotypic summand of type j has positive rank over k[Z]. It has a nonzero quotient of type j upon setting Z to any scalar λ. In the specialization of the free complex at Z=λ this quotient injects into the ith homology by the reduction sequence. All the specialized homology modules are finite dimensional, by the same sequence, whose other term comes from the kernel of Z−λ on Nᵢ₋₁.

Take λ=−(j+2). Tensor this specialized free complex over U(sl₂) with the left dual of the usual weight-j representation. The result has nonzero homology. In fact take the least homological degree with a type-j constituent. Its ordinary tensor with that left representation is nonzero by the invariant pairing. All lower degrees have zero derived tensor because the Casimir acts there by distinct scalars. The central Casimir acts the same way from either argument on Tor. The truncation triangles now preserve the stated lowest nonzero degree.

On the other hand this free-complex evaluation computes Hⱼ⊗^L_Γ U. The [projective dual of the resolution of Lⱼ](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md#a-dual-of-the-resolution-over-the-five-vertex-base), reindexed as the right resolution of D Lⱼ, has differential s minus the four exterior arrows with transposed coefficient matrices. In the complex at h₀=1 the negative transposes are precisely the matrices of the dual Lie representation, with Z=−(j+2). This contradicts the Lie test. Each Nᵢ therefore has rank zero over k[P].

Inverting h₀ identifies the graded complex with the complex at h₀=1 extended by k[h₀,h₀⁻¹], using the normalized generators E/h₀,F/h₀,H/h₀,Z/h₀ and rescaling the degree-i term. Under this identification P/h₀² is the specialized P. Thus every Aᵢ has rank zero over k[h₀,P].

## The fourth dimension identity

Localize k[h₀,P] at the prime (h₀). Its residue field is k(p), and each localized Aᵢ has finite length over this discrete valuation ring. The kernel and cokernel of multiplication by h₀ consequently have the same residue-field dimension. After localization the reduction sequence

    0 → Aᵢ/h₀Aᵢ → Fᵢ → ker(h₀ on Aᵢ₋₁)(−1) → 0

gives Σᵢ(−1)ⁱ dimₖ₍ₚ₎(Fᵢ⊗k(p))=0. Each Fᵢ is a finite graded k[p]-module and p has degree two. Its Hilbert series has at most a simple pole at one, with coefficient one half its k[p]-rank in front of 1/(1−t). The alternating Hilbert series therefore has no pole there. From the free complex over S it equals

    (Σᵢ (−t)ⁱ dim Uᵢ)/(1−t)⁴.

The numerator has degree at most four and is divisible by (1−t)⁴. This proves dim U=(dim U₀)v. Reflection fixes v and interchanges the two tensor orientations.

## Canonical implications

For an inflated ordinary module of finite projective dimension over the original Γ⋉J, the square-zero dimension formula gives the eventual J-vanishing used here. Its dimension vector must therefore be balanced. The assertion gives a necessary dimension condition, and the exact exterior and Lie tests used in the proof already suffice for it.
