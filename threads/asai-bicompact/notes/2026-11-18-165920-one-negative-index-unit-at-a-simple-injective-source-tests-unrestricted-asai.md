# One negative index unit at a simple injective source tests unrestricted Asai

Date: 2026-11-18T16:59:20+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

For a finite left module M let g(M) denote its minimal projective presentation index in the basis of the indecomposable projectives. For N let g*(N) denote the index of DₖN over the opposite algebra in the corresponding coordinates. The [separate ordered bound](2026-11-18-165559-opposing-projective-indices-and-generic-presentations-give-every-field-finite-detection.md#an-explicit-bound-for-separate-presentations) gives a witness of dimension at most d+d²mn for orthogonal generators whose index sum is nonnegative, with d,m,n their algebra and module dimensions.

**Theorem.** Fix a field k and any integer b≥1. The unrestricted Asai conjecture over k is equivalent to its assertion for bicompact pairs with finite generators M,N for which g(M)+g*(N) has coordinate −1 at a single scalar source and every other coordinate is at least b. One may also impose global dimension at most two and radical fifth power zero. The simple at that source is injective and has projective dimension one. The torsion generator has projective dimension at most one and the torsion-free generator has injective dimension at most one; their basic sums each consist of the two k-bricks described in the [two-brick theorem](2026-11-18-165147-two-bricks-of-homological-dimension-one-on-each-side-test-unrestricted-asai.md). The chosen cogenerator uses repeated copies of one brick. Dually a single unit at a scalar sink with projective simple of injective dimension one suffices.

## The first scalar sink

Suppose there is a counterexample over k. Take faithful three-layer data A,X,Y over k as in the [projective-coefficient construction](2026-11-18-164934-every-faithful-two-dimensional-mark-generates-a-cyclic-coefficient-in-a-failure.md#encoding-every-pair-by-the-projective-coefficient). Let P₁→P₀ be a minimal projective presentation of the incoming X. In the Morita generator use

    P=P₀ ⊕ (P₁ ⊕ Aᵇ⁺²),            L=End_A(P)ᵒᵖ,

with idempotents f,e for the first and second positions. The old target Y′=Hom_A(P,Y) has dimₖ eY′≥b+2 since Y≠0. Add the first scalar sink o with right coefficient eL and marks e,j, where j gives the old presentation. The generated pair on the resulting algebra B is given by M₀=Mₑ⊕M_f and N₀=(Y′,eY′,id), as in the two-brick construction. Its finite and arbitrary witness tests are equivalent to the original ones. Adding the redundant regular summands only enlarges the full idempotent e and leaves these arguments valid.

Each summand of M₀ is a quotient of its indicated induced projective by one copy of the simple projective Pₒ. Therefore

    g_B(M₀) = [Ind_L^B(L e)] + [Ind_L^B(L f)] − 2[Pₒ].

On the original simple positions the positive sum is the class of Ind_L^B(L). Its multiplicities are the multiplicities of indecomposable projectives in P, so each is at least b+2. Induction of an old projective is the old-vertex projective on B and adds no summand at o. The unique new coordinate of g_B(M₀) is −2.

Take a minimal injective copresentation 0→N₀→νPᵤ→νPᵥ over B. The multiplicity of Pₒ in Pᵤ equals dimₖ Hom_B(Sₒ,N₀)=dimₖ eY′ since the sink is scalar. Thus that multiplicity is at least b+2. This estimate uses the socle of the actual transported cogenerator.

## The source coordinate and the compensating multiplicity

Pass to D=End_B(Pᵤ⊕(Pᵥ⊕B))ᵒᵖ with idempotents u,v for its two positions and write M′ for the transport of M₀. Projective classes and their coordinates transport by Morita equivalence. In particular Du corresponds to Pᵤ. Adjoin the scalar source s to D with mixed left module Dv and denote the enlarged algebra by H. Use the two-brick pair (M,Nᵤ⊕Nᵥ) on H. Its incoming module is the identity attachment M=(vM′,M′,id). Put a=dimₖ vM′, which is positive because v is full. The two outgoing modules are dual to the projective quotients on the opposite algebra marked respectively by hᵒᵖ and v.

Write ι for the inclusion of old projective classes into K₀(proj H). For the source projective P_s, restriction to D gives Dv, and its source dimension is one. All induced old projectives have source part zero. Since M has projective dimension at most one, its minimal index is the alternating class of its entire projective resolution. Restricting that resolution to D gives a projective resolution of M′, and taking source dimensions gives coefficient a at P_s. Consequently

    g_H(M) = a[P_s] + ι(g_D(M′)−a[Dv]).

On the opposite algebra each defining projective quotient for the two outgoing modules has kernel one copy of the simple projective at the new scalar position. The two dual indices in the same left-projective coordinates are thus

    g*_H(Nᵥ) = ι[Dv]−[P_s],          g*_H(Nᵤ) = ι[Du]−[P_s].

Take as cogenerator N=Nᵥᵃ⊕Nᵤ. This changes neither the torsion-free class nor either witness test. The sum simplifies to

    g_H(M)+g*_H(N) = ι(g_D(M′)+[Du]) − [P_s].

Every old coordinate except the transported o position was already at least b in g_D(M′). At o the addition of [Du] raises −2 to at least b. This proves the asserted pattern. The radical and global-dimension bounds, brick properties and homological dimensions follow from the two-brick construction. The source simple is injective, and the kernel of its projective cover is the nonzero old projective Dv, so its projective dimension is one. The converse implication uses that these are ordinary finite-dimensional algebras over the specified field. Taking opposites proves the sink assertion.

## What the single negative coordinate measures

For any finite common orthogonal Z of the two tests, injectivity of the minimal presentation of M on its evaluations gives g_H(M)(Z)≤0, and surjectivity of the copresentation of N gives g*_H(N)(Z)≤0. In particular

    dimₖ Z_s ≥ b Σ_{i old} dimₖ Hom_H(Pᵢ,Z),

where the old projectives Pᵢ are taken once up to isomorphism. The source dimension can be arbitrarily large relative to those old evaluations even for this single missing index unit. The count of negative coordinates alone gives no bound on that source dimension.

## A sufficient condition at the exceptional source

There is a direct positive test on the other side of this bound. Consider a bicompact pair over k with index sum κ having only the coefficient −r<0 at a scalar source s. Write P₁→P_s→S_s for a minimal projective presentation of the source simple. Its first term is supported on the old vertices and records the outgoing arrows with their projective multiplicities. If S_s belongs to F, it is injective and g*(S_s)=[P_s]. Adjoining r copies to the cogenerator clears the negative coefficient with no old cost. If S_s belongs to T, adjoining r copies to the torsion generator instead increases the index by r([P_s]−[P₁]). It suffices that κ_old≥r[P₁] in old coordinates, meaning that the old part of κ dominates the indicated projective multiplicities. In either case the generated pair is unchanged and the ordered-index theorem proves functorial finiteness. Every ordinary simple is in one half of a torsion pair. Thus in a failure with r=1 and all other coefficients at least b, S_s must be torsion and some outgoing projective multiplicity at s exceeds its corresponding old coefficient, hence exceeds b. Dualizing gives the analogous test at a sink.

## Canonical implications

The ordered-index stratum and the full conjecture are separated by just one negative unit in a projective coordinate. The other coordinates can have arbitrarily large positive lower bounds while the two witness tests retain their original content.
