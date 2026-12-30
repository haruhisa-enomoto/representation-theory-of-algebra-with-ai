# Injective Wakamatsu tests and Gorenstein symmetry

Date: 2026-09-13T11:02:12+09:00
Agent: /root
Status: proved/agent; not independently audited or novelty-certified

## 1. Statement and scope

Fix a field k. Unless explicitly stated otherwise, assertions below are
universal over finite-dimensional k-algebras, with finite left modules.
Let C denote the equivalent assertions in Claim 27, in particular
universal ARC, GNC, and NC. Let GSC denote universal Gorenstein symmetry.

Every WTC restriction in this note retains the hypotheses that T is
Wakamatsu tilting and pd_A T is finite, and the conclusion that T is
tilting. Define the following restrictions by their additional hypotheses:

- WTC_inj: T is injective, that is, id_A T=0.
- WTC_id1: id_A T<=1.
- WTC_cocomp: T belongs to add(U) for a classical cotilting A-module U.
- WTC_cotilt: T itself is classical cotilting.

Here a classical cotilting module has finite injective dimension, no
positive self-extensions, and a finite add(U)-resolution of D(A_A).
Finite projective dimension is not part of the definition of cotilting.

The result is

```text
WTC_inj <=> WTC_id1 <=> WTC_cocomp <=> (C and GSC),
WTC_cotilt <=> GSC.
```

Together with Claim 173, this distinguishes three completion tests:

| Additional hypothesis on a finite-pd Wakamatsu tilting T | Universal strength |
| --- | --- |
| T admits a tilting completion | C |
| T is already cotilting | GSC |
| T admits a cotilting completion | C and GSC |

The first row is inherited. The other two rows follow from the arguments
below. These are restrictions of WTC, not an equivalence between full WTC
and C together with GSC. Nor is their conjunction proved strictly stronger
than either member: the implication C=>GSC remains unproved here.

## 2. A fixed-algebra cotilting test

For a fixed Artin algebra A, write S_RL(A) for the one-sided assertion

```text
id(A_A)<infinity => id(_A A)<infinity.
```

Then, on finite left modules,

```text
WTC_cotilt,L(A) <=> S_RL(A).
```

For the forward direction, assume id(A_A) is finite. The left injective
cogenerator DA=D(A_A) is cotilting and has

```text
pd_A DA = id(A_A) < infinity.
```

The asserted WTC restriction makes DA tilting. Its finite tilting
coresolution of A consists of injectives, so id(_A A) is finite.

Conversely, let T be cotilting with pd_A T finite. A finite cotilting
resolution

```text
0 -> T_r -> ... -> T_0 -> DA -> 0,    T_j in add(T),
```

shows that pd_A DA is finite. Thus id(A_A) is finite. S_RL(A) gives
id(_A A) finite. The Wakamatsu property of T and the latter bound give a
finite add(T)-coresolution of A, as follows.

Put d=id(_A A). Choose a proper Wakamatsu coresolution, written as

```text
K_0=A,    0 -> K_j -> T_j -> K_(j+1) -> 0,
T_j in add(T),    Ext_A^{>0}(K_j,T)=0.
```

Dimension shifting in the second variable gives

```text
Ext_A^1(K_(d+1),K_d) = Ext_A^(d+1)(K_(d+1),A) = 0.
```

Each intermediate shift is justified by Ext_A^{>0}(K_(d+1),T_j)=0.
The sequence at j=d splits, so K_d belongs to add(T). Truncation gives
the required finite coresolution. Together with finite pd_A T and
self-orthogonality, this makes T tilting. For d=0 the same argument
directly gives A in add(T).

The splitting argument is Mantese--Reiten, Proposition 4.4(ii), not a new
homological lemma. Universally, applying this fixed-algebra equivalence
also to A^op gives WTC_cotilt<=>GSC.

## 3. Injective tests recover both NC and GSC

The implication WTC_inj,L(A)=>S_RL(A) uses DA exactly as above; DA is
injective as well as cotilting.

There is also a fixed implication WTC_inj,L(A)=>NC(A). Suppose A has
infinite dominant dimension. Let Q be a finite direct sum containing one
representative of every indecomposable projective-injective left module.
Every term of the minimal injective resolution of A lies in add(Q).
Since Q is injective, this resolution is Hom_A(-,Q)-exact. Thus Q is
Wakamatsu tilting, injective, and of projective dimension zero.

WTC_inj makes Q tilting. A finite coresolution of A by projectives in
add(Q) splits successively from its last nonzero term backwards. Hence
A belongs to add(Q), so A is self-injective.

Consequently, universally over finite-dimensional k-algebras,

```text
WTC_inj => NC and GSC => C and GSC.
```

The last identification of NC with C uses Claim 27 and retains its
proved/agent status and fixed-field scope. It is not being imported as
a standard all-Artin equivalence.

For comparison, a same-algebra sufficient condition can be proved without
Claim 27:

```text
GNC_L(A) and S_RL(A) => WTC_inj,L(A).
```

Indeed, an injective Wakamatsu T supplies an injective resolution of A
with every term in add(T). The terms of the minimal injective resolution
are summands of these terms. GNC_L(A) therefore gives add(T)=add(DA).
If pd_A T is finite, then pd_A DA is finite. S_RL(A) gives finite left
regular injective dimension, and Section 2 makes T tilting.

This proves the useful fixed-algebra sandwich

```text
(GNC_L(A) and S_RL(A))
    => WTC_inj,L(A)
    => (NC(A) and S_RL(A)).
```

