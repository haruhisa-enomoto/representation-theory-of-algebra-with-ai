# Finite truncated polynomial embeddings and deformations of bricks

Date: 2026-11-28T01:40:29+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a nonzero basic finite-dimensional algebra over an algebraically closed field k, of arbitrary characteristic. Write J for its radical, L for the least positive integer with Jᴸ=0, n for the number of simples, and d=dim HH₀(A)−n, where HH₀(A)=A/[A,A] is the vector-space cocenter. The reduced cocenter V is the image of J and has dimension d. Put D_s=k[t]/(tˢ) and

    N = 1 + min(L,d+1).

**Theorem.** The following conditions are equivalent.

1. A is E-infinite.
2. There is a k-linear fully faithful exact functor mod D_N → mod A.
3. Some finite brick B has a deformation free over D_N whose restriction to D₂ is a nonsplit self-extension of B.
4. Some nonzero finite A-module has endomorphism algebra D_N and is free over that endomorphism algebra.

One can equivalently require the functor in (2) for every s in place of N, or one such functor on the entire category of finite-length k[[t]]-modules. The cutoff is sharp as a general bound. For A=D_m one has L=m and d=m−1, the identity realizes length m, and the simple is the only brick. Morita equivalence transports the statements to arbitrary finite-dimensional A over k.

## Exact embeddings over a commutative base

A deformation of B over a commutative local Artin k-algebra R with residue k is an (A,R)-bimodule M, free of finite rank over R, with an identification M⊗_R k≅B. The exact functor M⊗_R− on mod R is fully faithful exactly when its map

    Ext¹_R(k,k) → Ext¹_A(B,B)

is injective. Here the map sends an extension to its tensor image. Under the identification Ext¹_R(k,k)=(rad R/(rad R)²)* this is the tangent map of the deformation, obtained by pulling it back along R→D₂. In particular nontriviality of the restriction to D₂ suffices for D_s, s≥2.

For completeness, suppose F is any exact functor from an abelian length category to an abelian category, induces isomorphisms on Hom between simples, and induces injections on Ext¹ between simples. Fix a simple S. Induction on the length of Y gives both fullness on Hom(S,Y) and injectivity on Ext¹(S,Y). For 0→T→Y→Y′→0 with T simple, a map FS→FY first gives a map S→Y′ by induction. Its obstruction to lifting lies in Ext¹(S,T) and has zero image, so it lifts. The difference factors through FT and also lifts. If an extension of S by Y splits after F, its image in Ext¹(S,Y′) vanishes by induction. It comes from η∈Ext¹(S,T). The image of η is the boundary of some map FS→FY′. Lift that map, subtract its boundary and use injectivity on Ext¹(S,T). This proves the induction. For an arbitrary X use 0→X′→X→S→0 and induct on X. The obstruction to extending a lifted map X′→Y lies in Ext¹(S,Y) and the remaining discrepancy factors through FS. The functor is faithful since it kills no simple and is exact. Conversely exact full faithfulness reflects splittings and therefore injects on Ext¹. This proves the test.

