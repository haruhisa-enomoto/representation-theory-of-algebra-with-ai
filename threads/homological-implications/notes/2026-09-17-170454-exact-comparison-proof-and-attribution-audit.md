# Proof and attribution audit of the exact-category comparison

Date: 2026-09-17T17:04:54+09:00
Agent: /root
Status: proved/agent for the rechecked comparison package; identified literature results retain their source status
Scope: claims 178--180, with a check of the four-corner transfer used from claim 177

## Verdict and audit scope

The owner requested a proof audit and an attribution/novelty check of
the exact-category package. The proofs of claims 178--180 survive
the rederivation below. No implication is withdrawn and no additional
finiteness hypothesis is needed. The main changes are attribution,
an explicit comparison of tilting definitions, and a literature-based
alternative to the bounded-complex step in claim 180.

This audit was performed by the constructing agent, working alone.
It is a fresh rederivation, not independent verification by another
agent or by the owner. The agent proofs remain proved/agent.
The earlier universal ARC/TC2 equivalence in claim 27 is a prerequisite;
its entire proof and the other conjecture-map branches were not rerun.
The particular four-corner ARC-to-MSOC transfer in claim 177 was checked
because the exact NC/GNC/MSOC comparisons depend on it.

Fix a commutative artinian R. E is essentially small, idempotent-complete
and Hom-finite over R, with projective generator P; I denotes an
injective cogenerator when required. All dimensions and Ext are
intrinsic. The equality formulas for distinguished dimensions refer
to nonzero E; the zero category satisfies the conjecture assertions
trivially, with numerical values determined by the chosen zero-object
dimension convention.

## Definitions agree with existing exact-category tilting theory

Our object T is tilting if it is self-orthogonal, has finite pd_E,
and P has a finite add(T)-coresolution in E. This is the finite-object
case of Sauter's tilting subcategory definition, under the present
enough-projectives hypothesis. More precisely, Theorem (and definition)
labelled usualtilting in [S], source lines 1096--1128, characterizes
n-tilting by

    T self-orthogonal and closed under summands,
    pd_E T<=n,
    projectives(E) contained in Cores_n(T).

Apply it to add(T). A finite core of P gives finite cores of all
objects in add(P), either by summand closure of the core class or
by lifting and splitting after the Morita embedding. For the unbounded
definition choose n at least the pd and the core length. Our bounded
d-tilting definition has both bounds <=d and agrees verbatim.

Properness of a finite core follows from self-orthogonality by
backward dimension shifting. All intermediate objects must still
belong to E. No assertion that T generates all of D^b(E) is part of
this definition. Sauter's discussion at source lines 482--491
distinguishes the derived-generation convention used by Krause.

Sauter already formulates exact-category FDC as finite global
dimension of the subcategory of objects of finite pd: [S], lines
580--596. With enough projectives this subcategory is resolving
with the same projectives, so its global dimension is precisely our
little finitistic dimension. The definition of exact FDC is therefore
not new.

## Audit of the Morita and duality steps

Put Gamma=End_E(P) and use right Gamma-modules. The following facts
were checked against [E17] and rederived from projective resolutions:

    F=Hom_E(P,-) is fully faithful and exact;
    F(E) is resolving and F reflects conflations;
    Ext_Gamma^i(FX,FY)=Ext_E^i(X,Y), i>=0;
    pd_Gamma FX=pd_E X, including infinity;
    F preserves the number of indecomposable summand types.

For pd reflection, apply F to an E-projective resolution and lift a
splitting when its terminal syzygy becomes Gamma-projective. For
finite-core reflection, start at the rightmost term and use closure
of F(E) under kernels of epimorphisms. Thus the proof never assumes
closure of F(E) under arbitrary cokernels.

These observations validate the universal FDC, SNC, BC, object WTC
and object PIC comparisons in 178. Their reverse implications use
module categories. Structural PIC uses X_T for its reverse. The
subcategory formulation of structural PIC is already [E23], source
lines 1021--1033; the abstract formulation follows immediately from
[E17]. Exact GSC/WTC is explicitly [E23], Lemma 4.12.

For the endomorphism step in 179 let M=FT and Delta=End_Gamma(M).
The Wakamatsu duality in [E23], source lines 452--455, gives the
natural balance isomorphism End_Delta(M)=Gamma^op, the left Delta
Wakamatsu structure, and the duality on the proper core classes.
It follows that the summand counts are

    number of Delta projective types = number of M right-Gamma types,
    number of M left-Delta types = number of Gamma projective types.

