# Numerical classes of self-orthogonal coherent sheaves on surfaces

Date: 2026-12-05T17:39:39+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

On every smooth projective surface over a field, the classes of the distinct indecomposable summands of a self-orthogonal coherent sheaf freely generate a direct summand of its integral numerical Grothendieck group. This applies to all coherent sheaves, including torsion sheaves. If the surface admits a tilting bundle inducing an equivalence with the bounded derived category of finite modules over its finite-global-dimension endomorphism algebra, a self-orthogonal sheaf at full count generates the bounded derived category. In particular both statements apply to every smooth projective rational surface over an algebraically closed field, including blowups without a smooth anticanonical member.

## Two tilts in a noetherian heart

Let H be a noetherian abelian k-linear category with a bounded derived category D in which the total Hom between two bounded objects is finite-dimensional. Fix a finite direct sum M=⊕M_i of distinct indecomposables in H. Assume that all positive self-extensions of M vanish and that Hom_D(M,X[q])=0 for all X in H and q>2. The construction of diagonal Euler tests in the [two-tilt proof for modules](../../boundedness-counterexample/notes/2026-12-02-213646-low-projective-dimension-and-two-radical-layers.md) requires only the ascending chain condition at its first step.

Indeed let T be the smallest quotient- and extension-closed class of H containing finite sums of M. Each object has a largest T-subobject. The sum of two such subobjects is again in T, and the ascending chain condition gives a maximal one. This produces the torsion pair (T,F). The vanishing of Hom_D(M,−[2]) is closed under quotients and extensions in H since the next group vanishes, and hence holds on T. For an object in the first tilted heart H₁, its triangle with terms F′[1] and T′ therefore gives Hom_D(M,H₁[q])=0 for q≥2.

Any H₁-quotient I of a finite sum of M satisfies Hom_D(M,I[q])=0 for q≥1 by the triangle of its kernel and self-orthogonality. For every X in H₁ take the image I of evaluation from copies of M for a basis of Hom(M,X). Every map M→X/I lifts, and every lift lands in I. Thus the quotients of finite sums of M and the Hom-perpendicular to M form a torsion pair in H₁. Its tilt H₂ contains M and has Hom_D(M,Y[q])=0 for each Y in H₂ and q≠0. In particular Hom(M,−) is exact on H₂.

For E=End(M) lift a presentation of the simple top of each indecomposable projective Hom(M,M_i) through the equivalence add M≃proj E. The H₂-cokernel Y_i represents that simple under Hom(M,−), and its endomorphism ring in H₂ is the division endomorphism ring Δ_i of the simple. In detail, taking H₂-cokernels of lifted finite projective presentations defines a left adjoint to Hom(M,−): mapping the cokernel to any object gives precisely the kernel of the two presentation maps on Hom. Exactness of Hom(M,−) makes the unit an isomorphism, so the left adjoint is fully faithful. The integral Euler tests are therefore

    λ_i([Z]) = Σ_q (−1)^q dim_{Δ_i} Hom_D(Z,Y_i[q]).

They satisfy λ_i([M_j])=δ_ij. Also λ_i([Z])=χ(Z,Y_i)/dim_k Δ_i, so λ_i factors through K₀ modulo the left radical of the Euler form. The tests split the inclusion of the summand classes in this numerical group. [Integral Euler tests over arbitrary fields](2026-12-04-050330-integral-euler-tests-over-arbitrary-fields.md)

For H=coh X on a smooth projective surface, noetherianity and total Hom-finiteness hold. Serre duality identifies the dual of Ext^q(F,G) with Hom(G,F⊗ω_X[2−q]), which vanishes for q>2 and arbitrary coherent sheaves F,G. The left radical equals the usual numerical kernel by Serre duality. This proves the asserted integral numerical independence. The previous [anticanonical-curve argument](2026-12-04-150905-presilting-complexes-over-the-beilinson-algebra.md) treats complexes of arbitrary amplitude on its class of surfaces. [Serre duality for proper Gorenstein schemes](https://stacks.math.columbia.edu/tag/0FY7)

## Full count on a surface with a tilting bundle

Let T be a tilting bundle as above, A=End(T), and let Φ=RHom_X(T,−) use right A-modules. Take one large common ample twist F_i(t) of the summands. The positive cohomology of T^∨⊗F_i(t) vanishes by Serre vanishing, so every Φ(F_i(t)) is an ordinary module. For an ordinary finite A-module N, its inverse image ΨN under the tilting equivalence is represented by a nonpositive complex of bundles in add T: apply the inverse to a projective resolution of N. Ext from an ordinary sheaf to any sheaf is zero above degree two. Successive truncations of this nonpositive complex yield

    Hom_X(F_i(t), ΨN[p]) = 0  for p>2.

Thus every marked module has projective dimension at most two, independently of the global dimension of A. The Euler pairing between A's projectives and simples is diagonal with positive diagonal entries, so finite global dimension identifies its numerical Grothendieck rank with its simple count. At that count the modules form a classical tilting module by the [full-count theorem in projective dimension two](2026-12-04-130806-tilting-at-full-rank-in-projective-dimension-two.md). Transferring generation and undoing the common twist proves the full-count assertion for the original sheaf. For rational surfaces over an algebraically closed field, the tilting bundle and equivalence are given by Hille and Perling, arXiv:1110.5843v1, source lines 451–453, 480–497 and 528–532. [Hille and Perling, Tilting Bundles on Rational Surfaces and Quasi-Hereditary Algebras](https://arxiv.org/abs/1110.5843v1)
