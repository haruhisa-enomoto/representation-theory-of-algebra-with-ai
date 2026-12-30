# Completable Wakamatsu modules and tilting-complement finiteness

Date: 2026-09-13T10:11:30+09:00
Agent: /root
Status: proved/agent; checked directly by the same agent, not independently audited
Scope: finite modules over Artin algebras; all constructions preserve a fixed coefficient field in the finite-dimensional case

## 1. The implication package

Use RIGHT A-modules, and put Gamma=End_A(T), with composition as
multiplication. Hom_A(-,T) then takes values in LEFT Gamma-modules.
Tilting means classical finite-projective-dimension tilting, with a finite
coresolution of the regular module. A tilting completion of T is a tilting
module U with T in add(U). This is an actual hypothesis, not a consequence
of self-orthogonality and finite projective dimension in general.

The main transfer is the following.

Let T be Wakamatsu tilting of finite projective dimension. Suppose U is
self-orthogonal, has finite projective dimension, and contains T in its
additive closure. Then

    G=Hom_A(U,T)

is a self-orthogonal generator over Gamma, and

    G is Gamma-projective iff U belongs to add(T).        (1)

Thus any such U outside add(T) is an explicit full ARC counterexample
over Gamma. In particular, ARC_L(End_A(T)) implies that a Wakamatsu
tilting T admitting a tilting completion is already tilting.

At universal Artin-algebra scope this proves

    ARC_all <=> CC_tilt,all
            <=> WTC restricted to completable modules
            <=> WTC restricted to pd <= 1
            <=> WTC restricted to pd = 0.                (2)

Here CC_tilt is the existing conjecture that every almost-complete
tilting module has only finitely many nonisomorphic indecomposable
complements. The same equivalences hold over every fixed field k, for
all finite-dimensional k-algebras. Claim 27 therefore identifies each
node in (2) with C at that scope. There is NO implication to unrestricted
WTC or FDC in this proof.

The mathematical proof is explicit below. Publication novelty is a
different issue: an informal passage in Buan--Solberg already points
toward the complement equivalence. Section 7 records that antecedent
and the incomplete discovery coverage. This package is not certified
as an implication missing from the literature.

## 2. The finite-projective-dimension coresolution input

For a Wakamatsu tilting T, denote by X_T the modules V admitting an
exact sequence

    0 -> V -> T^0 -> T^1 -> ...

with terms in add(T), with V and every successive cokernel in
the positive Ext-perpendicular to T. Equivalently this is a
Hom_A(-,T)-exact T-coresolution, with Ext_A^{>0}(V,T)=0.

Mantese--Reiten, Proposition 4.1, gives, when pd_A(T) is finite,

    X_T intersect {pd finite} = {V: pd V finite,
                                      Ext_A^{>0}(V,T)=0}. (3)

Their notation for X_T is Y_T; the direction of the coresolution, not
the letter, is what is used here. The published statement and its proof
were visually checked on pp. 545--546.

For completeness, the mechanism behind (3) is as follows. Wakamatsu
duality supplies an add(T)-resolution of every injective module. If
V has finite projective dimension and Ext_A^{>0}(V,T)=0, pull back the
first epimorphism T_0 -> I along an injective envelope V -> I. Write
K_0 for its kernel and K_j for the later kernels of the T-resolution.
Dimension shifting gives

    Ext_A^1(V,K_0) = Ext_A^{j+1}(V,K_j)=0

for sufficiently large j. The pullback splits, so V embeds in T_0.
A left add(T)-approximation of V is consequently injective. Its
cokernel V_1 still has finite projective dimension, since T does, and
lies in the positive Ext-perpendicular to T: degree one follows from
the approximation property and higher degrees from the long exact
sequence. Repetition gives the required coresolution.

The premise on U in Section 1 implies Ext_A^{>0}(U,T)=0, so (3)
applies to U.

## 3. The actual projective resolution and all-degree Ext calculation

Choose the coresolution of U from (3), with successive cokernels U_j
and U_0=U:

    0 -> U_j -> T^j -> U_{j+1} -> 0.                    (4)

Apply F=Hom_A(-,T). Hom-exactness gives an ordinary projective
Gamma-resolution

    ... -> F(T^1) -> F(T^0) -> G -> 0.                  (5)

Every term is projective because F(T)=Gamma. There is no derived
replacement of the ordinary module G in this assertion.

