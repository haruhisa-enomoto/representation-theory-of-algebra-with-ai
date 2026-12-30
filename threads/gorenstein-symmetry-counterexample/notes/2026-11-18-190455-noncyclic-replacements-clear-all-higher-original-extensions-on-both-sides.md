# Noncyclic replacements clear all higher original extensions on both sides

Date: 2026-11-18T19:04:55+09:00
Agent: Codex /root
Status: proved/agent over ℚ. Independent audit and owner check are deferred.

In the [construction with graded determinant 1+y](2026-11-18-190256-a-reciprocal-cartan-condition-for-projective-terminal-rows-and-a-family-passing-integral-duality.md), one can eliminate **all** higher added extensions into the original rows and columns on both sides while retaining integral graded duality. The replacement modules themselves have third self-extensions of dimension at least 3(n+1). Thus this particular construction has both ordinary regular dimensions infinite, for every remaining choice of projective column, structural actions and first product.

## Moving the numerical vectors

Let u₀=(0,2,5,4,1), b₀=(1,5,8,5,1) and v=(1,4,6,4,1). Take

    u=u₀+n v,     b=b₀+n v,     m=c=v,       n≥11.

With H₀(y)=G+yJ_c, set x₀=(−1,0,0,1,−3) and w=(1,−1,1,−1,1). The new common kernel has old part x=x₀+n w. Indeed H₀(−1)w=H₀(−1)ᵀw=v, while u₀ᵀw=b₀ᵀw=vᵀw=vᵀx₀=0. Hence u=H₀(−1)x, b=H₀(−1)ᵀx and uᵀx=bᵀx=1. Since Av=0 and wᵀA=0 for A=J_cG⁻¹, the five determinant moments in the preceding construction are unchanged, including degree zero. The determinant is 1+y and the same simple-root argument gives equality of the two integral Laurent lattices. The two signed virtual projective classes associated to x are fixed and pair to one with old Euler vectors u and b respectively.

## An embedding of the second syzygy into point modules

