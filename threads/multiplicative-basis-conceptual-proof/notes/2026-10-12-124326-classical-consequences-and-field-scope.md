# Useful classical consequences of multiplicative bases and standardness

Date: 2026-10-12T12:43:26+09:00
Agent: OpenAI assistant in pi
Status: bounded literature investigation; source statements checked as specified below, not a new proof audit or field-extension theorem

## Scope and conclusion

The owner clarified that the question concerns useful mathematical consequences
of BGRS structure theory, not dependencies of the repository's own manuscripts.
This account therefore surveys classical applications using locally available
literature. No external discovery or manuscript editing was performed.
The reader is assumed to know finite-dimensional algebras, finite representation
type, and almost split sequences. Unless otherwise stated, the field is
algebraically closed; presentations and dimension-vector statements concern
basic algebras. Module-side choices do not affect the conclusions below.

The strongest payoffs divide into three groups:

1. **The multiplicative basis itself:** finite classification at fixed dimension,
   coefficient-free presentations, and integral/prime-field models.
2. **Standardness and good coverings:** reconstructing categories from meshes,
   reducing individual indecomposables to directed covering supports,
   accessibility, explicit matrices, and quantitative bounds.
3. **The extension of the machinery to mild algebras:** finite-type criteria,
   no-gap and Brauer–Thrall II/representation embeddings.

For extending fields, two findings are especially important. Several flagship
consequences already hold over arbitrary splitting fields. Conversely, the raw
basis-existence theorem for *all* representation-finite algebras characterizes
algebraically closed fields. A useful nonsplit generalization must change its
conclusion, not just remove the field hypothesis.

## Sources and verification boundary

- **BGRS:** R. Bautista, P. Gabriel, A. V. Roiter and L. Salmerón,
  *Representation-finite algebras and multiplicative bases*, Invent. Math. 81
  (1985), 217–285. The local opening-page derivative explicitly lists finite
  classification and combinatorial consequences:
  `references/derived/text/bgrs-representation-finite-multiplicative-bases.ocr.txt`,
  printed pp. 217–218. This OCR was used for orientation; substantive statements
  below are also available in the readable sources that follow.
- **B13:** K. Bongartz, *On representation-finite algebras and beyond*,
  arXiv:1301.4088v2. Local TeX:
  `references/items/arxiv/1301.4088v2/source/arxiv-source.tex`.
  Its standing algebraically closed/basic conventions are lines 89–90.
  Exact statement and proof-map locators are given below. This is a survey by
  a principal contributor; the older original proofs were not all rechecked.
- **B23:** K. Bongartz, *On representation-finite selfinjective algebras,
  coverings, multiplicative bases ...*, arXiv:2305.17418v1. Local TeX:
  `references/items/arxiv/2305.17418v1/source/arxiv-source.tex`.
  Sections 13–14 explicitly discuss consequences and their dependencies;
  standing algebraically closed convention at line 218, with explicit arbitrary
  field and k-split extensions where stated.
- **G85:** W. Gustafson, *A footnote to the multiplicative basis theorem*,
  Proc. Amer. Math. Soc. 95 (1985), 7–8. Both pages were read and visually checked
  against the source images:
  `references/derived/pages/a-footnote-to-the-multiplicative-basis-theorem_p1.png`
  and `_p2.png`; reusable text:
  `references/derived/text/gustafson-footnote-multiplicative-basis.ocr.txt`.
- **R:** C. M. Ringel, *The Theorem of Bo Chen and Hall Polynomials*,
  author PDF `https://www.math.uni-bielefeld.de/~ringel/opus/chen2.pdf`.
  Local derivative: `references/derived/text/ringel-bo-chen-hall-polynomials.txt`,
  pp. 1–2 and 11–12. Used only as an additional source pointer for the
  arbitrary-field split covering reduction; the present session read the
  derivative, with earlier visual checking recorded in the repository.

The classical theorem statements below are literature results. Recommendations
about which field-extension target is worthwhile are this agent's assessment.
No claim of novelty or comprehensive coverage of all later applications is made.

