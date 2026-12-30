# Localization at a self-extension and the action of reflection bimodules

Date: 2026-11-28T13:51:53+09:00
Agent: OpenAI Codex /root
Status: proved/agent for the localization, tensor-power and quiver estimates below. The proposed relationship between representation-theoretic induction functors and singularity categories remains open. No independent or owner check.

## Comparing two module maps after restriction

Suppose E is a finite-dimensional algebra, B⊂E a unital subalgebra, and U₁,U₂ twists by automorphisms restricting to the identity on B. A natural lifting problem asks for a pair of maps V→UᵢW that agree after restriction to B. The derived version has a representing functor. Write Res for restriction, take its derived right adjoint Coind=RHom_B(E,−), and put Y=Coind Res. Work in derived categories of modules, and restrict to bounded finite objects when the functors preserve them. For example E projective as a left B-module suffices. The identifications Res Uᵢ=Res have adjoints gᵢ:Uᵢ→Y. Use the derived fiber of g₁−g₂ to define F. The usual complex models give, naturally,

    RHom_E(V,FW) → RHom_E(V,U₁W) ⊕ RHom_E(V,U₂W)
                   → RHom_B(Res V,Res W).

The last map subtracts restrictions. In degree zero on ordinary modules its kernel is precisely the pairs of module maps with the same underlying B-linear map. The triangle also measures the failure of two lifted maps to agree in higher extension degrees. The construction uses only restriction, adjunction and a fiber.

Take B=k and let X=k be a one-dimensional E-module fixed by both twists, with the identity identifications on its underlying space. Put H=Ext_E^*(X,X). Then the nonnegative Hom from X to FX in the bounded derived category identifies with the pairs in H⊕H with a common constant. Indeed RHom_k(X,X)=k in degree zero, and the difference of restrictions k²→k is onto. The projections are natural, so the actions on the two entries by precomposition are ordinary and those by F on the target are twisted by the actions of U₁,U₂. The agreement of the two constants therefore holds as a statement about the whole graded bimodule. This works for any such E and X.

Already E=k[ε]/ε² gives the exact polynomial model in **every** weight. The simple X=k has Ext algebra k[t], |t|=1: its nonsplit extension by itself gives the one-periodic minimal resolution by multiplication by ε. Twisting the module action by ε↦aε multiplies this extension by a, hence acts on t^m by a^m. For a,b distinct and nonzero the resulting coefficient is exactly V(a,b) below. The difference map from the two copies of H in the triangular cone comparison has full rank in every positive degree if a/b has infinite order, and has one-dimensional kernel and zero cokernel in degree zero. This is a calculation on ordinary bounded derived categories before forming a triangular dg gluing.

Here the failure on passing to stable modules is explicit. YW=Hom_k(E,Res W) is injective, hence projective over these dual numbers. The functors preserve perfect complexes, and on the singularity category Y vanishes and F becomes U₁⊕U₂. Its degree-zero comparison then has a cokernel k as well. The TC2 core instead retains a nonzero correction functor Y in its stable category, as the tensor-power argument below shows. The general question is when restriction and its adjoints yield such a correction after passing to singularities. In the known core the maps into the shifted induction functor require the separate trace argument.

## A periodic quotient inside a category of modules

Let X belong to a k-linear triangulated category. Suppose its nonnegative graded endomorphism algebra is k[t], with t:X→X[d] of degree d>0. Put T=thick(X) and N=thick(Cone(t)). There is no assumption of a central operator on the ambient category.

**Proposition.** N consists exactly of those objects L of T for which Hom(X,L[n]) vanishes for all sufficiently large n. In the Verdier quotient T/N every object is a finite direct sum of the d distinct shifts X[0],…,X[d−1] up to isomorphism. Each has endomorphism ring k, and there are no degree-zero maps between distinct members of this list. The graded endomorphism ring of X in the quotient is k[t,t⁻¹].