This checks both handedness and the particular natural action used
in the bounded rank proof; an abstract ring isomorphism would not
be a sufficient substitute for balance.

## Audit of the dimension bounds and bounded WTC/PIC transfers

For nonzero X of finite pd_E X=t, Ext_E^t(X,P) is nonzero. After
F this is the usual minimal-resolution argument: vanishing of top
Ext into Gamma would make Hom(P_(t-1),Gamma)->Hom(P_t,Gamma)
surjective; since P_t is in add(Gamma), the terminal differential
would split. At t=0 a nonzero projective has a nonzero map to Gamma.
The opposite category gives the injective statement. Consequently

    id_E P=r finite => findim(E)<=r,
    pd_E I=s finite => findim(E^op)<=s.

When both distinguished dimensions are finite, evaluating these
bounds on I and P gives s<=r and r<=s. Both suprema are attained,
so the four dimensions coincide. This is a top-Ext argument, not
an assumption that End_E(P) is Gorenstein.

For a proper T-core K_j->T_j->K_(j+1), with K_0=P, the splitting
calculation is

    Ext_E^1(K_(d+1),K_d)
      = Ext_E^(d+1)(K_(d+1),P).

Every shift is legitimate because K_(d+1) lies in ^perp_E T.
The right side vanishes either by id_E P<=d, or by a finite-pd
bound on K_(d+1). The latter is available under finite findim when
pd_E T is finite: all core terms K_j have finite pd by induction.
This validates fixed-category FDC=>WTC and the finite-id truncation.
The ordinary mechanism is already in [MR], Proposition 4.4(i),(ii).

If id_E P<=d, apply Hom_Gamma(-,M) to the resulting finite M-core
of Gamma. Properness makes the dual sequence exact and gives a
left Delta-projective resolution of M of length <=d. This is the
precise finite-pd input for P_d or W_d; pd_Gamma M has not been
assumed finite. Under W_d the left Delta-module M is tilting.
Dualizing its finite proper core of Delta with Hom_Delta(-,M)
then gives a finite right Gamma-projective resolution of M.
Dimension reflection and top-Ext detection bound pd_E T by d.

For the reverse W_d transfer, start with an ordinary Wakamatsu
T_A of pd<=d and use E=X_T(mod-A)^op. Its projective generator
is T, its injective cogenerator is A, and id_E T=pd_A T<=d.
The asserted property applied to A gives finite id_(X_T) A,
which is exactly the finite T-core required for ordinary tilting.
For the structural P_d transfer use E=X_T; opposition exchanges
the two distinguished bounds. Applying object PIC to I gives the
reverse from the unrestricted object formulation. These steps
verify all equivalences displayed in 179 with the fixed base R intact.

## A checked literature alternative for claim 180

Zhu--Wei [ZW], Lemma 3.5, states that Wakamatsu tilting and Wakamatsu
cotilting subcategories coincide. Its definitions agree with the
proper-core and proper-resolution definitions used here. In our
setting the needed conclusion is

    T Wakamatsu in E => I belongs to Y_T(E).             (A)

The source proof constructs an approximation using a sum indexed
by all morphisms. Such a sum is not supplied by our Hom-finite
hypotheses. The following finite-object specialization verifies (A)
without assuming that coproduct exists or endorsing the theorem in
unrestricted generality.

Fix proper T-cores of every projective Q, written

    Q -> T_Q^0 -> C_Q^0,
    C_Q^j -> T_Q^(j+1) -> C_Q^(j+1).

Let S consist of T and these C_Q^j, and put Z=S^perp, with all
positive Ext degrees understood. Every injective belongs to Z.
For M in Z take a deflation Q->M. Since Ext_E^1(C_Q^0,M)=0,
this extends to g:T_Q^0->M. The extended map is a deflation:
its composite with Q->T_Q^0 is one, and E is weakly idempotent
complete. This can also be checked through the resolving embedding.

Hom-finiteness supplies a finite right add(T)-approximation h:T^r->M:
choose finitely many R-generators of Hom_E(T,M). The map [g,h]
is a deflation and remains a right approximation. Write its kernel
conflation as M_1->T'->M, with T' in add(T). Approximation and
self-orthogonality give M_1 in T^perp. For every j>=0 and i>=1,

    Ext_E^i(C_Q^j,M_1)
      = Ext_E^(i+1)(C_Q^(j+1),M_1)
      = Ext_E^i(C_Q^(j+1),M)=0.

