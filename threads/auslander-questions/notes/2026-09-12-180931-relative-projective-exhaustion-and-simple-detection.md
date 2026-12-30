# Relative-projective exhaustion and detection of simple modules

Date: 2026-09-12T18:09:31+09:00
Agent: /root

This note investigates AUS-035 for finite-dimensional algebras over an
algebraically closed field k. It proves a reduction and a representation-finite
case, not the general question. The arguments are proved/agent, using the
identified literature theorem in Section 4. No publication-priority claim is
made.

## 1. The source question and its Nakayama special case

Let Y be a covariantly finite coresolving subcategory of finite left A-modules.
Write its successive minimal left approximations as

    K_0=A,   0 → K_i --a_i→ T_i → K_{i+1} → 0,
    0 → A → T_0 --d_0→ T_1 --d_1→ T_2 → ⋯ .

The maps a_i are monomorphisms because Y contains the injectives. Auslander
and Reiten, *Homologically finite subcategories* (1992), Proposition 4.9
and its preceding paragraph, prove that the T_i are Ext-projective in Y
and ask whether their summands exhaust all the indecomposable
Ext-projectives. The imported source is
`references/items/papers/benson-auslander-reiten-homologically-finite-subcategories/original/homologically-finite-subcategories.pdf`,
PDF p. 36. This page was visually checked using the repository renderer;
its prepared text is
`references/derived/text/benson-auslander-reiten-homologically-finite-subcategories.txt`.

For Y=inj A the hypotheses hold: injective envelopes are minimal left
approximations, extensions split, and monomorphisms between injectives
split. Every object of Y is Ext-projective in Y. The displayed sequence
is precisely the minimal injective resolution of A. Thus AUS-035 includes
the generalized Nakayama conjecture over the stipulated algebraically
closed field. This specialization imposes a substantive obstacle even
when Y has finitely many indecomposables.

Write C for the Ext-projective objects of Y. Since Y is coresolving,
dimension shifting along injective coresolutions inside Y gives

    Ext_A^j(C,Y)=0 for every j>0.