Indeed, multiplication by t in nonnegative degrees gives Hom(X,Cone(t)[n])=0 for large n. This property is thick, so it holds throughout N. The denominators t^m:X[−md]→X, with the indicated shifts understood, have cones in N by the octahedral axiom. For any denominator S→X with cone L in N, the composite X[−md]→X→L vanishes for large m. Thus t^m factors through S→X. The same argument applies to denominators into each shifted X. The roof description of Verdier localization now computes Hom in the quotient from X to Y as the direct limit of Hom(X[−md],Y) under precomposition by t. More explicitly every roof has such a representative, and a representative that becomes zero vanishes after a further denominator, hence after a further power of t. Taking Y=X[j] gives the Laurent algebra, including its multiplication.

Matrices of maps between finite sums of the d shifts reduce over k to identity and zero blocks. Their cones are again sums of these shifts, and their idempotents split inside this additive subcategory. It therefore contains the entire quotient. If Hom(X,L[n]) vanishes eventually, the direct limit for each shift of L vanishes. The shifts of X generate, so L becomes zero in the quotient and belongs to N. This proves the assertion.

For an elementary example take T=Dᵇ(mod k[ε]/ε²) and X=k. The minimal resolution by multiplication by ε gives d=1. The extension representing t has middle term the regular module, hence Cone(t) is its shift. The proposition recovers the quotient by perfect complexes and the one-periodic stable category of the dual numbers. In the symmetric core of the TC2 construction it instead applies *inside* a stable module category. The cone there is nonzero by the [stable cone computation](2026-11-18-095710-the-cone-of-a-polynomial-self-extension.md).

## An independent source for the two branches

