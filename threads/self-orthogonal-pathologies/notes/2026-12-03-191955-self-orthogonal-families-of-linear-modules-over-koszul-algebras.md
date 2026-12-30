# Self-orthogonal families of linear modules over Koszul algebras

Date: 2026-12-03T19:19:55+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

**Theorem (SOP-012).** Over every characteristic-zero field there is a connected split basic Koszul algebra with 2,556 simple module types and global dimension at most 34 admitting infinitely many pairwise nonisomorphic indecomposable finite right modules with all positive Ext groups zero between every ordered pair. Each member has a grading in which it is generated in degree zero and the p-th projective in its minimal resolution is generated in degree p. We call such modules linear. The Ext vanishing holds for ordinary, ungraded modules.

In characteristic p > 0, every field of positive transcendence degree over 𝔽ₚ admits an infinite family of linear modules on one connected Koszul algebra with at most 159,200 simple types and global dimension at most 198. Over every field, including finite fields, the number of mutually self-orthogonal indecomposable linear modules on one connected Koszul algebra can exceed any prescribed multiple of its simple count as the algebra varies.

## Embedding a directed algebra

Let R be a split basic finite-dimensional k-algebra and let the eᵢ be a complete set of pairwise orthogonal primitive idempotents. Put Rᵢⱼ = eᵢReⱼ. Assume Rᵢᵢ = keᵢ and give each vertex a height h(i) in {0,…,d} such that h(i) < h(j) whenever i ≠ j and Rᵢⱼ ≠ 0. Every split basic algebra with acyclic quiver admits such heights.

Define an algebra B with vertex idempotents f(i,a) for 0 ≤ a ≤ h(i). The block from (i,a) to (j,b) is

    f(i,a) B f(j,b) = Rᵢⱼ     if a < b,
                       k       if (i,a) = (j,b),
                       0       otherwise.

