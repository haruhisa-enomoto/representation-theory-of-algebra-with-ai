# Diagonal Gorenstein-projectivity and the canonical corner gap

Date: 2026-09-10T21:40:31+09:00
Agent: /root/fresh_gsc_route
Status: source-matched eligibility audit and proved/agent reductions; the conjecture remains open in this investigation.

## 1. Exact target and current-source eligibility

Cruz–Marczinzik, *A new formula for the classical dominant dimension using bimodules*, arXiv:2508.18398v2, contains the following formally labelled conjecture in `source/Bimodules_and_dominant_dimension.tex`, lines 1303–1307:

> If finite-dimensional K-algebras A and B are derived equivalent and the diagonal A is Gorenstein-projective over A^e, then the diagonal B is Gorenstein-projective over B^e.

The official current version is v2, submitted 13 August 2026 and marked accepted in Transactions of the AMS. The adjacent noetherian statements at lines 1293–1301 are Questions and are not the target selected here. This is an eligible new statement inside the existing HI12 source branch, not a new thread.

The uncapped forward-citation command was

```sh
uv run python tools/reference_citations.py arxiv:2508.18398v2 --json > data/homological-implications/diagonal-gp-derived-invariance/forward-citations.json
```

Semantic Scholar resolved the correct paper and retrieved 2/2 citations. OpenAlex failed to resolve an exact title match. Therefore the JSON correctly has `complete: false`; there is no claim of complete coverage by both providers, much less exhaustive literature coverage.

The two indexed citing works are:

* Armenta, arXiv:2607.10913v1, current version dated 12 July 2026. Its local `tau-h-serre-tt.tex`, lines 64–86, 290, and 492–520, concerns the Serre-bimodule square and tau-Hochschild invariance questions. It does not prove this diagonal-GP conjecture. Its mathematical claims were not adopted for this proof or reopened as campaign targets.
* Marczinzik, arXiv:2511.21785v1, *On a question of Auslander and Bridger on 2-reflexive modules*, current version dated 26 November 2025. Its `source/main.tex`, lines 142–230, constructs a 2-reflexive but nonreflexive module. The citation to Cruz–Marczinzik at line 241 is background on reflexive modules. It does not settle diagonal-GP derived invariance. Its published identifier is DOI 10.1007/s10468-026-10392-7.

Both indexed citing versions predate the newly stated v2 conjecture. The exact source checks find no settlement; eligibility is qualified by the failed OpenAlex resolution and the inherent limits of citation indexes.

Additional source acquired in this bounded follow-up:

```sh
uv run python tools/fetch_arxiv.py 2511.21785v1 --source-only
```

This created `references/items/arxiv/2511.21785v1/` and refreshed its catalog metadata. The v2 target source had been acquired with the repository helper in the immediately preceding shortlist task. The raw citation response is preserved at the data path in the command above.

## 2. What diagonal GP actually says

Use finite left modules and A^e=A tensor_K A^op. Let D be the finite K-dual. The source theorem at lines 1145–1163 gives

    A in Gproj(A^e)
      iff domdim A=infinity and Ext_A^{>0}(DA,A)=0.       (1)

It also identifies the opposite-side Ext condition with the same assertion. This is a property of the actual diagonal. The main theorem at lines 248–266 and its infinite form at 1107–1123 give

    domdim A=infinity
      iff A is n-torsionfree over A^e for every n>=1.    (2)

Neither finite Gorenstein-projective dimension of B over B^e nor a bounded complex of GP B^e-modules representing B establishes the degree-zero conclusion of the conjecture. Likewise, knowing that a high syzygy of B is GP does not supply the missing initial torsionfree conditions.

The source proves the conjecture's input forces selfinjectivity in several existing classes, including finite finitistic dimension and either weakly Gorenstein side. These class consequences do not handle a general derived equivalence whose input is a hypothetical nonselfinjective diagonal-GP algebra.

## 3. A finite-amplitude dominant-dimension argument has a real obstruction

The local primary source Fang–Hu–Koenig, arXiv:1607.03513v1, `source/FHK-20160712.tex`, is still the only version on the official arXiv page as checked on 10 September 2026.

Lines 1513–1574 construct, for arbitrary n>=2, an APR tilting module of projective dimension one producing derived-equivalent algebras with

    domdim A_n=gldim A_n=n,       domdim B_n=1.           (3)

Thus there is no general bound on loss of dominant dimension depending only on the length of the tilting complex. This excludes the proposed route of transporting arbitrary finite torsionfree depths with a uniformly bounded loss and then passing to infinity. It is not a counterexample to the target: these finite-global-dimension inputs do not satisfy (1).

Only the source's numerical conclusion and explicitly two-term APR equivalence are used here. Its displayed target relations contain an apparent terminal arrow-index inconsistency; no new exact relation presentation or computational certificate is asserted in this handoff.

There is an applicable conditional theorem at lines 1580–1659. If BOTH algebras have nu-dominant dimension at least one, then

    |domdim A-domdim B| <= length(F(A))-1.               (4)

Its proof also transfers every finite threshold when one dominant dimension is infinite. A projective module is nu-stably projective when every positive iterate of nu=D Hom(-,A) remains projective. Nu-dominant dimension counts initial regular injective terms lying in this class. The hypothesis in (4) is stronger than ordinary dominant dimension. The source distinguishes them at lines 463–590 and gives hereditary A2 with ordinary dominant dimension one and nu-dominant dimension zero.

