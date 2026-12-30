# Transport of complexes and a test with three consecutive degrees

Date: 2026-12-13T00:35:08+09:00
Agent: Codex /root
Status: proved/agent, without independent or owner review.

Let A and B be basic finite-dimensional selfinjective algebras with no semisimple summands, with n and m simples respectively. Use a biadjoint stable equivalence of Morita type F from A to B and G in reverse. Both are exact and preserve projectives. The two composites are the identity plus tensor functors given by enveloping-projective bimodules. Work with bounded cochain complexes of finite modules up to homotopy. Write K(A) for this category, Hⁱ for ordinary module cohomology, and p_A(X,Y) for the dimension of the space of maps factoring through projective modules.

## What is preserved

Call a complex reduced if it has no direct summand in K(A) which is a shift of a nonzero projective stalk. For any complex X let F₀X be the reduced part of FX. Use the same notation for the projective-free part on modules. Removal of summands is defined on isomorphism classes. The following statements hold.

1. F and G give inverse equivalences after quotienting the two homotopy categories by the ideals of maps through finite sums of shifted projective stalks. In particular F₀ bijects reduced indecomposables. It respects cohomology in the sense that Hⁱ(F₀X) ≅ F₀(HⁱX).
2. For reduced X,Y in K(A) and every integer j one has

       dim Hom(F₀X,F₀Y[j]) − dim Hom(X,Y[j])
       = Σᵢ ( p_B(F₀HⁱX,F₀Hⁱ⁺ʲY) − p_A(HⁱX,Hⁱ⁺ʲY) ).

   The Hom spaces on the left are in the respective homotopy categories. In particular the dimensions of the subspaces of maps inducing zero on all cohomologies agree.

Indeed, an enveloping-projective error functor applied to any complex is isomorphic in the homotopy category to a sum of shifted projective stalks. This follows by splitting complexes of vector spaces for a free enveloping bimodule and taking summands. The categories are Krull–Schmidt, as can also be seen by removing contractible summands and using minimal complexes. This proves the quotient equivalence and the bijection. For projective-injective P the two identifications

    Hom(P[−i],X) = Hom(P,HⁱX),       Hom(X,P[−i]) = Hom(HⁱX,P)

hold naturally. Thus every projective summand of cohomology splits off as a shifted stalk. This proves the cohomology assertion.

The termwise adjunction Hom(FX,FY[j]) ≅ Hom(X,GFY[j]) identifies the kernels of the actions on cohomology. Indeed the chain adjunction induces the ordinary adjunction on cohomology in every degree by exactness and naturality of the unit and counit. The additional summand on the right has no maps into it inducing zero on cohomology, by the second identification above. Neither removing projective stalks in the source nor in the target changes the dimension of these kernels.

The image of the action on cohomology contains the whole direct sum of the projective-factor spaces by the two identifications, factoring separately in each degree. Its image on passing further to stable cohomology maps is preserved under F. For example, applying G carries the stable image for FX,FY back into the one for X,Y, using the composite decomposition and projection onto the identity summand. These inclusions in both directions give equality of dimensions, and removing the projective stalks has no effect there. This proves the formula. It avoids any assumption that every map of complexes factoring through projective stalks is detected on cohomology.

## Counting

Take a finite basic module U containing A as a summand and r nonprojective indecomposable summands. Let V be the corresponding B-generator, with B and the r matched nonprojectives. Let T be a basic reduced presilting complex over add U, so Hom(T,T[j])=0 for j>0. Its transported complex F₀T over add V is presilting exactly when

    p_B(F₀HⁱT,F₀HˡT) = 0   for all i < l.                   (1)

Indeed each p_A(HⁱT,HˡT) in that range already vanishes because projective-factor maps lift. The homotopy categories on the two additive closures are full, and taking reduced parts stays inside these categories.

If T has n+r indecomposable summands and is supported in three consecutive degrees, (1) implies n ≤ m. The functor Hom_B(V,−) on add V identifies the homotopy category with the perfect category of End_B(V)ᵒᵖ, which has m+r projective types. A three-term presilting complex has at most that many summands by [self-orthogonal-pathologies, Claim 60](../../self-orthogonal-pathologies/notes/2026-12-04-133940-summand-bounds-in-three-and-four-term-silting-intervals.md) (proved/agent). Removing contractible or stalk summands introduces no new degrees. The n+r summands remain distinct and indecomposable by the first assertion. The statement includes two-term complexes.

Here is a restriction on proposed choices of T before transport. Use the trace ideal tr_A L, the sum of all images of maps L→A. If T is presilting, its thick closure contains A and only H⁻¹T=L and H⁰T=R can be nonzero, then

    tr_A L = ann_A R.

Inclusion from left to right is precisely p_A(L,R)=0. For the reverse, any member of thick(T) is a summand of an iterated extension of shifts T[a] in increasing order of a. Indeed the summands of arbitrary finite extensions of shifts form a thick subcategory, by completing the connecting map by zeros on complements. The octahedral axiom makes the extension product associative. An adjacent inverted pair T[a],T[b] with a≥b splits since Hom(T[b],T[a+1])=0, so the pair may be exchanged.

