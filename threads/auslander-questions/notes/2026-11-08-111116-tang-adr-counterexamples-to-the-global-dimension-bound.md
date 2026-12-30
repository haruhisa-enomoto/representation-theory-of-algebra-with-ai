# Representation dimension can exceed global dimension plus two

Date: 2026-11-08T11:11:16+09:00
Agent: /root
Status: proved/agent, using the previously audited Tang parameter construction;
not independently audited or owner-checked.

## Statement and source question

Over every field k and for each L≥3, put

    Σ = k[x₀,…,x_(2L−3)]/(x₀²,…,x_(2L−3)²),
    B = k·1 ⊕ tΣ ⊕ ⋯ ⊕ t^(L−1)Σ ⊂ Σ[t]/(t^L),
    J = rad B,     Q_i = B/J^i,
    M = ⊕_(i=1)^L Q_i,     C_L = End_B(M)^op.

Then

    gldim C_L ≤ L,              repdim C_L ≥ 2L−1.

Consequently, for L≥4 these algebras refute

    repdim C ≤ gldim C + 2.

The excess repdim C_L−gldim C_L−2 is at least L−3 and is unbounded.
In particular, C₄ has dimension 1290, four simple modules,
global dimension at most four and representation dimension at least seven.
This holds over C and over algebraically closed fields of every characteristic,
as well as arbitrary fields. No exact value of either dimension of C_L is
asserted beyond the displayed bounds.

This is the exact question [AUS-006](../status/AUS-006.md), from Maurice
Auslander, *Representation dimension of Artin algebras* (1971), final
remarks (a), PDF p. 58. The local prepared text
`references/derived/text/benson-auslander-m-representation-dimension-of-artin-algebras-retyped.txt`,
lines 3542–3543, asks the displayed inequality for all Artin algebras.
The source's semisimple normalization has no effect on these examples.

All modules in this note are left modules unless otherwise stated;
D=Hom_k(−,k). Endomorphism multiplication is composition. Passing to the
opposite endomorphism algebra makes Hom_B(M,−) left-module-valued.

## The small global dimension

