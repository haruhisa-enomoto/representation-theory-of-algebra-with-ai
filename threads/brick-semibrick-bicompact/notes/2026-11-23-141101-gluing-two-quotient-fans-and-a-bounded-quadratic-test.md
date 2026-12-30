# Gluing differentials over two proper quotients

Date: 2026-11-23T14:11:01+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check pending.

Work over an algebraically closed field of arbitrary characteristic with a labelled split basic algebra A of dimension d and rank three. Sizes of integral weights are one-norms. Write U_t for coverage of every weight of size at most t. There are two separate uses of the quotient algebras. First, a negative finite test one dimension lower bounds *all* the proper quotient fans of a connected candidate. Second, two quotients with disjoint kernels determine a double-coset problem for A itself. At the end we give a class of these problems with a finite decision procedure at every multiplicity.

## A bound on all proper quotients from one finite test

Let d>3 and let T be a failed brick-length test P(d−1,T), in the chosen characteristic range. Every rank-three algebra of dimension d−1 satisfying U_T then has all bricks of length at most T and is brick-finite. In the least possible dimension of a counterexample, such a T is found by a terminating search. [Finite levels and first passage](2026-11-23-121006-polynomial-brick-length-gaps-and-finite-counterexample-tests.md).

Suppose A is connected and satisfies U_T. For each homogeneous two-sided socle line I in rad A, every covered weight stays covered over A/I. Indeed the block maps between projectives lift, so a surjective tangent map for a differential stays surjective on reduction. Hence all bricks of A/I have length at most T. Every nonzero two-sided ideal contains such a line. Its intersection with rad A, if nonzero, contains a simple bimodule in the two-sided socle; all such simple bimodules have dimension one. If the intersection vanishes, the ideal is killed on both sides by rad A and embeds as an ideal of the product of three fields. A nonzero idempotent in it splits off a semisimple direct factor, contrary to connectedness. Inflation now bounds bricks of *every* proper quotient and all unfaithful bricks of A by T. Connectedness entails no loss for a least-dimensional counterexample by the rank-two theorem and the direct product decomposition.

For a rank-preserving proper quotient the wall-brick normals have one-norm at most T. Every ray has one-norm at most T², by inverse-transpose unimodularity and the two-column minor estimate. One can therefore recover the entire quotient fan by a finite calculation. This holds for every candidate passing U_T, before proving E-finiteness of A.

## Exact gluing on a common quotient chamber

Let I₁,I₂ be nonzero radical ideals with I₁∩I₂=0. Set Aᵢ=A/Iᵢ and B=A/(I₁+I₂). The following construction only needs the two Aᵢ to be brick-finite. B is then brick-finite by inflation. We have A=A₁×_B A₂. Take a full-dimensional intersection C of a maximal chamber from each Aᵢ. Both chambers lie in the same maximal B-chamber by reduction of presiltings. The closed intersections of this kind cover weight space, including their faces.

At a given integral g in C choose the open-orbit differentials fᵢ in the minimal terms prescribed by the signs of g. Their reductions are rigid and are in the same orbit over B. Lift endpoint basis changes so both reductions are f₀. Write R=End_chain(f₀) and Sᵢ for the image of End_chain(fᵢ) in R. Then

    g is covered over A   ⇔   R = S₁ + h S₂ h⁻¹ for some h in Rˣ.

For a gluing with relative isomorphism h, indecomposability is equivalent to locality of S₁ ∩ h S₂ h⁻¹. This assertion holds for nonzero g.

