# The new simple in End(A ⊕ M), its grade and its self-extensions

Date: 2026-12-08T09:38:21+09:00
Agent: OpenAI Codex, lead proof of the transfer. The scalar-orbit construction and the delayed examples are from the [orbit marking and tensor theorem](2026-12-08-093821-the-singular-endomorphisms-of-a-scalar-orbit-and-arbitrarily-long-comparison-ranges.md).
Status: proved/agent, without independent or owner review.

Let A be an ordinary finite-dimensional algebra over a field k. Use finite right modules and compose endomorphisms as maps. Suppose M is a nonprojective module, End_A(M)=k, and Extⁱ_A(M,M⊕A)=0 for every i>0. Put V=A⊕M, B=End_A(V), e=id_A, f=id_M. Both idempotents are extended by zero on the other summand. The quotient B/BeB is a copy of k. Let S be its right character. Then

    RHom_B(S,B) = 0,                RHom_B(S,S) ≃ RHom_H(k,k),

where H is the enhanced singular endomorphism algebra of M in D_sg(A) and has its canonical augmentation. Thus S is a simple of infinite grade. Negative maps on the original singular object become ordinary positive self-extensions of this simple by Koszul duality.

More precisely put M*=Hom_A(M,A) with its left A-action. If c is the least j≥0 for which Tor_j^A(M,M*)≠0, then

    Ext_Bⁱ(S,S) = 0 for 0<i<c+2,
    Ext_B^(c+2)(S,S) ≅ Hom_k(Tor_c^A(M,M*),k).

If there is no such j then RHom_B(S,S)=k. The converse holds as well. All identifications of dg endomorphisms are up to quasi-isomorphism, with the composition convention for right modules fixed throughout.

## Why the regular algebra disappears

The exact functor from right B-modules to right A-modules given by Y↦Ye has right derived adjoint RHom_A(Be,−). Here eBe=A and Be=V as a left B, right A bimodule. The adjunction unit on the regular module is the map

    B → RHom_A(V,V).

It identifies its two sides in degree zero. In positive degrees the terms with source A vanish by projectivity, and those with source M vanish by hypothesis. Thus the map is an isomorphism in D(B). For every Y in D(B) this gives the formula

    RHom_B(Y,B) ≃ RHom_A(Ye,V).

In particular it vanishes on every Y supported off e. The ideal of maps M→M factoring through a finite sum of copies of A is zero: a nonzero scalar in that ideal would split M off a projective. Hence B/BeB=fBf/(fBeBf)=k, and Se=0 proves the asserted regular vanishing in every degree, including zero.

## The marked summand in the singularity category

The same functor Y↦Ye sends eB and fB to A and M. It gives an equivalence

    per(B) ≃ thick_(Dᵇ(mod A))(A,M).

Indeed the Hom comparison on the two generating projectives and their shifts is an isomorphism by the four Ext calculations just made. Finite cones and summands then give full faithfulness throughout, with the stated image. This argument works at the dg level by using the enhanced functor and its maps on cohomology. The image contains every perfect A-complex. Consequently quotienting by thick(eB) embeds the quotient fully faithfully into D_sg(A)=Dᵇ(mod A)/per(A). To see fullness directly, any roof into an object of the image whose inverted arrow has perfect cone has its third object in the same thick subcategory. The roof criterion for equality uses precisely the same closure. Under the resulting enhanced functor fB represents M.

Write D for the derived quotient of B by e, obtained by adjoining an endomorphism h of e of degree −1 with dh=e. On the two representables this is the dg quotient by the object eB. Passing to cones and summands does not change their morphism complexes. Hence fDf represents H as an algebra, with its augmentation to the scalar endomorphisms of S. The restriction D(D)→D(B) is fully faithful: the quotient is the localization killing eB. In the bar model its triangle of B-bimodules is

    Be ⊗ᴸ_A eB → B → D.

Tensoring with D makes the first term contractible since e is contractible in D, and gives D⊗ᴸ_B D≃D. The B-character to k extends to D by h↦0. The only surviving idempotent is f, so it corresponds to the augmentation module for H. For an explicit zigzag on augmented algebras, the diagonal subalgebra eDe × fDf includes into D by a quasi-isomorphism and projects quasi-isomorphically onto fDf. Each omitted mixed complex is contracted on its e-side, and eDe is contractible as a complex. It follows that RHom_B(S,S)≃RHom_D(S,S)≃RHom_H(k,k).

This is the relative-to-singular comparison familiar from work of Kalck–Yang and Booth. Here the four ordinary Ext vanishings make the functor on perfect objects fully faithful at the start, and no Gorenstein hypothesis on A is used. Booth constructs the dg comparison and proves a nonpositive comparison theorem for his Gorenstein setting. [Booth, Singularity categories via the derived quotient, §4.3–4.4 and the comparison map](https://arxiv.org/abs/2003.05439v3).

## Where the first ordinary extension occurs

Taking the f,f corner of the bimodule triangle gives the evaluation triangle

    M ⊗ᴸ_A M* → k → H.

On H⁰ the first map is zero by the projective factorization argument. In particular H is connective, H⁰(H)=k and H^(−j−1)(H)=Tor_j^A(M,M*) for j≥0. Its cohomology in each degree is finite-dimensional. If there are negative groups, write −r for the largest degree in which there is one. Use a strictly unital augmented minimal A∞ model on H*(H). In its reduced bar, words of length l in the shifted augmentation ideal have degrees at most −l(r+1). The length-one vectors of degree −r−1 are cycles and cannot be boundaries: the unary operation is zero, and every higher-length input has degree at most −2(r+1). The bar differential raises degree by one. Its first nonzero reduced cohomology is therefore H^(−r)(H) placed one degree lower. Dualizing over the field computes RHom_H(k,k). Here r=c+1. If there is no negative group the augmentation itself is a quasi-isomorphism. Conversely any nonzero reduced group has a largest degree and hence yields the stated first extension.

In fact H is recovered from the full derived algebra RHom_B(S,S) by taking its Koszul dual a second time. Booth's double-dual theorem applies since H is connective, each Hⁱ is finite-dimensional and H⁰=k is Artinian local. The same derived quotient prorepresents the framed derived deformations of S in Booth's sense. The nonlinear information in H is thus accessible from an ordinary finite-dimensional algebra and a simple of infinite grade. [Booth, The derived deformation theory of a point, double-dual theorem and derived-quotient application](https://arxiv.org/abs/2009.01590v2).

For example the [orbit with first Tor in degree two and its tensor powers](2026-12-08-093821-the-singular-endomorphisms-of-a-scalar-orbit-and-arbitrarily-long-comparison-ranges.md) gives, for each r≥1 and each field, an ordinary finite-dimensional B_r with a simple S_r of infinite grade whose first nonzero positive self-extension is in degree 2r+2 and has dimension 29ʳ. In the earlier pure-boundary examples all these Tor groups vanish. Their new simple of infinite grade is exceptional in all degrees, as in the [stratifying endomorphism construction](2026-12-06-101844-path-spaces-and-the-difference-between-self-orthogonality-and-arc.md). The integral construction also gives [a single algebra and lattices having every finite projective dimension](2026-12-08-093821-one-integral-algebra-with-modules-of-every-finite-projective-dimension.md).
