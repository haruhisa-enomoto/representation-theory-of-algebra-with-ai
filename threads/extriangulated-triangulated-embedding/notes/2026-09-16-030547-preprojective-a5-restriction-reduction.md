# Restricting the type-A₅ octahedral counterexample

Date: 2026-09-16T03:05:47+09:00
Agent: Codex

## Outcome

For the specified Chen–Liu–Lu–Zhang pretriangulation on
C=proj Π(A₅) over F₂, every extriangulated restriction is one of
32 explicitly defined candidate subbifunctors. Twenty-nine candidates
agree with relative structures on an algebraic triangulation. The full
candidate is not extriangulated. The other two candidates are exchanged
by suspension. Thus this source reduces to one concrete remaining test,
not a general search over possible realization correspondences.

The reduction and comparison below are `proved/agent`, using the
identified source construction. Whether either exceptional candidate
satisfies (ET4) and its dual remains open here. Even if it does, failure
of a triangulated realization would require a separate proof.

A general projective-detection lemma is the main reusable ingredient.
It applies even when the ambient structure is only pretriangulated.

## 1. Projectives determine a restriction with enough projectives

Let (C,Σ,Δ) be a pretriangulated category, in the Puppe sense:
rotation, completion of morphisms, and the morphism axiom hold; no
octahedral axiom is assumed. Put E(Z,A)=C(Z,ΣA), with realization s
obtained by forgetting the last arrow of a distinguished pretriangle.

Suppose F⊆E is an additive subbifunctor and (C,F,s|F) is
extriangulated with enough F-projectives. Let P be its full class of
projective objects. Then

    F(Z,A) = { δ∈E(Z,A) : δh=0 for every h:P→Z,
                                      every P∈P }.       (1)

One inclusion follows from F(P,A)=0 and naturality. For the other,
choose an F-conflation

    K --j--> P_Z --p--> Z --ω⇢,

with P_Z projective. If δ satisfies the right-hand side of (1),
then δp=0. Hom exactness of this pretriangle, in the ambient Puppe
structure, gives

    C(K,A) --ω^#--> E(Z,A) --p^*--> E(P_Z,A)

exact. Hence δ=a_*ω for some a:K→A. Since ω belongs to F,
so does δ. This proves (1). Only Hom exactness, not ambient (ET4),
was used.

Consequently, on a Hom-finite, idempotent-complete k-linear category
with n indecomposable isomorphism classes, a fixed pretriangulation
has at most 2^n extriangulated restrictions. Indeed, any such
restriction has enough projectives by the
[finite-type theorem](2026-09-15-210730-finite-type-defect-reduction.md),
and its projective class is the additive closure of a subset of those
indecomposables. Formula (1) determines its extension subbifunctor;
the realization is already fixed by restriction.

This is a bound on restrictions of one specified pretriangulation,
not on all extriangulated structures on its additive category.

## 2. The checked type-A₅ construction

