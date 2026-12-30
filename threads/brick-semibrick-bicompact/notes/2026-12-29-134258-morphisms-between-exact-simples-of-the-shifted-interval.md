# Mixed extension bounds for shifted simples of the two hearts

Date: 2026-12-29T13:42:58+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Assume the algebraically closed minimum-model hypotheses of the
[two tilting faces](2026-12-16-133602-the-two-tilting-faces-detected-by-induction-at-a-stage.md).
Use [the filtration and nilpotent matrices](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md)
and their notation at a sufficiently late finite stage S⊂F.

    ℰ=J^⊥∩V,      𝒟=G[1]∗J,       H₋=J^⊥∗J[−1],       H₊=G[1]∗V.

Use u,v for the stage-simple coordinates in K₀, valid on every
derived object and nonnegative on ℰ. Denote the U_i,T_s lists by
negative and positive stage simples, respectively. Denote the
simple H₋-socle of each U_i by L_i and the simple H₊-top of each
T_s by R_s. Write

    u(L_i)=e_i−N e_i,         v(L_i)=−E' e_i,
    u(R_s)=−D' e_s,           v(R_s)=e_s−M e_s.

The nonnegative matrices N,M have zero diagonal. The remaining
simples of H₋,H₊ are respectively the T_s,U_i.

## Shifted simple objects

As J and G are both nonzero on the tail, there are indices i,s
with

    L_i=Q_i[−1],       R_s=K_s[1],             Q_i∈J, K_s∈G.

Indeed J[−1] is subobject closed in H₋ and G[1] is quotient closed
in H₊. Use a simple subobject and a simple quotient respectively.
All lengths

    d=|Q_i|,     e=|K_s|,     x=|U_i|,     y=|T_s|

go to infinity uniformly over choices of such indices, with
ordinary B-dimensions. For any fixed nonzero P∈t and U∈f,

    ext¹_B(P,K_s) → ∞,             ext¹_B(Q_i,U) → ∞.             (1)

For the proof recall the [fixed extension bound](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md)
and [filtrations of one sign](2026-12-29-130818-filtrations-by-labels-of-just-one-sign-at-every-stage.md).
The escape of x,y is part of the simple target theorem. A nonzero
member of ℰ consequently has length tending uniformly to infinity.
Every proper ordinary quotient of K_s lies in V. Indeed if it has
a nonzero quotient in G, then the corresponding quotient of K_s
in G shifts to an epimorphism in H₊ as its kernel also belongs to G.
This contradicts simplicity. Hence a bounded sequence of K_s would
consist eventually of negative B-labels, since a nonzero proper
f-quotient would belong to V∩f⊆ℰ.

There are only finitely many such bounded negative labels. For those
in the ambient class this follows from the equal-class test in each
vector and the negative label property. The others are covered by
the [exterior label bound](2026-12-12-205617-escape-or-stabilization-of-all-interval-simples-at-a-strict-cut.md).
Alternatively use the opposite minimum model. Fix a proposed repeated
K_s=K. Choose a positive label P₀ with p(P₀)<p(K) and
Ext¹_B(P₀,K)≠0 by the fixed extension bound and vanishing absolute
weights on long labels. Here p denotes absolute separator weight.
Every such nonsplit middle belongs to f by the two label signs.
Indeed its t-radical would otherwise map onto P₀ with nonzero
intersection with K by nonsplitting. The f-quotient is then a
proper quotient of K, forcing the middle into t against the weight.
But P₀∈J eventually, so the map P₀→K[1] is epic in H₊ by simplicity.
Its extension middle therefore lies in V, hence in ℰ. This is
impossible at bounded length. This proves e→∞, and the dual
argument proves d→∞.

To see (1) choose a negative B-label Z⊂K_s with K_s/Z∈f, using
a filtration by negative labels. If Z has length tending to infinity,
the fixed bound applies to Ext¹_B(P,Z), which injects into
Ext¹_B(P,K_s) since Hom_B(P,K_s/Z)=0. Otherwise pass to a subsequence
with Z bounded. Then K_s/Z is eventually nonzero and belongs to
V∩f. Its one-sign filtration by negative labels admitting S has a
first nonzero term Z' of length tending to infinity with f-quotient.
Thus ext¹_B(P,K_s/Z) goes to infinity by the same injection. In
passing to ext¹_B(P,K_s) the only loss is bounded by ext²_B(P,Z),
bounded in terms of P and the bound on |Z|. This proves the first
limit. Dualize for the second.

## The extension between two shifted simples

For any shifted pair let r=ext¹_B(Q_i,K_s). Then

    r ≤ min(D'ᵢₛ,E'ₛᵢ) ≤ min((d+x)/y,(e+y)/x).                    (2)

Suppose r>0. Use a basis to give a joint map Q_i^r→K_s[1].
It is epic in H₊ by simplicity of the target, and after shifting
by −1 it is monic in H₋ by simplicity of L_i and independence.
Its ordinary extension middle Z belongs to both hearts, hence
to ℰ. Indeed Z is the kernel in H₊ and cokernel in H₋. Thus

    0 ≤ u_i(Z) = D'ᵢₛ−r.

Use the column map Q_i→K_s[1]^r similarly, reading v_s, for the
second bound. Finally

    [Q_i]+[U_i] = Σ_j N_ji[U_j]+Σ_l E'ₗᵢ[T_l],
    [K_s]+[T_s] = Σ_j D'ⱼₛ[U_j]+Σ_l M_ls[T_l].

Taking ordinary dimensions proves (2).