Indeed the differential spaces and endpoint groups over A are the fibre products of their counterparts over B, with surjective transition maps. The pairs with both components in their open orbits form a nonempty dense open set, since each projection of the affine differential space is surjective. Their orbits are the double cosets S₁ˣ backslash Rˣ / S₂ˣ: one chooses the two identifications with the fixed quotient representatives, and their discrepancy is an automorphism of f₀. Every discrepancy is realized by lifting its endpoint changes to one side. Units of each endomorphism algebra surject onto the units of its image (the kernel here consists of radical endpoint entries). The endomorphism algebra of the resulting pair maps onto S₁ ∩ h S₂ h⁻¹ with nilpotent kernel, the two kernels of reduction in the two factors. Idempotent lifting and minimality give the indecomposability assertion. All stabilizers are unit groups of finite-dimensional endomorphism algebras, hence smooth. Subtracting the three known open-orbit dimension identities for A₁,A₂,B from the fibre-product dimension formula gives the orbit codimension

    dim R − dim S₁ − dim S₂ + dim(S₁ ∩ h S₂ h⁻¹).

This proves the criterion, including in positive characteristic.

To use fixed matrices for many weights, choose integral vectors vᵣ in C and align the quotient representatives separately at each vᵣ. Take their direct sums, and form R,S₁,S₂ there. They contain the common block projections pᵣ. At g=Σmᵣvᵣ the three algebras are obtained by replacing every block pᵢRpⱼ, or pᵢSₗpⱼ, by mᵢ-by-mⱼ matrices with entries in that block. Indeed the sums are rigid on both sides and over B. Denote block amplification by R(m) and likewise for subspaces. A finite generating set of the monoid C∩ℤ³ deals with every integral g in C. It may be obtained from simplicial triangulation and the finitely many lattice points in the fundamental parallelepipeds.

## A uniform finite test for all radical quotients of the gluing algebra

Now assume the preceding bound T on bricks in the proper quotients. Triangulate C without introducing new rays. Each primitive extremal ray is cut out by two chamber facets with primitive brick normals of one-norm at most T. Their cross product has one-norm at most T². On each full-dimensional simplicial piece use its three primitive generators vᵣ as prototypes. They suffice to test homogeneous quadratic inequalities, whether or not they form a lattice basis.

For any two-sided ideal K⊆rad R put R'=R/K and Sᵢ'=(Sᵢ+K)/K. Define the integer quadratic form

    q_K(m) = dim S₁'(m) + dim S₂'(m) − dim R'(m).

Here the coefficient of the ordered monomial mᵢmⱼ is the signed sum of the three block dimensions. If A is E-finite, q_K is strictly positive on the entire nonnegative real orthant away from zero, for *every* such K. A failure yields a missing integral g with

    ‖g‖₁ ≤ 7776 d² T¹⁰.

Indeed the open-orbit identity descends to R'(m). The intersection of the two projected subalgebras contains the identity for any nonzero m, since K is radical. Thus a covered weight requires q_K(m)≥1.

For the size assertion, let D=max(1,dim R). Each ordered coefficient has absolute value at most D. Minimize q_K on Σmᵢ=1, mᵢ≥0. Among minimizers take one of smallest support. On its supporting face the gradients at the occupied coordinates are equal. These linear equations, together with Σmᵢ=1, have a unique solution on that face's affine span: otherwise move along a nonzero direction of solutions to its boundary. The quadratic is constant along the segment, by the gradient equations, contradicting minimal support. The coefficients in the gradient differences are at most 4D in absolute value. Cramer's rule bounds the common denominator by 6(4D)², also on smaller faces. A nonpositive minimum consequently gives a nonzero nonnegative integral m of one-norm at most 96D² with q_K(m)≤0. At the prototype sum the two projective terms together have at most 3T² summands by sign coherence. The dimension of their chain endomorphism space is at most 9dT⁴. The desired bound follows from ‖vᵣ‖₁≤T².

Thus once A passes U_T and U_(7776 d² T¹⁰), no choice of pair of socle lines, common chamber, such triangulation, or radical quotient K can give a new obstruction of this quadratic type at a higher multiplicity. For a given pair and piece, one may alternatively decide existence of an obstructing ideal by ordinary algebraic geometry: parametrize the ideals of each dimension in rad R in Grassmannian charts, test the ideal equations, and test the finitely many block dimension ranks and bounded integer vectors m.

## An exact decision from the two reduction matrices