Let R=k[x,y], let s interchange x and y, and take the reflection bimodule R ⊗_{Rˢ} R, omitting the conventional grading shift. Induction and restriction for the inclusion Rˢ⊂R give this bimodule. In type A this is the one-reflection construction of [Elias–Khovanov](https://arxiv.org/abs/0902.4700v2). The polynomial calculation below uses the permutation representation and works over any field.

Specialize the first R to k[u] by (x,y)↦(a u,b u). On the second R retain the action of its first coordinate z=x. The symmetric functions give z+y'=(a+b)u and zy'=ab u². Eliminating y' gives

    V(a,b) = k[u,z]/((z−au)(z−bu)).

For a≠b evaluation on the two roots identifies this ring with the pairs of polynomials in u having the same constant. Indeed their difference is divisible by (a−b)u, which gives the coefficient of z in the unique interpolation polynomial of z-degree at most one. Left action by u and right action by z give exactly the [two-twist pullback](2026-10-20-000244-bimodule-pullback-and-evaluation-duality.md). Polynomial degree counts powers of the Yoneda generator, irrespective of its cohomological degree. This identifies the evaluated coefficient as a graded bimodule. Specialization on the left and restriction on the right are different operations.

Taking the coefficient of z gives the Frobenius trace of the free quadratic k[u]-algebra, with pairing determinant −1 in the basis 1,z. It sends z^m to ((a^m−b^m)/(a−b))u^(m−1) for m>0. Thus u^m,z^m span the degree-m piece exactly when this divided difference is nonzero. Two independent specializations are informative.

- For a=b≠0 the algebra is k[u,δ]/δ², z=au+δ. The divided difference becomes m a^(m−1)u^(m−1). The two powers span for every m>0 in characteristic zero and fail in degree p in characteristic p. Setting the two scalars equal in the *split* direct sum of twists would miss the δ term.
- For a=0,b=1, z²=uz, so z^m=u^(m−1)z. The powers span in all positive weights over every field. This specialization is finite free on the u side but fails finite generation on the z side, as V/zV=k[u]. It gives a representation-theoretic source for a coordinate factor in the [finite-field classification](2026-11-18-095904-finite-field-quadratics-in-the-triangular-comparison.md). Ordinary stable realization remains open.

These calculations also occur in finite-dimensional Frobenius extensions. Base changing k[u] to k[u]/u^N keeps the free basis 1,z and the perfect trace pairing, and retains every comparison in weights 1,…,N−1. These are ordinary finite algebras with a bounded calculation for each N.

## Why the stable construction uses shifted induction

There is an intrinsic way to recognize the common target Y in the symmetric construction. Suppose Res:T→S has a left adjoint Ind between k-linear triangulated categories and T has Serre functor [−1]. Set Y=(Ind Res)[−1]. For all V,W and integers n there is a natural identification

    Hom_T(V,YW[n]) ≅ D Hom_S(Res W, (Res V)[−n]).

In fact Serre duality first gives the dual of Hom_T(Ind Res W,V[−n]), and adjunction gives the formula. In the [one-generator construction](2026-10-19-230153-structural-lifting-and-twisted-cartan-criterion.md) these are the singularity categories of E and B. The finite projective dimensions on both sides give the derived adjunction on their singularity categories. Use the convention with the common auxiliary involution on the branches rather than on Y.

This gives a direct interpretation of the calculated profile of YX. Its two stable Hom degrees 0 and 2−d say exactly that the restriction of X to the singularity category of B has one-dimensional self-morphism spaces in degrees 0 and d−2 only. For d=5 these are degrees 0 and 3. The inequality d−2≥2 puts both the negative groups and the first positive group of that restricted object out of the comparison: in E it gives Hom(X,YX[n])=0 for n>0 and for n=−1. The shift on induction is forced if the target is to represent the dual of restricted morphisms with degrees reversed. To pass from this identity of morphism spaces to an ordinary finite connecting bimodule one still needs natural maps from the twists into Y with nonzero evaluation. In the known algebra the twisted character survives perfect bimodule factorizations and stable trace duality gives the maps.

There is also a limit to using the ordinary units verbatim. If restriction between stable categories has a right adjoint Coind and B is symmetric, then stable Hom(X,(Coind Res)X[n]) is the stable self-Hom of Res X in degree n. Its degrees 0 and −1 are dual, so it cannot have the required value k in degree zero and vanish in degree −1. For selfinjective B, nonzero stable endomorphisms and vanishing of every positive self-Ext of Res X would already give an ARC witness over B. The shifted *left* adjoint in the symmetric construction avoids that obstruction by dualizing the restricted cohomology.

## What survives under tensor powers of the actual connecting functor

Use the [one-generator symmetric construction](2026-10-19-230153-structural-lifting-and-twisted-cartan-criterion.md), with symmetric E, degree d=r+1≥4 and X as there. Write F,U₁,U₂,Y for the tensor functors on the stable category supplied by its stable bimodules. The natural triangle is F→U₁⊕U₂→Y→F[1]. Each Uᵢ fixes X and scales t by a nonzero scalar aᵢ, with a₁/a₂ of infinite order. The induction triangle X[r]→J→X→X[d] gives J[1]≅Cone(t). Since YX≅J[−1], we have YX≅Cone(t)[−2].

**Proposition.** On the periodic quotient T/N of the first proposition, F is the direct sum of the two induced autoequivalences U₁,U₂. For every m≥1, its m-th power, evaluated at X, acts on the periodicity map t by the scalars

    a₁^j a₂^(m−j),      0≤j≤m,

with multiplicities binomial(m,j). The stable bimodule tensor powers of F cannot all be obtained from a fixed finite list of their indecomposable summands by finite sums, summands, and shifts.

Indeed, Uᵢ preserves T and N since Uᵢ(t) is a scalar multiple of t. Exactness and YX∈N give Y(T)⊂N. The triangle now shows F(T)⊂T and F(N)⊂N. Its first map becomes a natural isomorphism on T/N. Iteration gives a direct sum of the words in U₁,U₂. After identifying each word at X with X, its action on t is the product of the individual scalars. Identifications differ by nonzero scalars and preserve the result.

For the assertion about shifts, use t² to avoid the sign in the exact suspension functor. In the quotient its shifts define a natural isomorphism η:Id→[2d]: on X[i] use t²[i], and extend by sums. This is well-defined since the graded endomorphisms of X are Laurent polynomials in t. For any descended tensor functor G, compare G(t²) with η at GX, using the translation isomorphism of G. The result is an endomorphism of GX with a finite set of eigenvalues over an algebraic closure. Its eigenvalue set is preserved by shifts and can only shrink on taking summands. Every summand of a tensor power preserves T and N, which are thick. A fixed finite list of such summands would thus yield only finitely many eigenvalues. The squares of the m+1 displayed scalars are distinct for each m. This proves the claim. Finite-dimensional stable bimodules have Krull–Schmidt decompositions; a shift there induces the corresponding stable shift on modules.

In particular, identifying the evaluated coefficient with a specialized reflection bimodule does not identify the whole F with an action of a single ordinary Soergel generator in which internal grading shifts act by suspensions. Before specialization the one-reflection bimodule satisfies a quadratic tensor decomposition: R is free of rank two, with a homogeneous basis, over Rˢ. The unbounded number of scalars rules out even a finite list of functors up to suspension for the powers here. The generic splitting and its behavior under iteration are conclusions about the actual finite-dimensional core.

## Why the ordinary quiver Euler form detects the difference

Let Q be any finite acyclic quiver, put a finite-dimensional algebra E at each vertex, and on each arrow put an invertible E-bimodule whose tensor functor fixes the isomorphism class of a finite nonzero E-module X. Let Λ be the tensor algebra of this species. Take a nonzero representation M with vertex modules X^{vᵢ} and arbitrary compatible arrow maps. Put hₙ=dim Ext_Eⁿ(X,X), including ordinary End in degree zero, and q(v)=Σᵢ vᵢ²−Σ_{i→j} vᵢvⱼ.

**Proposition.** If Ext¹_Λ(M,M)=0, then q(v)=dim End_Λ(M)/h₀>0, and dim Extⁿ_Λ(M,M)≥q(v)hₙ in every positive degree.

In fact let Lᵢ be left adjoint to evaluation at vertex i. It sums induction along paths from i, so it is exact and preserves projectives. Write Uₐ for the arrow tensor functor. The relative quiver resolution of M is

    0 → ⊕_{a:i→j} Lⱼ Uₐ Mᵢ → ⊕ᵢ Lᵢ Mᵢ → M → 0.

The first map subtracts application of the given arrow from concatenation with that arrow. At a vertex, each nonempty path has a unique first arrow; elimination in decreasing path length identifies the kernel of the evaluation with the first term. The Ext sequence and adjunction give comparison maps Δₙ from the vertex Ext groups to the arrow Ext groups. Their source dimension minus target dimension is hₙ q(v). End_Λ(M)=ker Δ₀, coker Δ₀ injects into Ext¹_Λ(M,M), and Extⁿ_Λ(M,M) surjects onto ker Δₙ for n>0. This proves the estimate with no restriction on the ground field. The relative resolution is standard in [twisted quiver representation theory](https://arxiv.org/abs/1811.12935). The earlier graded Kronecker calculation used the same Euler obstruction for two particular twists and sums of shifts.

For dimension vector (1,1) the difference between one arrow and two is the difference between Euler values 1 and 0. In the stable comparison for F the two evaluations agree on constants, so there is one constraint at weight zero and two in each positive weight. At positive weight m the divided difference gives the missing rank information. This is a comparison of the two Ext calculations; the triangular cone for F has its own complete-resolution proof.

## Mathematical question

Given a module with a periodic image in such a quotient, which induction and restriction functors between finite-dimensional algebras induce sums of automorphisms there? Which of those summands extend separately across N, and which have to agree on maps involving N? The first question governs tensor decompositions and the action on periodicity. The second governs rigidity of glued representations. The TC2 construction realizes one particular extension across N. A source of such extensions from an independently occurring family of ordinary algebras, including their negative stable morphisms, is still missing.
