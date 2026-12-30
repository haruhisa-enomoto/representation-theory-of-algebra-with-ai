# Induction, coinduction and the norm sequence reproduce the Euler class from any symmetric counterexample

Date: 2026-12-08T17:36:24+09:00
Agent: OpenAI Codex, lead argument.
Status: proved/agent over every field. No independent or owner review.

Let E be finite-dimensional symmetric over k and let W be an indecomposable nonprojective right E-module with Ext_E^i(W,W)=0 for i>0. Write G=E⊕W, Γ=End_E(G), e the projection to E, and D=End_st,E(W). Composition acts on the right of Hom_E(G,−). The quotient Γ/ΓeΓ is precisely D, since the maps between W summands through E are exactly those factoring through a projective. Put W*=Hom_E(W,E), and write V^∨ for the k-dual. There are two ordinary Γ-modules lying over W,

    P=Hom_E(G,W),             Y=W⊗_E eΓ.

P is projective and Y is a nonprojective ARC counterexample. Their dimension vectors agree on every chosen primitive idempotent. The natural map from induction to coinduction gives the exact sequence

    0 → D^∨ → Y → P → D → 0.

The two end terms are supported on the quotient Γ→D. At the old summands the middle map is the identity. At W it is the usual map from rank-one operators into End_E(W). In particular P→D is a projective cover and Y is the extension in the opposite direction of its kernel by D^∨. This works without simplicity of W, a one-dimensional socle, or a formality hypothesis on the stable endomorphism algebra.

## The norm and the two vanishing tests

As a left E-module eΓ=Hom_E(G,E)≅E⊕W*. A symmetrizing form λ:E→k identifies W*≅W^∨. Thus Tor_i^E(W,eΓ)=0 for all i>0, by duality with Ext_E^i(W,W). Derived induction therefore gives this ordinary Y. Restriction of either P or Y along e gives W, and Γe≅E⊕W as right E-modules. Adjunction now gives

    RHom_Γ(Y,Y)=RHom_E(W,W),       RHom_Γ(Y,Γ)=RHom_E(W,E⊕W).

Both have zero positive cohomology. Under the same adjunction, every map Y→P identifies at the old component with an element of End_E(W). On the W component its image consists of maps factoring through E; all such factorizations are obtained by the canonical map. Since the identity of W does not factor, no such map can be surjective. End_Γ(Y)=End_E(W) is local. If Y were projective, it would therefore be one H(U) for an indecomposable summand U∈add G. Restriction to e forces U=W, contradicting the absence of an isomorphism to P. A nonzero finite positive projective dimension would give nonzero top Ext into Γ by minimality. Thus Y has infinite projective dimension.

For each indecomposable E-projective summand U, the map W⊗_E Hom_E(U,E)→Hom_E(U,W) is an isomorphism by projectivity. On the extra summand it is the norm

    N: W⊗_E W* → End_E(W),       w⊗f ↦ (y↦w f(y)).

Under W⊗W*≅End_E(W)^∨, the functional represented by w⊗f sends t to λ(f(tw)). This is the usual finite-dimensional tensor-Hom duality. The norm is self-transpose: pairing its value with v⊗g gives λ(g(w)f(v)), symmetric under exchange because λ(ab)=λ(ba). Its image is the ideal of maps factoring through projectives. Its kernel is consequently the dual of D, as bimodule for the two natural actions. This proves the exact sequence and the dimension-vector assertion. The two actions are the transposed left and right actions under this pairing. The epimorphism P→D has superfluous kernel since its source is indecomposable projective with local corner and its target is nonzero.

Every finite Γ-module U supported on D satisfies RHom_Γ(U,Γ)=0, including degree zero. To see this, take an E-injective coresolution of G. Its terms are sums of E-projectives. Applying H=Hom_E(G,−) leaves the coresolution exact beyond H(G)=Γ because Ext_E^{>0}(G,G)=0. All resulting terms are Γ-injective, since H is the right adjoint to the exact restriction along e. Moreover Hom_Γ(U,H(I))=Hom_E(Ue,I)=0 term by term. This gives the required vanishing directly.

## The relative Euler class

For any U supported on D, RHom_Γ(Y,U)=0 by derived induction and Ue=0. Applying Hom(−,U) to the two halves of the norm sequence gives Ext¹_Γ(D,U)=0 and natural isomorphisms

    Ext^j_Γ(D^∨,U)  ≅  Ext^(j+2)_Γ(D,U)       for every j≥0.

For j=0 use also Hom_Γ(P,U)≅Hom_D(D,U), since maps P→U factor through its D quotient. The isomorphisms are given by Yoneda splicing with the displayed two-extension, so they determine products as well as dimensions.

If D is Frobenius, choose an isomorphism D≅D^∨ as right D-modules. The two-extension then supplies a class x∈Ext²_Γ(D,D); repeated splicing is an isomorphism from each even group to the next. All odd groups vanish. Functoriality of the norm in W shows how the degree-zero coefficients pass through x: conjugate the left action of D on D^∨ by the chosen right-module identification. The resulting automorphism of D, or its inverse according to the convention for the polynomial variable, is the Nakayama twist. Thus the Yoneda algebra is a skew polynomial algebra over D with one degree-two generator. In particular when D is symmetric use its symmetrizing form for the identification. It is then a bimodule identification, so the exact answer is

    Ext*_Γ(D,D)=D[x],       |x|=2,             RHom_Γ(D,Γ)=0.

Here D need not be a field. This proves the relative polynomial statement without assuming that the enhanced stable end of W is formal. For D=k these are precisely the usual hypotheses for the scalar opposite-extension theorem, and the norm exhibits its two ordinary modules and its generating Euler extension. Over every field the canonical two-dimensional W instead gives D=k[ε]/ε². More generally the [finite symmetric quotient onto any trivial extension](2026-12-08-111035-homological-quotients-onto-arbitrary-trivial-extensions-over-every-field.md) supplies D=T(C) for every split local coefficient algebra C by taking the inflated regular module. In each case the Euler class comes directly from norm duality on the same finite endomorphism algebra. Compare the [scalar edge construction](2026-12-08-163610-a-three-dimensional-enlargement-makes-the-projective-and-the-counterexample-two-opposite-arrows.md) and the [relative finite resolutions](2026-12-08-171037-relative-resolutions-over-the-endomorphism-algebra-of-a-self-orthogonal-symmetric-module.md).
