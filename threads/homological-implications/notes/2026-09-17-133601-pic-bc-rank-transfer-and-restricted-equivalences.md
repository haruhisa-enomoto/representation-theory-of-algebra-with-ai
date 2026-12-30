# PIC and BC: rank transfer and restricted equivalences

Date: 2026-09-17T13:36:01+09:00
Agent: /root
Status: proved/agent for the deductions below; checked by the constructing agent, not independently audited or owner-checked
Scope: finite right modules over Artin algebras for Sections 1--2; finite-dimensional algebras over each fixed field k for Sections 3--5

## 1. Definitions and the current comparison

For a finite module X, write |X| for the number of isomorphism classes of
indecomposable summands, and |A| for the number of simple types of A.
BC(A) asserts |X|<=|A| whenever Ext_A^{>0}(X,X)=0.
PIC(A) asserts |T|=|A| whenever T is Wakamatsu tilting.
There is no projective-dimension hypothesis in PIC.

The current universal comparison remains

    BC_all => PIC_all => C_all,
    C_all = ARC_all = MSOC_all = weak MSOC_all = TC2_all
          = GNC_all = AGC_all = NC_all.

The first arrow and PIC=>ARC are from Enomoto; the identification with
MSOC uses claim 177. This investigation proves no reverse between these
three classes and no new arrow from FDC_all or WTC_all to PIC_all or BC_all.
The constructions below distinguish universal arrows from fixed-algebra
implication schemata.

Standard Artin duality gives BC(A)=BC(A^op) and PIC(A)=PIC(A^op): it
preserves indecomposable types and self-orthogonality, and Wakamatsu
tilting is self-dual. These are unconditional side equalities, unlike
WTC's finite-projective-dimension side symmetry.

## 2. Restrictions already controlled by C

### Injective and projective Wakamatsu modules

For every fixed Artin algebra A, PIC restricted to injective right
Wakamatsu modules is equivalent to GNC_R(A).

Indeed, if T is injective and Wakamatsu tilting, a proper add(T)-
coresolution of A is an injective resolution. Each term of the minimal
injective resolution is a summand of the corresponding term of that
resolution. GNC_R therefore forces every indecomposable injective to
belong to add(T), so |T|=|A|.

Conversely let I be the sum of the injective types occurring in the
minimal injective resolution of A. There are finitely many such types.
I is self-orthogonal and that resolution is Hom_A(-,I)-exact, so I is
Wakamatsu tilting. The restricted PIC implies |I|=|A|, which is GNC_R.

By duality, PIC restricted to projective right Wakamatsu modules is
equivalent to GNC_L(A). Equivalently, a projective Wakamatsu module has
full rank exactly when it is a projective generator, hence tilting;
this matches the pd=0 WTC equivalence in claim 173.

Consequently, universally over each fixed field, both restrictions are
equivalent to C. So is PIC restricted to Wakamatsu modules admitting a
tilting completion: C gives tilting by claim 173, hence full rank;
the converse follows by restricting further to projective modules,
each of which belongs to add(A). The unrestricted finite-pd PIC case
is not settled by this argument.

### Self-injective algebras

For a fixed self-injective Artin algebra A,

    BC(A) <=> PIC(A) <=> TC2(A).

For a self-orthogonal X, the module A direct_sum X is self-orthogonal,
since A is both projective and injective, and is Wakamatsu tilting by
the split coresolution of A. Either numerical conjecture forces X to
be projective. Conversely TC2 makes every self-orthogonal X projective,
which proves BC. If T is Wakamatsu tilting, TC2 makes it projective;
the first embedding A->T^0 splits because A is injective. Thus T is a
projective generator and PIC holds.

Universally, BC and PIC restricted to self-injective algebras therefore
both have strength C, by claim 27.

### Gorenstein-projective modules

For every fixed Artin algebra A, BC restricted to self-orthogonal
Gorenstein-projective right modules is equivalent to GPC_R(A). For
such an X, A direct_sum X is again self-orthogonal Gorenstein-projective;
the bound forces X projective. The converse is immediate. Universally
over each fixed field this restriction also has strength C (claim 27).
None of these equivalences makes arbitrary self-orthogonal modules
Gorenstein-projective or Wakamatsu tilting.

