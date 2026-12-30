# Nonprojective modules which start no short chain can have identical composition factors

Date: 2026-09-12T10:06:10+09:00
Agent: /root

Status: proved/agent. The proof works over every field. QPA checks over
Q and F₂ are supplementary; neither owner checking nor publication priority
is asserted.

Campaign accounting was corrected in the
[source-scope note](2026-09-12-102049-clarify-source-scope-and-correct-pool-completion.md).
The mathematical proof below remains valid; the final paragraph's claim
that this completed the renewed goal is withdrawn. The nonprojective
restrictions were considered in our records, not identified as separate
original questions certified open in the literature.

## The questions and the result

Auslander–Reiten, *Modules determined by their composition factors*,
Illinois Journal of Mathematics 29 (1985), 280–301,
[DOI 10.1215/ijm/1256045730](https://doi.org/10.1215/ijm/1256045730),
printed p. 295, asks whether two indecomposables with the same composition
factors must be isomorphic if neither starts a short chain (AUS-041).
The following paragraph asks the same conclusion when both functions
X↦length Hom(M,X), for indecomposable X, depend only on the composition
factors of X (AUS-042).

Both assertions are false even when both modules are nonprojective and
noninjective. More generally, over every field k and for every r≥2 there
is a connected split basic algebra of dimension r²+4r with r pairwise
nonisomorphic, nonprojective, noninjective bricks M_i such that:

- every M_i has projective dimension one;
- all M_i have the same square-free composition class;
- no M_i starts a short chain;
- for every i, dim_k Hom(M_i,X) depends only on [X] when X is indecomposable.

Here a short chain means two nonzero maps U→V→τU with U and V
indecomposable, exactly as in the source's introduction, printed p. 280.
There is no condition on their composite. The requirement that V be
indecomposable matters.

The earlier [projective examples](2026-09-07-131025-projective-defects-in-composition-questions.md)
already refuted the literal questions. The new result settles the
nonprojective branches left uncertified in their dossiers. It does not
recount the earlier wording correction as a new result.

We use finite left modules, with path products in composition order.
An arrow i→j acts from the space at i to the space at j. Write P_i=Ae_i,
I_i=D(e_iA), S_i for the corresponding simple, and τ=DTr.

## An eight-dimensional example

Let A=kQ/J², where J is the arrow ideal and Q has arrows

    a:1→2,   b:2→1,   c:1→3,   d:2→4.

All paths of length two vanish. Define M and N by

    dim M = dim N = (1,1,0,0),
    M_a=1, M_b=0;     N_a=0, N_b=1.

Every other arrow map is zero. Their tops are respectively S_1 and S_2,
so M and N are nonisomorphic. Commuting with the single nonzero arrow
forces both scalar components of an endomorphism to agree. Thus
End(M)=End(N)=k, and both modules are indecomposable. Their composition
classes are [M]=[N]=[S_1]+[S_2].

There are minimal projective resolutions

    0 → P_3 --c--> P_1 → M → 0,
    0 → P_4 --d--> P_2 → N → 0.

Here P_3=S_3 and P_4=S_4. The nonzero kernels lie in the radicals of
the projective covers, so M and N are nonprojective, of projective
dimension one.

Apply Hom_A(−,A) to the presentation of M. The resulting right-module
map is

    e_1A → e_3A,     e_1↦c, b↦cb=0.

The target has basis e_3,c, and the image is kc. The cokernel is the
simple right module at 3. Dualizing gives τM=S_3. The identical
calculation for d gives τN=S_4.

If X is indecomposable and Hom(X,S_3)≠0, a nonzero map X→S_3 is an
epimorphism. Since S_3 is projective, it splits; hence X≅S_3.
But Hom(M,S_3)=0. Thus no indecomposable X supports nonzero maps
M→X→τM. Similarly, N starts no short chain. This proves the claimed
failure of the nonprojective AUS-041 assertion over every field.

## The Hom-length functions

For any finite module X, applying Hom_A(−,X) to the displayed
presentation identifies

    Hom(M,X) = ker(X_c:X_1→X_3),
    Hom(N,X) = ker(X_d:X_2→X_4).

Since 3 is a sink and c is its only incoming arrow, coker X_c is the
multiplicity space of S_3 in top X. A nonzero such quotient splits off
a copy of the projective simple S_3. Therefore X_c is surjective for
every indecomposable X other than S_3. Treating X=S_3 separately yields

    dim Hom(M,X) = max(0, dim X_1 − dim X_3),
    dim Hom(N,X) = max(0, dim X_2 − dim X_4)

for every indecomposable X. The algebra is split basic, so each dim X_i
is a composition multiplicity. Both functions consequently depend only
on [X], proving the failure of the nonprojective AUS-042 assertion.
The two functions need not equal each other; the question requires each
separately to factor through composition classes.

## Removing injectivity and obtaining arbitrarily many witnesses

Fix r≥2. Start with the oriented cycle on old vertices 1,...,r, with
arrows a_i:i→i+1 (indices modulo r). At every i attach two new vertices
p_i and q_i and arrows

    u_i:p_i→i,       c_i:i→q_i.

Let A_r be the path algebra modulo all old-cycle paths of length r
and every length-two path containing any u_i or c_i. Thus every path
of length at least two involving a new arrow vanishes. The old-vertex
quotient is B_r=kC_r/J^r. Its dimension is r². The new vertices and
arrows add 4r basis elements, so dim A_r=r²+4r. This is a connected
split basic finite-dimensional algebra.

Let M_i be the inflation of B_re_i, with zero spaces at all new
vertices. It is uniserial of length r, with top S_i, and contains each
old simple once. Its endomorphism ring is k: it has a one-dimensional
space at every old vertex, and its r−1 nonzero arrow maps force all
endomorphism scalars to agree. The different tops distinguish the r
modules.

The projective cover over A_r has precisely one extra radical summand,
giving the minimal resolution

    0 → S_{q_i} --c_i--> A_re_i → M_i → 0.

The dual presentation is e_iA_r→e_{q_i}A_r. The latter module has basis
e_{q_i},c_i. The map sends e_i to c_i and every nonconstant incoming
path to zero, by the relations. Consequently

    τM_i = S_{q_i}.

This is a projective simple. The splitting argument above proves that
no M_i starts a short chain. The same projective presentation and the
unique incoming arrow at q_i give, for every indecomposable X,

    dim Hom(M_i,X) = max(0, dim X_i − dim X_{q_i}).

All desired Hom-length properties follow.

It remains to check noninjectivity, since adding the p_i vertices was
not needed for the preceding properties. Put j=i−1 modulo r. The
old-cycle injective I_j over B_r is M_i: its paths ending at j have
lengths 0,...,r−1, so its top is S_i and its socle is S_j. Over A_r,
the injective D(e_jA_r) has the same old part and one additional
one-dimensional space at p_j, with u_j mapping nontrivially to its
socle S_j. All other new spaces are zero. Hence it contains M_i as a
proper submodule. This inclusion is essential because D(e_jA_r) has
simple socle S_j, already contained in M_i. Thus M_i cannot be
injective. The projective resolution above already proves that it is
nonprojective of projective dimension one.

For r=2, rename q_1,q_2,p_1,p_2 as 3,4,5,6. The resulting algebra
is the twelve-dimensional radical-square-zero algebra with the four
arrows of the eight-dimensional example and two further arrows
5→1 and 6→2. The witnesses retain dimension vector (1,1,0,0,0,0),
and their translates remain S_3 and S_4.

## Source and verification audit

The source's definition and both questions were checked in the existing
Benson PDF, printed pp. 280 and 295 (PDF pp. 1 and 16). The repository
rendering tool supplied the page images; no ad hoc extraction was used.
The reusable text is
`references/derived/text/benson-auslander-reiten-modules-determined-by-their-composition-factors.txt`,
lines 25–28 and 680–701. In particular, the source uses ordinary maps
and requires both members U,V of a short chain U→V→τU to be
indecomposable.

A renewed forward-citation query used

    uv run python tools/reference_citations.py doi:10.1215/ijm/1256045730 --json

and is preserved at
`data/auslander-questions/nonprojective-short-chain/citations.json`.
OpenAlex resolved the exact 1985 paper and exhausted its 102 records,
giving 97 merged entries. Semantic Scholar returned HTTP 429, so the
combined audit is explicitly incomplete. The titles and the existing
[composition-factor literature audit](2026-09-07-114529-tau-rigid-composition-literature-audit.md)
were reviewed; focused searches did not identify an exact prior
nonprojective counterexample. This is not a claim of publication novelty.

Cao, *Modules determined by their Newton polytopes*,
[arXiv:2501.07310v2](https://arxiv.org/abs/2501.07310v2), local `main.tex`,
lines 194–222, records the projective cycle seed. The present extension
changes its projectives into nonprojective modules and computes their
translates. The known uniqueness theorem for modules outside the
*middle* of short chains does not apply to our assertion about their
*start*. Martins, *Composition factors of indecomposable modules*
(1998), introduction, concerns algebra-wide uniqueness and does not
settle this local question.

The [QPA verifier](../../../experiments/auslander-questions/verify_nonprojective_short_chain_counterexample.py)
checks both examples over Q and F₂, including nonisomorphism, endomorphism
rings, minimal projective resolutions, injectivity and the two translates.
Over F₂ it also exhausts the AR-knitting queue: the eight-dimensional
algebra has 10 indecomposables and the twelve-dimensional one has 18.
For every member of both complete censuses it checks the absence of
short-chain middles for M,N and the two displayed Hom formulas. The
[result record](../../../results/auslander-questions/nonprojective-short-chain-counterexample.md)
specifies conventions, versions, commands and the certificate. These
finite checks supplement the unrestricted proof, and are not used to
infer the all-field statement.

## Canonical implications

AUS-041 and AUS-042 are refuted even after requiring both witnesses to
be nonprojective and noninjective. Their previously uncertified
nonprojective branches can therefore be closed at proved/agent evidence.
The arbitrary-r family is Claim 53. Claim 3 remains useful because it
gives a smaller algebra for the weaker jointly τ-rigid conclusion.

This resolves the remaining substantive branch selected for the renewed
free-choice Auslander goal after AUS-012. The previous projective wording
correction is not counted again. AUS-014, AUS-036 and the separate union
session retain their prior mathematical status.