In particular (4) cannot be applied by replacing its two hypotheses with ordinary infinite dominant dimension on the input alone. Even after its hypotheses are supplied, it transports the dominant-dimension half of (1); the target's extra TC1 vanishing remains a separate requirement.

## 4. Exact projective-injective support reduction

Assume now domdim A=infinity and replace A by a basic representative. This is a Morita reduction only. The full Auslander condition holds with every regular injective term projective. Use the notation and already audited actual corner functors of HI125–126:

* T=D(eA) is the basic sum of occurring left injective types.
* f labels left projectives with finite injective dimension.
* Gamma=eAe and N=eA, with N the actual Gamma-A bimodule.

Every projective-injective occurs already as a summand of I^0(A): its inclusion into A followed by the envelope splits. Conversely every occurring injective is projective. Hence T is exactly the projective-injective sum and d=pd_A T=0. HI126 gives id_A(Af)=0 and thick(T)=thick(Af), so T and Af have the same additive category. The supports e and f still have different definitions.

The following conditions are equivalent:

    (a) nu-domdim A>=1;
    (b) nu sends add(T) to add(T);
    (c) e=f;
    (d) Gamma is selfinjective.                          (5)

For (a)=>(b), the source lemma at lines 548–578 says all projective-injectives are nu-stably projective. Their finite number and injectivity of nu on projective types make nu a permutation of those types. Conversely (b) gives every positive nu iterate of T projective, and I^0(A) belongs to add(T), proving (a). As nu(Af)=D(fA), equality of its additive category with add(T)=add(D(eA)) is exactly equality of the primitive injective labels f and e. This proves (b)<=>(c). Condition (c)<=>(d) is the d=0 specialization of the actual canonical-corner dichotomy HI126; it does not invoke general Gorenstein symmetry.

Therefore using (4) through a supposed automatic nu-stable core requires a selfinjectivity theorem about this particular corner. The finite partial Nakayama permutation alone has not supplied that theorem.

## 5. Where the added TC1 hypothesis goes on the corner

The actual corner theorem gives

    Ext_Gamma^i(N,N)=0          (i>0),
    Gamma, D Gamma in add(N).                           (6)

The first statement comes from fully faithful restriction on per(A). For the second, Gamma is a summand of eA, while T is projective and eT=D Gamma. Thus N is a selforthogonal generator-cogenerator. In particular

    Ext_Gamma^{>0}(D Gamma,Gamma)=0                     (7)

already follows from domdim A=infinity; it does not use the extra TC1(A) condition in (1). Deducing selfinjectivity of Gamma just from (7) would insert the unresolved first Tachikawa conclusion at the corner.

The extra TC1(A) condition does have a precise stronger image. The unconditional all-source comparison HI126, with finite-pd target A, gives for all i>=0

    Ext_A^i(DA,A) = Ext_Gamma^i(eDA,N).                  (8)

Here eDA=D(Ae) as Gamma-A bimodules, by restricting a functional on A to Ae. The actual multiplication identification in the same corner theorem is

    Hom_Gamma(N,Gamma)=Ae,
    ae |-> (x |-> xae),       x in eA.                 (9)

Combining (8) and (9), with the ordinary Nakayama functor on finite Gamma-modules, gives

    Ext_A^i(DA,A)
      = Ext_Gamma^i(nu_Gamma N,N),
    nu_Gamma N := D Hom_Gamma(N,Gamma).                 (10)

The identifications retain the outside actions; no projectivity of N over Gamma is used. In particular the added hypothesis in (1) becomes exactly

    Ext_Gamma^{>0}(nu_Gamma N,N)=0.                     (11)

Equation (11) is stronger than merely reasserting (7). This argument does not identify nu_Gamma N with a module in add(N), prove selforthogonality of N direct_sum nu_Gamma N, or show that Gamma is selfinjective. The missing implication is precisely whether the actual generator-cogenerator N and the additional mixed vanishing (11), arising from this corner of A, force the nu-stable-core condition (5). No replacement of the target N by Gamma was used to claim that implication.

## 6. Bounded stop

The new formal derived-invariance conjecture passed the stated source and qualified forward-citation check. The ordinary dominant-dimension approach meets two explicit barriers: general finite-amplitude loss is false by (3), and the available positive theorem requires a nu-stable core that is equivalent here to selfinjectivity of an already-TC1 corner. The extra diagonal coupling is retained exactly in (10)–(11), rather than discarded in passage to that corner.

This note proves necessary reductions and identifies the remaining step. It proves neither diagonal-GP derived invariance nor a counterexample. The independent two-sided tilting analysis belongs to root; no finite-Gpd-to-GP inference is supplied or used here.

## Root review and current status

/root checked the exact v2 Theorem 6.4, the distinction between finite Gorenstein-projective dimension and dimension zero, and the outside actions in the corner comparison. A two-sided tilting transport offers a bounded representative by Gorenstein-projectives; it has not supplied a proof that its module cohomology B is itself Gorenstein-projective. No new theorem identifying a degree-zero representative is claimed. The renewed goal remains active and this conjecture remains open.
