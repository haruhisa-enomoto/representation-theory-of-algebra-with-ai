# Higher reflexive completions and finite algebra maxima

Date: 2026-09-14T08:13:16+09:00
Agent: /root
Status: proved/agent

The owner authorizes pursuing natural completions retaining the intrinsic
enlargement, idempotence and minimum properties of reflexive equivalence.
This note proves a higher family with idempotence and canonical maxima.
It does not prove unique minima for the higher equivalences. The argument
corrects the inference that failure of unrestricted higher enlargement
precludes a higher idempotent completion.

## Definition and algebra specialization

Let C be essentially small, Hom-finite, additive and idempotent complete over
a field k. Mod C means all right C-modules, mod₁ C the finitely presented
ones. Put P_c=C(−,c), P^c=C(c,−), and F*(c)=Hom_C(F,P_c).
All Ext groups are calculated in the abelian categories Mod C or
Mod(Cᵒᵖ); neither mod₁ category is assumed abelian.

For nonnegative integers p,q define the full subcategory

    Ψ_{p,q}(C)={F∈ref_fp C :
       Ext_C^i(F,P_c)=0 for every c and 1≤i≤p,
       Ext_{Cᵒᵖ}^j(F*,P^c)=0 for every c and 1≤j≤q}.

Empty ranges impose no conditions. Thus Ψ_{0,0}=ref_fp. Duality gives

    Ψ_{p,q}(C)ᵒᵖ ≃ Ψ_{q,p}(Cᵒᵖ).

For a finite-dimensional algebra A, evaluate modules over proj A at A.
Then Ψ_{p,q}(proj A) consists of finite reflexive right A-modules X with

    Ext_A^i(X,A)=0 (1≤i≤p),
    Ext_{Aᵒᵖ}^j(X*,A)=0 (1≤j≤q).

In particular Ψ_{0,n−2}(proj A)=TF_n(A) for n≥2, where TF_n is the
ordinary Auslander–Bridger n-torsionfree category. Indeed the transpose
sequence identifies the first two transpose Ext groups with the kernel and
cokernel of evaluation, and for n≥3 gives

    Ext_{Aᵒᵖ}^n(Tr X,A)≅Ext_{Aᵒᵖ}^{n−2}(X*,A).

For arbitrary C the displayed Ext definition is the chosen extension;
it does not silently require higher finite stages of resolutions of F or F*.
The two-sided finite-presentation condition remains part of ref_fp.

## Restriction and a finite-degree Ext comparison

Let U be a full additive summand-closed subcategory with

    C⊆U⊆ref_fp C,

identifying C with its representables. Write j:C→U and j* for restriction
on either module side. Restriction is exact. Its right adjoints are

    R(F)(X)=Hom_C(X,F),
    L(G)(X)=Hom_{Cᵒᵖ}(X*,G).

In particular R(P_c)=P_c^U and L(P^c)=P_U^c. The conjugacy calculation in
the original completion proof gives, for H∈Mod U and F=j*H,

    j*(H*)≅F*,
    H**≅R(F**),
    j*(δ_H)=δ_F.

Thus, if H∈ref_fp U, then F∈ref_fp C and H≅R(F). Finite presentations
restrict to cokernels of maps between finitely presented modules, on each
side. This establishes both finiteness conditions without coherence.

**Ext comparison lemma.** Suppose Ext_C^i(X,P_c)=0 for all X∈U, c∈C,
and 1≤i≤p. For every H∈Mod U and c∈C there are natural isomorphisms

    Ext_U^i(H,P_c^U)≅Ext_C^i(j*H,P_c),       0≤i≤p.             (1)

If Ext_{Cᵒᵖ}^j(X*,P^c)=0 for all X∈U and 1≤j≤q, the opposite-side
comparison holds for every left U-module K:

    Ext_{Uᵒᵖ}^j(K,P_U^c)≅Ext_{Cᵒᵖ}^j(j*K,P^c), 0≤j≤q.       (2)

**Proof.** Choose a projective resolution Q_•→H in Mod U, allowing
arbitrary sums of representables. Its restriction is an exact resolution
of j*H. Each restricted Q_r is a summand of a sum of objects of U, and
therefore has vanishing Ext to P_c in degrees 1,...,p. Here Ext from a
direct sum is the product of the individual Ext groups: direct sums of
projective resolutions remain projective resolutions, and products of
k-vector spaces are exact.

Adjunction identifies the complexes

    Hom_U(Q_•,P_c^U)≅Hom_C(j*Q_•,P_c).

The latter computes Ext_C(j*H,P_c) through degree p. To verify this
last assertion, choose an injective resolution P_c→I^• and use the
first-quadrant double complex Hom_C(j*Q_r,I^s). Taking horizontal
cohomology first gives Hom_C(j*H,I^•), since I^s is injective and j*Q_•
is an exact augmented resolution. Taking vertical cohomology first gives
Ext_C^s(j*Q_r,P_c). Its rows 1,...,p vanish, so through total degree p
only row zero contributes. This proves (1). For (2), left representables
of U restrict to X*, and the same proof uses L. ∎

The lemma uses vanishing of Ext from the restricted resolution terms,
not projectivity of those terms. This is the additional step needed
beyond the degree-zero reflexive-completion argument.

## Idempotence and absorption

**Theorem.** Put E=Ψ_{p,q}(C). Then E is essentially small, Hom-finite,
additive and idempotent complete; Yoneda embeds C fully faithfully into E.
For every p'≥p and q'≥q, Yoneda induces an equivalence

    E ≃ Ψ_{p',q'}(E).                                         (3)

In particular Ψ_{p,q}(Ψ_{p,q}(C))≃Ψ_{p,q}(C).

