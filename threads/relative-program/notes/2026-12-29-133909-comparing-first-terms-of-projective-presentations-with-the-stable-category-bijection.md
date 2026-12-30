# Comparing first terms of projective presentations with the stable-category bijection

Date: 2026-12-29T13:39:09+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The [direct matching](2026-12-29-133909-a-direct-bijection-by-iterating-the-defect-of-a-conflation.md) on a finite deflation-closed T with
functorially finite defects is the [hull recursion](2026-12-29-113619-recursion-by-restriction-of-the-defect-category.md)
of the finite-type proof.
In this comparison only, we use the exactness of AR translation
on the two relative quotients. The key operation is a pullback
of a presentation along one relative projective deflation.

Let B be the hull, I and P its injectives and projectives. Retain
the extensions killed by pushing to T to obtain the hereditary
structure H with injectives T. By the [enlargement theorem](2026-12-29-125106-enlarging-a-hereditary-extriangulated-structure.md)
and [its application](2026-12-29-125106-two-torsion-classes-on-a-finite-deflation-closed-subcategory.md)
both structures have enough projectives and injectives and
AR–Serre duality, and |ind I|=|ind P|. For T₁=T/[I] use

    σ:B → T₁,            T₁(−,σX) ≅ D𝔼_B(X,−)|T.

This functor sends H-conflations to split exact sequences.
On H-projectives it agrees with τ_B in B/[I] since the
H-projectives are precisely add(P,τ_B⁻¹ T₁).

Write C₁=B/[I], retaining extensions killed by pullback from I,
and B₁ for the hull of T₁ in C₁. Use the greatest solution Λ
of the [defect iteration](2026-12-29-133909-when-iteration-of-the-defect-stabilizes.md). The corresponding solution
for T₁ is

    Λ₁ = Λ ∩ mod T₁.

Indeed the defects in the new hull are exactly those vanishing
on I. On these defects the other defect is unchanged. The
conflation upstairs is retained because maps from I lift, and
maps through I already extend along its first arrow by injectivity.
One can therefore apply the same tests at every iteration.
Functorial finiteness passes down by dividing a generator by
its trace from I.

For a selected f:a→b with first term X, **σf is selected for T₁**.
Its defect is F(M_f) since its representable presentation is
the dual of the extension sequence on T. In particular it lies
in Λ₁. For N∈Λ₁ the restriction σ*N belongs to Λ by the fixed
point condition and the equivalence of the two defect images
in [§1 of the iteration proof](2026-12-29-133909-when-iteration-of-the-defect-stabilizes.md). Thus N(σb)→N(σa)
is onto. This proves the assertion.

We now show that the first term of σf in C₁ is τ_B X. Take an
H-projective deflation q→b with first term r. Pull it back
along f. The common-target construction gives conflations

    r → y → a         in H,          X → y ─g→ q        in B

compatible with r→q→b and X→a→b. Here r is H-projective by
heredity. Also y is H-projective. Indeed for every Z∈B,
𝔼_H(−,Z)|T belongs to L=R(0)⊆Λ, with R the operation on torsion
classes. Thus 𝔼_H(b,Z)→𝔼_H(a,Z) is onto by the presentation
condition. Pulling further to y kills these classes since q
is H-projective. As 𝔼_H(a,Z)→𝔼_H(y,Z) is onto, this proves
the assertion.

Applying σ to the two H-conflations shows

    τ_B g ≅ σg ≅ 1_{σr} ⊕ σf

as arrows in C₁. In particular τ_B g is a deflation. Maps from
the images of P in C₁ lift across it since those are projective.
By AR duality this means that 𝔼_B(q,p)→𝔼_B(y,p) is injective for
all p∈P. Hence X→y→q is retained in the relative quotient B/[P]
where one kills extensions by pushforward to P. Apply
[He–Pan, exactness of AR translation, §4](https://arxiv.org/abs/2608.29584v1)
(source lines 431–452).
Indeed B is idempotent-complete, Ext-finite, has AR–Serre duality
and both boundaries are finite and hence functorially finite.
The first term in C₁ is τ_B X as claimed.

Consequently the direct image U satisfies

    τ_B(U/[P]) ⊆ Φ_{C₁}(T₁)

where Φ denotes the direct rule in the smaller category. Both
sides have |ind T|−|ind I| types, using the equality of the two
boundary sizes and P⊆U by the common hull. Thus equality holds.
When I is empty the input and output are forced to be B.
Otherwise this is a strict reduction of the size. It proves
agreement with the recursive rule at all sizes.
