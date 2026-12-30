# Applications of multiplicative bases: a literature survey

Date: 2026-11-06T09:57:28+09:00
Agent: Codex
Status: bounded literature survey; exact source results and narrower discovery leads distinguished below

## Scope and conclusion

This survey assumes familiarity with finite-dimensional algebras and their
module categories. Its question is what established mathematics becomes
available once an algebra has a normed multiplicative basis, independently of
the problem of constructing such a basis.

Here a multiplicative basis B satisfies bb′ ∈ B ∪ {0}. In the split basic
setting, a normed basis also respects primitive-idempotent corners and the
radical filtration. A **filtered** multiplicative basis spans the radical by
a subset; this already implies compatibility with its powers. A
**semi-normed** basis in the cohomology literature allows nonzero scalar
multiples of basis elements as products. These hypotheses must not be
interchanged. “Normed” here has no analytic meaning.

The literature is broader than a title search suggests. Three particularly
useful additional search terms are **semi-monomial relations**, **representation
rings of quivers**, and **Clebsch–Gordan problem**. The strongest direct
application found is Strassen's asymptotic-degeneration theorem. Herschend's
work then supplies substantial applications of the same tensor construction
for string algebras. Computational and cohomological applications have
additional hypotheses, while many famous consequences of BGRS use its
standardness and covering theorems, not merely basis existence.

| Application | Principal sources | Required input beyond a chosen normed basis |
| --- | --- | --- |
| Asymptotic degeneration and subquotient comparison | Strassen 2000, Theorem 2 | Ground field C; semisimple stabilization and tensor-power asymptotics |
| Tensor decomposition, representation rings, tensor ideals | Herschend 2009 preprint; Kinser–Schiffler 2012 | String-algebra or acyclic-path-algebra hypotheses for the specific calculations |
| Gröbner theory and algorithms | Green 2000 | An admissible order; specific path-algebra hypotheses for several algorithms |
| Simplicial topology and Hochschild comparison | Martins–de la Peña 1999; Bustamante, arXiv v3 | Semi-normed basis for the topological model; stronger conditions for Hochschild isomorphisms |
| Finiteness at fixed dimension and descent | BGRS 1985; Gustafson 1985 | Finite representation type supplies basis existence; perfect-field hypotheses for descent |
| Uniform homological bounds within finite type | Membrillo-Hernández–Salmerón 1996, §5.1 | Finite representation type and the paper's injective-resolution argument |
| Explicit 0/1 module normal forms | Dräxler 2001 | Standard form, finite representation type, and good coverings |
| Associated-graded obstructions | Bovdi–Grishkov–Siciliano 2014 preprint | Filtered basis; group or restricted-Lie hypotheses for specific obstructions |

The exact literature results described below have status **proved/literature**
in their stated scope. This means that source statements and hypotheses were
matched, not that their proofs were independently audited. Assessments of
usefulness and the translation between conventions are identified separately.
No general vanishing theorem for Ext or Hochschild cohomology follows from
this survey.

## 1. Strassen: a direct application to degeneration

