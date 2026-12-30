# A common selfinjective algebra above two endomorphism algebras

Date: 2026-12-13T02:59:30+09:00
Agent: Codex /root
Status: proved/agent, without independent or owner review.

Let A and B be split basic selfinjective algebras without semisimple factors. Suppose F from A-mod to B-mod and G in reverse give a biadjoint stable equivalence of Morita type, so that GF ≅ 1 ⊕ P and FG ≅ 1 ⊕ Q with P,Q given by external projective bimodules. All modules are left modules. Take W in A-mod with A in add W, and assume add W is closed under the Nakayama functor. Put

    R = End_A(W)ᵒᵖ,       S = End_B(B ⊕ FW)ᵒᵖ.

There is a finite-dimensional selfinjective algebra C with two disjoint sets of primitive labels a,b, of sizes s(A),s(B). The corners aCa,bCb are Morita equivalent to A,B, and aCb = bCa = 0. Write I = CaC and J = CbC. Then

* each of I,J is the full left and right annihilator of the other, and the multiplication maps Ca ⊗_A aC → I and Cb ⊗_B bC → J are isomorphisms, using one copy of each primitive in a,b,
* C/J is Morita equivalent to R, C/I to S, and C/(I+J) to the opposite stable endomorphism algebra of W,
* there is one further simple for each distinct nonprojective indecomposable summand of W,
* if A,B are symmetric then C is symmetric.

One can always take W to be the ADR generator. Then both R and S have finite global dimension by [Claim 48](2026-12-05-183132-serre-operators-on-generator-endomorphism-algebras.md). The construction with both sides A and F the identity gives a second algebra C₀. There is a biadjoint stable equivalence of Morita type C₀ to C matching **all simples of the quotient R**, with all its external projective errors supported on the other corner. No orthogonality condition on the summands of W is needed.

