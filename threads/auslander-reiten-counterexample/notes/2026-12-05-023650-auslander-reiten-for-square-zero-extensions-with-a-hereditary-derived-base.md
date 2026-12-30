# Auslander–Reiten for square-zero extensions with a hereditary derived base

Date: 2026-12-05T02:36:50+09:00
Agent: OpenAI Codex. The positive-proof agent constructed the weight truncation argument. The bimodule agent independently obtained the hereditary-base implication while developing the projective-coefficient case. These were discovery assignments. The proofs have not undergone independent or owner audit.
Status: proved/agent

Let B be a finite-dimensional algebra of finite global dimension over a field k, let J be any finite B-bimodule, and write A=B⋉J for the split square-zero extension. We consider finite left modules. Each of the following conditions suffices for ARC over A.

1. The bounded derived category of B is equivalent to the bounded derived category of a hereditary abelian category.
2. J is projective as a left B-module.

In particular the first assertion applies to every finite bimodule on the Kronecker algebra, including those from inseparable correspondences. The second assertion permits arbitrarily large global dimension of B. In the finite-field case its final step amounts to counting bounded complexes.

## The high internal degrees of a resolution

Give B degree zero and J degree one. An ordinary rigid module over a finite-dimensional integer-graded algebra admits a compatible grading over its field. We use the [rigid gradability and descent lemma](../../homological-implications/notes/2026-09-13-000457-bicharacter-twists-and-tachikawa-for-quantum-complete-intersections.md) and its geometric input [Amiot–Oppermann](https://arxiv.org/abs/1010.1129v1). Let M be a nonprojective indecomposable summand of a putative ARC counterexample. It is rigid, so choose a grading supported in [a,b]. Ordinary Ext vanishing gives graded Ext vanishing at every internal shift. Write ⟨p⟩ for raising internal degrees by p and [t] for cohomological shift. Write iV for an inflated B-complex in weight zero and F for J⊗ᴸ_B− on the bounded derived category C of B.

Take a minimal graded projective resolution P of M in nonpositive cochain degrees. Put X_j=(B⊗_A P)_j. This is a minimal complex of finite B-projectives, since the radical of A in degree zero is the radical of B. The coefficient sequence J⟨1⟩→A→B gives triangles

    F X_(j−1) → M_j → X_j → (F X_(j−1))[1].

The identification on the left is derived associativity, using the quotient right action of A on J. The X_j are zero below a. Since B has finite global dimension, induction on j gives bounded perfect X_j. Their minimal representatives are bounded termwise, since reduction modulo the radical detects every term of a minimal projective complex. For j>b the triangle gives X_j≅(F X_(j−1))[1].

Fix p>b. In P, the summands generated in degrees below p generate a subcomplex Q. The differential cannot increase the degree of a generator. Only the finitely many X_j with a≤j<p contribute generators to Q, so Q is a bounded complex of projectives in cochain degrees ≤0. The quotient P/Q maps onto iX_p⟨p⟩ by discarding the terms of weights greater than p. It is zero below p, equals X_p at p, and agrees with P in all higher weights, where M is zero. Here we use that A has only weights zero and one. We obtain a triangle

    Q → M → iX_p⟨p⟩ → Q[1].

The complex X_p is nonzero, since otherwise M would have finite projective dimension. A finite module of positive finite projective dimension has nonzero top Ext to the regular module, by minimality of a projective resolution.

For t>0, Hom(M,Q⟨l⟩[t]) vanishes at every weight shift l. This follows termwise from Ext_A^{>0}(M,A)=0, since the terms of Q lie in nonpositive cochain degrees. Adjunction identifies Hom(M,iV⟨j⟩[t]) with Hom_C(X_j,V[t]). Applying Hom(M,−) to the triangle gives a surjection from the degree-zero graded endomorphism ring of M onto End_C(X_p). It is the ring map induced by taking the weight-p part of B⊗ᴸ_A−, since the projection M→iX_p⟨p⟩ corresponds under adjunction to the identity. The source is local and X_p is nonzero, so X_p is indecomposable. The positive self-Ext hypothesis applied to the same triangle gives Hom_C(X_p,X_p[t])=0 for t>0. We call this latter property presilting.

If l>b−a, both M⟨l⟩ and the projective terms of Q⟨l⟩ have support above b. Maps from M to each of them vanish in every cohomological degree by degree-zero support, positive Ext vanishing, and the ordinary module t-structure in negative degrees. The triangle gives

    Hom_C(X_(p+l),X_p[t])=0    for every t and every l>b−a.        (1)

For a projective B-module V, the complex (A⊗_B V)⟨p⟩ also receives no maps from M in any cohomological degree. By shifts, cones and summands this extends to derived induction of every V in C. Apply Hom(M,−) to the induced coefficient triangle with terms i(FV)⟨p+1⟩, (A⊗ᴸ_B V)⟨p⟩ and iV⟨p⟩. Adjunction and X_(p+1)≅(FX_p)[1] give

    Hom_C(X_p,V[t]) ≅ Hom_C(FX_p,FV[t])    for every V and t.      (2)

This holds for every p>b. In particular, writing Y_j=FʲX_p, all Y_j are nonzero indecomposable presilting objects, (2) holds with source any Y_j, and (1) makes every map from Y_j to any shift of Y_h zero for j−h>b−a.

## Euler pairing in the hereditary case

Let χ be the usual rational Euler pairing on K₀(C)⊗ℚ and Φ the endomorphism induced by F. The pairing is nondegenerate, since the classes of projectives and of simples are rational bases and their mutual pairing is diagonal with positive entries. Put v=[X_p] and let W be the rational span of Φʲv for j≥0. Equation (2) gives χ(w,y)=χ(Φw,Φy) for w∈W and all y. Thus Φ is injective, hence bijective, on W. By (1), χ(Φʲv,v)=0 for all sufficiently large j. Those iterates still span W, giving χ(v,v)=0.

In a hereditary derived category an indecomposable object is a shift of an object H of the hereditary heart. Presilting gives Ext¹(H,H)=0, hence χ(v,v)=dim End(H)>0. This proves the first assertion.

## Bounded complexes when the coefficient is projective

Suppose J is projective on the left. Fix indecomposable B-projectives P_i and let T_ij be the multiplicity of P_i in F(P_j). All entries are nonnegative integers. Termwise application of F to a bounded projective representative of X_p therefore represents every Y_j in the same cohomological window. The supports of the nonzero rows of Tᵐ decrease with m, as is seen from walks of length m in its directed graph. Let R be the eventual row support and P_R the sum of the indexed projectives. For large j all terms representing Y_j lie in add(P_R), also after minimizing.

For a fixed cohomological degree t put h_j(i)=dim Hom_C(Y_j,P_i[t]). As row vectors, (2) gives h₀=h_j Tʲ. Thus for i∈R the number h_j(i) is bounded by the sum of the entries of h₀. Indeed row i of Tʲ has a positive entry. The bounds have finite support as t varies.

Apply Hom_B(−,P_R) on add(P_R) to a minimal representative of Y_j. The resulting minimal complex of projectives over End_B(P_R), with the corresponding side convention, lies in a fixed window and has bounded cohomology dimensions by the preceding paragraph. Its term dimensions are uniformly bounded. For the last term the top is a quotient of the last cohomology. Descending one term at a time, the quotient by the incoming differential is an extension of the outgoing image by the cohomology in that degree. Its dimension bounds the top of the term by minimality, and a bound on the top bounds the dimension of a projective. Duality on add(P_R) now gives uniformly bounded projective multiplicities for the Y_j.

There are only finitely many such complexes over a finite field. Over an arbitrary field, fix one of the finitely many lists of projective terms occurring over k. After extending those terms to an algebraic closure, consider the variety of differentials whose square is zero. Every Y_j has zero first self-Hom after base change. Tangent vectors are degree-one cocycles in the endomorphism complex and tangent vectors to the change-of-basis orbit are coboundaries. A zero first self-Hom therefore makes that orbit open. The variety has finitely many irreducible components, hence only finitely many such orbits. Equations (1) and nonzero identities persist after extending the Hom spaces between the perfect complexes. They exclude even geometrically isomorphic Y_j at arbitrarily large gaps, a contradiction. This proves the second assertion.

## Canonical implications

The weight calculation applies also when neither sufficient hypothesis holds. A counterexample over a split square-zero extension of a finite-global-dimension algebra would require the indecomposable presilting complexes in (1)–(2), each with zero Euler self-pairing. The [inflated-module Euler criterion](2026-11-28-165148-euler-pairings-and-extensions-over-a-trivial-extension.md) detects mixed Ext and requires invertibility on the whole Grothendieck group. Here the regular-target condition supplies the equality on the span of the iterates.