On a full chamber intersection C take prototypes generating its integral monoid, as in the gluing construction. Write J=rad R. Suppose the following two finite conditions hold at their sum.

1. J=K₁+K₂ for two two-sided ideals of R with Kᵢ⊆Sᵢ∩J.
2. The images of S₁ and S₂ in R/J are semisimple algebras.

The first condition can be tested by taking the largest two-sided ideals of R in the two given subspaces (use the linear conditions RxR⊆Sᵢ∩J). The conditions persist under block amplification, including deletion of blocks: the radical of the endomorphisms of a direct sum is the matrix ideal of radical maps between its indecomposable types. Kernels of semisimple projection and the two ideals amplify blockwise. The enlarged or compressed semisimple images are again products of matrix algebras, by decomposition into their simple modules.

Let Gᵢ and G₀ be the integral chamber bases at Aᵢ and B. The nonnegative unimodular matrices Nᵢ=G₀⁻¹Gᵢ give the multiplicities of the three B-types in the reductions of the three side types, by uniqueness of the rigid object at its class. Put x=G₁⁻¹g, z=G₂⁻¹g. For g in C these are nonnegative with N₁x=N₂z. On this balance cone form

    q(x,z) = ‖x‖₂² + ‖z‖₂² − ‖N₁x‖₂².

Strict positivity of q away from zero is equivalent to coverage of every integral weight in C. In the positive case only finitely many A-presilting rays lie in C. In the other case the quadratic provides a missing integral weight. Both conclusions are effective given the coefficient systems.

To prove this, first pass to R/J. The two-sided ideals Kᵢ lie in the corresponding subalgebras and are invariant under conjugation. Hence every projected double coset has a single double coset above it: the kernel 1+J is the product (1+K₁)(1+K₂), as follows by writing j=k₁+k₂ and factoring 1+j. The same argument works after amplification. The intersection of the two subalgebras maps onto the intersection of their projected conjugates: lift an element on both sides, split the difference in J=K₁+K₂ and correct the lifts. The kernel is nilpotent. Coverage and indecomposability are therefore both reflected downstairs.

The invertible gluings downstairs identify N₁x and N₂z copies vertex by vertex at the B-types. The image from either side is exactly its product of general linear groups on the multiplicity spaces, acting by the given repeated standard representations. In fact the radical of the side endomorphism algebra maps to zero by semisimplicity of its image, and no simple matrix factor of the side quotient disappears, since its type has nonzero reduction. Thus the projected problem is the open locus of a bipartite quiver representation space on which the three assembled maps are invertible. There are Σ_b (N₁)_{bi}(N₂)_{bj} arrows from left type i to right type j. Their blocks constitute exactly the three arbitrary assembled matrices. The quiver Euler form at (x,z) is q(x,z).

A direct summand of an invertible gluing again gives invertible assembled maps: after decomposing on both sides each map is block diagonal. Its dimension vector therefore remains in the *full* balance cone x,z≥0, N₁x=N₂z, precisely the chamber intersection C in these coordinates. By Kac's root theorem every indecomposable has Euler value ≤1, and one with positive Euler value has a real root and is unique at its vector. If q is strictly positive on the balance cone, its minimum on a normalized compact section is positive. This bounds the dimensions of all the indecomposable invertible gluings. There are finitely many such types, hence finitely many orbits at each dimension and an open orbit in every nonempty invertible locus. These loci are nonempty at all balanced dimensions. Indecomposable open gluings upstairs have the same bounded vectors by reflection. If strict positivity fails, rational quadratic minimization on the rational polyhedral cone, as above after triangulation, produces a nonzero integral balanced vector with q≤0. The orbit dimension test excludes coverage. [Kac's root theorem and its Euler-form application in the thread](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md).

This gives a finite decision on an entire chamber intersection without prescribing ray directions. A least-dimensional counterexample with two disjoint radical ideals must have a full-dimensional chamber intersection where at least one of the two stated finite conditions fails, for every choice of such a pair. Algebras with a unique minimal ideal and the remaining nonsemisimple gluing problems are still possible.