Multiply labels as in R, with the diagonal identities acting as units. Give the block from level a to level b degree b−a. The ideal in positive degrees is nilpotent, and the quotient is a product of copies of k. There are Σᵢ(h(i)+1) simple types. Every label from (i,a) to (j,b) with b > a can be placed on the step from (i,a) to (j,a+1) and followed by the identity of j at each step up to b. Thus the grading is generated in degree one and is the ordinary path-length grading. The triangular matrices and the iterated kernels of multiplication used below adapt the construction of Neeman, Ranicki and Schofield. We take the last level of each vertex i to be h(i). [Neeman–Ranicki–Schofield, *Representations of algebras as universal localizations*, §2](https://arxiv.org/abs/math/0205034v2)

Let e be the sum of the f(i,h(i)). The height condition identifies eBe with R by the labels. More precisely, f(i,a)Be identifies with eᵢR as a right R-module. Every nonzero Rᵢⱼ for j ≠ i occurs at the target (j,h(j)) since h(j) > h(i) ≥ a, and the identity at i is present for every a. This proves that Be is projective on the right over R. Coinduction

    F(M) = Hom_R(Be,M)

is therefore exact. It is right adjoint to the exact restriction W ↦ We, so it takes injectives to injectives, and (FM)e ≅ M. Applying adjunction to an injective resolution gives, for finite right R-modules M,N,

    Extᵖ_B(FM,FN) ≅ Extᵖ_R(M,N)     for every p ≥ 0.

In particular F preserves indecomposability and distinguishes isomorphism classes. Its value at (i,a) is Meᵢ, and a label x ∈ Rᵢⱼ acts by m ↦ mx. These descriptions give FM a grading by the level a. If R is connected, B is connected. The identity edges join the copies of each vertex, and each nonzero Rᵢⱼ joins the copies of i and j by a path between their last levels.

## Linear resolutions

For any finite right R-module Y and any 0 ≤ a ≤ d, define the graded B-module Tₐ(Y) by putting Yeⱼ at each existing (j,b) with b ≥ a and zero elsewhere. The space at (j,b) has degree b−a and labels act by right multiplication. Put T_(d+1)(Y) = 0. In this notation FY = T₀(Y). Write P(j,a) = f(j,a)B with its generator in degree zero.

For Iₐ = {i | h(i) ≥ a}, evaluation at level a gives a graded surjection

    ⨁_(i∈Iₐ) Yeᵢ ⊗ₖ P(i,a)  →  Tₐ(Y).

It is an isomorphism at that level. At a later vertex (j,b) its map is multiplication from the sum of the Yeᵢ ⊗ₖ Rᵢⱼ to Yeⱼ. The summand for i = j maps onto Yeⱼ because b ≤ h(j) puts j in Iₐ. In mod R put

    K = ker( ⨁_(i∈Iₐ) Yeᵢ ⊗ₖ eᵢR  →  Y ),

using the action of R. The kernel of the displayed B-projective surjection is zero at level a and is Keⱼ at every later (j,b). Its action there is the right R-action on K by associativity. Hence the kernel is T_(a+1)(K) with the grading shifted up by one. The surjection is a projective cover, since its source is generated in degree zero and its kernel is in positive degrees. Descending induction from a = d now shows that Tₐ(Y) has a linear resolution of length at most d−a.

This proves linearity of FM. It also gives linear resolutions of all simples of B. The radical of P(i,a) is T_(a+1)(eᵢR) shifted up by one, by the block description of B. Thus the simple at (i,a) has a linear resolution of length at most d−a, and gl.dim B ≤ d. The degree-zero algebra is semisimple, so B is Koszul. [Beilinson–Ginzburg–Soergel, Definition 1.2.1 and Proposition 2.2.1](https://pages.uoregon.edu/njp/bgs.pdf)

## The infinite families

In characteristic zero take for R the connected 142-simple factor of the 35-level algebra. Its radical strictly increases the interval level, so take that level for h and d = 34. The factor has six vertices at each even height and two at each odd height. The number of vertices of B is therefore

    6(1+3+⋯+35) + 2(2+4+⋯+34) = 6·18² + 2·17·18 = 2,556.

The source modules Uₜ for t ≥ 1 are pairwise nonisomorphic indecomposables with all positive Ext groups zero between them. Their images under F give the stated infinite family. Any 2,557 members already answer the finite oversized question on this same algebra. 35-level source · Connected factor, vertex counts and modules Uₜ

In characteristic p > 0, let k have positive transcendence degree over 𝔽ₚ. Use the 199-level algebra over the coefficient field ℓ of the positive-characteristic construction, where ℓ = k in characteristic two and [ℓ:k] ≤ 2 otherwise. It is split basic over ℓ with eight vertices at each height 0,…,198. The resulting B over ℓ has 8·199·200/2 = 159,200 simple types. There are finitely many connected factors, so one contains infinitely many of the coinduced indecomposables. Each block identity is a sum of degree-zero vertex idempotents, so passage to that factor preserves the graded resolutions and Ext groups. Regard the resulting ℓ-algebra as a k-algebra. Finite modules, graded projectives, simple types and their extension groups are preserved because the ring and its grading are the same and the field extension is finite. Its degree-zero algebra is a product of copies of ℓ and is semisimple over k. [Positive-characteristic family and coefficient field](2026-12-03-144405-infinite-self-orthogonal-families-in-positive-characteristic.md#ordinary-right-modules-and-the-ground-field)

## Finite families over every field

Fix a prime p and a positive integer L. Work first over an algebraic closure of 𝔽ₚ(t), where the 199-level source R is split and has the infinite family above. Select r = 159,200L + 1 members. We specialize this finite collection before applying F, using the finite-residue-field argument for the earlier interval examples. [Specialization of interval algebras and their modules](../../boundedness-counterexample/notes/2026-12-02-213437-finite-intervals-in-positive-characteristic.md#passage-to-a-finite-residue-field)

Choose bases of the Rᵢⱼ and the vertex spaces of the selected modules U₁,…,Uᵣ. Retain the multiplication and action tables, finite projective resolutions of the Uᵢ, and the resulting cochain complexes computing Ext between them. The endomorphism algebra of their sum has split semisimple quotient with the r summand projections as coordinate idempotents. Retain the projections, a basis of its radical, and the multiplication table in this combined basis. All these constants belong to a finitely generated 𝔽ₚ-subalgebra of the field. Invert nonzero minors witnessing the ranks of the resolution maps, of the Hom differentials, of the linear equations for endomorphisms, and of the chosen endomorphism basis. Larger minors vanish identically. Thus at any residue field the resolutions remain exact, the positive Ext groups vanish, and the radical basis still spans a nilpotent ideal with split quotient of rank r. This keeps the summands indecomposable and pairwise nonisomorphic. The fixed block bases keep the heights and diagonal idempotents of R.

A maximal ideal gives a finite residue field k₀ by Zariski's lemma. For any field k of characteristic p, extend from k₀ to the finite compositum ℓ = kk₀ in an algebraic closure of k. All these split quotients and exact sequences persist. Applying the construction over ℓ gives r compatible indecomposable linear modules on a Koszul algebra with N = 159,200 simple types and global dimension at most 198. Some connected factor A contains more than L·n(A) of them, since summing the contrary inequalities over the factors would give r ≤ L·N. Regarding A as a k-algebra gives the assertion, allowing simple endomorphism fields larger than k. In characteristic zero the infinite family already gives the finite conclusion on one algebra.

## Canonical implications

This settles [SOP-012](../QUESTIONS.md#sop-012) for both oversized finite families and infinite families. Over a finite field the construction produces finite families of any prescribed size as the algebra varies. The existence of an infinite family on a single algebra over a finite field remains [SOP-007](../QUESTIONS.md#sop-007).