The canonical evaluation V -> Hom_Gamma(F(V),T) is an isomorphism
for every V in X_T. One can check the needed assertion directly: use
the first two terms of its T-coresolution, apply F, then apply
Hom_Gamma(-,T). The resulting kernel is V, since evaluation is an
isomorphism on add(T). In particular F is fully faithful, contravariantly,
on the objects used here. This is also the standard Wakamatsu duality.

Termwise, including the differentials, this gives

    Hom_Gamma(F(T^j),G) = Hom_A(U,T^j).                 (6)

Since U is self-orthogonal and T belongs to add(U),
Ext_A^{>0}(U,T^j)=0. Hence the right side of (6), applied to the
coresolution, computes Ext_A^*(U,U). Equivalently, induction in (4)
shows Ext_A^{>0}(U,U_j)=0 and exactness of Hom_A(U,-) at every stage.
Therefore

    Ext_Gamma^n(G,G) = Ext_A^n(U,U)=0,   n>0.           (7)

Because T belongs to add(U), Gamma=F(T) belongs to add(G). Thus G is
a generator and (7) also gives Ext_Gamma^{>0}(G,Gamma)=0. These are
the full ARC hypotheses, not just eventual vanishing.

If G is projective, the evaluation isomorphism implies

    U = Hom_Gamma(G,T) belongs to add(T).

The converse is immediate from F(T)=Gamma. This proves (1). In the
finite-dimensional setting Gamma and G are finite over the original
field; dim_k Gamma <= (dim_k T)^2. No splitness or basicness is required.

## 4. Consequences for completion and complements

If U is a tilting completion of T, all hypotheses above hold. Under
ARC_L(Gamma), (1) makes add(U)=add(T), so T is tilting. This proves
ARC_all implies the completable restriction of WTC.

Every self-orthogonal module of projective dimension at most one has a
classical Bongartz completion. Consequently the completable restriction
implies WTC restricted to pd <= 1. Restriction then gives the pd=0 case.

For the complement node, suppose an almost-complete tilting module T
has infinitely many indecomposable complements. Mantese--Reiten,
Theorem 4.5, states the Buan--Solberg result that such a T is Wakamatsu
tilting. It already admits a tilting completion by the definition of
almost-complete tilting. The preceding transfer therefore gives an ARC
counterexample over End_A(T), since an almost-complete tilting module
is not itself tilting. This proves ARC_all => CC_tilt,all.

The reverse CC_tilt,all => GNC_all => ARC_all is the classical
algebra-changing chain in claims 26 and 4. Claim 26 has an opposite-side
GNC conclusion at a fixed algebra; the universal quantifier over
algebras includes their opposites. No same-algebra reverse is inferred.

## 5. Why projective Wakamatsu modules already encode ARC

Here is a direct verification of the last reverse arrow in (2).
Let M be a self-orthogonal generator over an Artin algebra R. Set

    B=End_R(M),       P=Hom_R(R,M),

using right R-modules and left B-modules. Since R belongs to add(M),
P is B-projective. Apply Hom_R(-,M) to a projective R-resolution of M.
Self-orthogonality gives an exact sequence

    0 -> B -> Hom_R(Q_0,M) -> Hom_R(Q_1,M) -> ...        (8)

whose terms belong to add(P). Applying Hom_B(-,P) to (8) recovers
the original resolution of M: on the relevant objects the identification
is Hom_B(Hom_R(V,M),Hom_R(R,M))=Hom_R(R,V). This follows from the
ordinary representable duality on add(M). Thus (8) is Hom_B(-,P)-exact,
and P is a projective Wakamatsu tilting B-module.

If the pd=0 case of WTC holds, P is tilting. A finite coresolution
of B by projectives in add(P) splits backwards from its final term,
giving B in add(P). The representable duality then yields M in add(R).
Thus every self-orthogonal generator is projective, which is ARC.
This construction preserves any fixed coefficient field.

This completes every direction of (2). None requires the two-fold
extension theorem; claim 27 is used only to attach the other members of C.

## 6. The exact remaining gap toward full WTC

Finite projective dimension is enough to put U in X_T once a suitable
self-orthogonal U containing T has been supplied. It does not supply
such a U outside add(T). For a non-tilting Wakamatsu T with no tilting
completion, the transfer in Section 3 therefore has no witness to use.

In particular, choosing U=A direct_sum T is invalid in general:
Ext_A^{>0}(T,A) need not vanish. Choosing U=T merely gives the
projective regular Gamma-module. Nor may one assume that every
self-orthogonal finite-projective-dimension module has a tilting
completion. These distinctions prevent replacing the restricted WTC
node in (2) by unrestricted WTC.

