# Papers on the structure of homological counterexamples

The initial collection on 2026-10-08 had fourteen papers.
The eleven papers in the first nine entries have matched theorem statements
used in the [survey](SURVEY.md); three were initially listed for further reading.
The December extension uses the additional sources and locators below. Source matching does not mean a fresh
independent proof audit. Exact applications and convention checks are in
the [source note](notes/2026-10-08-093847-initial-source-matches.md).

## Martinez Villa 1992 and 1994

**Roberto Martínez-Villa, Modules of dominant and codominant dimension.**
Communications in Algebra 20 (1992), 3515–3540.
[DOI](https://doi.org/10.1080/00927879208824528) ·
Local PDF

Read Propositions 12–13, Theorem 14 and its corollary, pp. 3533–3538. They connect right
approximations by modules of infinite dominant dimension to eventual
cosyzygies and force self-injectivity when this category is contravariantly
finite. This is the starting paper for understanding the approximation
failure of a Nakayama counterexample.

**Roberto Martínez-Villa, Algebras of infinite dominant dimension and torsion theories.**
Communications in Algebra 22 (1994), 4519–4535.
[DOI](https://doi.org/10.1080/00927879408825085) ·
Local PDF

Propositions 1–8 and Theorem 9, pp. 4521–4533, give
[the stable functor torsion criteria](notes/2026-12-31-193038-stable-functor-torsion-and-explicit-failures-of-approximation.md).
The definition on p. 4527 uses mutual Hom-perpendiculars. The trace
on p. 4524 need not be finitely presented. The original published
PDFs were copied from the Benson archive without alteration.

## Mantese Reiten 2004

**Francesca Mantese and Idun Reiten, Wakamatsu tilting modules.**
Journal of Algebra 278 (2004), 532–552.
[DOI](https://doi.org/10.1016/j.jalgebra.2004.03.023) ·
Local PDF

Read Propositions 4.1, 4.3–4.4, 5.3 and Corollary 5.4, pp. 545–550.
These give the perpendicular finite-pd approximation obstruction, unbounded
projective dimensions, and infinite complements when a completion exists.
In the [finite and unrestricted comparison](notes/2026-12-31-193318-wakamatsu-cotorsion-pairs-and-the-size-of-dominant-dimension-approximations.md),
Proposition 3.1, p. 541 and Theorem 3.8, pp. 543–544, are essential.
The source uses X for resolutions and Y for coresolutions.
The word “partial tilting” in Proposition 5.3 includes an actual tilting
completion. Published PDF already local; the misextracted author/title
metadata was corrected from its first page.

## Enomoto 2016

**Haruhisa Enomoto, Classifying exact categories via Wakamatsu tilting.**
[arXiv:1610.07589v3](https://arxiv.org/abs/1610.07589v3), final arXiv
revision 2019; Journal of Algebra 485 (2017), 1–44.
Local TeX

Definition `xxxww` and Proposition `xxww`, lines 630–667, define X_W and
identify its projective and injective objects. The classification and
higher-kernel results explain which exact categories come from Wakamatsu
or cotilting data. This is the bridge from rank-defective Wakamatsu modules
to resolving exact categories. Local source/PDF reused; the matched claim
is the X_W realization, not a new classification theorem.

## Beligiannis Krause 2006

**Apostolos Beligiannis and Henning Krause, Thick subcategories and virtually Gorenstein algebras.**
[arXiv:math/0608710v1](https://arxiv.org/abs/math/0608710v1);
Illinois Journal of Mathematics 52 (2008), 551–562.
Local TeX

The main equivalence, lines 250–263 and 582–599, characterizes virtual
Gorensteinness by either approximation finiteness of the module-category
thick closure of projectives and injectives. Read it together with the
finite-versus-arbitrary module discussion. Combined with Chen–Xi, it
identifies a second concrete subcategory whose approximation properties
fail for the symmetric witness's endomorphism algebra. Local source reused.

## Chen Xi 2022 and 2025

**Hongxing Chen and Changchang Xi, Homological theory of self-orthogonal modules.**
[arXiv:2208.14712v2](https://arxiv.org/abs/2208.14712v2);
Transactions of the AMS 378 (2025), 7287–7335,
[DOI](https://doi.org/10.1090/tran/9426).
Local TeX

The local TeX title includes “self-orthogonal”; the arXiv landing-page title
is “Homological theory of orthogonal modules.” The pinned identifier
disambiguates the source. Read Theorem `Conjecture`, lines 219–238,
Lemma `Gorenstein` and Proposition `Limits`, lines 1068–1100. These connect
a self-orthogonal Nakayama-stable generator with large relative Gorenstein
modules, filtered colimits, and compact stable objects. This paper provides
the richest structural continuation of the symmetric counterexample in
the initial collection. Local source reused.

**Hongxing Chen and Changchang Xi, Virtually Gorenstein algebras of infinite dominant dimension.**
[arXiv:2509.04990v1](https://arxiv.org/abs/2509.04990v1).
Local TeX

Read Theorems `DM+EXT` and `Main result` and Corollaries `Nakayama stable`
and `Gendo-symmetric`, lines 190–228. The result for a general algebra
needs both infinite dominant dimension and regular Ext vanishing; the
strongly Morita corollary has its own hypotheses. These restrictions prevent
an unjustified conclusion about every Nakayama counterexample. Local source
reused; arXiv version checked online.

## Rickard 2018

**Jeremy Rickard, Unbounded derived categories and the finitistic dimension conjecture.**
[arXiv:1804.09801v1](https://arxiv.org/abs/1804.09801v1).
Local TeX

Theorems `thm:findim` and `thm:perp`, lines 495–576, show exactly what
infinite big finitistic dimension creates: a nonzero bounded-below derived
object in the right orthogonal of DA. The sum-to-product construction in
the proof is useful when a counterexample family is known explicitly.
Source uses right modules and arbitrary modules in the derived category;
the survey applies it to opposites for left-module statements. Local source
reused; version checked online.

## Cummings 2022

**Charley Cummings, Left-right symmetry of finite finitistic dimension.**
[arXiv:2211.04394v1](https://arxiv.org/abs/2211.04394v1);
Bulletin of the LMS 56 (2024), 624–633,
[DOI](https://doi.org/10.1112/blms.12954).
Local source directory

Read Construction 2.1, the two propositions in `content_files/fin_dim.tex`
lines 18–32, and the injective-generation propositions in
`content_files/IG.tex` lines 19–37. These convert an existing failure into
one-sided infinity with opposite dimension zero and opposite injective
generation. The displayed construction assumes a basic algebra over an
algebraically closed field; general-field universal reduction can extend
the field. Local source reused; version checked online.

## Chen Fang Xi 2022

**Hongxing Chen, Ming Fang and Changchang Xi, Mirror-reflective algebras and Tachikawa's second conjecture.**
[arXiv:2211.08037v2](https://arxiv.org/abs/2211.08037v2);
Compositio Mathematica 160 (2024), 2704–2737.
Local TeX

Theorem `Tachikawa's second conjecture`, lines 221–231, is a fixed-field
equivalence with absence of nontrivial stratifying ideals in indecomposable
symmetric algebras. Sections 3–4 give the mirror constructions and derived
recollements. The theorem and the meaning of stratifying were source-matched;
the full construction has not been independently replayed. Local source
reused; version checked online.

## Chen Hu Qin Wang 2020

**Yiping Chen, Wei Hu, Yongyun Qin and Ren Wang, Singular equivalences and Auslander-Reiten conjecture.**
[arXiv:2011.02729v1](https://arxiv.org/abs/2011.02729v1).
Local TeX

Read Theorem `thm-adjoint`, lines 269–275, its proof and corollary around
lines 521–550. The prescribed adjoint tuple and preservation of bounded
projective complexes transfer ARC, hence its failure. Derived invariance,
attributed to Jiaqun Wei's 2012 paper, is a special case. This is not a
theorem about arbitrary singular equivalences. Local source reused;
version checked online.

## Tilting and relative dominant dimension

**Hongxing Chen and Changchang Xi, Dominant dimensions, derived equivalences and tilting modules.**
[arXiv:1503.02385v2](https://arxiv.org/abs/1503.02385v2) ·
Local TeX

See Corollary `compare-Morita`, lines 1240–1250, and the canonical
tilting modules, lines 1460–1475. The [explicit comparison](notes/2026-12-31-193520-following-the-injective-arc-witness-through-canonical-tilting.md)
uses right modules and determines the images for this tilting family.

**Zhaoyong Huang, Wakamatsu Tilting Modules, U-Dominant Dimension and k-Gorenstein Modules.**
[arXiv:math/0409150v2](https://arxiv.org/abs/math/0409150v2) ·
Local TeX

Definition 1.2, Theorem I and Proposition 2.2, lines 69–83, 121–146
and 374–407, give the relative dimension and balanced bimodule facts.
See the [calculation for eΓ](notes/2026-12-31-193318-wakamatsu-cotorsion-pairs-and-the-size-of-dominant-dimension-approximations.md#the-wakamatsu-bimodule-of-the-same-example).
Use Huang's convention for U-dominant dimension.

## Additional sources used on 2026-12-31

**Zhaoyong Huang, On Auslander-Type Conditions of Modules.**
[arXiv:1012.1703v2](https://arxiv.org/abs/1012.1703v2) ·
Local TeX

Lemma 5.7 and Theorem 5.8, lines 1511–1537 and 1560–1614, identify
the syzygy intersection on the Auslander stratum and characterize its
contravariant finiteness. The name Ω^∞ here denotes an intersection.

**Karin Erdmann, Miles Holloway, Nicole Snashall, Øyvind Solberg and Rachel Taillefer, Support varieties for selfinjective algebras.**
[arXiv:math/0311311v1](https://arxiv.org/abs/math/0311311v1) ·
Local TeX

Read lines 236–245 and 330–401 on Fg1 and Fg2. The original support
variety result uses an algebraically closed field. Claim 9 uses the
action on Ext directly.

**Haruhisa Enomoto, An integral algebra refuting the Auslander–Reiten conjecture over every base ring.**
[hexagon:2612.03817v1](https://hexagonmath.org/2612.03817v1) ·
Local TeX

Theorems A and C, Corollary B and Proposition `prop:gamma-fields`,
lines 99–127 and 2369–2404, give the all-field inputs. The paper
uses right modules, except for the left little finitistic-dimension
family. The formalization record
covers its specified assertions. The structural applications here
are agent deductions. These sources were already in the local catalog.

## Further reading

**René Marczinzik, Gendo-symmetric algebras, dominant dimensions and Gorenstein homological algebra.**
[arXiv:1608.04212v2](https://arxiv.org/abs/1608.04212v2) ·
Local TeX

Local source/PDF already available; abstract and version checked. The
relation between dominant/codominant dimension and Gorenstein
projective-injective modules, and the CM-finiteness obstruction, are
promising next topics. The survey does not yet assert that a particular
module in the audited construction meets those additional hypotheses.

## Acquisition and evidence record

The local catalog was searched before public discovery. New local holdings
in the October session were Huang's versioned source/PDF and the two Martínez-Villa
published PDFs copied from Benson. The remaining sources were reused.
Originals, hashes, and provenance are retained in their `item.json` files.
PDF derivatives were made with the repository preparation/rendering tools.
No original was altered and no source was committed to Git.

This collection follows theorem dependencies for existing homological
targets. It is not a forward-citation census, an exhaustive bibliography,
or a priority claim. The witness audit and the existing implication map
remain the references for the current resolution status of the conjectures.
