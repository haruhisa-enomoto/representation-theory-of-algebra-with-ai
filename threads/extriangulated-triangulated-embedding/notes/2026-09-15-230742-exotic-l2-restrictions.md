# Restricting the exotic L₂ pretriangulation removes its obstruction

Date: 2026-09-15T23:07:42+09:00
Agent: Codex

## Outcome

Let k be algebraically closed and let C=proj P(L₂), with the exotic
pretriangulated structure constructed by Díaz Cabrera–Muro in
[arXiv:2608.15203v3](https://arxiv.org/abs/2608.15203v3).
Write (E_σ,s_σ) for its extension bifunctor and realization, without
assuming the octahedral axiom.

We prove the following at `proved/agent`:

Every additive subbifunctor F⊆E_σ for which (C,F,s_σ|F) is
extriangulated admits the realization sought in this campaign.
If F is proper, that structure is algebraic. If F=E_σ, its being
extriangulated makes it triangulated already, so the identity is a
realization.

This does not settle the octahedral axiom for the full exotic structure,
and does not settle the general extriangulated realization question.
It closes a specific new route: restricting the extensions of this
exotic pretriangulation cannot produce a counterexample.

## 1. Checked source and terminology

Javier Díaz Cabrera and Fernando Muro, *An exotic finite pretriangulated
category over any algebraically closed field*, arXiv:2608.15203v3,
revised 2026-08-23. The official arXiv record was checked and the
versioned source fetched with the repository helper. The source is
`references/items/arxiv/2608.15203v3/source/main.tex`.

The following locators were checked:

- lines 121–186: terminology, the main statement, the concrete inverse
  shift, and the explicit unresolved octahedral-axiom warning;
- lines 261–277: the Heller description and decomposition of exact
  pretriangles into minimal and trivial ones;
- lines 282–322: construction of the exotic structure from an algebraic
  one by a stably trivial twist, and comparison of their minimal triangles;
- lines 365–405: the algebra basis and the automorphisms ν and φ;
- lines 415–429: the chosen stable natural isomorphism is represented
  by the identity on every module without projective summands, since
  the socle annihilates such modules.

Here “pretriangulated” means Puppe's axioms, without Verdier's octahedral
axiom. It does not mean a pretriangulated dg category. The paper proves
nonalgebraicity and nontopologicality of its specified structure, but
explicitly does not know whether that structure satisfies the octahedral
axiom. Thus its main theorem is not a ready-made extriangulated example,
much less a counterexample to realization in an arbitrary triangulated
category. We use the source's construction, not an inference from its title.

## 2. The two structures and the radical comparison

Put Λ=P(L₂). It has vertices 1,2, arrows a₁,a₂ between them and
a loop b at vertex 1, with relations

    a₁a₂=b²,       a₂a₁=0.

Use the multiplication convention and projective-module maps of the
source. The corner and cross spaces have bases

    e₁Λe₁: e₁,b,b²,b³,      e₂Λe₂: e₂,c,  c=a₂ba₁,
    e₁Λe₂: a₁,ba₁,         e₂Λe₁: a₂,a₂b.

In particular Λ is symmetric, rad(Λ)^4=0, and
soc(Λ)=(b³,c). Write P¹=e₁Λ, P²=e₂Λ.

The source fixes an algebraic triangulation with inverse shift Ω_ν
given by twisting modules along ν, which negates all three arrows.
The exotic pretriangulation has inverse shift Ω_σ, where σ=νφ and

    φ(e_i)=e_i,       φ(a₁)=a₁,       φ(a₂)=a₂,
    φ(b)=b+b³.

The automorphisms ν and φ commute. Both inverse shifts fix the
isomorphism classes of P¹ and P². We use the inverse-shift description
of extensions:

    E_ν(C,A)=C(Ω_ν C,A),       E_σ(C,A)=C(Ω_σ C,A).

For either structure an inverse triangle

    Ω C --f--> A --i--> B --q--> C

realizes the extension f by the pair A --i--> B --q--> C.

Let rad E_ν and rad E_σ denote extensions for which f is a radical
map of projectives. There is a natural isomorphism of bifunctors

    θ: rad E_σ → rad E_ν                                  (1)

under which their realizations agree. We prove both assertions, since
agreement of the underlying additive category alone would not suffice.

Work first on the additive skeleton with chosen projective generators.
For each projective P there is an isomorphism

    ψ_P: P_ν → P_σ

which fixes each chosen primitive generator and applies φ to its
coefficients. This family is not a natural transformation of inverse
shift functors: that failure is part of the exotic construction.
However, its naturality defect on a projective-module map has matrix
entries in k b³. Indeed φ differs from the identity only by sending
the b coefficient to that coefficient times b³.

Every radical map of projectives kills this defect, since
rad(Λ)soc(Λ)=0. Consequently f↦fψ_C, for radical f:Ω_σ C→A,
is natural in C as well as A. The inverse family gives its inverse.
This proves (1), including the full bimodule actions. It extends from
the additive skeleton to C by equivalence.

For the realizations, start with a minimal inverse triangle for the
algebraic structure. The source constructs its exotic counterpart
with the same three unshifted objects A,B,C and the same maps i,q.
Its first map factors through M_σ≅M_ν, where M=coker q has no
projective summand. In this example the representative of that
isomorphism is the identity: φ acts identically on M because
soc(Λ) annihilates M. If p_ν:C_ν→M_ν and p_σ:C_σ→M_σ
are the quotient maps in this construction, then

    p_σ ψ_C=p_ν.

This equality follows directly from the coefficient description of
ψ_C, since their difference has values in M·soc(Λ)=0. The two
first maps therefore satisfy f_σ ψ_C=f_ν, while i,q are unchanged.
Thus θ identifies their extensions and their realizations.

Every radical extension has an inverse triangle which decomposes into
minimal inverse triangles and trivial ones. A trivial summand with
an invertible first map cannot occur, because radicality is invariant
under endpoint isomorphisms and direct-summand extraction. The remaining
trivial summands have zero first map and give split conflations in both
structures. Additivity and naturality of (1) therefore prove

    s_σ(f)=s_ν(θ(f)) for every f∈rad E_σ.                 (2)

This conclusion does not assert that rad E_σ itself is closed or
extriangulated. It compares the realization data on that subbifunctor.

## 3. A proper extriangulated restriction has only radical extensions

Suppose F⊆E_σ gives an extriangulated structure and contains a
nonradical extension. Extracting a matrix component between
indecomposables by biadditivity shows that F contains a nonradical
map Ω_σ P^j→P^i. The endomorphism rings are local and the two
indecomposables are nonisomorphic. Hence i=j and this component is
invertible. Its realization in the pretriangulated category is a
zero-middle conflation

    P^i → 0 → P^i.

Within (C,F,s_σ|F), Hom–F exactness now gives

    C(P^j,P^i) ≅ F(P^j,P^i)

for j=1,2. Both Hom spaces are nonzero by the displayed algebra
basis. Thus neither indecomposable is F-projective, and the only
F-projective object is zero.

The [finite-type theorem](2026-09-15-210730-finite-type-defect-reduction.md#5-absence-of-projectives-forces-a-triangulation)
applies: C is Hom-finite, k-linear, idempotent-complete and has two
indecomposables. It follows that the specified F structure is
triangulated, and in particular has zero-middle conflations for
every object as first term.

Take such an F-conflation A→0→C. In the ambient Puppe structure
its extension f:Ω_σ C→A is invertible, by Hom exactness for a
zero-middle pretriangle. Therefore pullback of this f induces an
isomorphism C(-,C)→E_σ(-,A). Since f lies in F, its image lies
in F(-,A). Hence F(-,A)=E_σ(-,A) for every A, and F=E_σ.

We have proved the contrapositive:

    F proper and extriangulated  ⇒  F⊆rad E_σ.           (3)

No octahedral axiom for the full pretriangulation was used. Its
Hom exactness and zero-middle behavior are Puppe-axiom consequences;
the finite-type theorem was applied only to the assumed extriangulated
restriction.

## 4. Realization of every valid restriction

If F is proper, (1)–(3) identify (C,F,s_σ|F) with the relative
structure (C,θF,s_ν|θF) on the algebraic triangulation. In particular
θF is closed: the extriangulated axioms transport across the natural
isomorphism of extension bifunctors with the matching realization (2).
Algebraicity survives closed relative substructures by Claim 3, whose
source check is in the
[initial survey](2026-09-15-204224-initial-literature-survey.md#recent-closure-results).
Thus every such proper restriction has a full extension-closed
algebraic triangulated realization, with its specified E and s.

If F=E_σ and the data are extriangulated, Nakaoka–Palu's
triangulated/extriangulated comparison applies because Ω_σ is already
an autoequivalence. Equivalently all maps are inflations and (ET4)
supplies the missing octahedral axiom. The full structure is then
triangulated and realizes itself. This is a conditional statement,
not a proof that (ET4) holds for the full exotic structure.

This proves the outcome for every additive subbifunctor whose
restriction is genuinely extriangulated. No assertion about arbitrary
unrelated extriangulated structures on proj Λ is made.

## 5. Consequence and remaining scope

The source supplies fresh nonenhancement data, but the particular
deformation is invisible on every proper extriangulated restriction:
its naturality defect lies in the socle, which radical extensions kill.
This explains why simply discarding extensions does not retain the
obstruction needed for this campaign.

The result is a comparison of specified structures, not the incorrect
inference that any triangulation on an algebraically triangulable
additive category must be algebraic. It also does not turn the
paper's unresolved octahedral axiom into a new campaign target.
Other nonenhanceable constructions and the general preservation
problem for adjoining shifts and cones remain open routes.

No computation was performed and no data files were produced.
The comparison was checked using the actual twist on projective
coefficients, the source's identity representative on nonprojective
modules, and the decomposition of radical pretriangles. No novelty
is claimed.

## Canonical implications

Record the checked distinction between exotic pretriangulated and
extriangulated input, and the positive result for all extriangulated
restrictions of this specific L₂ structure. The general realization
question is unchanged. This is a closed candidate route, not a
replacement target or a claim of campaign completion.