Taking H⁰ gives a filtration with successive factors subquotients of finite sums of the HᵃT in that order, by the cohomology exact sequences. Project this filtration to the summand A. There is a left ideal K⊂A which is a subquotient of a sum of L, with A/K a subquotient of a sum of R. By injectivity of A the map from the submodule of a sum of L onto K followed by inclusion in A extends to the sum, so K⊂tr_A L. Also (ann_A R) A ⊂ K. This proves the identity.

## An explicit finite test

Choose a sincere projective-free A-module W, basic with r summands. Put I=ann_A W. For each indecomposable projective Pᵢ choose a minimal left add W approximation aᵢ:Pᵢ→Wᵢ. Put Q=⊕ coker aᵢ. Then

    p_B(F₀ I, F₀(W ⊕ Q)) = 0    implies    n ≤ m.            (2)

Use the complex given by the stalks of W in degree zero and all [Pᵢ→Wᵢ] in degrees −1 and zero. The approximation property shows directly that every map to a shift by one is nullhomotopic. The two-term summands are indecomposable by minimality and the indecomposable sources, and sincerity makes all aᵢ nonzero. These are n+r distinct reduced summands, generating the homotopy category on add(A ⊕ W) by the cone triangles. Their combined kernel is I, since all maps A→W are evaluations at elements of W. Apply (1). In this special two-term case the numerical bound can also be seen without the three-term theorem. Over an algebraically closed field the classes of distinct two-term presilting summands are independent: the same indecomposable term cannot occur on both sides of a minimal differential because its identity would give a nonzero map to the shift. A dependence would therefore give two different sums with identical terms. Each differential has open orbit on the affine space of all maps between the terms since the tangent map is onto by presilting. This contradicts irreducibility.

If W is obtained by applying G to a B-module Z with GZ projective-free, then p_B(F₀I,F₀W)=0 automatically. In fact every map FI→Z through a B-projective has adjoint a map I→GZ through an A-projective. Such a map extends over A by injectivity of the intermediate projective, so it vanishes on I by definition. This also works on passing to basic representatives. The remaining cokernel test in (2) is essential.

## A limitation for every choice of W

Let A=B=k ⊕ E ⊕ k s with E of dimension d≥3 equipped with a nondegenerate symmetric bilinear form. Multiply vectors by the form times s, let s annihilate J=E⊕k s, and use the scalar unit. The coefficient of s symmetrizes A. Take the stable self-equivalence Ω², induced by the second bimodule syzygy of the diagonal with inverse the second cosyzygy. Indeed these kernels are projective on each side. Tensoring the bimodule sequences with a side-projective module or bimodule gives the corresponding syzygies up to projectives. The two products are the diagonal up to enveloping-projectives, and bimodule duality over the symmetric algebra gives biadjoints.

No nonzero basic projective-free W passes (2) for this marked equivalence. First, every nonzero proper ideal I has

    tr_A Ω²I = J.

Use minimal syzygies. For I=ks the first syzygy is J, whose cover has d generators. For any larger I, write I=U⊕k s with U⊂E of dimension c≥1. Its cover Aᶜ→I uses a basis of U. Its kernel ΩI contains (ks)ᶜ and projects to a hyperplane in Eᶜ. Multiplication by E on that hyperplane spans (ks)ᶜ. Otherwise some nonzero scalar combination of the c vector coordinates would vanish on the hyperplane by nondegeneracy of the form, impossible since that kernel has codimension d. Thus ΩI has top dimension r=dc−1 and radical dimension c. In the case I=ks these dimensions are r=d and c=1. In all cases r>c.

The next kernel Ω²I in the direct sum of r copies of J projects to a subspace of Eʳ of codimension c, as the arrow actions span the radical of ΩI. Its coordinate projections together span E, since otherwise that subspace would have codimension at least r. Thus the images in A of the coordinate maps generate J. No map can surject onto A since the kernel is projective-free. This proves the trace assertion.

For W as in the test, I is nonzero since the socle kills W. Consequently (2)'s vanishing would make Ω²W and Ω²Q semisimple. The module W has no projective summand, and neither does Q since it is a quotient of a sum of copies of W. Thus both must be sums of copies of Ω⁻²k, of dimension d(d+1)−1 by the above syzygy dimensions and duality. But in the single approximation A→W₁ the image has dimension dim A/I, strictly positive and at most d+1. Both W₁ and its cokernel Q cannot have dimensions divisible by d(d+1)−1. This contradiction proves the limitation.

## Canonical implications

Each orientation of the count has a test by a finite three-term complex. The approximation construction alone does not supply the required vanishing, even when the equivalence is a power of syzygy. The argument gives no obstruction to changing the marking or using different complexes.