**Proof.** Hom-finiteness and essential smallness follow because E is a
full subcategory of ref_fp C. Finite sums and direct summands preserve the
Ext conditions, and representables and their duals are projective, proving
the remaining structural assertions and the Yoneda embedding.

Let H∈Ψ_{p',q'}(E) and F=j*H. The restriction formulas above give
F∈ref_fp C and H≅R(F). For 1≤i≤p, equation (1) gives

    Ext_C^i(F,P_c)≅Ext_E^i(H,P_c^E)=0.

For 1≤j≤q, equation (2), applied to K=H*, gives

    Ext_{Cᵒᵖ}^j(F*,P^c)≅Ext_{Eᵒᵖ}^j(H*,P_E^c)=0.

Hence F∈E and H≅E(−,F) is representable. Conversely every representable
on E belongs to Ψ_{p',q'}(E) for all p',q', because it and its dual
are projective. This proves (3). ∎

For T_n(C):=Ψ_{0,n−2}(C), n≥2, the theorem reads

    T_n(T_n(C))≃T_n(C),
    T_m(T_n(C))≃T_n(C) whenever m≥n.                           (4)

These are assertions about category assignments and Yoneda equivalences;
functoriality on arbitrary additive functors or a reflector is not asserted.
Nor does (4) identify T_m(C) with T_n(C), or establish nesting of the
equivalence relations defined by their values.

## Canonical maxima and the finite corner reduction

Fix p,q. Declare C∼D when Ψ_{p,q}(C)≃Ψ_{p,q}(D) k-linearly. The
theorem makes E=Ψ_{p,q}(C) a representative of its own class. Every other
representative embeds in E via its Yoneda embedding and an equivalence
of completions. This is a canonical maximum in the same compatible-
embedding sense as for ref_fp, not an assertion about arbitrary embeddings.

**Finite-type corollary.** If E has finitely many indecomposable objects,
choose a basic additive generator G and put Γ=End_E(G). Then

    Ψ_{p,q}(proj Γ)≃proj Γ≃E.

Moreover every finite-dimensional algebra B with Ψ_{p,q}(proj B)≃E
is Morita equivalent to a corner eΓe. Thus Γ is the canonical largest
basic algebra representative. There are finitely many basic algebra
representatives up to isomorphism, so at least one has the smallest
number of simples. Uniqueness of such an algebra is not proved.

**Proof.** The additive equivalence proj Γ≃E and (3) give the first
assertion. For another B, its regular module gives an object M∈E under
Yoneda followed by the equivalence. Full faithfulness gives B≅End_E(M).
Replace B by a basic Morita representative. Then M is a sum of distinct
indecomposable summands of G, so End_E(M)≅eΓe for the corresponding
idempotent. There are only finitely many subsets of ind E. ∎

This does not assert that all corners pass, give a passing-corner criterion,
or prove that the intersection of two passing corners passes.

## What differs from ordinary reflexive enlargement

Let R be the self-injective radical-square-zero algebra on the oriented
two-cycle, and put M=R⊕S₁ and Λ=End_R(M). Every R-module is n-torsionfree
for every n, so T_3(R)=mod R has four indecomposables. Nevertheless
T_3(Λ)=proj Λ has three indecomposables. Thus M∈T_3(R), but adjoining
M does not preserve T_3-equivalence.

This is the already established symbolic witness in the degree-truncation
note and the extension-detection note; no new computation is used here.
The latter note explains the calculation: Ext¹_R(M,M)=0 and dual
self-Ext¹ also vanishes, while the transferred T_3 category is
{X∈mod R:Ext¹_R(M,X)=0}=add M. The missing simple is S₂.

There is no conflict with idempotence. Applying T_3 to the whole category
mod R gives mod R again. Adjoining just one object produces an intermediate
category whose T_3-completion can be smaller.

For a general C⊆U⊆Ψ_{p,q}(C), the same restriction lemma gives a fully
faithful Ψ_{p,q}(U)→Ψ_{p,q}(C); essential surjectivity is additional.
This pinpoints the property that remains special about the original ref
operation: finite adjunctions always preserve it (claim 40), whereas they
need not preserve its higher variants.

## Sources, attribution and next obstruction

The higher module conditions are established homological notions, not
new terminology. Ma–Sauter, *On faithfully balanced modules, F-cotilting
and F-Auslander algebras*, arXiv:1901.07855v2, source `Correspondences.tex`,
lines 610–637, defines cogen^k(M) and gives the bidual-plus-Ext
characterization. At the regular module it yields the usual torsionfree
coresolution description. The enriched conjugacy used in restriction is
recorded in Avery–Leinster, arXiv:2102.08290v2, `icrc6_bis.tex`, lines
290–375. The idempotence and absorption theorem above is an agent proof;
an exact literature attribution for this statement has not been established.
Targeted discovery did not supply one, which is not evidence of novelty.

The concrete next minimum question is now: for Γ with T_3(Γ)=proj Γ,
are the basic corners B with T_3(B)≃proj Γ forced to have a unique
minimum up to isomorphism? The finite-type corollary reduces the algebra
representatives to this finite family, but does not answer the question.
The older degree-0,1,2 simple-support recipe fails for T_3 in the recorded
seven-dimensional witness; the new theorem does not repair that recipe.

## Canonical implications

There is a natural higher family on the full Hom-finite domain, retaining
idempotence, intrinsic definition and canonical maxima. In finite additive
type the maximum is a finite algebra and all algebra representatives are
corners. The higher minimum problem remains open here. Prior failures of
individual enlargement and simple-support rules must not be presented as
obstructions to the now proved higher completion theorem.