In particular, any finite sum of objects of C is self-orthogonal.
Applying Hom_A(−,Y') to each short exact sequence above is exact for
every Y' in Y, by the approximation property. Wakamatsu's lemma also
gives Ext_A^1(K_i,Y)=0 for i>0, and shifting in the second argument
gives Ext_A^{>0}(K_i,Y)=0.

## 2. A finite endomorphism algebra detects each approximation term

Assume C=add T, with T basic and finite. Put

    B=End_A(T),       N=Hom_A(A,T),
    P_i=Hom_A(T_i,T).

These are left B-modules, with B acting by postcomposition. Evaluation
at 1 identifies N with T as a vector space with its natural B-action.
For an indecomposable Q in add T let S_Q be the simple top of the
indecomposable projective left B-module Hom_A(Q,T).

**Proposition.** The complex

    ⋯ → P_2 → P_1 → P_0 → N → 0

is a minimal projective B-resolution. Consequently, for every i≥0,

    multiplicity of Q in T_i = dim_k Ext_B^i(N,S_Q).

Here Ext^0 means Hom. In particular, Q is omitted from the whole
approximation sequence if and only if Ext_B^i(N,S_Q)=0 for every i≥0.

**Proof.** Exactness follows from the Hom-exactness in Section 1, and
the P_i are projective because T_i belongs to add T. It remains to
check minimality. If d_i were outside the categorical radical, it
would have an invertible component between indecomposable summands.
There would then be a nonzero split epimorphism p:T_i→Q' factoring
through d_i, with section s. But p a_i=0, so

    (1−sp)a_i=a_i.

The endomorphism 1−sp is not invertible, contradicting left minimality
of a_i. Thus every d_i is radical. The duality from add T to the
projective left B-modules sends these to radical differentials;
the resulting projective resolution is minimal, including its
augmentation. Applying Hom_B(−,S_Q) gives zero differentials. Since
k is algebraically closed, each indecomposable projective has a
one-dimensional Hom-space to its own simple top and zero Hom-space
to the other simple tops. This proves the formula. ∎

## 3. What an omitted simple would require

The Wakamatsu symmetry used here is standard; it is also recorded in
Enomoto's source cited below, lines 452–458. The verification fixes the
module sides and the particular coresolution needed for this reduction.

The module N in Section 2 is Wakamatsu tilting over B. Here this means
that it is self-orthogonal and there is an exact sequence

    0 → B → N^0 → N^1 → ⋯

with terms in add N which remains exact under Hom_B(−,N).

To verify this directly, apply Hom_B(−,N) to the projective resolution
in Section 2. For X in add T there is a natural isomorphism

    Hom_B(Hom_A(X,T),Hom_A(A,T)) ≅ Hom_A(A,X).

The resulting cochain complex is the underlying exact coresolution
of A. Its positive cohomology vanishes, proving Ext_B^{>0}(N,N)=0.
Its degree-zero kernel gives the double-centralizer isomorphism

    End_B(N) ≅ End_A(A) ≅ A^op.

Indeed, the displayed kernel consists exactly of maps A→T_0 whose
image lies in the kernel A of d_0; its identification with End_B(N)
is induced by precomposition. The isomorphism is therefore compatible
with the natural A^op-action on N, not merely a dimension equality.

Take a projective A-resolution ⋯→E_1→E_0→T→0. Self-orthogonality of
T makes its image under Hom_A(−,T) exact, giving

    0 → B → Hom_A(E_0,T) → Hom_A(E_1,T) → ⋯ .

All terms are in add N. The double-centralizer isomorphism identifies
its image under Hom_B(−,N) with the original projective resolution
of T. This proves the required Hom-exactness.

**Consequence.** If id_B S_Q=d<∞, then Q occurs among T_0,…,T_d.
In particular an omitted Q would have id_B S_Q=∞.

For otherwise Ext_B^i(N,S_Q)=0 for 0≤i≤d by Section 2. Write the
Wakamatsu coresolution as 0→L_j→N^j→L_{j+1}→0, with L_0=B.
Successive long exact sequences, using these vanishings and
id_B S_Q=d, give

    Hom_B(B,S_Q) ≅ Ext_B^1(L_1,S_Q) ≅ ⋯
                  ≅ Ext_B^{d+1}(L_{d+1},S_Q)=0,

a contradiction. For d=0 the first isomorphism uses the vanishing
of Hom_B(N^0,S_Q) and Ext_B^1(N^0,S_Q), the latter supplied by
injectivity of S_Q. The same endpoint reasoning applies for d>0.

This is a restriction on the corresponding simple over End_A(T),
not a claim that its injective dimension over A is finite. Neither
finiteness of C nor self-orthogonality alone establishes the required
nonvanishing in the general case.

## 4. Finite occurrence and the representation-finite case

Suppose only that finitely many different indecomposable summands
occur among all T_i. Let U be their basic sum. The Hom-exact
coresolution of A shows that U is Wakamatsu tilting. If Q is any
Ext-projective of Y, then U⊕Q is self-orthogonal by Section 1.
Consequently:

* If U is maximal self-orthogonal, every such Q belongs to add U,
  and AUS-035 holds for this Y.
* If Q is omitted, U is a Wakamatsu tilting module which is not
  maximal self-orthogonal.

Here maximal self-orthogonal means that U⊕M self-orthogonal implies
M belongs to add U. These assertions do not assume that all of C
has a finite additive generator.

Enomoto, *Maximal self-orthogonal modules and a new generalization
of tilting modules*, arXiv:2301.13498v2, Theorem A, proves that a
Wakamatsu tilting U is maximal self-orthogonal when U^perp has
finitely many indecomposables. Checked source locators are
`references/items/arxiv/2301.13498v2/source/arxiv-source.tex`,
lines 289–298 (the theorem), 392–445 (the coresolution definition
and Wakamatsu tilting conventions), and 446–450 (higher Ext
vanishing in coresolving categories). The paper uses right modules;
apply it to A^op for the left-module convention here. Perpendiculars
use all positive Ext degrees on both sides of this comparison.

It follows that AUS-035 holds whenever the finite occurrence
condition holds and U^perp is representation-finite. In particular,
**AUS-035 holds for every representation-finite A**, without a finite
global-dimension assumption: finite occurrence and finiteness of
U^perp are then automatic. This is an agent corollary of the checked
literature theorem, not a new theorem about Wakamatsu tilting modules.

## 5. Evidence and remaining work

The existing forward-citation audit for the original source is
`data/auslander-questions/citations/homologically-finite-subcategories.json`.
OpenAlex resolved the 1992 chapter, DOI 10.1017/CBO9780511661853.002,
and completed 28 records; Semantic Scholar returned HTTP 429.
This is incomplete combined coverage and does not certify priority
or that the general question remains open in all later literature.
The present note contains no computational claim or new data output.

The outstanding mathematical step is to rule out an omitted relative
projective in representation-infinite type. With C=add T it is exactly
the all-degree simple-detection problem in Section 2. Finite occurrence
would instead reduce a counterexample to failure of maximal
self-orthogonality for a Wakamatsu tilting module. Without either
finiteness assumption, neither finite endomorphism-algebra reduction
is available as stated.

## Canonical implications

AUS-035 has a proved/agent representation-finite case, using Enomoto's
theorem, and an exact simple-detection reduction when C has a finite
additive generator. Its full algebraically closed finite-dimensional
scope is unresolved in this campaign. The owner's fresh pool goal
remains active and is not completed by these partial results.