V. Strassen, *Asymptotic degeneration of representations of quivers*,
Commentarii Mathematici Helvetici 75 (2000), 594–607,
[DOI 10.1007/S000140050141](https://ems.press/journals/cmh/articles/308).

Section 2 treats a finite-dimensional associative C-algebra A with a chosen
multiplicative basis B such that rad A is spanned by B₁ ⊆ B. It does not
assume finite representation type, standardness, or a good covering.

For an A-module U, write b_U for the linear operator giving the action of b.
The basis defines a product by b ↦ b_U ⊗ b_V. Strassen permits nonunital
modules, and identifies U and V after adding semisimple summands. On the
resulting classes he defines asymptotic degeneration by allowing Nth tensor
powers and N^k copies of the comparison module, for one fixed k and all
sufficiently large N.

Theorem 2, p. 598, says that asymptotic degeneration of U from V is equivalent
to asymptotic realization of U as a subquotient of V, and both are equivalent
to the following tests:

- rank(b_U) ≤ rank(b_V) for every b ∈ B₁;
- for b,c ∈ B₁ and θ ∈ C, the equality b_V = θc_V implies b_U = θc_U.

The second test retains proportionality information; ranks alone do not
suffice in general. Equation (7), p. 599, spells out the stabilization:
there are semisimple S,T, allowed to depend on N, such that
S ⊕ U^{⊗N} is a degeneration of T ⊕ (V^{⊗N})^{⊕N^k}.
This is not a criterion for ordinary orbit-closure degeneration.

**Relation to the vertexwise product (agent identification).** For a split
basic normed basis, the unital summand of Strassen's full-vector-space tensor
is the vertexwise product: at vertex i it is U_i ⊗ V_i. The remaining
U_i ⊗ V_j with i ≠ j are annihilated by A. Indeed, a corner basis element
acts on only one source component in each factor, and
1 acts as Σ_i (e_i)_U ⊗ (e_i)_V. The discarded summand is already zero in
Strassen's semisimple-stabilized equivalence. Thus the theorem concerns the
same basis-induced product after accounting for his convention.

Annotations 8–9, p. 606, explicitly emphasize basis dependence and the reason
for allowing nonunital modules. The bibliography does not cite BGRS; searching
only BGRS's citing papers would have missed this application.

**Checked source:** published PDF in the Benson archive,
`maths-papers/si/strassen/asymptotic-degeneration-of-representations-of-quivers.pdf`;
derivative `references/derived/text/strassen-asymptotic-quivers-2000.txt`,
pp. 597–599 and 606–607. Theorem 2 was also checked in the rendered image
`references/derived/pages/strassen-asymptotic-quivers-2000/asymptotic-degeneration-of-representations-of-quivers_p5.png`.
The public [publisher PDF](https://ems.press/content/serial-article-files/42879)
agrees on the hypotheses and statement.

## 2. Herschend: the product supports a substantial representation theory

M. Herschend, *Solution to the Clebsch–Gordan problem for string algebras*,
[arXiv:0902.2050v2](https://arxiv.org/abs/0902.2050v2),
revised 5 May 2009; published DOI 10.1016/j.jpaa.2010.02.003.

The preliminary construction applies to quivers with **semi-monomial
relations**, meaning relations generated by zero paths and differences of
parallel paths. The tensor product is taken at each vertex and each arrow.
These relations remain valid under tensor products. This is the presentation
language naturally associated with a split basic normed multiplicative basis.

For string algebras over an algebraically closed field, Herschend obtains
explicit decompositions of products of indecomposable strings and bands.
Products involving a string are sums of strings. Products of bands with
different shapes are also sums of strings; products of bands with the same
shape can contain bands and strings. The formulas combine fibre products
of shapes with the tensor decomposition of Jordan blocks; the latter retains
its characteristic dependence.

He then describes the split representation ring and the additive tensor
ideals of the module category. Here a tensor ideal is closed under
isomorphisms, finite sums, summands, and tensoring with arbitrary modules.
It is not being asserted to be a triangulated tensor ideal or to classify
thick subcategories. In particular, the tensor ideal generated by a string
consists of strings whose shapes are subshapes of its shape.

The ring uses direct-sum relations, not all exact-sequence relations.
It can lack an identity. The paper therefore gives a concrete precedent for
using this product even when it has no tensor unit.

**Checked source:** `references/items/arxiv/0902.2050v2/source/article.tex`:
lines 80–102 (field and product), 294–308 (string hypotheses),
434–447 (tensor decompositions), 477–481 (ring convention),
519–544 (ring structure), 672–680 and 708–713 (tensor ideals).

Useful antecedents, identified from its bibliography and publisher records:

- Herschend, *Galois coverings and the Clebsch–Gordan problem for quiver
  representations*, Colloq. Math. 109 (2007), 193–215,
  DOI 10.4064/cm109-2-3.
- Herschend, *Tensor products on quiver representations*, J. Pure Appl.
  Algebra 212 (2008), 452–469,
  [DOI 10.1016/j.jpaa.2007.06.004](https://doi.org/10.1016/j.jpaa.2007.06.004).
- Herschend, *On the representation ring of a quiver*, Algebr. Represent.
  Theory 12 (2009), 513–541, DOI 10.1007/s10468-008-9118-1.

These three are reading pointers; their individual full theorem statements
were not matched in this survey. The checked 2009 source establishes the
claims used above.

R. Kinser and R. Schiffler, *Idempotents in representation rings of quivers*,
Algebra & Number Theory 6 (2012), 967–994,
[arXiv:1009.0029v2](https://arxiv.org/abs/1009.0029v2), gives a further example.
For a finite acyclic quiver, the multiplicity of P(w) in P(x) ⊗ P(y) is

    n_xw n_yw − Σ_(arrows z→w) n_xz n_yz,

where n_ij counts paths i→j. It also decomposes the representation ring
using idempotents constructed by categorical Möbius inversion. These are
path-algebra results, not assertions that arbitrary normed algebras preserve
projectives under the tensor product.

**Checked source:** `references/items/arxiv/1009.0029v2/source/kinsch-revision3.tex`,
Introduction, lines 168–208, especially the two displayed theorem statements.

## 3. Green: computational applications require an order

E. L. Green, *Multiplicative Bases, Gröbner Bases, and Right Gröbner Bases*,
J. Symbolic Computation 29 (2000), 601–623,
[DOI 10.1006/jsco.1999.0324](https://doi.org/10.1006/jsco.1999.0324).

A multiplicative basis equipped with an admissible well-order supports
Gröbner-basis theory. The order must respect left and right multiplication
when the products are nonzero, and satisfy a factor condition.
Existence of a normed basis alone does not supply this order.

Green studies right Gröbner bases for modules, elimination and intersections
of submodules of projectives over path algebras, and solutions to homogeneous
linear systems over finite-dimensional quotients. Section 10 explains how
the intersection algorithm supplies a step in constructing projective
resolutions. Several of these algorithms work over a path algebra presenting
A even when the quotient A itself is not equipped with an ordered
multiplicative basis; that distinction prevents overstating the application.

Section 2 also characterizes quotients whose induced basis remains
multiplicative using ideals generated by basis elements and differences
of basis elements, called 2-nomial ideals.

**Checked source:** Benson `maths-papers/gr/green_el/multiplicative-bases-Groebner-bases-and-right-Groebner-bases.pdf`;
derivative `references/derived/text/green-multiplicative-groebner-bases.txt`.
Introduction pp. 601–603; admissible-order axioms p. 604; §§8–10,
especially the algorithm summary and projective-resolution discussion
pp. 621–622. No blanket termination claim is made for arbitrary input.

## 4. Simplicial topology and Hochschild cohomology

Ma. I. R. Martins and J. A. de la Peña,
*Comparing the simplicial and the Hochschild cohomologies of a finite
dimensional algebra*, J. Pure Appl. Algebra 138 (1999), 45–58,
DOI 10.1016/S0022-4049(97)00205-3.
Its results are used here through the precise statements and comparisons in
the checked Bustamante source below; the original full text was not checked.

J. C. Bustamante, *The classifying space of a bound quiver*,
[arXiv:math/0305338v3](https://arxiv.org/abs/math/0305338v3),
revised 13 February 2004.

In Bustamante's setting of finite-dimensional bound-quiver algebras over an
algebraically closed field, a semi-normed basis lets one build a simplicial chain complex from tuples
of basis elements with nonzero total product. Bustamante identifies this
complex with the cellular complex of the classifying space of the bound
quiver. A normed basis therefore gives a topological model for this
simplicial homology.

This does **not** automatically identify Hochschild cohomology with
topological cohomology. For a schurian triangular semi-commutative algebra,
Bustamante proves the comparison is an isomorphism in every degree, compatible
with cup products. Here schurian means all corners have dimension at most
one; triangular means the quiver has no oriented cycles; semi-commutative
means parallel paths either both vanish or both do not vanish. The paper
also gives a schurian monomial example for which the higher comparison is
not surjective. Outside the schurian setting the simplicial groups can
depend on the chosen presentation.

**Checked source:** `references/items/arxiv/math-0305338v3/source/ClasscorrF.tex`,
lines 70–71 (standing field convention), 992–1052 (definition and presentation dependence), 1115–1158
(complex comparison and corollary), 1355–1405 (counterexample, hypotheses,
Hochschild comparison), and 1426–1435 (cup products and incidence algebras).

## 5. Fixed-dimension finiteness has further uses

BGRS, *Representation-finite algebras and multiplicative bases*,
Inventiones Math. 81 (1985), 217–285,
[DOI 10.1007/BF01389052](https://doi.org/10.1007/BF01389052),
implies finitely many isomorphism classes of representation-finite
d-dimensional algebras over a fixed algebraically closed field.

The immediate basis argument is elementary but useful: there are at most
(d+1)^(d²) labelled multiplication tables on d basis elements with products
in the basis or zero. Restricting to associative unital tables and then to
finite representation type preserves finiteness. This is finiteness of
algebra isomorphism classes; it does not say every such algebra is rigid.

W. Gustafson, *A footnote to the multiplicative basis theorem*,
Proc. Amer. Math. Soc. 95 (1985), 7–8,
[DOI 10.1090/S0002-9939-1985-0796436-1](https://doi.org/10.1090/S0002-9939-1985-0796436-1),
uses BGRS and descent to prove, for a perfect field k, that fixed-dimension
finiteness of representation-finite k-algebras in every dimension is
equivalent to finiteness of degree-n field extensions for every n.

There is an explicit homological downstream use:
F. H. Membrillo-Hernández and L. Salmerón,
*A geometric approach to the finitistic dimension conjecture*,
Arch. Math. 67 (1996), 448–456,
[DOI 10.1007/BF01270608](https://doi.org/10.1007/BF01270608).
Section 5.1, p. 455, invokes the multiplicative-basis theorem to obtain,
over an algebraically closed field, a bound depending only on d for the
number of indecomposable modules of representation-finite d-dimensional
algebras. This enters their ultimate-closure argument to obtain uniform
bounds in the Ext-nonvanishing questions of §4.1. They cite a separate result
for the bound over arbitrary fields.

This is an application within finite representation type, not a proof of the
finitistic dimension conjecture for every algebra with a normed basis.
The paper's general geometric results do not require multiplicative bases.

**Checked sources:** Bongartz, arXiv:1301.4088v2, source lines 319–334 for
the BGRS consequence; Gustafson's two published pages as checked in the
[earlier survey](2026-10-12-124326-classical-consequences-and-field-scope.md);
`references/derived/text/membrillo-salmeron-geometric-finitistic.txt`,
§§4.1–5.1, especially printed p. 455. The last source was read for the
explicit dependency and qualitative bound; no OCR-dependent Ext formula
is used as an exact theorem statement here.

## 6. Module normal forms use the stronger BGRS structure theory

P. Dräxler, *Normal Forms for Representations of Representation-finite
Algebras*, J. Symbolic Computation 32 (2001), 491–497,
[DOI 10.1006/jsco.2000.0480](https://doi.org/10.1006/jsco.2000.0480).

Theorem 3.1, p. 494, states that for the standard form kQ/I of a
representation-finite algebra over an algebraically closed field, each
indecomposable admits arrow matrices with entries only 0 and 1.
Its proof uses universal coverings and a computation in the CREP database
of exceptional sincere simply connected algebras.

The source explicitly explains the passage to standard forms away from
characteristic two, and the use of Bongartz's faithful-indecomposable
standardness result for a single module's faithful quotient in all
characteristics. The literal theorem concerns the standard presentation;
one must not infer 0/1 matrices for arbitrary preassigned arrow generators.

**Checked source:** Benson
`maths-papers/di/draexler/normal-forms-for-representations-of-representation-finite-algebras.pdf`;
derivative `references/derived/text/draexler-normal-forms-2001.txt`,
pp. 493–494, including the exact theorem and Step 1 of the proof.

Accessibility, finite-type criteria, no-gap results, and Brauer–Thrall II
belong to the broader covering/ray-category story. The
[earlier survey](2026-10-12-124326-classical-consequences-and-field-scope.md)
records these with field and standardness distinctions. They should not
be presented as formal consequences of a multiplicative table.

## 7. Associated graded algebras and two secondary branches

V. Bovdi, A. Grishkov and S. Siciliano,
*On filtered multiplicative bases of some associative algebras*,
[arXiv:1404.7202v2](https://arxiv.org/abs/1404.7202v2),
revised 1 October 2014; published DOI 10.1007/s10468-014-9494-7.

Theorem 3 states that a filtered multiplicative basis of A induces one in
gr_rad A. Combined with the relation between modular group algebras and
restricted enveloping algebras, this yields nonexistence results:
Corollary 2(ii) excludes filtered multiplicative bases of FG when G is
a finite p-group of nilpotency class exactly two and char F = p > 2.
This is a useful obstruction mechanism. Much of this branch remains focused
on existence and classification of bases rather than new module-category
consequences.

**Checked source:** `references/items/arxiv/1404.7202v2/source/arxiv-source.tex`,
lines 58–85, 414–435, and 438–446. Historical open questions in its
introduction are not asserted to remain open in 2026.

Two further nearby papers merit keeping on the map without overstating them:

- K. R. Fuller, *Algebras from diagrams*, J. Pure Appl. Algebra 48 (1987),
  23–37, DOI 10.1016/0022-4049(87)90105-8. The introduction explains how
  specified module diagrams can be used to construct algebras. This survey
  checked the construction's purpose and definitions, not a general
  equivalence between Fuller's diagram hypotheses and normed bases.
- M. Saorín, *Monoid gradings on algebras and the Cartan determinant
  conjecture*, Proc. Edinburgh Math. Soc. 41 (1998), 539–551,
  DOI 10.1017/S0013091500019878. Lemma 2.7 uses a multiplicative path basis
  in a construction for local diagram algebras. The Cartan-determinant
  conclusion of Theorem 1.8 requires a strongly adequate grading by a
  commutative aperiodic monoid and finite global dimension. A multiplicative
  basis alone is not the hypothesis of that theorem. The lemma is retained
  as a source pointer, not generalized to arbitrary normed algebras here.

Reusable derivatives are
`references/derived/text/fuller-algebras-from-diagrams.txt` and
`references/derived/text/saorin-monoid-gradings-cartan.txt`.
The specialized diagram-algebra construction was not independently audited.

## Search coverage and assessment

The local catalog was checked before external discovery. Forward-citation
queries on 6 November 2026 used
`tools/reference_citations.py doi:10.1007/BF01389052 --json`
and the same command with `doi:10.1007/S000140050141`.
The BGRS query returned 195 merged discovery records
(Semantic Scholar 183; OpenAlex 149); Strassen returned 12
(Semantic Scholar 8; OpenAlex 9). Both providers resolved and exhausted
pagination in both queries. These are metadata records, with some noise,
not counts of verified application papers or exhaustive scholarly coverage.

Selected primary sources were then read as identified above. Versioned
arXiv sources were fetched with the repository helper; Benson originals
were preserved and derivatives prepared with the repository tooling.
The local reference catalog audit passed after preparation.

The search also encounters nonassociative and quasi-multiplicative-basis
papers in which products may be arbitrary scalar multiples. Those do not
automatically provide applications of strict normed multiplicative bases.
Similarly, a multiplicative basis of an Ext algebra is a different input
from a multiplicative basis of A.

**Assessment (agent).** The most useful next reading for the present question
is Strassen §2, then Herschend's string-algebra paper. They demonstrate that
basis existence supplies a productive extra operation on modules and that
this operation has consequences beyond its own construction. Green and
Bustamante show computational and cohomological uses with precise additional
hypotheses. Fixed-dimension finiteness, descent, and the 0/1 normal-form
theorem explain a different part of BGRS's influence.

This survey did not locate a general theorem turning normed-basis existence
alone into strong homological vanishing, a classification of modules, or
finite representation type. This is a statement about the survey's findings,
not a literature-wide nonexistence theorem. The prior arithmetic-specialization
note remains a separate agent argument, not a newly verified literature result.

## Canonical implications

The literature map now includes a checked general theorem of Strassen for
radical-adapted multiplicative bases and a checked branch on representation
rings and tensor ideals. These supply concrete prior applications of the
basis-induced product. The ledger points here; the categorical recognition
problem and all existing claim evidence statuses remain unchanged.