The first equality uses the core of Q and M_1 in T^perp; the second
uses C_Q^(j+1) in ^perp T and the kernel conflation. Hence M_1
is again in Z. Iteration gives a proper T-resolution of M, proving
Z contained in Y_T. In particular it proves (A). The opposite
argument gives the dual implication if needed.

Now assume both pd_E I and id_E P are finite. F(I) is an ordinary
tilting module, and F(T) belongs to X_(FI). Statement (A) gives
FI in Y_(FT). Thus Conjecture 4.11 applies directly to (FT,FI).
The finite resolution in the original proof also follows by
truncating the resolution in (A) at pd_E I. The bounded-complex
argument in the original note was separately checked: full
faithfulness of K^b(add T), idempotent completeness, removal of
positive split tails, and reflection of the resulting finite
resolution are all valid. The literature alternative is shorter.

For the reverse in 180, the category X_U has P=A and I=U with
both distinguished dimensions equal to pd_A U. The critical
membership check survives: U in Y_T and finite pd_A U give a
finite T-resolution of U. Therefore ^perp T is contained in
^perp U. Every cycle of a proper T-core of A lies in ^perp U;
thickness of X_U inside ^perp U puts those cycles in X_U by
induction. T is consequently Wakamatsu inside this exact category.
This verifies the reverse and the preservation of every bound d.
The degree-zero and degree-one conclusions use the one-syzygy
calculation in the original note and exact ARC, not a higher-degree
self-orthogonality assertion.

## Audit of the exact Nakayama--Tachikawa comparisons

For exact TC1, apply ordinary ARC at both End_E(P) and the opposite
of End_E(I). The hypothesis Ext_E^{>0}(I,P)=0 gives respectively
I in add(P) and P in add(I). Using only the first implication would
not prove Frobenius; the original proof uses both correctly.

Conversely, for an ordinary ARC input M, put T=A direct_sum M
and E=X_T. P=A is already injective in E and I=T. The asserted
Frobenius conclusion makes M projective. This validates exact
TC1 and the one-sided Frobenius equivalence with ordinary ARC.

For the remaining use of MSOC, the four-corner transfer in 177
was checked at its load-bearing steps: the square-zero algebra is
associative; two projective rows are Matlis duals of left projective
columns; the other two are controlled by the stated coinduction
adjunctions with the required self-Ext vanishings. The forbidden
corner supports exclude all projective summands except those in
add(F(T)). This confirms the ARC-to-MSOC implication used here.
No dimension formulas for that host or other nearby results were
needed. Exact GNC and NC then follow from their recorded rank-free
MSOC arguments. Restriction to module categories gives the reverse
implications. The universal/fixed-category distinction is preserved.

## Attribution and novelty assessment

| Part of the package | Assessment after this audit |
|---|---|
| Definitions of exact tilting, Wakamatsu objects and intrinsic FDC | Existing literature: E17 and S |
| Morita embedding, all-degree Ext preservation and resolving image | Existing literature: E17 |
| Exact GSC equivalent to WTC | Explicitly E23, Lemma 4.12 |
| Structural PIC interpreted using relative projectives and injectives | Explicit subcategory result in E23; abstract version is an immediate Morita consequence |
| Exact FDC, SNC, BC and object WTC/PIC comparison | Valid formal consequences of the established embedding; do not market as separate deep transfer theorems |
| Finite-findim and finite-id splitting | Ordinary argument already MR, Proposition 4.4; intrinsic version uses the same proof |
| Exact TC1 equivalent to ordinary ARC/TC2 | No exact statement match found in the checked sources; depends on the explicit X_(A direct_sum M) reverse construction |
| Bounded WTC/PIC equivalences and restricted exact FDC equivalent to WTC | No exact package match found; combines known duality and splitting with the stated quantifier changes |
| Exact IGWTC equivalent to E23 Conjecture 4.11 | No exact equivalence found; ZW supplies a key duality and shortens one direction |

The last three rows are candidates for original contributions, not
certified novelty. In particular the intrinsic FDC definition and
the general projective/injective interpretation of PIC were already
available; the earlier discussion should not suggest their invention.

The term tilt-up is a repository shorthand for E23 Conjecture 4.11,
not a name printed in the paper. Current-facing descriptions now
use the numbered conjecture. The source's label is
conj:tilt-up-closed, and Proposition 4.13 proves WTC implies it.

## Sources and search coverage