No new arrow between WTC and FDC, between unrestricted S-tau and SNC,
or from TC1/GBC to C is established in this checkpoint.

## 7. Sources and the novelty boundary

The main exact sources checked are:

- Francesca Mantese and Idun Reiten, *Wakamatsu tilting modules*,
  Journal of Algebra 278 (2004), 532--552,
  DOI 10.1016/j.jalgebra.2004.03.023. Proposition 4.1, pp. 545--546,
  gives (3); Theorem 4.5, p. 547, gives the infinite-complement criterion.
  The definition on p. 545 explicitly requires a tilting completion for
  a partial tilting module. Local text:
  `references/derived/text/mantese-reiten-wakamatsu-tilting-2004.txt`,
  lines 688--839. PDF pp. 14--16 were rendered and visually checked.
- Haruhisa Enomoto, *Maximal self-orthogonal modules and a new
  generalization of tilting modules*, arXiv:2301.13498v2,
  `source/arxiv-source.tex`, lines 392--455: exact core categories,
  the injective-resolution counterpart, and Wakamatsu duality.
  Lines 578--593 give compatibility with classical tilting completion
  and the projective-dimension-at-most-one existence statement.
  The proof at line 589 has a terminal variable typo; the stated
  conclusion about the completion T, not the arbitrary module X, is
  the one supported by the preceding Ext calculation.
- Aslak Bakke Buan and Oyvind Solberg, *Relative cotilting theory and
  almost complete cotilting modules*, CMS Conference Proceedings 24
  (1998), 77--92. The local author version is available at
  https://oyvinso.folk.ntnu.no/Papers/almostcompnakayama.pdf.
  Its Theorem 3.4 states the fixed injective-restricted complement
  equivalence. More importantly for novelty, the discussion in Section 6,
  local PDF p. 14, after the two chains attached to arbitrary complements,
  identifies finiteness of those chains with Generalized Nakayama.
  This is an antecedent pointing toward the present universal complement
  equivalence, although that passage does not give the explicit ordinary
  ARC witness of Sections 2--4. Do not describe this implication as
  absent from classical literature on the basis of the older graph alone.
- Kamran Divaani-Aazar, Ali Mahin Fallah and Massoud Tousi,
  *On the Wakamatsu tilting conjecture*, arXiv:2407.06353v3,
  `source/On_the_Wakamatsu_tilting_conjecture.tex`, lines 334--371 and
  451--474, state and prove the universal GARC=>WTC implication.
  Its proof uses eventual regular-Ext vanishing and the generalized
  conjecture; it does not establish ARC=>unrestricted WTC.

The local catalog was checked before public discovery. Targeted searches
covered the ARC/Wakamatsu/complement combinations, and the relevant
Mantese--Reiten, Buan--Solberg and Enomoto passages were read directly.
The forward-citation command

    uv run python tools/reference_citations.py doi:10.1016/j.jalgebra.2004.03.023

returned 64 OpenAlex records with that provider's pagination complete,
63 deduplicated leads, but Semantic Scholar returned HTTP 429. Thus the
combined citation lookup was incomplete, and exited 2. Relevant available
follow-ups were checked, including Chen--Hu's arXiv:2209.11627v1,
lines 636--665 on resolving-duality criteria, and the 2024/2025 WTC paper.
There is no exhaustive novelty certification or independent proof audit.

## 8. Formal Gorenstein-projective closure

There is also a separate immediate corollary of claim 27:

    GPC_all,k <=> C.                                    (9)

ARC(A) implies GPC(A), since Gorenstein-projective modules have no
positive Ext into A. Conversely every finite module over a self-injective
algebra is Gorenstein-projective: splice a projective resolution and an
injective coresolution, using equality of finite projectives and injectives.
Thus universal GPC implies universal TC2, and claim 27 implies ARC.
The GPC formulation and fixed ARC=>GPC arrow are stated in Chen--Hu--Qin--Wang,
*Singular equivalences and Auslander--Reiten conjecture*, arXiv:2011.02729v1,
`source/arxiv-source.tex`, lines 699--713. This is formal closure of our
existing equivalence, not a new transfer theorem or a resolution.

## Canonical implications

Claim 173 records the explicit transfer and the universal equivalences
in (2). Claim 27 adds the formal GPC member (9). The graph gains an
equivalence between CC_tilt,all and C, together with precisely restricted
WTC nodes. The broad missing-implication program is active, while direct
resolution of C remains stopped by the owner. No conjecture is resolved
and no campaign resolution count changes. No computation or data output
supports this package.