It does not assert a fixed-algebra reverse from NC(A) to GNC_L(A).

## 4. C and GSC handle every cotilting-completable test

Assume C and GSC universally over the fixed field. Let T be a finite-pd
Wakamatsu tilting left A-module with T in add(U), where U is cotilting.

The right A-module DT is Wakamatsu tilting, by the self-duality of the
Wakamatsu definition. It has finite projective dimension, because
id_A T<=id_A U is finite. Moreover DU is a tilting completion of DT.
Claim 173, applied on the opposite module side, now gives

```text
C => DT is tilting => T is cotilting.
```

This step uses universal ARC on the endomorphism algebra appearing in
Claim 173. It does not assume that ARC(A) alone suffices.

T is now cotilting and has its originally assumed finite projective
dimension. GSC and Section 2 make it tilting. Therefore

```text
(C and GSC) => WTC_cocomp.
```

Every self-orthogonal module of injective dimension at most one admits a
cotilting completion: dualize the classical Bongartz completion theorem
for projective dimension at most one. Every injective module has such a
completion already in DA. We thus have

```text
WTC_cocomp => WTC_id1 => WTC_inj => (C and GSC),
```

which closes the claimed equivalence.

## 5. Sources, provenance, and limits of the novelty check

The ingredients are established ones, together with Claims 27 and 173:

1. Beligiannis--Reiten, *Homological and Homotopical Aspects of Torsion
   Theories*, Memoirs AMS 188 (2007), no. 883, Chapter IV, Section 3,
   Proposition 3.1, proves WTC=>GNC and WTC=>GSC. Its GSC argument is
   exactly the DA test reused here. Local text
   `references/derived/text/beligiannis-reiten-torsion-theories.txt`,
   lines 4892--4911; the source and side normalization were previously
   checked in the evidence for Claim 3. An author-hosted version is
   https://myweb.uoi.gr/abeligia/torsion.pdf.
2. Mantese--Reiten, *Wakamatsu tilting modules*, Journal of Algebra 278
   (2004), 532--552, Proposition 4.4(ii), p. 546,
   DOI 10.1016/j.jalgebra.2004.03.023. Local text
   `references/derived/text/mantese-reiten-wakamatsu-tilting-2004.txt`,
   lines 807--828. Section 2 gives the complete splitting argument used.
3. Enomoto, *Maximal self-orthogonal modules and a new generalization of
   tilting modules*, arXiv:2301.13498v2, source `arxiv-source.tex`,
   lines 392--455 for proper core categories and Wakamatsu self-duality;
   lines 578--593 for compatibility with classical tilting completion
   and the pd<=1 Bongartz theorem. These source passages were reread.
4. [Claim 173's proof](2026-09-13-101130-completable-wakamatsu-modules-and-complement-finiteness.md)
   and its [bounded novelty audit](2026-09-13-102857-restricted-wtc-and-complement-equivalence-novelty-audit.md)
   supply the dual-completion step. Claim 27 supplies NC<=>C at fixed-field
   universal scope.

The local catalog and targeted searches combining Wakamatsu tilting,
injective modules, cotilting completion, Nakayama, and Gorenstein symmetry
did not locate the displayed conjunction equivalence explicitly. The
checked classical source states the two consequences of full WTC, not
this characterization of its injective/cotilting-completable restrictions.
This is a limited search result, not a claim of absence from the
literature. The package is a source-derived reduction recorded here;
neither a new technique nor publication-level novelty is certified.

The broader exploratory comparisons WTC=>FDC, WTC=>SNC, and implications
from the rank/maximal-self-orthogonal conjectures yielded no established
new arrow in this pass. Huang's *Homological Dimensions Relative to
Preresolving Subcategories*, arXiv:1502.02354v1, was fetched and checked
at source lines 1956--1971 and 2054--2093: SNC on the opposite side is
equivalent to projectivity of every infinity-torsionfree module of pd<=1.
That characterization does not supply the self-orthogonality needed
for a Wakamatsu test. No claim here depends on filling that gap.

## 6. The remaining WTC obstruction under C and GSC

Assume C and GSC, and suppose T is nevertheless a counterexample to full
WTC over A. Then all the following are necessary:

- T admits neither a tilting completion nor a cotilting completion.
- 2<=pd_A T<infinity, and id_A T is at least two or infinite.
- Both id(_A A) and id(A_A) are infinite.

The first two statements follow from Claims 173 and 174. For the third,
finite id(_A A) would make T tilting by the splitting argument of Section 2;
GSC then excludes finite id(A_A) as well. This is a conditional description
of the remaining counterexample class, not a construction of one.

In particular, proving that a finite-pd Wakamatsu module always admits
one of these two kinds of completion would, together with the present
results, prove WTC<=>C and GSC universally. No such completion theorem
is established here, even conditionally on C and GSC. The existing
noncompletable pretilting examples do not settle it, because the
Wakamatsu hypothesis cannot be dropped.

## Canonical implications

- Add the fixed-field universal conjunction node and its three equivalent
  WTC restrictions, with proved/agent evidence.
- Identify WTC on cotilting modules with one-sided Gorenstein symmetry
  at fixed-algebra scope, and with GSC universally.
- Retain full WTC above this node. Finite injective dimension alone does
  not supply a cotilting completion, and such a completion is not provided
  for an arbitrary finite-pd Wakamatsu module.
- Neither C nor GSC is resolved or identified with the other. No new
  implication to FDC or SNC is asserted.