- [E17] Enomoto, *Classifying exact categories via Wakamatsu tilting*,
  [arXiv:1610.07589v3](https://arxiv.org/abs/1610.07589v3).
  Source/arxiv-source.tex: 287--313 (embedding and Ext), 419--448
  (resolving image and reflection), 638--710 (X_T and its thickness),
  718--740 (injective image and resolving/coresolving realization).
- [E23] Enomoto, *Maximal self-orthogonal modules and a new
  generalization of tilting modules*,
  [arXiv:2301.13498v2](https://arxiv.org/html/2301.13498v2).
  Source/arxiv-source.tex: 443--455 (Wakamatsu dualities), 930--989
  (Conjecture 4.11, Lemma 4.12, Proposition 4.13, Corollary 4.14),
  1021--1033 (structural PIC formulation).
- [MR] Mantese--Reiten, *Wakamatsu tilting modules*, J. Algebra 278
  (2004), 532--552, DOI 10.1016/j.jalgebra.2004.03.023. Existing
  derivative references/derived/text/mantese-reiten-wakamatsu-tilting-2004.txt:
  PDF page 4 / printed page 535, Proposition 2.1; PDF page 16 /
  printed page 547, Proposition 4.4 and its proof.
- [S] Sauter, *Tilting Theory in exact categories*,
  [arXiv:2208.06381v1](https://arxiv.org/abs/2208.06381v1).
  Source/Sauter-TiltExact.tex: 482--491 (definition comparison),
  580--596 (FDC), 1096--1128 (theorem usualtilting).
- [ZW] Zhu--Wei, *Wakamatsu-tilting subcategories in extriangulated
  categories*, [arXiv:2503.00010v1](https://arxiv.org/abs/2503.00010v1).
  Source/arxiv-source.tex: 360--386 (definitions), 410--442
  (Lemma 3.5, including the approximation construction at 437).
  Only the explicitly checked finite-object specialization is used.
- Christensen--Ding--Estrada--Hu--Li--Thompson, *The singularity
  category of an exact category applied to characterize Gorenstein
  schemes*, [arXiv:2009.03270v2](https://arxiv.org/abs/2009.03270v2),
  source/arxiv-source.tex: 1998--2062. It treats FDC through a large
  cotorsion pair and defect categories; it does not give the
  finite-generator universal comparisons audited here.
- Zhao--Sun, *Tilting pairs and Wakamatsu tilting pairs of subcategories
  over cleft extensions*, arXiv:2605.20720v1, was screened at its
  abstract/introduction and source lines 433--451. Its transfer
  setting is cleft extensions, and the checked material supplies
  no identification with E23 Conjecture 4.11.
- Sauter, [*Why exact categories?*](https://www.math.uni-bielefeld.de/~jsauter/WhyExactCats.pdf),
  dated April 2, 2025, pages 1--3. This survey cites E23 and reports
  an older FDC equivalence for Auslander--Solberg exact substructures
  on page 2. Page 3 explicitly excludes homological conjectures
  from the survey's coverage. It does not supply the comparison
  theorems audited here. The older equivalence remains a secondary
  attribution, not an independently checked source theorem.

Local catalog lookup preceded discovery. Focused searches covered
exact FDC/tilting, exact Wakamatsu and symmetry, exact Tachikawa and
Nakayama formulations, bounded Wakamatsu dimension transfers, and
Conjecture 4.11. The Sauter survey was read at the passages specified
above; the excluded relative-bridge investigation was not reopened.

The forward-citation helper was run on both E17 and E23 on 2026-09-17.
OpenAlex completed with 26 and 1 records respectively. Semantic
Scholar returned HTTP 429 in both runs, so both combined checks
are incomplete. The E17 results led to ZW; the E23 result is
Marczinzik's periodic Cohen--Macaulay special-case paper, already
screened in the original 180 note. Search coverage does not certify
absence from the literature, even where no exact match was found.
The web search also located the Sauter survey citing E23, beyond
the one OpenAlex result; completion of an API result set therefore
does not mean exhaustive citation coverage.

## Canonical implications

Keep 178--180 at their existing evidence grades and link this audit.
Identify the established definitions and formal-corollary rows more
clearly, record the checked literature alternative for 180, and use
Conjecture 4.11 in the current map. No new conjecture implication is
added as part of this audit. No manuscript, computational certificate,
or data/ file is produced. The three newly fetched source items are
2208.06381v1, 2503.00010v1 and 2009.03270v2 under ignored references/.