## 3. An exact rank-defect transfer

Use the algebra of claim 176 and its primary proof:

    C0=k[epsilon]/(epsilon^2), N=D(_A A),
    B=[[A,0],[N,C0]], jX=(X,0), Q=fB=(N,C0),

where C0 acts on N through C0->k. For every nonzero A, B is connected,
right Kasch, has center C0, dimension 2 dim A+2 and |B|=|A|+1.
It satisfies findim_L(B)=0 and WTC_L(B).

For every finite right A-module X, set U_X=jX direct_sum Q. Then

    Ext_B^i(jX,V)=Ext_A^i(X,Ve),  i>=0,
    Ext_B^{>0}(jX,Q)=Ext_A^{>0}(X,N)=0,
    Ext_B^{>0}(Q,-)=0.

Thus U_X is self-orthogonal if and only if X is. The functor j is
fully faithful, so it preserves indecomposables and distinguishes their
isomorphism types. The module Q is indecomposable because fBf=C0 is
local, and is not any jX because Qf is nonzero. Therefore

    |U_X|=|X|+1,
    |U_X|-|B|=|X|-|A|.                              (1)

Moreover pd_B U_X=pd_A X, including infinity. If X is Wakamatsu tilting,
so is U_X: inflate its proper add(X)-coresolution of A and add the split
Q-coresolution of Q. Hom(-,jX) exactness is the old properness;
Hom(-,Q) exactness follows from injectivity of N. This argument needs
no finite-pd hypothesis. All the algebra properties and Ext formulas
are proved in the [original triangular-transfer note](2026-09-13-123023-wakamatsu-counterexample-lifts-and-left-right-symmetry.md),
Sections 2--5; only the arbitrary-self-orthogonal extension and numerical
consequences are added here.

Equation (1) transports either sign of a PIC rank defect and every BC
excess. It does not turn an arbitrary self-orthogonal X into a Wakamatsu
module. In particular this is not a BC-counterexample-to-PIC-counterexample
construction.

## 4. Universal reductions and their exact quantifiers

For P equal to BC or PIC, each of the following is equivalent over
finite-dimensional algebras over the same fixed field:

1. P holds for every algebra.
2. P holds for every connected right-Kasch algebra with center C0.
3. P holds for every algebra with findim_L=0.
4. For every A, FDC_L(A) implies P(A).
5. For every A, WTC_L(A) implies P(A).
6. For every A, SNC_R(A) implies P(A).

The forward directions are restrictions. A hypothetical P counterexample
lifts to B by (1). The old construction gives items 2--5's premises at B.
For item 6, every nonzero finite right B-module has a simple quotient,
which embeds in B because B is right Kasch. Thus Hom_B(X,B) is nonzero
for every nonzero X, proving SNC_R(B) already in degree zero.

Duality and replacement by A^op allow either side of FDC, WTC or SNC
in these schemata, since P itself is side-invariant. In particular even
proving the same-side fixed-algebra implication FDC_R(A)=>P(A), or
WTC_R(A)=>P(A), for every A would settle P universally. One uses B^op
for those orientations, not an unproved symmetry of finitistic dimension.

These schemata must not be confused with

    FDC_all => P_all, WTC_all => P_all, SNC_all => P_all.

Those universally quantified conjecture implications remain open here.
We have not proved that any fixed-algebra schema is false: they are
of equivalent strength to P, which itself remains open.

## 5. The completion route from PIC to BC

If a self-orthogonal X is a summand of a finite Wakamatsu tilting T,
then PIC(A) gives |X|<=|T|=|A|. More concretely, Enomoto's finite-cover
theorem says that if X^perp has a finite cover, then X admits a
projectively Wakamatsu tilting Bongartz completion. This proves the
conditional bound under that cover hypothesis and PIC(A).