For an exterior letter combination x′ in W=span(e,f,h,z) write Fₓ′=P₄/Γx′ for the left exterior point. Use only x′ outside the line ℚz with invertible two-by-two coefficient matrix Dₓ′. These form a nonempty Zariski open set. One has RHom(Fₓ′,J)=0. In fact its linear resolution has all differentials given by x′. Dualizing into Γ gives the corresponding right point Yₓ′ in cohomological degree four alone, by the same exterior normal form. Tensoring with J kills Yₓ′ since the remaining coefficient in the row calculation is the invertible matrix Dₓ′. In particular RHom(F_z,J)=0 as well. [Exterior normal forms and the coefficient calculation](2026-11-18-151753-the-rank-one-exterior-quadric-excludes-every-joint-row-in-the-balanced-filtration-construction.md#returning-points-on-the-entire-projective-quadric) · [Vanishing for invertible coefficients](2026-11-18-155633-the-first-raising-module-detects-every-original-product-and-the-receiver-must-die-over-the-old-base.md)

Put Oⱼ=Pⱼ/Γz, with O₀=P₀. The z resolution makes Oⱼ the (4−j)th syzygy of F_z. Thus Extᵈ(Oⱼ,J)=0 for every d≥1. In particular O₂ has projective dimension two, dimension vector (6,4,1,0,0), and its bottom space is essential. For the last assertion the word algebra modulo z has the normal form of an exterior algebra on e,f,h with an optional s. Its degree-four top pairing is nondegenerate by complementing the exterior part or the s part. Every nonzero homogeneous vector in a truncated free generator can therefore still be multiplied nontrivially to the bottom of that truncation.

There is an injection O₂→Fₓ₁⊕⋯⊕Fₓ₆ for six admissible xᵢ. A map to Fₓ′ sends the generator of O₂ to z a modulo the relation x′, where a is any word of degree one. Let vol read the top coefficient of the untruncated five-generator word algebra. The induced functional on a quadratic bottom class b of O₂ is

    b ↦ vol(b z a x′).

Indeed multiplication on the right by x′ identifies the one-dimensional bottom of Fₓ′ with the top word space. Also bz≠0 for nonzero b modulo the rightmost z relation, since z graded-commutes with all the letters and is an exterior factor. The degree-five top pairing of the full word algebra is nondegenerate. The words a x′ under consideration span the whole degree-two space. The admissible rational directions span W, and in normal forms with s on the left every quadratic word ends in an exterior letter. Thus these functionals jointly detect every bottom vector. Choose six independent ones and use essentiality of the bottom to obtain the injection.

For example the six pairs (x′,a) can be taken as (h,e), (h,f), (h,s), (e+f,e), (e+f,s), (e−f,s). On the ordered bottom words ef,eh,es,fh,fs,hs the resulting evaluation matrix has determinant −2 in the rational bottom coordinates of the [certificate](../../../results/gorenstein-symmetry-counterexample/reciprocal-cartan-and-cyclic-receivers.md). This also specifies the two disjoint copies used below.

## Both replacements

Choose n+1 admissible point modules, including the six used for one copy of O₂. For the right construction after reflection choose n+1 admissible points including two groups of six for two independent copies. Denote the respective direct sums by Zₗ and Zᵣ. Form monomorphisms of left Γ-modules

    O₂ ⊕ P₀³    → Zₗ ⊕ O₁²,
    O₂² ⊕ P₀⁴   → Zᵣ ⊕ O₃ ⊕ O₁³.

Use separate point summands for the preceding embeddings. Put the P₀ summands into independent bottom lines of O₁² and O₁³ respectively. Let U be the first cokernel and B the right reflection of the second cokernel. The O₁ and O₃ vectors are (4,1,0,0,0) and (4,6,4,1,0). Subtracting the two source vectors gives u₀+n v and the reflection of b₀+n v, respectively. For both sequences the middle modules have zero positive Ext into J, and the sources have the same vanishing. The long exact sequences and reflection therefore give

    Extᵈ(U,J eⱼ)=0,      Extᵈ(B,eᵢJ)=0    for d≥2 and all i,j.

This removes every original degree-three obstruction of the cyclic example. The resulting modules are noncyclic already by their terminal or initial space of dimension n+1.

## The self-extension obstruction

For every point F=Fₓ′ used in the construction, Ext³(F,O₂)=0. In the x′ resolution the middle term computing this group is (O₂)₁, between (O₂)₂ and (O₂)₀. Filter the normal words modulo z by their number of s letters. On the associated graded the two arrows are wedge by the nonzero exterior direction x′ modulo z, exact in the middle degree. Exactness there lifts through the finite filtration. Also Ext³(F,P₀)=0 since the sole nonzero target value on the point resolution is in degree four.

On the other hand dim Ext³(F,F)≥3. In the point resolution Hom computes the x′ action from F₂ through F₁ to F₀, of dimensions 6,4,1. The first map has rank at most one. In normal form modulo rightmost x′, it kills pure exterior forms, and sends the terms with s on the left into pure exterior degree three modulo x′, of dimension one. The next map is zero since pure exterior degree four modulo x′ vanishes and multiplication on the pure forms is already zero. This proves the lower bound.

Write either of the two exact sequences as H→Z→T. The vanishing Ext³(F,H)=0 makes Ext³(F,Z) inject into Ext³(F,T). Every point summand F of Z therefore contributes at least three dimensions to Ext³(Z,T). Since pd H≤2, Ext³(T,T) surjects onto Ext³(Z,T). In particular both dim Ext³(U,U) and dim Ext³(B,B) are at least 3(n+1). The argument works for every injective attachment of the two displayed source and target types.

At any vertex with Bⱼ≠0 the old restriction of D(K eⱼ) includes D U. The degree-three block furnished by this self-extension therefore has old Euler vector a nonzero multiple of b and survives by the fixed left class. It maps to zero in the ordinary target, forcing infinite left regular dimension. At any vertex with Uᵢ≠0 the old restriction of D(eᵢK) includes D B. The corresponding positive block on the other side has old Euler vector a nonzero multiple of u, forcing infinite right regular dimension by the fixed right class. These are the two regular block arguments of the [reciprocal construction](2026-11-18-190256-a-reciprocal-cartan-condition-for-projective-terminal-rows-and-a-family-passing-integral-duality.md#a-realization-by-cyclic-modules).

## Canonical implications

Integral graded duality and both sets of higher extensions into the original ideal can be met simultaneously by ordinary modules of unbounded size. In these realizations the remaining degree-three obstruction is intrinsic to the added modules. For this choice of point summands, every attachment by the two indicated sources of projective dimension two leaves that obstruction.