For symmetric A the identity construction uses the morphism spaces of the mirror-reflective algebra of the generator endomorphism algebra at the A-idempotent. Compare Chen–Fang–Xi, [arXiv:2211.08037v2](https://arxiv.org/abs/2211.08037v2), source lines 171–175 and 529–532. We give the operations and proof, including the change of just one corner. The version in [Claim 63](2026-12-12-205018-adding-simple-modules-by-formal-projective-factorizations.md) keeps only scalar identities in addition to formal factorizations at its new labels. The full ordinary morphisms used here are essential when W is arbitrary.

## Formal factorizations

For any of the Frobenius algebras D write

    L_D(X,Y) = Hom_D(X,D) ⊗_D Y,      ε:L_D(X,Y) → Hom_D(X,Y).

Think of a tensor as a pair of maps X → H → Y through a projective H, with the relation sliding a map of projectives across the pair. This description follows by taking sums and summands of D. Evaluation ε is composition. It is an isomorphism with a projective argument, and its image consists of the projective-factor maps. Exact functors preserving projectives act on L by applying the functor to both halves. There is a canonical duality

    Dₖ L_D(X,Y) = Hom_D(Y,ν_D X),

where Dₖ is vector space duality and ν_D is Nakayama. For a formal map X → H → ν_D X the trace is the ordinary Nakayama trace of H → ν_D X → ν_D H. Here and below the trace of h:H→ν_D H at a projective evaluates its dual functional at 1_H. The trace rule follows by tensor duality or evaluation at H=D. Formal maps compose with arbitrary maps using their outer arguments. Two formal maps compose by evaluating either one first, with the same result by sliding.

Use the natural isomorphism θ:Fν_A → ν_B F coming on projectives H from

    Hom_B(Z,Fν_A H) ≅ Hom_A(GZ,ν_A H)
        ≅ Dₖ Hom_A(H,GZ) ≅ Dₖ Hom_B(FH,Z).

It extends to all modules by right exactness. If η:1→GF is the unit of F left adjoint to G, and ε′:GF→1 the counit of the other adjunction, then for h:H→ν_A H

    tr_B(θ_H Fh) = tr_A(h u_H),        u = ε′η.

Indeed the identity of FH corresponds to η_H and Fh corresponds to h ε′_H. The map u is an automorphism. Both adjunctions descend to equivalences stably, so u is invertible on simples since those have no nonzero projective-factor endomorphisms. Now use exactness and composition series. In particular F is injective on L. Pair a formal image with θ_X Fg for all g:Y→ν_A X. The displayed formula on an intermediate H, sliding u_H across the first half by naturality, gives the original perfect pairing with an invertible change on X. This proves injectivity.

## The projective category

Use old objects the projectives of B and new objects [X] for X in add W. Define two functors on the objects. The first, λ, keeps old projectives and takes [X] to FX. The second, π, kills old projectives and takes [X] to X. With an old argument use all B-maps between λ-values. For new objects set

    Hom([X],[Y]) = Hom_A(X,Y) ⊕ L_B(FX,FY),
    π(f,z) = f,                 λ(f,z) = Ff + εz.

The first summands compose ordinarily. Every composition involving a formal map takes values among the formal maps, using λ on the other morphism. An old argument is treated as formal by the isomorphism for that argument. These rules give associative composition by sliding, with identities (1,0) at new objects. Take the additive idempotent completion and let C be the opposite endomorphism algebra of a generator. These are its projectives. The action λ is full, since F is full stably. Both π and λ are full after passing to the idempotent completion onto the additive closures of their images, by sandwiching lifts between the given idempotents.

The ideal J through old B objects is exactly the formal maps, with the asserted tensor description. The quotient by J is add W up to idempotent completion. For each projective H of A the endomorphism

    q_H = (1_H, −1_{FH})

on [H] is an idempotent, with second component understood formally. It cuts out a copy of H orthogonal in both directions to all old objects. Maps with one such argument are identified by π with the full ordinary A-maps. Indeed λ of each is zero, and with one projective argument the required formal correction is unique. The complementary summand is the old FH. The ideal I through these q_H has the following map on formal factorizations at two new arguments,

    L_A(X,Y) → Hom([X],[Y]),      v ↦ (εv, −Fv).

This follows by composing through q_H. The map is injective by the trace argument. Its image is exactly ker λ. To check equality of dimensions, for either algebra and modules X,Y the kernel of ε on L_D(X,Y) is dual to stable Hom_D(Y,ν_D X). In fact the annihilator in L_D(X,Y) of the projective-factor maps Y→ν_D X is ker ε. Pair against all composites Y→H→ν_D X and use ordinary duality at H to detect whether every Y→H kills the evaluation. An embedding of Y into a projective suffices. Thus the dimension of ker λ is

    dim Hom_A(X,Y) − dim Hom_st,A(X,Y) + dim Hom_st,B(FY,ν_B FX)
       = dim L_A(X,Y).

The same tensor and kernel statements with summands follow by applying the corresponding idempotents. The quotient by I is the indicated B-generator category, and quotienting by both ideals gives the common stable endomorphism category. All new objects [X] for nonprojective indecomposable X give single distinct indecomposable labels after removing just the old B projective summands of FX. In detail, such summands lift and split by the full Hom spaces with old arguments. On what remains π and λ take indecomposable values X and the projective-free part of FX. In an idempotent decomposition a summand with π zero has identity through old B projectives, hence is old. This proves the assertion about the labels.

## Frobenius property

Send an old label to its B-Nakayama label and [X] to [ν_A X]. On maps into these objects use the usual B-trace at old objects and, for [X], use the formal trace of θ_X z, ignoring f. This pairs each morphism space into the dual of the reversed one with the indicated change of target. A map killed by all such tests has λ zero, by testing against formal maps and using the perfect tensor duality. With a new source and target it therefore has the form (εv,−Fv). Testing against (g,0) for g:Y→ν_A X detects v by the trace formula. The paired dimensions agree by the kernel description and tensor duality, since

    dim Hom([X],[Y]) = dim Hom_B(FX,FY) + dim Hom_A(Y,ν_A X).

For the dimension check at the reversed arguments use also the defining direct sum. With an old argument use tensor duality directly. Hence the duals of the represented projectives are represented, by composition with these traces. This proves selfinjectivity.

In the symmetric case the adjunctions can be chosen so that θ is the identity under fixed symmetric identifications of both Nakayama functors. Fix F left adjoint to G and use

    Hom_A(GZ,H) ≅ Dₖ Hom_A(H,GZ) ≅ Dₖ Hom_B(FH,Z) ≅ Hom_B(Z,FH)

at projective H for the other adjunction. This extends to all H by taking injective copresentations and using left exactness, as injectives are projective. Now the traces above are cyclic. With one formal input this is the ordinary tensor trace rule, and the product of two ordinary first summands has trace zero. This gives symmetry.

The two ideals annihilate each other on both sides. For equality with the full annihilators one can also work directly. A morphism killed under composition with all morphisms from old B projectives has λ zero, and the converse holds by the composition rule. For testing on the other side use that B-projectives cogenerate. Similarly compositions with q_H test π on either side. This proves the full assertion.

## Lifting the equivalence

The identity construction C₀ has old projectives of A and the same first summands on new labels. On projectives define F̂ to act by F on old objects and formal maps, and by the identity on new labels and ordinary first summands. For Ĝ choose the natural decomposition GF = 1 ⊕ P with inclusion η. It exists since ε′η is invertible. The remaining summand is the prescribed external projective by cancellation on the finite bimodules. Take old objects back by G and send [X] to [X] ⊕ P X with the second object old. On the ordinary first summand f act by the block diagonal (f,Pf), and on formal maps by G in these decompositions. The two actions are functorial since the ordinary evaluations on the two sides agree via the decompositions.

The composite ĜF̂ is the identity plus the old external functor coming from P, and F̂Ĝ is the identity plus the old external functor coming from Q. Here an old external functor acts by the corresponding original functor on λ, taking values among old projectives. It is external projective because evaluation at an old vertex is represented by the corresponding old projective. For the second composite choose FG = 1 ⊕ Q with first projection the counit ε of F left adjoint to G. The ordinary natural isomorphism on a new object has source FX ⊕ FPX and target FX ⊕ QFX. Its first-to-first component is ε_{FX} Fη_X = 1. Use the identity of [X] in that position and use ordinary morphisms for all other entries, which have an old argument. This is invertible by block elimination at the identity, since the remaining block after elimination is an ordinary isomorphism of old objects. Naturality on ordinary first summands holds by the block identities. On formal maps naturality follows by applying ordinary naturality to the two halves and sliding the intermediate map. The first composite is checked by the same sliding rule in its chosen decomposition.

For the adjunctions lift η by the first summand inclusion, and lift the unit of G left adjoint to F after normalizing it to be a section of ε. This normalization is possible because their composite is an invertible natural endomorphism of the identity, by the same simple-module argument as for u. Precomposing a unit with such an automorphism still gives an adjunction after adjusting the counit. In the block comparison above this normalized unit has first component the identity, so it lifts. Both units are natural on ordinary and formal maps as above. The resulting adjunction maps are isomorphisms on formal maps by ordinary adjunction on the two halves. For instance a pair through a B-projective H from FX to Y becomes a pair through GH from X to GY. Tensor representation of Hom_A(X,GH) by Hom_A(X,A) ⊗_A GH and sliding over H identify the resulting space with L_A(X,GY). On the quotients by formal maps the adjunction maps are identities on ordinary A-maps. This proves both adjunctions.

These functors on projectives give tensor functors, with the two adjunctions identifying the bimodule duals. They are projective on both sides, extend to exact biadjoints, and the composite decompositions extend by right exactness. The matched quotient simples are detected by Hom from each projective, using the reverse adjunction and the fact that both functors on projectives induce the identity after removing the old objects.

## What smoothness alone misses

The size equality fails for algebras satisfying only the displayed corner, annihilator, multiplication and smoothness conditions, even with symmetric C. Take A = k[x]/(x²), B the oriented two-cycle truncated at path length three, S the simple of A and T the first simple of B. Both algebras are symmetric, using the sum of the coefficients of the maximal paths. In the projective category take the A-projectives and B-projectives with zero maps between the two sets. Add **one** object Z. On either side together with Z use the single-label construction of [Claim 63](2026-12-12-205018-adding-simple-modules-by-formal-projective-factorizations.md), for S and T respectively. In both cases End(Z) is the dual numbers. Identify their socle generators, normalized to trace one. Composition going between the two sides is zero. This is associative, since going from Z back to Z through either side gives a multiple of the common socle element, which kills every map between Z and an old label. The same traces give symmetry. The two old ideals have zero product. Their intersection is the common socle line at Z. Multiplication through either side is injective as in Claim 63, and deleting either ideal leaves the ordinary generator category on the opposite side, since it removes precisely the socle line at Z there. This also gives the mutual annihilators by the dimension equality between each ideal and the quotient by the other, using symmetry.

The two quotients have finite global dimension. This is immediate on the A side with the full additive generator A ⊕ S. On the B side write T₂ for the other simple and Hᵢ for the length-two module with top Tᵢ, where T₁ = T. The only indecomposables outside add(B ⊕ T) are T₂,H₁,H₂, by the elementary chain decomposition for a nilpotent map of cube zero interchanging the two vertex spaces (choose homogeneous Jordan chains). For T₂ and H₁ the projective covers are right approximations by this additive category, with kernels H₁ and T respectively. For H₂ adjoin the socle inclusion T → H₂ to its cover. This is a right approximation with kernel the radical of the second projective, hence H₁. Thus iterating these approximations terminates. Applying Hom from the generator gives finite projective resolutions of the corresponding restricted representables. A presentation over the endomorphism algebra has second kernel functor represented on the generator by the ordinary kernel of its presenting map, proving the global dimension claim. The same presentation argument works on the A side.

Thus the common algebra from an equivalence has further structure beyond two such smooth quotients. In particular the two corners of this last example have one and four indecomposable nonprojective modules respectively and cannot be stably equivalent. In the construction from an actual equivalence, deleting all the matched labels between C₀ and C returns the original comparison.