Universal completion is not an available lemma. Enomoto's example
labelled ex:mso-not-wak, borrowed from Rickard--Schofield, has a simple
S(1) of pd two that is maximal self-orthogonal but not Wakamatsu tilting.
Any self-orthogonal T containing S(1) must lie in add(S(1)); hence there
is no Wakamatsu completion at all. Thus its perpendicular has no finite
cover. This refutes that completion strategy, not PIC=>BC.

The more recent Chang--Tang full-rank pretilting examples over
quasi-hereditary complex algebras additionally show why one cannot
replace Wakamatsu tilting by self-orthogonality plus full rank, or assume
a tilting completion from finite pd and full rank. They are not BC or
PIC counterexamples: the rank is equal to |A|, and the module is not
Wakamatsu tilting.

Our four-corner ARC--MSOC transfer also does not by itself count summands:
for its input T, the self-orthogonal F(T) is projective over the host.
The host has 2|A|+2|T| simple types. Its projectivity detects membership
in add(T), not the equality |T|=|A|. No rank-sensitive replacement
producing an ARC witness from a PIC rank defect was constructed here.

## 6. Source checks and novelty boundary

The local reference catalog was checked before public discovery.
Sources below were read in their local TeX versions; originals were unchanged.

- Haruhisa Enomoto, *Maximal self-orthogonal modules and a new generalization
  of tilting modules*, arXiv:2301.13498v2, source/arxiv-source.tex:
  lines 438--454 (Wakamatsu self-duality and endomorphism-side duality),
  575--603 (Bongartz completion and finite covers), 999--1032 (BC/PIC and
  exact categories), 1062--1102 (known implications and injective-support
  argument), 1359--1372 (maximal self-orthogonal non-Wakamatsu example).
  The projective/injective restricted equivalences above are formal
  completions of these arguments, not certified new literature gaps.
- Dajun Liu, Jiaxuan Feng, Hanpeng Gao, *Projectively Wakamatsu Tilting
  Modules over One-Point Extensions*, arXiv:2604.10118v1,
  source/4PWT-___2.tex, lines 303--325 and 362--399: ordinary Ext
  comparisons and lifting an already projectively Wakamatsu tilting module
  when the gluing module belongs to its perpendicular. These are related
  transfer antecedents, not completion of arbitrary self-orthogonal modules
  or the zero-finitistic-dimension numerical reduction proved here.
- Wen Chang, Quanyu Tang, *Tilting Completion and Full-Rank Self-Orthogonal
  Modules*, arXiv:2608.20722v2, source/Tilting-completion-self-orthogonal.tex:
  lines 124--138 and 231--262 (abstract and main existence theorem); the arXiv page
  was checked for the current version. The existing claim 67 records the
  full-rank implications and refutations; no new refutation is imported.
- Classical asymmetric-cover and triangular-transfer antecedents remain
  those checked in claim 176's original note, Section 7.

On 2026-09-17T13:36:01+09:00, tools/reference_citations.py arxiv:2301.13498v2 returned seven
deduplicated citing works: the one-point-extension paper; Chang--Tang;
omega-left approximation dimensions under stable equivalence;
On the Wakamatsu tilting conjecture; Tilting-completion for gentle algebras;
On self-orthogonal modules in Iwanaga--Gorenstein rings; and Resolving
dualities and applications to homological invariants. Semantic Scholar
returned seven records and OpenAlex one, both with complete provider
pagination. This is provider coverage, not exhaustive literature coverage;
not all returned papers were read in full. The focused search did not
establish a new unrestricted comparison of PIC and BC, or certify novelty
of the deductions in this note.

## Canonical implications

Extend claim 19 with the fixed-algebra restricted equivalences, retaining
the distinction between literature antecedents and agent deductions.
Extend claim 176 with exact rank-defect preservation and the resulting
BC/PIC reductions, without creating a duplicate construction claim.
Keep PIC=>BC, C=>PIC, FDC_all=>PIC/BC and WTC_all=>PIC/BC open.
The separate boundedness-counterexample thread remains parked; no
counterexample campaign was resumed. No manuscript, computation or data
output is part of this checkpoint.
