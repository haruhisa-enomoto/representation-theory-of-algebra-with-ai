# ARC, boundedness and symmetry in self-injective dimension one

Date: 2026-09-17T14:51:51+09:00
Agent: /root
Status: proved/agent; constructing-agent check, no independent audit or certified publication novelty
Scope: finite right modules over Artin algebras

Attribution update, 2026-09-17: the opposite regular id<=1 bound is
already unconditional, as recorded in gorenstein-symmetry-proof:1.
The [correction and proof](2026-09-17-150912-finite-regular-injective-dimension-and-wakamatsu-rank-transfer.md#attribution-correction-concerning-dimension-one)
remove it from the count of new conjecture implications. The conditional
rank equivalences proved below remain valid.

## The fixed-algebra implication

Let A be an Artin algebra with id(A_A)<=1. Then the following assertions
about this same algebra are equivalent:

1. ARC: Ext_A^{>0}(M,M direct_sum A)=0 implies M projective.
2. Every self-orthogonal M has pd_A M<=1.
3. BC: every self-orthogonal M has |M|<=|A|.
4. PIC: every Wakamatsu tilting T has |T|=|A|.
5. Every Wakamatsu tilting module is 1-tilting.
6. MSOC: every Wakamatsu tilting module is maximal self-orthogonal.

Here |M| counts distinct indecomposable summand types. As usual, 1-tilting
allows projective dimension zero. Each of these assertions also implies

    id(_A A)<=1.

Thus ARC supplies Gorenstein symmetry in the stated one-sided range.
Neither the other self-injective-dimension bound nor a hypothesis on an
endomorphism algebra is assumed. In particular this proves fixed-algebra
reverse arrows ARC=>BC and ARC=>PIC on this class.

## The one-syzygy argument

The useful modulewise statement does not require id(A_A)<=1. For any
self-orthogonal right M satisfying Ext_A^{>=2}(M,A)=0, its first syzygy
K is self-orthogonal and satisfies Ext_A^{>0}(K,A)=0.

Indeed take 0->K->P->M->0 with P finite projective. For i>=1,

    Ext_A^i(K,A)=Ext_A^{i+1}(M,A)=0,
    Ext_A^i(K,K)=Ext_A^{i+1}(M,K).

Applying Hom_A(M,-) to the same sequence gives an exact segment

    Ext_A^i(M,M) -> Ext_A^{i+1}(M,K) -> Ext_A^{i+1}(M,P).

Both outer terms vanish. The first uses self-orthogonality; the second
uses i+1>=2 and P in add(A). This includes i=1: no vanishing of
Ext_A^1(M,A) is needed. Hence K is an ordinary ARC witness whenever
pd M>1. Under ARC(A), K is projective and pd M<=1.

If id(A_A)<=1, the regular-Ext hypothesis is automatic for every M.
This proves (1)=>(2). Conversely a self-orthogonal ARC input M has
pd M<=1 by (2). In its projective presentation, Ext_A^1(M,K)=0 because
K is projective and Ext_A^1(M,A)=0. The presentation splits, so M is
projective. This proves (2)=>(1).

For symmetry, apply (2) to the injective cogenerator DA, which is
self-orthogonal. Then pd(DA_A)<=1, and ordinary Artin duality gives
id(_A A)<=1. There is no appeal to Gorenstein symmetry in this argument.

## Rank and Wakamatsu consequences

A self-orthogonal module M of pd<=1 has a Bongartz completion. For
completeness, choose finitely many extension classes generating
Ext_A^1(M,A) over the artinian base, and form an extension

    0 -> A -> E -> M^r -> 0

whose connecting map Hom_A(M,M^r)->Ext_A^1(M,A) is onto. The long
exact sequences give Ext_A^1(M,E)=Ext_A^1(E,M)=Ext_A^1(E,E)=0.
Both M and E have pd<=1. Therefore M direct_sum E is 1-tilting.
The usual tilting summand-count theorem gives |M|<=|A|, proving
(2)=>(3). It also shows that a full-rank self-orthogonal M of pd<=1
is already 1-tilting.

To prove (2)=>(5), let T be Wakamatsu tilting and use its proper core

    0 -> K_j -> T_j -> K_(j+1) -> 0,
    K_0=A, T_j in add(T), Ext_A^{>0}(K_j,T)=0.

By (2), pd T<=1. Every finite-pd right module X over the present A
has pd X<=1: a finite positive projective dimension m is detected by
Ext_A^m(X,A)!=0, whereas id(A_A)<=1. To recall the detection argument,
in a finite minimal projective resolution ending at P_m, vanishing of
Ext_A^m(X,A) makes Hom(P_(m-1),A)->Hom(P_m,A) onto. Since P_m is a
summand of a finite sum of A, this would split its differential and
contradict minimality.

The first two short exact core sequences show that K_1 and K_2 have
finite pd, hence pd K_2<=1. Properness and the first sequence now give

    Ext_A^1(K_2,K_1)=Ext_A^2(K_2,A)=0.

Consequently the second sequence splits, K_1 belongs to add(T), and
0->A->T_0->K_1->0 is a tilting coresolution of length one. This proves
(5), which implies (4) by the tilting summand-count theorem.

For any algebra, (3), (4), or (6) implies ARC: if M is an ARC input,
A direct_sum M is a self-orthogonal generator and is Wakamatsu tilting
(use the identity coresolution of A). BC or PIC forces all summands
of M to occur in A. For MSOC, apply maximality to T=A.

Finally under (1), the implications already proved give both BC and (5).
Every Wakamatsu T has full rank; if T direct_sum N is self-orthogonal,
BC forces N in add(T). This gives (6) and completes all equivalences.
The same proof also gives S-tau(A): a self-orthogonal tau-tilting module
has pd<=1 and full rank, so the completion argument makes it 1-tilting.
No converse from S-tau(A) is asserted.

## Universal consequences

Fix a commutative artinian base R and let C denote the existing universal
ARC--TC2--Nakayama equivalence class (claim 27, with claim 177 for MSOC).
Then each of the following restricted universal assertions has strength C:

- BC for every Artin R-algebra with id(A_A)<=1;
- PIC for every such algebra;
- every self-orthogonal module over every Iwanaga--Gorenstein Artin
  R-algebra of self-injective dimension at most one has finite pd;
- every Wakamatsu tilting module over every such Iwanaga--Gorenstein
  algebra is tilting.

C implies these statements by the fixed theorem. For the reverses,
restrict to self-injective algebras. There BC and PIC force every
self-orthogonal M to be projective by applying them to A direct_sum M.
The third statement does so because finite-pd modules over self-injective
algebras are projective. The fourth applied to the Wakamatsu module
A direct_sum M gives the same conclusion. Each therefore implies
TC2_all,R, and claim 27 supplies C.

Also C implies Gorenstein symmetry whenever either regular side has
injective dimension at most one: apply the fixed theorem to A or A^op.
This is not a proof of unrestricted C=>GSC, C=>BC, C=>PIC, or C=>IGWTC.

## Why dimension one matters

At a larger regular bound d, the displayed long exact sequence can have
nonzero Ext_A^{i+1}(M,P) for low i. Higher syzygies need not be
self-orthogonal. The failure is mathematical, not just a missing argument:
claim 153 gives a ten-dimensional 2-Iwanaga--Gorenstein algebra B over Q
(also over C) satisfying ARC, with a self-orthogonal simple L of infinite
pd and Ext_B^2(L,B)=k, all other positive regular Ext being zero.

Thus the conclusion that ARC forces every self-orthogonal module to have
finite pd cannot be extended from dimension one to dimension two. This
uses the existing agent proofs in claim 153; it is not a new counterexample
or an assertion that ARC=>BC/PIC fails in dimension two. The proof of
the positive theorem above is independent of that counterexample.

## Sources and canonical implications

The local catalog was checked first, followed by focused public searches
for self-orthogonality, one-dimensional Gorenstein hypotheses, ARC, and
boundedness. No exact literature attribution for the fixed equivalence
package was verified. No exhaustive forward-citation audit was completed;
no publication novelty is claimed.

The conjecture definitions and surrounding implications are in Enomoto,
*Maximal self-orthogonal modules and a new generalization of tilting
modules*, arXiv:2301.13498v2, source/arxiv-source.tex, lines 912--925
and 993--1010. Lines 584--592 recall the pd<=1 Bongartz completion.
Marczinzik, *On self-orthogonal modules in Iwanaga--Gorenstein rings*,
arXiv:2303.10433v1, source/arxiv-source.tex, lines 163--181 and
207--237, treats the periodic Cohen--Macaulay hypothesis; that hypothesis
is not used here. These sources locate the conjectures and standard
inputs; the new graph package is recorded as proved/agent.

Extend claim 22 with the one-syzygy criterion, the fixed equivalences,
the symmetry consequence and restricted universal identifications.
Update the map and ledger, including the owner's direction to seek
implications freely without centering the finite-cogenerator question.
No manuscript was edited, no computation was used, and no data/ file
was produced.