## 1. Finite representation type is finite at fixed algebra dimension

For fixed algebraically closed k and integer d, there are only finitely many
isomorphism classes of d-dimensional representation-finite k-algebras.

This is an immediate consequence of basis existence, with no covering theorem
needed: a multiplicative basis of size d gives a multiplication table with each
of its d² entries chosen from d basis elements or zero. Only finitely many such
tables exist. Associativity and the unit condition select a finite subcollection.
This is finiteness up to isomorphism, not just Morita equivalence.

**Value.** There are no continuous isomorphism parameters for representation-finite
algebras of fixed dimension. Finite type becomes a finite combinatorial
classification problem at each dimension. This does not say that every such
algebra is rigid: degenerations and deformations between the finitely many
isomorphism classes can still occur.

**Sources:** B13 lines 319–334; G85 p. 7; BGRS p. 217.

### A precise extension beyond algebraically closed fields

G85 proves the following theorem. For a **perfect** field k, the following are
equivalent:

- For every d, there are only finitely many d-dimensional representation-finite
  k-algebras up to k-algebra isomorphism.
- For every n, k has only finitely many field extensions of degree n, up to
  k-isomorphism.

This includes R, finite fields, p-adic fields, and C((t)). It fails for Q,
which already has infinitely many quadratic field extensions; each extension,
as a Q-algebra, is representation-finite. The proof uses BGRS after algebraic
closure, preservation of finite type under the relevant base change, and
finiteness of Galois-cohomological forms over fields of Serre's type (F).

The perfect hypothesis is essential to the theorem as checked. Gustafson's
remarks about possible imperfect-field examples are historical questions,
not a checked current open-problem list. His warning about inseparable base
change must not be dropped.

## 2. Coefficient-free presentations and integral models

A normed multiplicative basis contains primitive orthogonal identities and bases
of all radical powers. For a basic algebra, choose arrow representatives from
this basis modulo the radical square. Every path then evaluates either to zero
or to a basis element. Thus the relations can be chosen as zero paths and
identifications of paths, rather than relations with arbitrary scalar parameters.
This is not the same as being monomial: commutativity/binomial relations remain.

The same table defines an associative algebra free over Z, with the original
algebra as its scalar extension to k. Associativity holds integrally because it
is equality of table entries, not a cancellation identity special to one
characteristic. In particular the algebra has a model over the prime field.
These are elementary deductions from the normed basis theorem, not additional
covering results.

**Value.** One obtains discrete presentations and arithmetic models rather than
arbitrary structure constants. This makes change-of-characteristic comparisons
possible, but does not by itself prove representation-finiteness or preservation
of modules after changing the field.

### The stronger field-independence statement

For a fixed finite **ray category** P, if kP is representation-finite over one
field, it is so over every field. Its AR quiver and indecomposable dimension
vectors are independent of the field.

**Sources:** B13 lines 1305–1312, theorem `promild` (the survey leaves its proof
to the reader); B23 lines 3293–3302, following the finiteness criterion.

This is much stronger than merely having a zero-one multiplication table.
It applies to the same ray category, not to every algebra with a multiplicative
basis and not to arbitrary forms of kP. In particular the characteristic-two
nonstandard case cannot be silently identified with its ray algebra.

## 3. Recovering the module category from combinatorial data

For a standard representation-finite algebra A, the category ind A is its mesh
category: vertices are indecomposable modules, arrows represent irreducible
maps, and relations come from almost split sequences. The algebra is recovered,
up to the usual basic/Morita convention and handedness, from the full subcategory
of projective vertices. This is genuine information about composition, not just
about Hom dimensions.

The package consists of distinct statements:

- existence of a standard form with the same AR quiver (Bongartz–Gabriel and
  Bretscher–Gabriel);
- comparison with the ray algebra;
- BGRS standardness away from characteristic two, plus the description of
  exceptional forms in characteristic two.

