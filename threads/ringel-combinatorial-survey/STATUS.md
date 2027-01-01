# Literature status of Ringel's survey questions

Updated 2027-01-01T09:40:18+09:00. [Problem 8](CLAIMS.md#3-negative-answer-to-problem-8-for-tubular-canonical-algebras) has counterexamples over every algebraically closed field. The algebraically closed case of Problem 2 remains open. Over suitable nonclosed fields the ten-simple bound fails. [Proof audit](../fd-atlas-problem-resolution/notes/2026-12-06-105454-four-hexagon-preprints.md)

The November review identified seven numbered questions repeated in the 2023 Atlas and partial answers to Problems 9 and 14. [Question catalog](QUESTIONS.md)

The [evidence note](notes/2026-11-06-101943-literature-status.md) gives source
versions, theorem locators, search coverage, and limits. “Open in 2023” below
is a dated literature assessment from the November search.

## Numbered problems

| Problem | Assessment | Evidence and scope |
|---|---|---|
| 1. Minimal obstructions to Cartan bases | Resolved, proved/agent | [Atlas Claim 94](../fd-atlas-problem-resolution/status/FDA23-021.md) gives an irredundant recursive list. A shorter proof of the multiplicative basis theorem is a separate issue. |
| 2. Ten-simple bound for minimal wild algebras | Open over algebraically closed fields | [Atlas Claims 95–96](../fd-atlas-problem-resolution/status/FDA23-023.md) prove the bound for monomial algebras and for triangular algebras monomial modulo the ninth radical power over an algebraically closed field. With wildness over the fixed ground field, twelve simples occur in dimension 50 over ℚ, ℝ and every finite field. [Atlas dossier](../fd-atlas-problem-resolution/status/FDA23-023.md) |
| 3. Nagase-minimal wild algebras | Parametric classification, proved/agent | [Atlas Claims 99–100](../fd-atlas-problem-resolution/status/FDA23-024.md) give an unbounded matrix list and, over algebraically closed fields, irredundant geometric parameters. The split radical-square-zero list is finite with 5,409 basic classes. |
| 4. Radical-cube-zero representation types and detection by `A/J³` | Numerical classification, proved/agent | [Claim 23](notes/2026-12-23-164733-representation-type-from-the-radical-multiplication-tensor.md) gives sign and count formulas by partitions and dimensions of rank strata, including a separate test for the corresponding quotient. No bounded decision algorithm is claimed. |
| 5. Non-tube regular components of tame algebras | Open in 2023 | Atlas Problem 14.38, p. 271, repeats the two proposed component shapes. |
| 6. Finitely many nonhomogeneous components for 1-domestic algebras | Open in 2023 (partial progress) | Atlas Problem 14.37, p. 270; see partial results in [`FDA23-062`](../fd-atlas-problem-resolution/status/FDA23-062.md) (1-domestic local algebras, twisted 3-corner families, minimal infinite quotient & 10-block singular-triangle reduction). [Claim 18](CLAIMS.md) proves at agent level that all homogeneous mouths have the same dimension in 1-domestic type, but does not bound the number of other components. Pure-injective classification for domestic **string** algebras is a separate result. |
| 7. Domestic algebras with a faithful homogeneous tube | Unresolved; equivalent generic formulation proved by agent | No complete literature resolution was identified. [Claim 18](CLAIMS.md) shows that the 1-domesticity conjecture is equivalent to uniqueness of the generic module whenever a domestic algebra has a faithful generic module. The uniqueness implication remains unproved. Results assuming generalized standardness or absence of infinite short cycles do not settle the unrestricted question. |
| 8. A common algebra basis giving one exceptional matrix entry | Refuted, literature witness | The degree-seven tubular example rules out a repeated exceptional scalar over every algebraically closed field. The ordinary Kronecker algebra rules out one exceptional position. [Claim 3](CLAIMS.md#3-negative-answer-to-problem-8-for-tubular-canonical-algebras) |
| 9. Tree modules for all positive roots | Partial answer verified; full status not settled by this search | Weist proves existence for every Schur root, and at least two isomorphism classes for every isotropic root and every imaginary Schur root. His argument does not cover every non-Schur root. Later tree-normal-form work remains conjectural in general. |
| 10. Every wild algebra controlled wild | Resolved over algebraically closed fields, proved/agent | [Claim 24](CLAIMS.md#24-finite-control-for-every-wild-algebra) gives finite radical control. The [imperfect-field counterexample](../fd-atlas-problem-resolution/status/FDA23-010.md) to the unrestricted Atlas version still applies. |
| 11. Controlled embeddings into a fixed tame category | Related partial theory; general classification unverified | Gregory–Prest construct inverse interpretation functors for finitely controlled representation embeddings and prove preservation restrictions for tameness and domesticity. Their stronger control hypotheses do not classify all embeddings allowed by Ringel. |
| 12. Kronecker realization of every homogeneous tube | Active campaign; unresolved | No full literature resolution identified. [Claims 4–21](CLAIMS.md) give necessary restrictions, finitely controlled formal realizations on single source tubes with absolutely indecomposable generic fibers, and positive classes for the global Kronecker embedding problem. Claim 15 also proves nilpotence of the infinite radical on each homogeneous tube. Claim 19 proves that every homogeneous stable tube detects its annihilator at quasi-length two, closing the delayed-annihilator counterexample route without proving the required embedding. Claim 20 constructs a faithful exact functor from the whole Kronecker category for every tube with a brick mouth, but does not prove control; filtered realization can therefore obstruct only non-brick mouths. Claim 21 gives a finite control criterion and proves that a radical-annihilated transverse lift always exists for an orthogonal cut of a brick mouth. It yields a controlled realization when both factors are indecomposable and a full realization when either factor is a brick. A multiplicity-one simple composition factor of the brick mouth guarantees a cut with brick factors; an indecomposable cut remains unproved in general. Claim 18 matches tube annihilators and mouth dimensions with generic-module annihilators and endolengths, without identifying the original formal lattices with completions of their generic families. Claim 12 gives controlled syzygy and cosyzygy realizations for every primitive winding through a socle-killing monomial quotient of a selfinjective algebra, including the standard weighted-surface string quotients. Claims 14–15 cover every homogeneous tube of every radical-square-zero algebra and every tube with mouth composition length two; the faithful quotient has Loewy length bounded by the mouth length. Claim 14 also supplies a conditional transfer through vertex identifications. Claim 16 covers every cycle-finite homogeneous tube and, more generally, tubes without external short cycles in their faithful quotients; it also covers generalized standard tubes with derived canonical faithful quotients. Claim 17 transfers full Kronecker embeddings through Galois coverings with trivial finite-support stabilizer; a general tube-lifting theorem is not established. Other positive controlled classes include ordinary tubes meeting the module heart under tilting complexes on weighted projective lines, ordinary tubes from concealed generalized canonical presentations, every homogeneous stable tube of every special biserial algebra, and specified quaternion and deformed-loop tubes. A [quadratic example](notes/2026-11-06-115741-problem-12-global-control.md) separates whole-tube realization from global control. The general tame-target existence question remains unresolved. |
| 13. Combinatorial reconstruction for representation-finite Artin algebras | Current general status unverified | Work describing Auslander–Reiten quivers or mesh categories alone does not establish reconstruction of the whole module category for arbitrary Artin algebras. “Purely combinatorially” also needs a precise formulation. |
| 14. One-parameter families for tame Artin algebras | Partial answer verified over infinite perfect fields | Bautista–Pérez–Salmerón (2012), Theorems 1.1–1.2, supply bounded-dimension parametrizations for generically tame finite-dimensional algebras over infinite perfect fields. This does not include arbitrary mixed-characteristic Artin algebras. |
| 15. Openness of bounded domesticity | Open in 2023 (partial progress) | Atlas Problem 15.46, p. 309; see partial local-openness results in [`FDA23-068`](../fd-atlas-problem-resolution/status/FDA23-068.md) (`Claims 32–33`). Openness of representation-finite type and stability of tameness under deformation do not answer the general question. |
| 16. Which algebras degenerate to special biserial ones? | Resolved, proved/agent | [Atlas Claims 92–93](../fd-atlas-problem-resolution/status/FDA23-070.md). A finite list of rank comparisons on products of path determinants characterizes the class. |

Atlas source: Jan Schröer, [*Atlas of Finite-Dimensional Algebras*](https://www.math.uni-bonn.de/people/schroer/fd-atlas-files/FD_Atlas.pdf),
local edition dated 2023-12-29. All seven exact numbered matches were read in
the local text. The wording and extra radical condition for Problem 10 were
checked separately.

## What the partial answers establish

**Tree modules (Problem 9).** A Schur root is a dimension vector admitting
a representation with endomorphism ring `k`; an isotropic root has value zero
under the quiver's Tits quadratic form. For finite acyclic quivers over an
algebraically closed field, Weist's two theorems apply to every root in these
classes, including divisible isotropic roots. The second part of Ringel's
question—more than one tree module for imaginary roots—is included on the
stated subclasses. See [Weist, *Tree modules*, v3](https://arxiv.org/abs/1011.1203v3)
and [claim 1](CLAIMS.md).

The phrase about a recipe for every root in that paper's abstract is not a
universal existence theorem: the introduction and examples expressly discuss
where the construction fails. Kinser–Weist's
[*Tree normal forms for quiver representations*](https://arxiv.org/abs/1810.04977v1)
provides further constructions and formulates a general cellular-tree-normal-form
conjecture. Neither paper was used as a full resolution.

**Parametrizing families (Problem 14).** For a generically tame
finite-dimensional algebra over an infinite perfect field and any fixed
bound `d`, Bautista–Pérez–Salmerón obtain finitely many bimodules over bounded
principal ideal domains. Tensoring with these bimodules preserves
indecomposability and isomorphism classes, and covers all but finitely many
indecomposables of dimension at most `d`. Their field and generic-tameness
hypotheses are essential to the statement checked here. See
[*On generically tame algebras over perfect fields*](https://doi.org/10.1016/j.aim.2012.04.029),
Theorem 1.2, printed p. 438.

**Controlled embeddings (Problems 10–12).** A control class generated by a
single finite-dimensional module, with its factorization maps contained in
the radical, is more restrictive than the definition in the survey.
[Gregory–Prest](https://arxiv.org/abs/1411.3221v2) work with this restriction
for their inverse-interpretation theorem. Thus their results are useful
structural progress, but do not answer the three survey questions outright.

## The six unnumbered directions

| Direction | Assessment |
|---|---|
| General domestic structure theory | Broad program with major results in subclasses. Puninski–Prest prove Ringel's pure-injective classification for domestic string algebras; this neither treats all domestic algebras nor answers Problems 6–7. |
| Endomorphism-ring characterization of wildness | For exact endomorphism algebras (no quotient), [`FDA23-011`](../fd-atlas-problem-resolution/status/FDA23-011.md) is **resolved (`proved/literature`)**: over every field `k`, endo-wildness ⇔ strict wildness over `k`. For *quotients* of endomorphism algebras in Ringel’s §3 p. 10, [Claim 24](CLAIMS.md#24-finite-control-for-every-wild-algebra) gives the forward implication from wildness over algebraically closed fields. [Claims 27–28](CLAIMS.md#27-one-five-dimensional-symmetric-test-for-wildness) give the split converse and exclude every special biserial algebra in the unrestricted version. The general converse remains open. |
| Proper self-embeddings and controlled equivalence | No general classification verified. Gregory–Prest give restrictions under stronger finite-control assumptions. Examples already in the survey remain examples, not new resolutions. |
| Division-ring expectation for sincere Artin algebras | Unverified as a precise general statement; the intended sincerity and extension conventions remain to be clarified. The literal degree-two wording needs particular care, given the same survey's earlier discussion of degree-three data in type `G₂`. |
| Openness of tame type | Still Conjecture 15.45 of the 2023 Atlas, p. 309. No later full resolution identified. |
| Hall realization of elliptic quantizations | The positive-part realization envisaged in the outlook was achieved by Schiffmann: Theorem 5.2 gives a generic Hall-algebra realization for finite/affine star types, including the tubular `D₄`, `E₆`, `E₇`, `E₈` cases. This is a precise realization result, not a blanket claim about every elliptic Lie algebra or every specialization. |

Sources for the two positive developments above:
[Puninski–Prest](https://arxiv.org/abs/1407.7470v2), main theorem;
[Schiffmann](https://arxiv.org/abs/math/0205267v3), Theorem 5.2.

## Search limits

The survey itself could not be resolved by either forward-citation provider,
even after retrying the title without punctuation. Its citation audit remains
incomplete. For Weist's *Tree modules*, both providers did resolve and finish
pagination: 15 Semantic Scholar records and 12 OpenAlex records gave 16
deduplicated leads. Relevant follow-ups were screened; this is not a guarantee
that every later paper is indexed.

Local catalog searches and focused public searches covered all sixteen
questions and the six unnumbered directions. Searches with recent-year terms
were also used for controlled wildness, the ten-simple bound, tree modules,
and tame openness. For entries marked unverified, the result is an explicit
literature-search gap, not a declaration of openness or permission to claim
a new solution.