More generally the extension middle for Q_i^a→K_s[1]^b belongs to
ℰ whenever the columns are linearly independent as elements of
Ext¹_B(Q_i,K_s)^b and the rows are linearly independent in the
corresponding a-fold sum.

The fixed-module bounds (1) do not by themselves give a lower
bound on r for the moving pair.

## The first kernel in the mixed extension space

Write Yᵢ=U_i/L_i in H₋ and Zₛ=rad_{H₊}(T_s). For the shifted pair
there are ordinary short exact sequences

    0 → U_i → Yᵢ → Q_i → 0,          0 → K_s → Zₛ → T_s → 0.

There is a natural exact sequence

    0 → Hom_B(U_i,T_s) → Ext¹_B(Q_i,K_s) → Ext¹_B(Yᵢ,Zₛ)
             → Ext¹_B(U_i,Zₛ) ⊕ Ext¹_B(Yᵢ,T_s),

where the last arrow is restriction and pushforward. In particular
a crossing forces r>0.

For the argument use Yᵢ,Zₛ∈ℰ, with Yᵢ∈t and Zₛ∈f. The map of
Hom spaces Hom(Yᵢ,T_s)→Hom(U_i,T_s) is an isomorphism by the
[nonlinear factorization](2026-12-29-130818-opposite-label-maps-which-fail-linearity-over-a-stage.md),
since every nonzero map U_i→T_s is nonlinear over S. Dually the
same is true of Hom(U_i,Zₛ)→Hom(U_i,T_s). Pullback embeds
Ext¹(Q_i,K_s) into Ext¹(Yᵢ,K_s) by Hom(U_i,K_s)=0. The kernel
of the pushforward from Ext¹(Yᵢ,K_s) to Ext¹(Yᵢ,Zₛ) is identified
with Hom(Yᵢ,T_s), since Hom(Yᵢ,Zₛ)=0. Its restriction to U_i
vanishes since Hom(U_i,Zₛ)→Hom(U_i,T_s) is onto. This proves
exactness through the first Ext group. Conversely a class at
Ext¹(Yᵢ,Zₛ) killed by both last tests lifts first to Ext¹(Yᵢ,K_s).
Its restriction to U_i maps to zero in Ext¹(U_i,Zₛ), so it is
already zero by the latter Hom surjectivity. Thus it lifts from
Ext¹(Q_i,K_s) as required.

## Extremal multiplicity estimates for simple objects of 𝒟

For an arbitrary index i put A_i=L_i[1], for an arbitrary index
s put B_s=R_s. Use only active indices, meaning L_i≄U_i and
R_s≄T_s. They give objects of 𝒟. Indeed in H₋ a simple object
belongs to either ℰ or 𝒟[−1]. A simple L_i in ℰ must equal U_i
by the admissible embedding L_i→U_i and exact simplicity of U_i.
The argument in H₊ is dual.

Let W be a nonzero simple for the exact structure on 𝒟 and put

    a_i=hom_D(A_i,W),        b_s=hom_D(W,B_s).

Each of the vectors a,b is nonzero, by taking a simple subobject of
W[−1] in H₋ and a simple quotient of W in H₊. Every proper
H₋-quotient of W[−1] lies in ℰ. Indeed projecting further to its
torsion-free quotient would otherwise give an epimorphism in H₋
to a nonzero object of 𝒟[−1] with nonzero kernel, also in 𝒟[−1]
by subobject closure. Similarly every proper H₊-subobject of W
belongs to ℰ.

For any a_i>0 and 1≤m≤a_i we therefore have

    −u(W) ≥ m(e_i−N e_i),               v(W) ≤ m E'e_i.

Use the embedding L_i^m→W[−1] furnished by m independent maps
and the nonnegative coordinates of its quotient. The other
heart gives, for b_s>0 and 1≤l≤b_s,

    v(W) ≥ l(e_s−M e_s),               −u(W) ≤ l D'e_s.

In particular every pair in the two supports satisfies

    a_i ≤ D'ᵢₛ,                b_s ≤ E'ₛᵢ.                          (3)

One can use the simultaneous versions by summing the terms on
the right over any chosen submultisets of the socle and top.
Taking W=B_s or W=A_i also gives

    hom_D(A_i,B_s) ≤ min(D'ᵢₛ,E'ₛᵢ)

for all active indices. The objects A_i,B_s are exact simples
of 𝒟 by simplicity in one of the two finite hearts. For shifted
indices this recovers the first inequality of (2).

These estimates require exact simplicity. A fixed positive
B-label need not remain exact simple in 𝒟 on a cofinal sequence.
A nonsplit extension of that label by a negative B-label with
middle in t yields a proper subobject in 𝒟 eventually, by the
corresponding triangle in h.

In fact for each pair in (3),

    a_i + b_s − 1 ≤ hom_D(A_i,B_s).                                (4)

Every nonzero morphism of exact simples of 𝒟 is monic after
shifting by −1 into H₋. Otherwise its image there would be both
a proper quotient of the source, hence in ℰ, and a subobject
of an object of 𝒟[−1], impossible. Dually it is epic in H₊.
Composition through W therefore has no zero products between
nonzero vectors of the two indicated Hom spaces. The projective
dimension bound for the Segre variety gives (4) over the
algebraically closed field. In particular the same lower bound
by one plus the sum of the Hom dimensions minus one for each
arrow applies to any directed path of exact simples with these
ends. A nonisomorphism along such a path strictly decreases the
H₊-length and strictly increases the H₋-length.