Consequently, away from characteristic two, finite-type algebras can be recovered
from their AR mesh data. In characteristic two, the standard form still exists,
but the original algebra need not equal it; extra deformation information is
needed. A bare multiplicative basis does not supply this equivalence.

**Sources:** B13 lines 974–984, 1044–1084 and §§3.1, 3.7; B23 lines 3293–3302
states the bijection between finite representation-finite ray categories and
the finite AR translation quivers in its split setting.

**Value.** This is the structural foundation for classification by covering
quivers and configurations, especially for representation-finite selfinjective
algebras. The latter classification also uses the separate Riedtmann,
Bretscher–Riedtmann–Läser, Kupisch and Waschbüsch results; it is not a formal
corollary of basis existence. B13 §7.6 explains exactly how BGRS normalization
enters that classification.

## 4. Every individual indecomposable has a standard faithful quotient

Bongartz's supplement says that a representation-finite algebra admitting a
faithful indecomposable is standard, including in characteristic two.
Thus for any indecomposable M, the algebra A/ann M is standard.

The standard faithful quotient has a good universal covering, and M lifts to an
indecomposable with finite simply connected, representation-directed support.
One can therefore study an individual module by directed covering methods even
when A itself is nonstandard. This is a more flexible application than requiring
standardness of all of A.

**Sources:** B13 lines 329–334 and 1191–1202; Bongartz,
*Indecomposables are standard*, Comment. Math. Helv. 60 (1985), 400–410,
Corollary 3 on printed p. 402, as located in the local derivative
`references/derived/text/bongartz-indecomposables-are-standard.txt`;
B23 lines 3357–3362. Ringel R, §7, pp. 11–12, states the covering reduction
for representation-finite split algebras over arbitrary k.

**Value.** It transfers questions about module construction and filtrations to
directed categories. Ringel's application lifts Gabriel–Roiter inclusions and
preserves Gabriel–Roiter measure under the appropriate dense covering. Do not
infer that arbitrary submodules or prescribed maps lift homogeneously.

## 5. Accessibility, explicit matrices, and quantitative bounds

Combining the faithful-quotient reduction with the structure of simply connected
finite-type supports yields the following over an algebraically closed field:

- Every indecomposable over a representation-finite algebra is **accessible**:
  recursively it has an accessible indecomposable submodule or quotient of
  composition length one less, with simples as the starting point.
- Every such indecomposable admits an arrow-matrix realization with entries
  only zero and one, in the compatible presentation supplied by the construction.
- There are explicit uniform bounds on dimensions and numbers of
  indecomposables in terms of the dimension of the basic algebra.

The basis of a module in the second statement is different from a multiplicative
basis of the algebra. It is not an assertion about arbitrary fixed choices of
arrow generators or about simultaneous zero-one forms for all morphisms.

**Sources:** B13 lines 1128–1138 and 1191–1202; lines 1240–1251 give
`dim M ≤ max{2 dim A,1000}` and a bound for the number of indecomposables.
B23 §13.1, lines 3096–3100, states the sharper `dim M < max{2 dim A,30}`.
These are source-checked statements; the older classification calculations were
not independently rechecked here. Accessibility and zero-one matrices use
additional results on simply connected algebras, not just BGRS basis existence.

**Value.** This controls actual modules, rather than just presentations, and
turns existence proofs and finite searches into bounded problems. Accessibility
is stronger than no-gap; its field scope must not be enlarged simply because
no-gap has a split-field extension.

## 6. Detecting finite representation type by forbidden configurations

For a basic connected distributive algebra A of dimension d, the ray category
and its universal cover give a finite-type criterion. B13 §7.2 uses absence of
long zigzags and absence of convex BHV critical algebras in the cover. B23 §13.4
makes the bounded tests explicit:

1. No zigzag of length 2d in the ray category.
2. No convex category of the specified affine-D family with at most 2d+2 objects
   in the universal cover.
3. Every convex subcategory of that cover with at most nine objects is
   representation-finite.

