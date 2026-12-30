# Sources for the Auslander question catalog

The [corpus inventory](CORPUS.md) identifies the original Benson copies, and each question dossier gives its copy-specific PDF locator. PDF page numbers are one-based file pages, which can differ between scans and retyped copies. ArXiv locators below refer to the exact versioned TeX source, not a later PDF at the same unversioned URL.

A checked theorem below certifies only the stated scope. A research pointer is not a resolution. The source catalog was consulted before discovery; new arXiv sources were fetched through the repository helper, and Benson text was prepared through the extraction/OCR helper.

## QC: quantum complete intersections and rigid modules

Petter Andreas Bergh and Karin Erdmann, *The stable Auslander–Reiten
quiver of a quantum complete intersection*, Bulletin of the London
Mathematical Society 43 (2011), 79–90,
[arXiv:0909.5568v1](https://arxiv.org/abs/0909.5568v1).
Local `references/items/arxiv/0909.5568v1/source/arxiv-source.tex`,
lines 213–217, gives the defining presentation with arbitrary
exponents and commutation parameters, its dimension and
self-injectivity. The [agent proof](notes/2026-09-12-081134-quantum-complete-intersections-have-no-nonprojective-rigid-modules.md)
that rigidity implies projectivity uses an explicit free-module
filtration and connected diagonal automorphisms. It is not
attributed to this source and uses none of the source's later
restrictions for AR-quiver results. No new extraction or rendering
was needed; publication novelty is uncertified.

## MH: local Hopf self-extensions and the commutative boundary

René Marczinzik, *Upper bounds for dominant dimensions of
gendo-symmetric algebras*,
[arXiv:1609.00588v1](https://arxiv.org/abs/1609.00588v1).
Local `references/items/arxiv/1609.00588v1/source/arxiv-source.tex`,
lines 160–163 fix finite right modules over an arbitrary field;
lines 429–445 recall finite-Hopf tensor and self-injectivity facts;
lines 447–456, theorem `tachtheo`, prove that every nonprojective
module over a local Hopf algebra has nonzero self-Ext¹. This
generalizes Tachikawa's p-group theorem. Item (ii) of the preceding
lemma has a Hom_A/Hom_k typographical mismatch; the application
uses the k-linear Hom module.

Bernhard Böhmler and René Marczinzik, *Tor and Ext vanishing
results for commutative Artinian rings*,
[arXiv:2608.09701v1](https://arxiv.org/abs/2608.09701v1).
Local `references/items/arxiv/2608.09701v1/source/Mainfilenew_revised_1_.tex`,
lines 833–838 and 885–963 give a thirty-dimensional commutative
local self-injective F₂-algebra R and a thirty-one-dimensional
indecomposable nonprojective M with self-Ext¹ and self-Ext² zero.
Line 1120 states self-Ext³ is nonzero. The source includes its
Magma verification and reports a GAP/QPA check; neither was
rerun for this import.

The base construction is in Böhmler–Marczinzik, arXiv:2608.09701v1, Section 3.
The [Betti-growth proof](notes/2026-09-12-074115-betti-growth-excludes-the-commutative-rigid-syzygy-orbit.md)
uses the published Hilbert functions and End dimension to prove
absolute indecomposability and nonzero self-Ext in every degree
at least three over every field of characteristic two. These
extensions and the syzygy-orbit obstruction are agent results;
they are not attributed to the source's finite Ext computation.

The [tensor-ideal theorem and local-Hopf classification](notes/2026-09-12-072949-local-hopf-extension-categories-have-only-ordinary-relative-projectives.md)
are agent proofs, not statements attributed to these sources.
The second source supplies the boundary: add(R⊕M) has two
relative objects of each kind and lies strictly between
proj R and mod R. The absolute-indecomposability argument extends
that exact count to every field of characteristic two.
Both exact versioned sources were already
in the local catalog; no new extraction or rendering was needed.

## SCB: generic modules and defined Krull–Gabriel dimension

Kevin Schlegel, *Constructible Subcategories and Unbounded
Representation Type*, with an appendix by Andres Fernandez Herrero,
[arXiv:2507.22192v1](https://arxiv.org/abs/2507.22192v1).
Local `references/items/arxiv/2507.22192v1/source/main.tex`,
lines 683–688, lemma `geaan`, gives a generic in every infinite
closed Ziegler subset when Krull–Gabriel dimension is defined.
Line 691 states that defined dimension implies tameness over
an algebraically closed field. These statements do not require
the constructibility hypothesis of the paper's relative
Brauer–Thrall theorem.

William Crawley-Boevey, *Tame algebras and generic modules*,
Proceedings of the London Mathematical Society (3) 63 (1991),
241–265, printed page 242, unnumbered theorem (1), realizes
every tame generic using a finite free bimodule over a localization
of k[t]. Thus it is finite-dimensional over a commuting k(t).
Benson original `maths-papers/ci/crawleyboevey/tame-algebras-and-generic-modules.pdf`;
existing text `references/derived/text/crawley-boevey-tame-generic.txt`.
The theorem was checked against PDF page 2 using the repository
renderer. Apply the left-module statements to the opposite algebra.
The [countable-subcategory theorem](notes/2026-09-12-042202-defined-krull-gabriel-dimension-forces-relative-finiteness.md)
combines these inputs with Claims 35–37; that application is an
agent proof, not attributed to either source.

The same Crawley-Boevey paper, printed page 243, theorem following
Lemma 1.1, states local endomorphism rings for indecomposable
endofinite modules; its proof also gives pure-injectivity and
nilpotence of the endomorphism radical. PDF page 3 was visually
checked with the repository renderer for the
[residue-field lifting argument](notes/2026-09-12-043457-a-rigid-generic-without-a-commutative-field-realization.md#a-sufficient-residue-division-ring-condition).
The explicit rigid generic in that note is an agent construction.
The same local-endomorphism input is used in the
[finite-length-coefficient theorem](notes/2026-09-12-045550-centrally-finite-generics-cannot-be-approximation-limits.md),
which excludes centrally finite residue generics from the relevant
approximation limits without lifting a field.

## DBH: locally PI division rings

Trinh Thanh Deo, Mai Hoang Bien and Bui Xuan Hai, *On weakly
locally finite division rings*,
[arXiv:1510.08711v2](https://arxiv.org/abs/1510.08711v2), local
`references/items/arxiv/1510.08711v2/source/arxiv-source.tex`,
lines 66–83, definition `def:2.1` and theorem `thm:2.2`:
a division ring is locally PI exactly when every finite subset
generates a division subring finite-dimensional over its center.
This is the terminology and equivalent hypothesis used in the
[extension of Claim 36](notes/2026-09-12-051929-locally-pi-residue-generics-cannot-be-approximation-limits.md).
Approximation transport by finite matrix descent and the generic
exclusion are agent arguments, not results attributed to this source.
The introduction at line 45 omits “locally” in one sentence;
the checked theorem has the required local condition. The exact
versioned source was fetched with the repository helper; no PDF
extraction or rendering was needed.

## COH: free division rings and the rigid generic obstruction

P. M. Cohn, *Free Ideal Rings and Localization in General Rings*,
Cambridge University Press, 2006, printed p. 135, Corollary 2.5.2
and its following paragraph; pp. 450–451, Theorem 7.5.13(e)
and Corollary 7.5.14. A free algebra is a fir, and localization
at its full square matrices is its universal division ring of
fractions. The Benson copy is
`maths-papers/ci/cohn_pm/free-ideal-rings-and-localization-in-general-rings.pdf`.
Reusable prepared text is under `references/derived/text/` with
slugs `cohn-free-ideal-rings-localization`, `cohn-free-algebra-fir`
and `cohn-free-ideal-rings-localization-fields`. PDF pages 159,
474 and 475 were rendered through the repository tool and checked
visually. These supply the localization used in
[Claim 45](notes/2026-09-12-053417-a-rigid-definable-category-with-a-non-pi-generic.md).

Henning Krause and Jan Šťovíček, *The telescope conjecture for
hereditary rings via Ext-orthogonal pairs*,
[arXiv:0810.1401v2](https://arxiv.org/abs/0810.1401v2), local
`references/items/arxiv/0810.1401v2/source/arxiv-source.tex`,
lines 1100–1118, gives the full module-category description
of universal localization by invertibility of Hom(σ,−).
The extension, rigidity and definable-closure arguments in
Claim 45 are recorded separately as agent proofs.

## IY: finiteness of representation dimension

Osamu Iyama, *Representation Dimension and Solomon Zeta Function*, Fields Institute Communications 40 (2004), 45–64, [arXiv:math/0308010v2](https://arxiv.org/abs/math/0308010v2). Local source: `references/items/arxiv/math-0308010v2/source/arxiv-source.tex`, lines 635–667. The theorem constructs, for any finite module M over an Artin algebra, a finite N such that End(M⊕N) is quasi-hereditary. The following corollary explicitly gives finite representation dimension for every Artin algebra. This settles AUS-001 and AUS-004 in full scope.

For the sharper bound used in AUS-036, Iyama's *Rejective
subcategories of artin algebras and orders*,
[arXiv:math/0311281v1](https://arxiv.org/abs/math/0311281v1),
`references/items/arxiv/math-0311281v1/source/arxiv-source.tex`,
lines 745–762, Theorem 2.2.2 and Example 2.2.3(1), explicitly
gives gl.dim End_S(⊕_(j=1)^L S/J^j)≤L for an Artin algebra
with J^L=0. Example 4.1.4(1), lines 1118–1121, gives
repdim S≤LL(S) when S is self-injective. Passing to the
opposite algebra gives the right-module version. The
[twelve-simple reduction](notes/2026-09-12-023211-exact-dimension-four-and-the-pd-two-domdim-two-reduction.md)
uses the explicit L=4 construction. The retyped 1971 Auslander
notes display the weaker L+1 bound; the four used here comes
from the exact Iyama statement.

## MY: tilting summand counts over arbitrary fields

Yoichi Miyashita, *Tilting Modules of Finite Projective Dimension*,
Mathematische Zeitschrift 193 (1986), 113–146. Benson original
`maths-papers/mi/miyashita/tilting-modules-of-finite-projective-dimension.pdf`;
existing derivative `references/derived/text/miyashita-tilting-finite-pd.txt`.
Theorem 1.19 and Corollary 1, PDF page 12, printed page 124,
text lines 457–480, give the Grothendieck-group isomorphism and
equal simple counts for tilting over Artinian algebras. Corollary 2's
proof at lines 483–487 states the indecomposable summand count.
The source image was checked. Apply the left-module statement to
the opposite algebra for right modules. This is the every-field
summand-count input to [Claim 40's proof](notes/2026-09-12-021219-representation-dimension-three-bounds-rigid-families.md);
the AUS-036 application is an agent proof, not a theorem attributed
to Miyashita.

## HB: graded trivial extensions and the Beilinson twist

Dieter Happel, Bernhard Keller and Idun Reiten, *Bounded derived
categories and repetitive algebras*, Journal of Algebra 319
(2008), 1611–1635,
[arXiv:math/0702302v1](https://arxiv.org/abs/math/0702302v1).
Local `references/items/arxiv/math-0702302v1/source/arxiv-source.tex`,
lines 350–358, identifies the derived embedding with the identity
on modules concentrated in degree zero and states the equivalence
in finite global dimension. Apply its left-module statement to
the opposite algebra for the right-module convention.

Aaron Chan, Erik Darpö, Osamu Iyama and René Marczinzik,
*Periodic trivial extension algebras and fractionally Calabi–Yau
algebras*, Annales scientifiques de l'École normale supérieure
58 (2025), 463–510,
[arXiv:2012.11927v4](https://arxiv.org/abs/2012.11927v4).
Local `references/items/arxiv/2012.11927v4/source/arxiv-source.tex`,
lines 497–521, gives the graded Happel equivalence and the
correspondence ν↔Ω∘(1); lines 420–435 recall the forgetful
properties. Together with Herschend–Iyama–Oppermann,
*n-representation infinite algebras*,
[arXiv:1205.1272v1](https://arxiv.org/abs/1205.1272v1),
`references/items/arxiv/1205.1272v1/source/arxiv-source.tex`,
lines 599–625, this yields K(E(−3)[3])≅K(E) after forgetting
the grading for the Beilinson algebra of P². These are the
identified inputs to the [mixed-syzygy obstruction](notes/2026-09-12-025142-mixed-beilinson-syzygies-cannot-form-an-infinite-relative-family.md);
the AUS-036 consequence is an agent proof.

## FP: a purity criterion for approximation subcategories

Ziba Fazelpour and Alireza Nasr-Isfahani, *Finiteness and purity
of subcategories of the module categories*,
[arXiv:2203.03294v1](https://arxiv.org/abs/2203.03294v1).
Local `references/items/arxiv/2203.03294v1/source/arxiv-source.tex`,
lines 568–600, Theorem 3.1, equates finite type with pure
semisimplicity of the filtered-colimit closure for a covariantly
finite subcategory over a left Artinian ring whose simple
covariant functors are finitely presented. Containment of the
regular module adds the equivalent condition that every object
of that closure decomposes into indecomposables. These hypotheses
hold for the rigid category in the [perpendicular construction](notes/2026-09-12-032056-rigid-perpendiculars-and-the-two-missing-syzygies.md),
after passing to the opposite algebra for right modules. The
decomposition condition remains unproved. The source gives a
criterion, not an affirmative answer to AUS-036.

## DI: compactness of a countable product modulo its direct sum

Radoslav M. Dimitrić, *Algebraic compactness of ∏ M_α / ⊕ M_α*,
International Journal of Pure and Applied Mathematics 14 (2004),
61–66, [arXiv:0708.2569v1](https://arxiv.org/abs/0708.2569v1).
Local `references/items/arxiv/0708.2569v1/source/arxiv-source.tex`,
lines 291–299, Proposition 1, makes this quotient pure-injective
for a countable family over a countable ring. The ring assumption
is explicit at lines 238–242, and the equivalence with algebraic
compactness at lines 269–274. Lines 305–308, Lemma 2, state that
a pure quotient of a pure-injective is pure-injective under
pure global dimension at most one. Passing to the opposite ring
gives the right-module version used in the
[product criterion](notes/2026-09-12-070920-products-detect-the-rigid-finiteness-gap-over-countable-fields.md).
Neither source assertion supplies that criterion's missing
Ext vanishing.

## BIRS: infinite cluster-tilting families over completed preprojective algebras

Aslak Bakke Buan, Osamu Iyama, Idun Reiten and Jeanne Scott,
*Cluster structures for 2-Calabi–Yau categories and unipotent
groups*, Compositio Mathematica 145 (2009), 1035–1079,
[arXiv:math/0701557v3](https://arxiv.org/abs/math/0701557v3),
DOI [10.1112/S0010437X09003960](https://doi.org/10.1112/S0010437X09003960).
Local `references/items/arxiv/math-0701557v3/source/arxiv-source.tex`,
lines 2552–2610, theorem `teoII2.7` and its proof, constructs
infinite rigid cluster-tilting categories of successive regular
quotients in fl B, where B is the completed preprojective algebra
of a connected acyclic non-Dynkin quiver over an algebraically
closed field. Lines 1722–1730 give these hypotheses and lines
313–314 specify left modules. Lines 2279–2299 give the pairwise
Ext¹ vanishing, and lines 2708–2730 give strictness for a
repeating Coxeter word. The
[realization obstruction](notes/2026-09-12-063945-cofinal-quotient-families-have-no-finite-algebra-approximation-realization.md)
is an agent proof; the source does not assert that these
categories are subcategories of modules over a finite-dimensional
algebra with the same approximation properties. Lines 1865–1888,
proposition `2CY`, part (d), give Hom_B(F,B)=0 for every
finite-length F. This is the additional input for the
[covariant obstruction on every infinite subfamily](notes/2026-09-12-064910-infinite-preprojective-subfamilies-have-no-full-approximation-realizations.md).

## EE: matrix Hilbert series of non-Dynkin preprojective algebras

Pavel Etingof and Ching-Hwa Eu, *Koszulity and the Hilbert series
of preprojective algebras*,
[arXiv:math/0512287v1](https://arxiv.org/abs/math/0512287v1).
Local `references/items/arxiv/math-0512287v1/source/arxiv-source.tex`,
lines 475–481, theorem `nondyn`, gives
H_Π(t)=(I−Ct+t²I)⁻¹ for every connected non-Dynkin quiver
over every field, where C is the adjacency matrix of the
double. Lines 112–140 define the matrix Hilbert series, and
lines 489–491 give the affine-subgraph lemma. The
[subfamily proof](notes/2026-09-12-064910-infinite-preprojective-subfamilies-have-no-full-approximation-realizations.md)
deduces that every corner e_iΠe_i is infinite-dimensional by
an explicit spectral argument; this deduction supports the
contravariant obstruction and is recorded as an agent proof.

## RO: large representation dimension and a categorical formulation

Raphaël Rouquier, *Dimensions of triangulated categories*, [arXiv:math/0310134v3](https://arxiv.org/abs/math/0310134v3). Local source `arxiv-source.tex`, lines 5129–5140, theorem labelled `exterior`: repdim ∧(k^n)=n+1 for n≥1 over a field. The instances n≥2 used here avoid all semisimple conventions. This settles AUS-007 and supplies the exterior-algebra value in Claim 1. The discussion of representation dimension for abelian categories in the preceding subsection is a partial framework for AUS-009, not a classification of all additive-category extensions.

## OP and RI: quotient counterexamples and surviving questions

Karin Erdmann, Thorsten Holm, Osamu Iyama and Jan Schröer,
*Radical embeddings and representation dimension*,
[arXiv:math/0210362v1](https://arxiv.org/abs/math/0210362v1).
Local `references/items/arxiv/math-0210362v1/source/arxiv-source.tex`,
lines 199–207, Proposition `projinj`, and proof lines 650–695:
for A basic and P indecomposable projective-injective,
repdim(A/soc P)≤3 implies repdim A≤3. The proof uses the
identification of all indecomposables other than P with quotient
modules. This is the checked boundary for the
[socle-deletion argument](notes/2026-09-12-060239-socle-deletion-preserves-relative-finiteness.md);
the AUS-036 transfer itself is an agent proof.

Steffen Oppermann, *Lower bounds for Auslander's representation dimension*, Duke Mathematical Journal 148 (2009), 211–249, DOI [10.1215/00127094-2009-025](https://doi.org/10.1215/00127094-2009-025). Checked author manuscript: [repdim.pdf](https://opperman.folk.ntnu.no/repdim.pdf), local `references/items/papers/oppermann-lower-bounds-representation-dimension-2009/original/paper.pdf`; prepared text `references/derived/text/oppermann-lower-bounds-representation-dimension-2009.txt`. Example 7.3 (PDF p. 27, text lines 1563–1599) gives repdim of the l-level, n-arrow commutativity algebra at least min(l+1,n+1); Example A.8 (PDF p. 34, lines 2032–2059), credited to Iyama, gives the upper bound l+1. Thus l=n=3 has representation dimension exactly 4.

Claus Michael Ringel's [2008 survey](https://www.math.uni-bielefeld.de/~sek/2008/survey.html) explicitly describes the hereditary-cover/Beilinson-quotient counterexample to Auslander's quotient question. The [companion problem list](https://www.math.uni-bielefeld.de/~sek/2008/problems.html) gives the normalized radical-layer inequality and repeats corner and triangular-matrix questions. These are primary historical problem records; their 2008 dates do not establish openness in 2026.

## DU: stable equivalence is a different relation

Alex Dugas, *Representation dimension as a relative homological invariant of stable equivalence*, Algebras and Representation Theory 10 (2007), 223–240, DOI [10.1007/s10468-006-9015-4](https://doi.org/10.1007/s10468-006-9015-4). [Author manuscript](https://web.math.ucsb.edu/~asdugas/Research/RDRHISE.pdf); local PDF under `references/items/papers/dugas-representation-dimension-stable-equivalence-2007/original/`, prepared text `references/derived/text/dugas-representation-dimension-stable-equivalence-2007.txt`. Corollary 4.5, PDF p. 9, proves invariance of representation dimension under stable equivalence for Artin algebras. It does not answer Auslander's broader representation-equivalence question AUS-008.

## XI and YZ: numerical bounds with hypotheses

Changchang Xi, *On the representation dimension of finite-dimensional algebras*, Journal of Algebra 226 (2000), 332–346. [Author copy](https://www.wemath.cn/~ccxi/Papers/Articles/repdimension.pdf); checked Benson copy `maths-papers/x/xi_cc/on-the-representation-dimension-of-finite-dimensional-algebras.pdf`, prepared text `references/derived/text/xi-representation-dimension-2000.txt`. Theorem 5.1, text lines 484–489, assumes finite representation type of Fac(DA) and a Hom-vanishing condition before concluding repdim A≤gldim A+2. Theorem 4.1 imposes an additional condition on injectives in a Loewy-length bound. Neither is an unrestricted solution of AUS-005 or AUS-006.

Hongbo Yin and Shunhua Zhang, *Representation dimensions of triangular matrix algebras*, Linear Algebra and its Applications 438 (2013), 2004–2017, [arXiv:1107.3865v1](https://arxiv.org/abs/1107.3865v1). Local `arxiv-source.tex`, lines 165–173: hereditary algebras over an algebraically closed field have repdim T₂(A)≤3 in Dynkin type and between 3 and 4 otherwise. This does not cover T₂(Z/pⁿZ).

## JS: bounded Ext-vanishing is false

David A. Jorgensen and Liana M. Şega, *Nonvanishing Cohomology and Classes of Gorenstein Rings*, [arXiv:math/0306001v2](https://arxiv.org/abs/math/0306001v2). Local `arxiv-source.tex`, lines 129–167 and 808–825. The source states Auslander's bounded Ext question, attributes it to *Selected Works*, p. 795, and constructs commutative Artinian self-injective counterexamples over fields not algebraic over finite fields. For one fixed module and varying second module, the nonvanishing degrees can be 0,q−1,q with q arbitrarily large. This settles AUS-024, including over C. It is not the Auslander–Reiten conjecture and is not the Auslander–Gorenstein condition.

## BB: the four-in-the-middle theorem

Raymundo Bautista and Sheila Brenner, *On the number of terms in the middle of an almost split sequence*, in *Representations of Algebras*, Lecture Notes in Mathematics 903 (1981), 1–8. Benson `maths-papers/ba/bautista-brenner/on-the-number-of-terms-in-the-middle-of-an-almost-split-sequence.pdf`; prepared text `references/derived/text/bautista-brenner-middle-terms.txt`. The introductory theorem, PDF p. 1, states the bound of four for **Artin algebras** of finite representation type and the existence of a projective-injective summand if there are four. The inequality and hypotheses were checked against the rendered source page. This proves AUS-045 and AUS-046, including the opposite-algebra clause.

## RSS, HL and JMS: composition factors and short chains

Idun Reiten, Andrzej Skowroński and Sverre O. Smalø, *Short chains and short cycles of modules*, Proceedings of the American Mathematical Society 117 (1993), 343–354. DOI [10.1090/S0002-9939-1993-1136238-4](https://doi.org/10.1090/S0002-9939-1993-1136238-4). Checked Benson copy `maths-papers/r/reiten-skowronski-smalo/short-chains-and-short-cycles-of-modules.pdf`; text `references/derived/text/reiten-skowronski-smalo-short-chains-short-cycles-1993.txt`. Proposition 2.1 and Corollary 2.2 (PDF p. 5) show that an indecomposable outside short cycles is uniquely determined by its composition factors. Their short-chain corollary alone has an extra hypothesis; see HL for its removal.

Dieter Happel and Shiping Liu, *Module categories without short cycles are of finite type*, Proceedings of the American Mathematical Society 120 (1994), 371–375. Benson `maths-papers/ha/happel-liu/module-categories-without-short-cycles-are-of-finite-type.pdf`; text `references/derived/text/happel-liu-no-short-cycles-1994.ocr.txt`. Lemma 1 is the later result linking a short cycle through a module to a short chain through it; its exact checked locator is recorded in AUS-040.

Alicja Jaworska, Piotr Malicki and Andrzej Skowroński, *Classification of modules not lying on short chains*, [arXiv:1112.3464v1](https://arxiv.org/abs/1112.3464v1), local `arxiv-source.tex`, lines 63–103. The introduction explicitly states the full Artin-algebra composition-factor conclusion, citing RSS Corollary 2.2 together with HL Lemma 1. This is a later result from a checked primary paper, not a claim that RSS's displayed corollary already had that full scope.

## EN and ENR: perpendicular categories and Grothendieck relations

Haruhisa Enomoto, *Maximal self-orthogonal modules and a new generalization of tilting modules*, [arXiv:2301.13498v2](https://arxiv.org/abs/2301.13498v2). Local `arxiv-source.tex`, lines 512–566 distinguish AR tilting from other self-orthogonal conditions; lines 704–733 give the finite-type rank equality; lines 1021–1035 formulate the Proj=Inj branch. The exact implication ownership is in [homological-implications](../homological-implications/CLAIMS.md). Ordinary cotilting and the source's general cotilting must not be conflated. The finite-cover proposition at lines 467–474 and Bongartz-completion theorem at lines 595–623 settle AUS-028 affirmatively after Artin duality; lines 576–580 identify all relative projectives with the additive closure of the completion. This works for arbitrary Artin algebras (lines 344–345), without finite injective dimension. See the [exact source match and construction](notes/2026-09-08-073918-finite-ext-injectives-from-bongartz-completion.md).

Haruhisa Enomoto, *Relations for Grothendieck groups and representation-finiteness*, Journal of Algebra 539 (2019), 152–176, [arXiv:1806.07650v1](https://arxiv.org/abs/1806.07650v1), [author publication page](https://haruhisa-enomoto.github.io/papers/relations/). Local `arxiv-source.tex`, lines 741–760: for an order over a complete Cohen–Macaulay local ring with at most an isolated singularity, the condition AR=Ex is equivalent to finite Cohen–Macaulay type if the order is Gorenstein or has finite global dimension. Lines 829–835 give finite type of the syzygy category without those extra assumptions. These are direct partial answers to AUS-059; the subsequent remark explicitly leaves the unrestricted order question open at that source date. This generalizes Hiramatsu's Gorenstein commutative result and Kobayashi's syzygy result.

## YU: dimension vectors require a scope check

Toshiya Yurikusa, *Dimension vectors of τ-rigid modules and f-vectors of cluster monomials from triangulated surfaces*, [arXiv:2410.00133v1](https://arxiv.org/abs/2410.00133v1). Local `dim_tau_surface.tex`, lines 320–356. The theorem compares tau-rigid modules over particular surface Jacobian algebras and isolates ambiguities in a specified projective part. It does not compare with all indecomposable modules; projective counterexamples do not settle Auslander's nonprojective question AUS-043.

## CE: Auslander–Goldman's Brauer-purity question

Kęstutis Česnavičius, *Purity for the Brauer group*, Duke Mathematical Journal 168 (2019), 1461–1486, [arXiv:1711.06456v4](https://arxiv.org/abs/1711.06456v4). Local `brauer-purity.tex`, lines 744–770. The theorem labelled `AG-cor` proves the intersection formula for regular integral Noetherian schemes. Lines 761–762 explicitly identify the affine case with Auslander–Goldman, §7.4, using agreement of the affine Azumaya and cohomological Brauer groups. This settles AUS-062 without a dimension or characteristic restriction.

## DR: unbounded relative dimensions over a fixed hereditary algebra

Vlastimil Dlab and Claus Michael Ringel, *The global dimension of the endomorphism ring of a generator-cogenerator for a hereditary Artin algebra*, C. R. Math. Rep. Acad. Sci. Canada 30(3) (2008), 89–96, [author-hosted published copy](https://www.math.uni-bielefeld.de/~ringel/opus/dr-cms.pdf). Theorem 1, p. 89, realizes each finite global dimension d≥3 for End_A(G) when A is hereditary with an infinite τ-orbit. Lemma 1, p. 90, identifies the resulting maximal G-resolution dimension as d−2. Thus the uniform supremum in AUS-032 is infinite for the Kronecker algebra. This is an immediate corollary, not the paper's own finitistic-dimension formulation. Local item `paper:dlab-ringel-generator-cogenerator-global-dimension-2008`; prepared text of PDF pp. 1–3 at `references/derived/text/dlab-ringel-generator-cogenerator-global-dimension-2008.txt`. [Claim 2's note](notes/2026-09-07-111356-unbounded-relative-finitistic-dimension.md) supplies a direct explicit proof and corrects the uniform equivalence previously recorded in the homological map.

## FG: comparison results for tau-rigid dimension vectors

Changjian Fu and Shengfei Geng, *On indecomposable τ-rigid modules over cluster-tilted algebras of tame type*, [arXiv:1705.10939v2](https://arxiv.org/abs/1705.10939v2), later Journal of Algebra 531 (2019), 249–282. Local `arxiv-source.tex`, lines 255–259, proves uniqueness for the specified class of cluster-tilted algebras.

The same authors, *Intersection vectors over tilings with applications to gentle algebras and cluster algebras*, [arXiv:2212.11497v2](https://arxiv.org/abs/2212.11497v2), local `arxiv-source.tex`, lines 340–347 and 1923–1927, characterize uniqueness among all tau-rigid modules over gentle algebras. The displayed witnesses for the negative direction are projective and need not be indecomposable. They do not directly answer AUS-043. The general nonprojective counterexample and its limited novelty audit are in [Claim 3's note](notes/2026-09-07-111356-nonprojective-tau-rigid-composition-counterexample.md).

## SZ and AD: ordinary rigidity and composition factors

Andrzej Skowroński and Grzegorz Zwara, *On Indecomposable Modules without Selfextensions*, Journal of Algebra 195 (1997), 151–169, [DOI](https://doi.org/10.1006/jabr.1997.7046). The example on printed p. 152 has a projective distinguished module, so it does not refute AUS-043. Theorem 2, p. 153, proves uniqueness among all indecomposables for an ordinary rigid module over a strongly simply connected algebra of polynomial growth over an algebraically closed field. Local text `references/derived/text/skowronski-zwara-without-selfextensions-1997.txt`; both pages were checked against rendered source images.

Ibrahim Assem and Grégoire Dupont, *Modules over cluster-tilted algebras determined by their dimension vectors*, [arXiv:1202.5698v1](https://arxiv.org/abs/1202.5698v1). Local `arxiv-source.tex`, lines 97–112 and Section 2.2 beginning at line 204. Theorem 1 gives uniqueness among indecomposable transjective modules. The Section 2.2 counterexample uses ordinary rigid modules that do not lift to rigid cluster-category objects; it is not a tau-rigid counterexample.

## CA: a known projective seed and stronger invariants

Peigen Cao, *Modules determined by their Newton polytopes*, [arXiv:2501.07310v2](https://arxiv.org/abs/2501.07310v2), local `main.tex`, lines 194–222 and 234–245. Example `ex:A2` is exactly the two-cycle projective pair used as the seed in Claim 3's smallest construction. It does not make those modules nonprojective. The main theorem proves uniqueness among indecomposable tau-rigid modules from Newton polytopes, over any field. Cao's *Newton polytopes in cluster algebras and τ-tilting theory*, [arXiv:2602.07929v2](https://arxiv.org/abs/2602.07929v2), `main.tex`, lines 329–332, extends this to arbitrary tau-rigid modules over an algebraically closed field. These polytopes are stronger invariants than composition-factor vectors.

The [focused literature audit](notes/2026-09-07-114529-tau-rigid-composition-literature-audit.md) compares these papers with AIR's g-vector theorem, Martins's algebra-wide composition-factor work, Reid's higher analogue, and the FG/YU results above. It records exact scope and the incomplete forward-citation coverage. No prior nonprojective refutation of AUS-043 was located there; publication priority is not certified.

## Additional sources and leads

- Chrysostomos Psaroudakis, *Homological theory of recollements of abelian categories*, Journal of Algebra (2014), DOI [10.1016/j.jalgebra.2013.09.020](https://doi.org/10.1016/j.jalgebra.2013.09.020), for abelian-category formulations of representation dimension.
- Teresa Conde, *The quasihereditary structure of the Auslander–Dlab–Ringel algebra*, [arXiv:1506.07923](https://arxiv.org/abs/1506.07923), and Kevin Coulembier, *Ringel duality and Auslander–Dlab–Ringel algebras*, [arXiv:1710.08019](https://arxiv.org/abs/1710.08019), for AUS-058. Axiomatic classes containing ADR algebras are not automatically intrinsic characterizations of precisely the ADR algebras.
- Antieau–Williams's regular-affine examples concerning Azumaya maximal orders are a lead for AUS-063. Locality, projectivity and existence of some maximal order all need matching; no refutation of the exact local question is certified here.
- Chang–Tang's 2026 full-rank pretilting counterexample is already source-checked in [FDA23-054](../fd-atlas-problem-resolution/status/FDA23-054.md) and [homological Claim 67](../homological-implications/CLAIMS.md). AUS-029 uses its Artin-dual form.

## Forward-citation audit boundary

The files `data/auslander-questions/citations/*.json` preserve title-based provider reports for 21 source works. Most returned partial OpenAlex coverage with Semantic Scholar failures. Only two files reported complete pagination from both providers, and one of these has a wrong target: Semantic Scholar matched Oppermann's similarly titled 2010 work instead of Auslander's representation-dimension monograph; OpenAlex matched a later collected-work record. Consequently the combined 375-entry representation-dimension file is a discovery aid, not a certified forward-citation audit of the 1971 monograph. The Coxeter-functor query matches the correct authors and DOI in both providers. Three queries returned no resolved target. Full provider pagination is distinct from reading all citing works, and none of these files proves absence of later resolutions.

## AR3 and BO: Ext semisimplicity and the endomorphism obstruction

Maurice Auslander and Idun Reiten, *Representation theory of Artin algebras III. Almost split sequences*, Communications in Algebra 3 (1975), 239–294, [DOI](https://doi.org/10.1080/00927877508822046). AUS-F040 retyped PDF p. 26 contains the final Ext-semisimplicity question; p. 1 defines the projectively stable endomorphism ring, and pp. 6–7 give the stable/costable transport. The [proof note](notes/2026-09-07-122015-ext-semisimplicity-and-representation-type.md) records the exact conventions, new partial results and incomplete citation audit.

Klaus Bongartz, *Representation embeddings and the second Brauer–Thrall conjecture*, [arXiv:1611.02017v5](https://arxiv.org/abs/1611.02017v5), local `arxiv-source.tex`, lines 54–66 and 754–769: a representation-infinite finite-dimensional algebra over an algebraically closed field admits the indicated free-bimodule representation embedding from k[t]-modules; the theorem explicitly extends to k-split algebras. This yields the required unbounded nilpotent endomorphisms, as in bounded-endomorphism-rings Claim 3. The [deletion issue](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-012548-deletion-and-the-first-family.md) affects the full Artin deduction from Qiyue Tang, *Endomorphism rings and finite representation type*, hexagon:2612.00224v1. The [Artin proof](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md) supplies the general Loewy-length assertion by a separate argument. The Ext deduction uses the two-sided inequality in Claim 4. [Proof audit](../bounded-endomorphism-rings/notes/2026-12-03-101712-tang-endomorphism-loewy-length.md)

M.C.R. Butler and Claus Michael Ringel, *Auslander–Reiten sequences with few middle terms and applications to string algebras*, Communications in Algebra 15 (1987), 145–179, [DOI](https://doi.org/10.1080/00927878708823416), unnumbered string/band classification theorem, p. 161 (Benson PDF p. 17, visually checked). It certifies the seven-string list in the finite-type boundary example. Existing derivative: `references/derived/text/butler-ringel-few-middle-terms-core.txt`.

## ZA: the semiprimary dimension question is already refuted

Abraham Zaks, *Semiprimary hereditary algebras*, Transactions of the American Mathematical Society 154 (1971), 129–135, [DOI](https://doi.org/10.1090/S0002-9947-1971-0276277-9), §3 Example 1, pp. 132–133; explicit application to Auslander in §4, p. 134. The triangular algebra with entries k, k(t), k(t) has global and bimodule projective dimension one and infinite-dimensional semisimple quotient. This exactly refutes AUS-067. The [source audit](notes/2026-09-07-122015-zaks-semiprimary-question-resolution.md) records the checked matrices, dimension conventions, original source, and completed forward-citation lookup. Prepared text: `references/derived/text/zaks-semiprimary-hereditary-1971.txt`; PDF pp. 4–6 were visually verified. Do not allocate AUS-067 as a new resolution target.

## LS: both triangular-matrix questions are already refuted

Zbigniew Leszczyński and Daniel Simson, *On Triangular Matrix Rings of Finite Representation Type*, Journal of the London Mathematical Society (2) 20 (1979), 396–402, [DOI](https://doi.org/10.1112/jlms/s2-20.3.396), final unnumbered example, pp. 401–402. It gives a radical-square-zero algebra R all of whose indecomposables are projective, injective or simple, stably equivalent to R' with every indecomposable projective or injective, but with T₂(R) infinite type and T₂(R') finite type. This exactly refutes AUS-053 and AUS-054 over any field. The [audit](notes/2026-09-07-125057-triangular-matrix-questions-already-refuted.md) records the original questions, checked diagrams, and the omission of this resolution from both citation providers' returned records. Prepared text: `references/derived/text/leszczynski-simson-triangular-finite-1979.txt`; PDF pp. 6–7 visually checked. Both questions are excluded from new allocation.

## HF and XA: the converse for images of adjoint functors

Maurice Auslander and Idun Reiten, *Homologically finite subcategories*, in *Representations of Algebras and Related Topics*, LMS Lecture Note Series 168 (1992), 1–42, [DOI](https://doi.org/10.1017/CBO9780511661853.002). In the 43-page AUS-F035 preprint, Section 1 opens with arbitrary categories on PDF p. 3, defines full essential images on p. 5, and asks for the converse of Corollary 1.4 on p. 7. The [agent counterexamples](notes/2026-09-07-125057-adjoint-image-converse-counterexamples.md) refute precisely this categorical question; pp. 3 and 7 were visually checked. No exact prior answer was located in the bounded search, and novelty is uncertified.

Changchang Xi, *Adjoint Functors and Representation Dimensions*, Acta Mathematica Sinica, English Series 22 (2006), 625–640, [DOI](https://doi.org/10.1007/s10114-005-0685-3), Lemma 3.2, pp. 628–629, recalls a criterion using approximations and Hom-orthogonality of their kernels, attributed to Gentle–Todorov. It does not assert the image-equality converse. Prepared text: `references/derived/text/xi-adjoint-functors-representation-dimensions-2006.txt`.

## NPC: nonprojective witnesses for the short-chain and Hom-length questions

Auslander–Reiten, *Modules determined by their composition factors*
(1985), printed pp. 280 and 295 (AUS-F037 PDF pp. 1 and 16), defines
short chains using two indecomposable modules and asks AUS-041 and
AUS-042. Both pages were visually checked. The
[new agent proof](notes/2026-09-12-100610-nonprojective-modules-outside-short-chain-starts-can-share-composition-factors.md)
refutes both questions with nonprojective noninjective witnesses over
every field, closing their previously uncertified nonprojective branches.
It starts from the known projective cyclic-Nakayama seed and adds
separate sinks, with optional separate sources. The proof computes the
translates and Hom functions directly. A renewed citation query exhausted
102 OpenAlex records (97 merged entries); Semantic Scholar returned
HTTP 429. No publication-priority claim is made. See the note for exact
locators, the retained citation output and the relation to Cao's seed.

## BR, DRA and MP: global tau-rigidity and composition factors

Auslander–Reiten, *Modules determined by their composition factors* (1985), printed p. 296, first paragraph (AUS-F037 PDF p. 17), asks AUS-044 with ordinary Hom and an algebra-wide hypothesis on nonprojective indecomposables. The visually checked source imposes no finite-global-dimension restriction. The [agent proof](notes/2026-09-07-131025-global-tau-rigidity-does-not-determine-composition-factors.md) gives a counterexample over every field. Printed pp. 294–295 were also visually checked for the [projective qualification defects](notes/2026-09-07-131025-projective-defects-in-composition-questions.md) in AUS-041 and AUS-042; Cao's known projective seed gives the elementary counterexamples to their literal formulations.

Butler–Ringel (1987), cited under AR3 and BO above, §3, definitions pp. 156–158 and unnumbered classification theorem p. 161, gives strings and bands over any field. Band parameters include arbitrary indecomposable k-linear automorphisms. The doubled-line algebra used here has no bands. Additional prepared text: `references/derived/text/butler-ringel-string-field-scope.txt`.

Peter Dräxler, *Auslander-Reiten Quivers of Algebras whose Indecomposable Modules are Bricks*, Bulletin of the London Mathematical Society 23 (1991), 141–145, [DOI](https://doi.org/10.1112/blms/23.2.141), theorem p. 141 and concluding remark pp. 144–145. Over an algebraically closed field, all indecomposables being bricks is equivalent to local representation-directedness, and the remark gives Hom(M,τM)=0 in that setting. All five pages were screened; no exact composition-factor refutation was located. Prepared text: `references/derived/text/draexler-brick-algebras-1991.txt`.

Kaveh Mousavand and Charles Paquette, *Geometric interactions between bricks and τ-rigidity*, [arXiv:2311.14863v3](https://arxiv.org/abs/2311.14863v3), local `Third_Version__Dec_2025_.tex`, lines 608–624, theorem labelled `Thm:new characterization of locally rep-directed`: the coincidence of indecomposables, bricks and indecomposable τ-rigid modules characterizes local representation-directedness. The checked version history still lists v3. This is the classical/modern framework for the example, not a source asserting our composition-factor conclusion. The needed tau-rigidity is proved independently over every field in the linked note. Publication priority for the exact AUS-044 answer is not certified.

## KGS, IST and HS: almost split sequences in finite projective dimension

Maurice Auslander and Idun Reiten, *k-Gorenstein algebras and syzygy modules*, Journal of Pure and Applied Algebra 92 (1994), 1–27, [DOI](https://doi.org/10.1016/0022-4049(94)90044-2), final sentence on p. 25 (AUS-F036 PDF p. 25), asks AUS-034 for arbitrary Artin algebras. The page was visually checked. The [agent proof](notes/2026-09-07-134608-finite-projective-dimension-without-right-almost-split.md) refutes the assertion at finitistic dimension one over every field. Prepared source text: `references/derived/text/auslander-reiten-k-gorenstein-syzygy-1994.txt`.

Kiyoshi Igusa, Sverre O. Smalø and Gordana Todorov, *Finite projectivity and contravariant finiteness*, Proceedings of the American Mathematical Society 109 (1990), 937–941, Proposition 2.3 and proof, pp. 939–941. The original AUS-034 paragraph already cites this non-contravariant-finiteness example; it does not itself settle the later relative almost-split question. Its quiver differs from the loop algebra used here. The diagram on p. 939 was visually checked. Prepared text: `references/derived/text/igusa-smalo-todorov-contravariant-1990.txt`.

François Huard and David Smith, *Approximations of injective modules and finitistic dimension*, [arXiv:1504.08282v1](https://arxiv.org/abs/1504.08282v1), local `arxiv-source.tex`, lines 177–187, theorem `thm:HS`, characterizes contravariant finiteness of P^∞ by its Ext-injectives forming a finite tilting module. This answers [AUS-030](status/AUS-030.md) for all Artin algebras by applying the right-module statement to the opposite algebra. It does not imply unconditional existence of relative almost split sequences in AUS-034. The focused search and the original paper's same-day citation report did not locate an exact earlier answer to AUS-034; publication priority is not certified.

## ARP1, DE and AIT: the left perpendicular to projective dimension one

Maurice Auslander and Idun Reiten, *Applications of contravariantly finite subcategories*, Advances in Mathematics 86 (1991), 111–152, [DOI](https://doi.org/10.1016/0001-8708(91)90037-8), printed p. 132 (PDF p. 22), question after Corollary 4.3 and before Proposition 4.4. The page was visually checked: the target is Ext¹(X,Y)=0 for all Y of projective dimension at most one. Corollary 4.3 already proves contravariant finiteness of this left perpendicular. The [agent proof](notes/2026-09-07-143119-bounded-tests-for-the-left-perpendicular-to-pd-one.md) gives an explicit bounded criterion and a finite polynomial test over algebraically closed fields, answering AUS-031 in algorithmic form. The source's opposite-perpendicular filtration theorem is a different statement.

Bangming Deng, *On contravariant finiteness of subcategories of modules of projective dimension ≤i*, Proceedings of the American Mathematical Society 124 (1996), 1673–1677, [DOI](https://doi.org/10.1090/S0002-9939-96-03438-7), Proposition 1.3, Corollary 1.4 and Proposition 2.3. All five pages were read. These are sufficient conditions and descriptions of P^i itself, not the bounded left-perpendicular test above. Prepared text: `references/derived/text/deng-contravariant-pd-bounded-1996.txt`.

Tokuji Araya, Kei-ichiro Iima and Ryo Takahashi, *On the left perpendicular category of the modules of finite projective dimension*, [arXiv:1008.3680v2](https://arxiv.org/abs/1008.3680v2), Communications in Algebra 40 (2012), 2693–2699. Local `arxiv-source.tex`, lines 207–283, defines the categories and states the main theorem for commutative noetherian local rings and modules of arbitrary finite projective dimension. These checked statements do not settle AUS-031 for arbitrary Artin algebras. The versioned TeX was fetched. The original 1991 source's same-day citation report was reused (689 OpenAlex records, 669 merged; Semantic Scholar HTTP 429). The focused search does not certify publication novelty.

## MU: the highest-Tor depth question is already refuted

M. Pavaman Murthy, *Modules over regular local rings*, Illinois Journal of Mathematics 7 (1963), 558–565, [DOI](https://doi.org/10.1215/ijm/1255645094), Section 3, final example on p. 565; its introduction p. 558 explicitly identifies the negative answer to Auslander. This exactly refutes AUS-064 even over a regular local ring containing any prescribed field. The [audit](notes/2026-09-07-143119-murthy-already-refuted-the-highest-tor-depth-formula.md) gives the specialization R=k[[x,y,z]], M=R/(x), N=R/(x)⊕R/(y,z), with depths one and two on the two sides. Prepared text: `references/derived/text/murthy-modules-regular-local-1963.txt`; PDF p. 8 was visually checked. AUS-064 is excluded from new campaign allocation.

## ADR recognition and the localization correction

- Maurice Auslander, *Representation theory of Artin algebras I*, Communications in Algebra 1 (1974), 177–268, [DOI 10.1080/00927877408548230](https://doi.org/10.1080/00927877408548230): AUS-F094, note after Proposition 7.3 (PDF p. 31), Propositions 9.3–9.4 (pp. 38–39), Theorem 10.3(d) (p. 40), and the recognition question after that theorem (p. 41). These distinguish the finite-module wording of AUS-056 from the classical projective version and supply the canonical recovery used in AUS-058.
- Jonathan S. Golan, *Matching torsion and cotorsion theories*, Glasgow Mathematical Journal 15 (1974), 176–179, [DOI 10.1017/S001708950000238X](https://doi.org/10.1017/S001708950000238X), definitions p. 176 and theorem pp. 177–178. Right perfect rings are exactly those for which each hereditary torsion class of left modules is the Hom-kernel of a finitely generated projective. The [reduction](notes/2026-09-07-203918-localization-question-and-perfect-rings.md) covers Auslander's weaker finite-module premise using Dlab.
- Vlastimil Dlab, *A characterization of perfect rings*, Pacific Journal of Mathematics 33 (1970), 79–88, [DOI 10.2140/pjm.1970.33.79](https://doi.org/10.2140/pjm.1970.33.79), Remark 2 and Theorem B p. 82, corollary p. 84. Semiartinianity plus product closure of all hereditary torsion classes gives right perfectness, for left modules.
- Teresa Conde, *The quasihereditary structure of the Auslander–Dlab–Ringel algebra*, Journal of Algebra 460 (2016), 181–202, [arXiv:1506.07923v2](https://arxiv.org/abs/1506.07923v2), source `QH_Struc_EndG.tex` lines 138–177 and 371–390: the basic ADR generator, opposite-ring convention, and strict enlargement to ultra strongly quasi-hereditary algebras.
- Kevin Coulembier, *Ringel duality and Auslander–Dlab–Ringel algebras*, Journal of Pure and Applied Algebra 222 (2018), 3831–3848, [arXiv:1710.08019v2](https://arxiv.org/abs/1710.08019v2), `arxiv-source.tex` lines 160–213: broader systems-of-ideals construction and Ringel duality. The [recognition note](notes/2026-09-07-203918-intrinsic-recognition-of-adr-algebras.md) distinguishes these results from its finite corner criterion and records the targeted citation audit.

## HU: the cotilting-summand converse is false

Dieter Happel and Luise Unger, *Partial tilting modules and covariantly finite subcategories*, Communications in Algebra 22 (1994), 1723–1727, [DOI 10.1080/00927879408824931](https://doi.org/10.1080/00927879408824931). The introduction on p. 1723 identifies the dual of AUS-027; Section 1 on p. 1724 gives its counterexample. Local Benson path: `maths-papers/ha/happel-unger/partial-tilting-modules-and-contravariantly-finite-subcategories.pdf` (the filename differs from the printed title). All five pages are prepared in `references/derived/text/happel-unger-partial-tilting-covariantly-finite-1994.txt`; the counterexample page was visually checked. The [audit](notes/2026-09-07-214014-happel-unger-settled-cotilting-summand-question.md) gives the precise cotilting-side transport. This is an existing literature resolution, not a new campaign result.

## BE and RO: two middle summands with unbounded representation dimension

Petter Andreas Bergh and Karin Erdmann, *The stable Auslander–Reiten quiver of a quantum complete intersection*, Bulletin of the London Mathematical Society 43 (2011), 79–90, [DOI](https://doi.org/10.1112/blms/bdq081), [arXiv:0909.5568v1](https://arxiv.org/abs/0909.5568v1). Local `arxiv-source.tex`, lines 133–145, 270–276, 294, 396–428. The exterior algebra on c≥3 generators over an algebraically closed field has all stable components of tree class A_∞; line 294 also records the indecomposable radical/socle quotient and the projective-containing middle term. Together with the full-middle-term argument in the [proof](notes/2026-09-07-222824-exterior-algebras-with-two-middle-summands.md), this refutes AUS-069. Rouquier's checked theorem RO above gives repdim=c+1. The precise 1980 source is Auslander–Reiten, *Uniserial functors*, LNM 832, Theorem 4.6 (p. 31) and the finite-type-removal question (p. 32), visually checked.

Mariano Suárez-Álvarez, *A simple homological characterization of string algebras of finite representation type*, [arXiv:2105.02948v1](https://arxiv.org/abs/2105.02948v1), source lines 535–573, retains finite representation type when using Theorem 4.6 and assumes a bound for all extensions between indecomposables. This is distinct from the almost-split-only condition. Neither this check nor the limited forward-citation searches certifies novelty of the present corollary.

## SS: preprojective-or-preinjective exhaustion

Andrzej Skowroński and Sverre O. Smalø, *Artin algebras with only preprojective or preinjective modules are of finite type*, Archiv der Mathematik 64 (1995), 8–10, [DOI](https://doi.org/10.1007/BF01193543). The unnumbered theorem on p. 9 proves that an arbitrary Artin algebra is representation-finite if and only if P_∞∩I_∞ is empty, in the partition sense. The introduction explicitly identifies Ringel's question from Auslander–Smalø's 1980 introduction. Prepared text `references/derived/text/skowronski-smalo-preprojective-preinjective-finite-1995.txt`; the theorem was visually checked. [Source-match note](notes/2026-09-07-222824-preprojective-preinjective-question-already-solved.md). AUS-050 is proved/literature and excluded from new allocation.

## UF: Uniserial functors and the projective-syzygy exception

Maurice Auslander and Idun Reiten, *Uniserial functors*, Lecture Notes in Mathematics 832 (1980), 1–47, [DOI](https://doi.org/10.1007/BFb0088457). Proposition 1.3(a)(ii)–(iii), p. 6; functor-duality proof and extension question, p. 8; Proposition 1.5(a), p. 9. Images of all three pages were checked. The paper proves simple top for ΩC, uniseriality for nonprojective ΩC, and the uniserial-projective-cover criterion for simple modules. The [agent proof](notes/2026-09-08-152242-uniserial-stable-representables-have-uniserial-syzygies.md) supplies the missing projective case and resolves AUS-070 in full Artin scope; that full statement is not asserted to be proved in this source.

## HH: the generator used in the prime-power triangular resolution

Thorsten Holm and Wei Hu, *On the representation dimension of rank 2
group algebras and related algebras*,
[arXiv:math/0505477v1](https://arxiv.org/abs/math/0505477v1), published
as *The representation dimension of k[x,y]/(x²,yⁿ)*, Journal of
Algebra 301 (2006), 791–802,
[DOI 10.1016/j.jalgebra.2005.11.037](https://doi.org/10.1016/j.jalgebra.2005.11.037).
Local `holm-hu-23-05.tex`, lines 328–349, 387–521 and 1243–1249,
gives the socle quotient, explicit modules and generator, and
its endomorphism-ring bound over every field. The defining diagrams
on PDF page 6 were visually checked. This is a literature input,
not a literature resolution of AUS-012. The separate agent proof
of the graded truncation and DVR specialization is in
[the Claim 52 evidence](notes/2026-09-12-094436-triangular-matrices-over-prime-power-rings-have-representation-dimension-three.md).

## RQ: real cyclic quotients and the valued AR end-loop

Auslander–Reiten, *Almost split sequences for rational double points*,
Transactions AMS 302 (1987), 87–97,
[DOI](https://doi.org/10.1090/S0002-9947-1987-0887498-8), printed
pp. 89–90, contains the original diagram question AUS-073.
Auslander, *Rational singularities and almost split sequences*,
Transactions AMS 293 (1986), 511–531, printed pp. 515–517,
gives the complex quotient construction used as an ingredient.
All these pages were visually checked with repository derivatives.

Blume, [math/0601550v4](https://arxiv.org/abs/math/0601550v4),
`arxiv-source.tex`, lines 986–1035, 1149–1218 and 2094–2144,
gives the known folded representation graph and nonsplit cyclic
examples, with a ground-field Hom-dimension edge convention.
Liedtke–Satriano, [2503.19787v1](https://arxiv.org/abs/2503.19787v1),
`arxiv-source.tex`, lines 365–416, gives the nonsplit A-type equations.
The [agent proof](notes/2026-09-12-130621-real-cyclic-quotients-realize-the-valued-end-loop.md) supplies the real reflexive-category
argument and the match to the original AR valuations; the construction
is classical and no novelty is claimed.

## TR: the trace question without a domain assumption

Auslander–Reiten, *Almost split sequences in dimension two*, Advances
in Mathematics 66 (1987), 88–118,
[DOI](https://doi.org/10.1016/0001-8708(87)90031-4), printed pp. 91–93,
gives the S₂ conventions and canonical trace, then asks before
Proposition 1.5 whether the domain assumption can be removed.
The definitions and question were visually checked against repository
page derivatives. The full affirmative [agent proof](notes/2026-09-12-132623-traces-of-radical-endomorphisms-without-a-domain-hypothesis.md)
is Claim 57 and resolves AUS-074, including for nonreduced rings.
The note records the incomplete Semantic Scholar coverage.

Zimmermann, *On Coxeter functors over tensor rings with duality
conditions*, Hokkaido Math. J. 19 (1990), 89–101,
[journal record](https://www.math.sci.hokudai.ac.jp/hmj/page/19-1/index.html),
explicitly announces on p. 89 a confirmation of the AUS-F022
Coxeter-duality conjecture. This is a selection exclusion, not a
new agent resolution or an imported equality with unchecked signs.
Local derivative: `references/derived/text/zimmermann-coxeter-duality.ocr.txt`.

## TU: uniqueness of the proposed Auslander–Rim trace

Auslander–Rim, *Ramification index and multiplicity*, Illinois J.
Math. 7 (1963), 566–581, [DOI](https://doi.org/10.1215/ijm/1255645095),
§4, printed pp. 579–580, defines the proposed trace and asks its
uniqueness for arbitrary commutative algebras. The pages were visually
checked. The [agent proof](notes/2026-09-12-172754-nonunique-auslander-rim-traces-and-the-frobenius-criterion.md) refutes AUS-075 and records
the completed DOI citation audit and bounded follow-up reading.

Huang, *Generalized tilting modules with finite injective dimension*,
J. Algebra 311 (2007), 619–634,
[math/0602572v3](https://arxiv.org/abs/math/0602572v3), source
`arxiv-source.tex` lines 127–147 and 901–906, identifies and refutes
the AUS-F079 Ext¹ submodule-closure question. This is a checked
literature exclusion, not an agent resolution.

## PS: projective summands outside the radical

Auslander, *Comments on the functor Ext*, Topology 8 (1969),
151–166, [DOI](https://doi.org/10.1016/0040-9383(69)90006-8), printed
pp. 154, 156–157, supplies the exact AUS-076 scope and question.
The [agent proof](notes/2026-09-12-174725-semilocal-rings-with-projective-summands-outside-the-radical.md) answers it with semilocal triangular rings
of left global dimension two and records the focused later-literature
check. The separate order-decomposition lead was already refuted by
Wiedemann, *The finite-infinite partition of the simple modules over
orders*, Comm. Algebra 12 (1984), 2619–2629,
[DOI](https://doi.org/10.1080/00927878408823123), pp. 2620–2621.
Source pages for both identifications were visually checked.

## TANG26: audited corner counterexamples and radical-layer consequences

Qiyue Tang, *Disproof of Xi's conjecture on the representation dimension
of idempotent corners*, hexagon:2611.00137v2 (6 November 2026 manuscript),
served at <https://hexagonmath.org/2611.00137v1> with inconsistent server
version labels. The [audit](notes/2026-11-08-095246-tang-corner-audit-and-consequences.md)
pins the source/PDF hashes and checks all four bounds. Local source:
`references/items/hexagon/2611.00137v2/source/Idempotent_Corners.tex`.
Lines 59–108 give the algebras and host upper bound, 110–143 the
parameter lemma, 145–372 the corner lower bound, 374–522 the host
lower bound, and 524–832 the corner upper bound. This refutes AUS-010
at proved/literature level. The audit deduces the substantive AUS-005
refutation, the exact ordinary Oppermann gap, and strengthened square-zero
quotient counterexamples at proved/agent level. The Psaroudakis thesis
citation has a title error, documented separately from the main proof.

## Tang's eight counterexamples

Qiyue Tang, *Counterexamples to eight questions on representation and global dimensions*, [hexagon:2612.00441v1](https://hexagonmath.org/2612.00441v1). Part I gives the radical-quotient endomorphism algebra for AUS-006 in algebraically closed characteristic two. Parts II and III give a commutative symmetric witness for AUS-002 and AUS-003. Part IV addresses Xi's square-zero extension and Ringel's triangular inequality for a rank-two connecting bimodule. AUS-011 asks about a single regular connecting bimodule. Parts V and VI address the monomial and Koszul-dual questions on Ringel's list. [Proof audit of all seven parts](../fd-atlas-problem-resolution/notes/2026-12-04-235711-tang-eight-counterexamples.md)