The source is Xiao-Wu Chen, Jian Liu, Xue-Song Lu, and Chencheng Zhang,
*A pre-triangulated category which is not triangulated*,
[arXiv:2608.09777v1](https://arxiv.org/abs/2608.09777v1),
local `source/2026CLLZ.tex`.

The following ingredients were checked in the source:

- Lines 473–583: Λ=Π(A₅) over F₂, projectives P_i=e_iΛ,
  1≤i≤5, and Σ induced by graph reflection ν(i)=6−i.
  The standard triangulation Δ₀ is transported from
  stable mod F₂[t]/(t⁶), and is therefore algebraic.
- Lines 350–421: an exact 3-Σ sequence
  X --u--> Y→Z→ΣX belongs to the pretriangulation associated
  with θ precisely when its complete Heller comparison at
  N=ker u equals θ_N in stable mod Λ.
- Lines 634–763: an indecomposable nonprojective module M has
  dimension vector (2,2,2,1,0), ΩM≅M_ν, and Ω²M≅M.
  Thus ΩM has dimension vector (0,1,2,2,2).
- Lines 765–807: the altered comparison θ_ε differs from θ₀
  only on the stable summands M,ΩM. It produces a pretriangulation
  Δ_ε with the same Σ.
- Lines 1064–1108: the specified Δ_ε fails the octahedral axiom.

The last assertion is `proved/literature`; it is not being inferred
from a nonenhancement statement. The source's finite-module calculations
have not been independently recomputed in this session.

## 3. All candidate subbifunctors

For I⊆{1,2,3,4,5}, define

    F_I(Z,A)={δ:Z→ΣA : δh=0 for all h:P_i→Z,
                                        all i∈I}.        (2)

Each is an additive subbifunctor of E. If an extriangulated
restriction of Δ_ε exists, Section 1 shows that it equals F_I,
where I indexes its indecomposable projectives.

For a Δ_ε triangle A→B→Z --δ-->ΣA, the contravariant defect
is

    D=coker[C(-,B)→C(-,Z)] = im C(-,δ).

Under mod C≅mod Λ, this is the module im δ. Therefore

    δ∈F_I  if and only if  D e_i=0 for every i∈I.        (3)

If N=ker(A→B), exactness of the 3-Σ sequence gives an actual
module isomorphism D≅ΣN. This is not just a stable isomorphism.

Suppose the triangle's comparison differs between θ_ε and θ₀.
Then N has a nonprojective direct summand isomorphic to M or ΩM,
because the twist is supported on precisely that stable orbit.
Over a finite-dimensional self-injective algebra, a specified
nonprojective indecomposable stable summand is an actual module
summand, after separating projective summands. Thus D has a
summand isomorphic to ΣM≅ΩM or ΣΩM≅M.

Their supports are respectively {2,3,4,5} and {1,2,3,4}.
It follows from (3) that no triangle labelled by δ∈F_I can
be changed by the twist if either

    I meets {2,3,4}, or {1,5}⊆I.                        (4)

For every such I, every Δ_ε triangle with last arrow in F_I
is also a Δ₀ triangle, with the same three maps, including δ.
Uniqueness of realizations of a fixed extension in either Puppe
structure then identifies the restricted realizations exactly.

The standard restricted structure (C,F_I,s₀|F_I) is
extriangulated. Here is the closure check. A standard deflation
g:B→Z belongs to F_I precisely when C(P_i,g) is surjective
for every i∈I, by the ordinary Hom–E sequence. This property is
closed under composition. The closed-subbifunctor criterion therefore
applies; see Enomoto,
[arXiv:2005.13381v1](https://arxiv.org/abs/2005.13381v1),
local `source/arxiv-source.tex`, lines 361–373, which states the
criterion from Iyama–Nakaoka–Palu, Proposition 5.5.
Chen's relative algebraicity theorem, recorded as Claim 3, now gives
an algebraic full extension-closed realization.

Thus all 29 subsets satisfying (4) give algebraic extriangulated
restrictions of Δ_ε. This conclusion does not assume in advance
that those restrictions are extriangulated.

## 4. The single remaining case up to equivalence

Exactly three subsets fail (4): ∅, {1}, and {5}.

For I=∅, F_I=E. If the full structure were extriangulated,
its specified Puppe realization would satisfy the octahedral axiom
by the triangulated/extriangulated comparison. This contradicts the
source's theorem. Thus this candidate is invalid.

Suspension sends P_1 to P_5 and P_5 to P_1, and preserves Δ_ε.
It identifies the realization data restricted to F_{1} with those
restricted to F_{5}. They are therefore either both extriangulated
or both invalid, and if valid they have the same realization answer.

We may consequently focus on the completely specified data

    C=proj Π(A₅) over F₂,
    F_5(Z,A)={δ:Z→ΣA : δ C(P_5,Z)=0},
    realization inherited from Δ_ε.                     (5)

The remaining twist is possible because the module M itself has
zero component at vertex 5. The support comparison alone cannot
remove it. The first test is (ET4) and its dual for (5), not the
ambient octahedral failure for Δ_ε. That failure was established
using a larger configuration; it cannot simply be inherited by (5).

Even a positive axiom check for (5) would not be a nonembedding
certificate. One would still need either a realization or an
obstruction to every triangulated target. In particular, a stable
quotient or an obstruction to an algebraic enhancement alone would
not settle that question.

## 5. A literature update on the earlier L₂ route

Ping He and Bo Le, *From Pre-triangulation to Triangulation:
Obstructions and Exact Lifting*,
[arXiv:2609.08684v1](https://arxiv.org/abs/2609.08684v1),
posted 2026-09-08, was fetched and checked in versioned source.
Its `source/From_Pre-triangulation_to_Triangulation.tex`, lines
262–269 (Theorem C), proves that the Díaz Cabrera–Muro structure on
proj P(L₂) is triangulated over every algebraically closed field.
Lines 2953–2997 identify the same ν,φ,σ and the relative comparison;
lines 3490–3516 conclude (TR4) from the exact-lifting construction.
This is a `proved/literature` update, not an independent campaign proof.

The original Díaz Cabrera–Muro version did leave (TR4) open. The
later theorem removes that uncertainty from the present literature
map. It does not change the earlier
[restriction comparison](2026-09-15-230742-exotic-l2-restrictions.md):
proper restrictions remain algebraic and the full structure realizes
itself. No new research target on its octahedral axiom is needed.

## Canonical implications

Record the projective-detection lemma and the exact type-A₅
restriction reduction. Add (5) to the live candidate map, with the
extriangulated-axiom check explicitly unresolved. Update the L₂
literature status without modifying the earlier note's historical
meaning. The unrestricted campaign remains open.

No computation was run and no data files were produced. The fetched
versioned source is held in the ignored literature workspace.