**Sources:** B13 lines 1254–1303; B23 lines 3272–3286. Both surveys explain
that this leads to a polynomial-in-d decision procedure under their presentation
and input conventions, even though the number of indecomposables can grow
exponentially. This report does not assert a bit-complexity theorem for arbitrary
black-box coefficient fields.

**Value.** One can decide finite type without listing every indecomposable.
The inputs include ray-category topology and critical-algebra structure in
addition to standardization. This also explains why replacing only the final
multiplicative-basis theorem would not replace the whole decision argument.

## 7. No-gap and Brauer–Thrall II beyond finite type

The extended mild-algebra structure theory has two major applications:

- **No-gap:** if an indecomposable of composition length n>1 exists, one of
  length n−1 exists.
- **Representation embeddings:** for a basic representation-infinite split
  algebra A of dimension d, there is a k[T]–A bimodule, free of rank
  `r ≤ max{4d,30}` over k[T], whose tensor functor
  `mod k[T] → mod A` is a representation embedding.

The second functor is exact, preserves indecomposability, and reflects
isomorphism classes. Over an infinite field it produces infinitely many
indecomposables in each of the dimensions rn, n≥1. Over a finite field the
embedding still has content, but there cannot be infinitely many isomorphism
classes at any one fixed dimension.

**Field scope:** B23 §13.5, lines 3325–3350, explicitly states both results for
k-split algebras, where split means End(S)=k for every simple S, rather than
requiring k algebraically closed. B13 line 1330 also explicitly extends no-gap
to splitting fields, while excluding that extension for the accessibility
strengthening proved just before it.

**Dependency:** these applications need standardness of distributive minimal
representation-infinite algebras and good universal covers for **mild** ray
categories (all proper quotients representation-finite). They are not formal
corollaries of a theorem restricted to representation-finite algebras. B13
§7.3 explains the concealed-subcategory/periodic-line alternatives; B23 §13.5
explicitly identifies the mild-cover theorem as the input for both applications.

## 8. What this suggests for a field-extension project

The following is a recommendation, not a new program or theorem.

1. **Separate split from nonsplit.** No-gap, representation embeddings, and
   faithful-module covering methods already have important arbitrary-field
   split formulations in the checked literature. Their exact scope should be
   the starting point, not an assumption that all applications stop at
   algebraically closed fields.
2. **Choose the payoff first.** For control of individual modules, the faithful
   quotient and directed-support covering theorem is a particularly useful
   target. For classification and numerical invariants, a standard-form theorem
   retaining division rings, arrow bimodules and mesh pairings may be enough.
   For arithmetic finiteness, Galois descent may suffice without a basis over k.
3. **Do not seek the unchanged basis theorem for arbitrary nonsplit algebras.**
   G85 observes that every nontrivial finite extension F/k is a
   representation-finite k-algebra but has no multiplicative k-basis. Such a
   basis would be a finite cancellative semigroup, hence a group, making F a
   nontrivial group algebra with a nonzero augmentation ideal. Equivalently,
   because products of nonzero basis elements never vanish in a field, sending
   every basis element to 1 gives an impossible noninjective unital map F→k.
   Every non-algebraically-closed field has a nontrivial finite extension, so
   universal basis existence characterizes algebraically closed fields.
4. **Preserve modulations, not just a valued graph.** Over nonsplit fields,
   division endomorphism rings and irreducible-morphism bimodules carry data
   absent from an ordinary scalar mesh presentation. A generalized standardness
   statement must say which of these structures are retained.
5. **Keep separate the weaker outcomes.** Integral models, field-independent
   finite type for a fixed ray category, descent of arbitrary forms, accessibility
   of a prescribed module, and preservation of all submodule configurations are
   different assertions. Neither a multiplicative basis nor a graph comparison
   alone establishes them all.

Hall-polynomial existence in broad finite-type scope was not established in
this investigation as an automatic consequence of BGRS and is not asserted.
Likewise, no claim is made here about current resolution of the imperfect-field
questions raised by G85. No proof campaign or manuscript revision is initiated.