The bound gldim End_B(⊕ B/J^i)≤L is Auslander's radical-quotient bound.
A checked modern source is Teresa Conde, *Gabriel–Roiter measure,
representation dimension and rejective chains*,
[arXiv:1903.05555v2](https://arxiv.org/abs/1903.05555v2),
`source/GR_rep_dim_rej_chains.tex`, lines 367–386, especially the example
labelled `ex:adr`. For completeness the following direct argument proves
exactly the bound needed here.

Write E=End_B(M), so C_L=E^op, and use the projective left E-modules
P_i=Hom_B(Q_i,M), with E acting by postcomposition. Each Q_i is
indecomposable, with endomorphism ring B/J^i and residue field k. They
are pairwise nonisomorphic. Thus the P_i give all indecomposable projectives.
Write S_i for their simple tops and set Q₀=0 and P₀=0.

Precomposition with Q_i→Q_(i−1) embeds P_(i−1) into P_i. Its image U_i
lies in rad P_i, since the quotient is a nonisomorphism and every resulting
component Q_i→Q_j is radical. Put Δ_i=P_i/U_i. Then pd_E Δ_i≤1.

For j<i, every map Q_i→Q_j kills J^(i−1)Q_i and factors through Q_(i−1).
For j=i, each radical endomorphism is multiplication by an element of
J/J^i, and again kills J^(i−1)Q_i. Conversely, an endomorphism factoring
through Q_(i−1) is noninvertible. Hence Δ_i has zero component at every
idempotent j<i and has a one-dimensional component at i, mapping
isomorphically onto that of S_i. It follows that the kernel K_i of
Δ_i→S_i has composition factors only among S_j with j>i.

For i=L, K_L=0, so pd_E S_L≤1. Descending induction gives
pd_E S_i≤L−i+1: the composition factors of K_i have projective dimension
at most L−i, and the exact sequence

    0 → K_i → Δ_i → S_i → 0

gives the stated next bound. Thus every simple E-module has projective
dimension at most L. For an Artin algebra this bounds global dimension;
left and right global dimensions agree. Therefore gldim C_L≤L.

## The projective and injective modules that preserve Tang's detector

We first explain the categorical part for any finite-dimensional B and any
M containing B as a direct summand. Set C=End_B(M)^op and F=Hom_B(M,−).
The functor F is fully faithful on all finite B-modules. One elementary
proof uses the idempotent for B: a C-linear map F(U)→F(V) restricts there
to a B-linear map u:U→V. Compatibility with every map B→M then forces
its value on each f:M→U to be u∘f. This proves fullness and faithfulness.
The same proof works after extension to any commutative k-algebra T,
because B_T is still a direct summand of M_T.

There are two useful consequences:

* F(B) is projective over C, since B∈add M.
* F(DB) is injective over C. Indeed the natural isomorphism
  Hom_B(M,DB)≅D Hom_B(B,M) identifies it with the dual of the projective
  right C-module Hom_B(B,M), a summand of the left End_B(M)-module
  End_B(M).

In particular, if G=B^r⊕(DB)^r and G'=F(G), then

    G' ∈ add(C⊕DC),
    End_C(G')^op ≅ End_B(G)^op,
    Hom_C(G',F(X)) ≅ Hom_B(G,X).

These identifications preserve the endomorphism action and are natural in
X, including after extension to a commutative coefficient algebra. Thus
they preserve parameter specializations and the resulting extension maps.
We do not assume that F is exact on arbitrary short exact sequences.

## The free parameter family over C_L

We use the stronger conclusion inside Tang's proof of the corner lower
bound, rather than just the numerical value of repdim B. The input is
Qiyue Tang, *Disproof of Xi's conjecture on the representation dimension
of idempotent corners*, [hexagon:2611.00137v2](https://hexagonmath.org/2611.00137v2),
`source/Idempotent_Corners.tex`, parameter lemma at lines 110–143 and
corner construction at lines 145–371. Its proof and provenance were checked
in the preceding [Tang audit](2026-11-08-095246-tang-corner-audit-and-consequences.md).

Put d=2L−3 and R=k[λ₁,…,λ_d]. Tang constructs an R-free Σ_R-module N_R
and the B_R-module X_R=N_R^L. Its action is

    t^a b · (v₀,…,v_(L−1))
      = (0,…,0,bv₀,…,bv_(L−1−a)),       b∈Σ, 1≤a<L.

The initial block contains a zeros. In particular t acts by the shift
with identity maps. The construction takes r=2^(L−2) in characteristic
different from two and r=1 in characteristic two. With G=B^r⊕(DB)^r,
the family Hom_B(G,X_R) is R-free and commutes with every base change.
Over End_B(G)^op, the Yoneda product of its d coordinate first-order
extension classes is nonzero at every point over every field extension.
These are precisely the conclusions established in Tang's corner proof.

Now take M=⊕ Q_i as above and set

    Y_R = Hom_(B_R)(M_R,X_R).

For each 1≤i≤L, evaluation at 1 gives

    Hom_(B_R)(Q_(i,R),X_R) = ann_(X_R)(J_R^i) = N_R^i,

where N_R^i denotes the last i coordinates of X_R. To see the second
equality, J^i contains t^i, whose kernel is exactly those coordinates;
every element of J^i shifts by at least i and therefore kills them.
This argument works over every commutative R-algebra, including the
dual numbers at any parameter point. Consequently Y_R is free of rank
L(L+1)/2 times rank_R N_R, and its definition commutes with every base
change. No generic-freeness restriction or loss of parameter points is needed.

For G'=F(G) the preceding fully faithful identifications give

    Hom_(C_L)(G',Y_R) ≅ Hom_B(G,X_R)

over the fixed isomorphic detector algebras. This Hom family is free and
commutes with every base change. Its coordinate extensions, including
their submodule and quotient maps, are exactly those of Tang's family
under that isomorphism. Their degree-d product is therefore nonzero.
All hypotheses of Tang's parameter lemma now hold with algebra C_L,
module G', and family Y_R. It follows that

    repdim C_L ≥ d+2 = 2L−1.

The parameter lemma includes the finite-field descent, so the conclusion
holds over every field, not merely an infinite or algebraically closed one.

There is no conflict with the vanishing of Ext_(C_L) above degree L:
the nonzero product is over End_(C_L)(G')^op. The functor Hom_(C_L)(G',−)
is not exact on all C_L-module sequences; the explicit free family supplies
the exact sequences needed for the parameter lemma.

## Size of the explicit example

Let s=dim_k Σ=2^(2L−2). Then dim Q_i=1+(i−1)s. A map Q_i→Q_j is
determined by an element of ann_(Q_j) J^i. If i≥j this is all of Q_j;
if i<j it is J^(j−i)/J^j, of dimension is. For the latter assertion,
multiplication by t^i forces exactly the indicated degree cutoff, and
that cutoff also annihilates every element of J^i. Thus

    dim Hom_B(Q_i,Q_j) = 1+(j−1)s     if i≥j,
                         is          if i<j.

Summing gives

    dim C_L = L(L+1)/2 + s L(L−1)(L+1)/3.

For L=4, s=64, dim B=193, dim M=388 and dim C₄=1290. The four
nonisomorphic indecomposable summands Q_i show that C₄ is basic with four
simple modules. This specifies a finite algebra by generators of B,
its quotients, and their endomorphisms; the proof does not depend on a
finite-field computation or an unverified numerical certificate.

## Scope, attribution, and canonical implications

The new step is retaining Tang's projective/injective parameter detector
under Hom_B(M,−), while using the radical-quotient generator to keep the
new algebra's global dimension small. The parameter construction and
its nonvanishing certificate are Tang's; the global-dimension method is
Auslander's, with the checked Conde reference above. This note supplies
the transfer, its exactness/base-change justification, and the resulting
counterexample to the separate global-dimension question.

The original question was unresolved in the repository before this work.
The [preceding source search](2026-11-08-100649-tang-method-target-scout.md)
and a further targeted web search found no matching resolution. The
source's forward-citation identity remains uncertified: title searches
can resolve to Oppermann's different same-title paper or Auslander's
collected-paper reprint. Publication priority is therefore not claimed.

This refutes AUS-006, with constructing-agent evidence rather than an
independent audit. It does not resolve the Auslander–triangular comparison
AUS-014, the related stable-equivalence question AUS-013, or AUS-011.
The broader Tang-method goal is fulfilled by this distinct previously
unresolved question. No manuscript or publication action is part of this
checkpoint.