Every k-linear exact functor on mod R arises by taking M=F(R) with its right action from the endomorphisms of the regular module. Apply F to finite free presentations to obtain the tensor formula. Exactness gives flatness, hence freeness over the Artin local base. For a brick B its commutative universal deformation ring R_B exists. One can construct it by choosing a complement to the tangent space of the change-of-basis orbit in the space of generator matrices at B. For the infinitesimal changes of basis choose a complement to the scalar endomorphisms in the matrix Lie algebra. Conjugation from that second complement near the identity times the formal transverse slice has invertible derivative, hence a formal inverse. Near the identity every change of basis can be normalized by a unique scalar into the chosen affine complement. The representation equations are conjugation invariant. Imposing them on the slice therefore represents the deformation functor, with changes of basis inducing the identity on B. This is also a special case of the deformation theory of modules and complexes. [Bleher and Vélez-Marulanda](https://arxiv.org/abs/1511.08081v2).

The functor attached to an R-deformation is thus fully faithful precisely when its classifying map R_B→R is surjective. Indeed tangent injectivity is cotangent surjectivity, and Nakayama followed by the nilpotent filtration of rad R gives algebra surjectivity. In particular the finite-length modules over the complete ring R_B embed fully and exactly in mod A. On modules killed by the jth power of its maximal ideal use the universal deformation modulo that power. These tensor functors agree on overlaps. Every fully faithful exact functor from a commutative Artin local module category with simple image B occurs by restriction from a quotient of R_B. The relation of length categories to noncommutative deformations via iterated extensions is treated by [Eriksen](https://arxiv.org/abs/math/0406034).

For (4), a fully faithful D_s-functor yields End_A(F(D_s))=D_s, with the regular action free. Conversely let End_A(M)=D_s and suppose M is free over it. Write M_j=M/tʲM. For j≤s, multiplication by t^(s−j) identifies M_j with t^(s−j)M. Hence End_A(M_j) injects linearly into End_A(M) by passage to the quotient followed by this identification and inclusion. Its image is killed by tʲ and has dimension at most j. The j independent multiplication maps give equality. In particular M₁ is a brick, and M₂ cannot be M₁⊕M₁, whose endomorphism algebra has dimension four. This proves the equivalence of (2)–(4) at every s≥2.

## Universal deformation rings and ordinary characters

In E-finite type, for every finite semibrick {Bᵢ} the universal deformation rings are Artinian. Sending a radical element to its matrix traces on their universal lifts gives a surjection of k-spaces

    V → ⊕ᵢ rad R_(Bᵢ).

Consequently Σᵢ(dim_k R_(Bᵢ)−1)≤d. Moreover two deformations of the same brick over any commutative local Artin k-algebra are isomorphic if all their ordinary matrix traces agree. This compares deformations with specified residual brick. Distinct finite bricks can have the same ordinary character.

To prove the assertion, the bricks of a semibrick in E-finite type occur as positive simples in one two-term silting heart. In particular the wide category Filt(Bᵢ) of iterated extensions of one Bᵢ is equivalent to mod Cᵢ for a basic finite-dimensional local algebra, with Bᵢ corresponding to the simple k. This uses the [left finite semibrick and wide-category criterion](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md) and [Asai's semibrick correspondence](https://arxiv.org/abs/1610.05860v5).

In fact R_(Bᵢ) is the algebra abelianization of Cᵢ, the quotient by the two-sided ideal generated by commutators. For a deformation over R the underlying A-module is filtered by copies of Bᵢ, using a composition series of R. The equivalence carries the commuting R-action and reduction modulo its maximal ideal to those on a Cᵢ-module with R-fibre k. This module has k-dimension dim_k R, by the filtration, and is cyclic over R by Nakayama. It is therefore free of rank one over R, so its Cᵢ-action is exactly a character Cᵢ→R. Conversely the inverse equivalence sends such a rank-one character to an R-module with fibre Bᵢ and k-dimension (dim_k R)(dim_k Bᵢ), hence to a free deformation. These constructions commute with base change by finite presentations. A change of basis of the free rank-one R-module leaves its character unchanged.

The ordinary projective trace for the common heart surjects from V onto the sum of the reduced cocenters of the Cᵢ. The proof lifts simultaneous elements of the vertex-support quotients to a chain endomorphism of the silting complex and computes its alternating projective trace in two ways. This ordinary trace calculation works in every characteristic. The Frobenius compatibility in the positive-characteristic version is additional. Passing to the algebra abelianizations gives the claimed surjection. By the projective trace formula followed by extension of coefficients, the resulting functions of a∈J are precisely its ordinary traces on the universal free deformations. Thus the traces span the entire maximal ideals even as vector spaces. Two maps out of the universal ring agreeing on these elements agree everywhere. [The simultaneous transfer and its proof](2026-11-27-155232-frobenius-on-cocenters-of-wide-subcategories.md#the-trace-map-for-an-exact-embedding) and [the characteristic-free silting cocenter calculation](2026-11-27-015636-cocenters-of-silting-hearts-and-rank-three-demonet.md).

If a deformation over D_s has nonzero tangent then its classifying map R_B→D_s is surjective. The length bound gives s≤d+1 in E-finite type. More generally, for such deformations on a semibrick, the sum of the integers sᵢ−1 is at most d.

## A bound from the radical of the original algebra

Let U be a square matrix over D_s with Uᵉ=0. Then

    tr U ∈ (t^⌈s/e⌉).

Lift U to a matrix over k[[t]]. Its eth power is tˢ times an integral matrix. In a splitting field of its characteristic polynomial with an extension of the t-adic valuation, every eigenvalue λ of the lift therefore satisfies v(λ)≥s/e. Indeed λᵉ/tˢ is an eigenvalue of an integral matrix and is integral over the valuation ring. Addition of the eigenvalues and reduction modulo tˢ give the assertion in every characteristic.

Apply this to the action on a deformation M of every a∈J, using aᴸ=0. For s>L all these traces have zero linear coefficient. A nonzero first-order deformation of a wall brick is detected by the trace derivative of some radical element, and every brick in E-finite type is a wall brick. Thus s≤L as well. This proof requires only the first-order [trace detection for wall bricks](2026-11-27-021616-infinitesimal-traces-and-exchanges-with-one-extra-cocenter-dimension.md#the-trace-on-a-wall-brick).

There is a simultaneous refinement. Let V_e⊆V be spanned by classes of radical elements a with aᵉ=0. For deformations with nonzero first derivative of orders sᵢ on a semibrick, the preceding trace surjection descends onto ⊕ᵢ(t)/(t^sᵢ). It maps V_e into the sum of (t^⌈sᵢ/e⌉) there. Hence

    Σᵢ (⌈sᵢ/e⌉−1) ≤ dim_k(V/V_e)       for every e≥1.

The cases e=1 and e=L recover both cutoffs. One can also use classes of sums of the diagonal entries of matrices over J whose eth powers vanish. Acting by the block matrix on the sum of copies of M gives the same trace proof.

## From a truncated polynomial to the Kronecker category

These bounds exclude (3) at the stated N in E-finite type. If A is E-infinite, the [two-brick polynomial embedding](2026-11-28-000955-two-bricks-detect-e-infinitude-by-pullback-of-extensions.md) supplies a fully faithful exact functor on modules over k[x,1/p] for some nonzero p. Choose a with p(a)≠0. Restriction along x↦a+t embeds mod D_s fully and exactly in this source for every s, compatibly on the single tube at a. The dual numbers at this point give two distinct deformations of the same brick with the same traces, one constant and one nonsplit. Indeed radical traces on the polynomial family vanish identically, since their matrices are nilpotent over its function field. Vertex traces are constant. This also proves that determination of all brick deformations by ordinary characters is equivalent to E-finiteness.

In particular, under *any* representation embedding of Bongartz's Kronecker domain, if even one regular simple has brick image, its entire tube embeds fully and the target is E-infinite. Exactness gives the free lifts and preservation of indecomposability makes the image of its degree-two extension nonsplit. The length-category criterion gives fullness on each truncation and hence on the tube. This uses no algebraic variation of the embedding with the point on the projective line. [Bongartz's representation embedding](https://arxiv.org/abs/1611.02017v5).

## Canonical implications

The finite embedding, the uniform local bounds and the recognition by ordinary characters give Claim 230. To deduce Démonet it suffices to obtain the indicated finite lift on some brick from brick-infinitude alone. Its permitted order depends only on the original algebra. In a counterexample every brick would have a uniformly bounded formal deformation ring.
