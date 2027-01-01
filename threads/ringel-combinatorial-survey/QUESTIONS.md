# Questions from Ringel's combinatorial representation theory survey

Source: C. M. Ringel, *Combinatorial Representation Theory: History and
Future* (2002), [author's manuscript](https://www.math.uni-bielefeld.de/~ringel/opus/beijing.pdf).
The locators below use its internal pages 1–22, not the proceedings pages
122–144. Bibliographic provenance and search coverage are in the
[source note](notes/2026-11-06-101149-source-and-question-inventory.md).

These are historical questions posed in the survey. The
[literature status review](STATUS.md), updated 2026-12-30 (including the Dec 23 resolutions of Problems 1, 3, 4, 16 and Problem 2 fixed-field counterexamples), distinguishes dated
open-problem attestations, partial answers, and unresolved searches. Inclusion
does not certify that a problem remains open. The numbered entries preserve
Problems 1–16; questions embedded in the surrounding discussion follow separately.

## Conventions

`J` denotes the Jacobson radical of `A`, `s(A)` the number of isomorphism
classes of simple modules, and `mod A` the category of finite-dimensional
modules (finitely generated modules in the Artin-algebra section). The main
setting is finite-dimensional algebras over an algebraically closed field `k`;
Problems 13–14 explicitly concern general Artin algebras.

Minimality means minimality under proper factor algebras. A multiplicative
Cartan basis contains a complete set of primitive orthogonal idempotents and
a basis of the radical, with products of basis elements either zero or basis
elements. `K(r)` is the path algebra of the two-vertex quiver with `r`
parallel arrows. A homogeneous tube is an Auslander–Reiten component of
shape `Z A∞ / ⟨τ⟩`; a faithful tube has zero common annihilator.

Ringel's domestic parameter is `p = max_d π_A(d)`, where `π_A(d)` counts
the minimum number of one-parameter families needed to cover all but finitely
many primitive homogeneous modules of dimension `d` (p. 7).

For Problems 10–12, an exact embedding `F: B → A` of exact categories is
controlled by a class `C` of objects when
`Hom(FX,FY) = F Hom(X,Y) ⊕ Hom(FX,FY)_C`, where the second summand consists
of maps factoring through finite direct sums of objects of `C` (p. 11).
The survey permits a class of control objects; finiteness of that class and
preservation of indecomposability are not additional requirements here.

## Problem 1 — Minimal obstructions to multiplicative Cartan bases

Classify algebras without a multiplicative Cartan basis for which every proper
factor algebra has such a basis. Ringel proposes this as a route to a shorter
proof of the multiplicative-basis theorem. Locator: §2, pp. 5–6.

Related repository work: [multiplicative-basis conceptual proof](../multiplicative-basis-conceptual-proof/LEDGER.md).
This is a topical connection, not a claim that its results classify these
minimal obstructions.

## Problem 2 — Number of simples in minimal wild algebras

Can a minimal wild algebra have more than ten simple-module isomorphism
classes? Ringel expects a negative answer, equivalently the bound
`s(A) ≤ 10` for every minimal wild algebra. Locator: §2, p. 6.

## Problem 3 — Nagase-minimal wild algebras

Classify wild algebras that are minimal under proper quotients and also
satisfy `s(B) ≥ s(A)` whenever a wild algebra `B` admits a full exact
embedding `mod B → mod A`. Locator: §2, pp. 6–7.

## Problem 4 — Representation type and the radical cube

Determine the representation type of algebras satisfying `J³ = 0`.
Separately, characterize algebras whose representation type agrees with that
of `A/J³`. The classification and quotient-detection questions are distinct.
Locator: §2, p. 7.

## Problem 5 — Regular components of tame algebras

For a tame algebra, must every regular Auslander–Reiten component that is
not a tube have shape `Z A∞^∞` or `Z D∞`? Here `A∞^∞` denotes the doubly
infinite line. Locator: §2, p. 7.

## Problem 6 — Exceptional components in the 1-domestic case

If `A` is 1-domestic, are all but finitely many components of its
Auslander–Reiten quiver homogeneous tubes? The survey contrasts this with
2-domestic examples having infinitely many non-tube components.
Locator: §2, p. 8.

[Claim 18](CLAIMS.md) shows at agent level that all homogeneous tubes of
a 1-domestic algebra have the same mouth dimension. This does not control
the number of other components, so the question remains unresolved.

## Problem 7 — Domestic algebras with a faithful homogeneous tube

Classify domestic algebras possessing a faithful homogeneous tube. The
accompanying conjecture is that every such algebra is 1-domestic. Keep the
domestic hypothesis: the discussion explicitly includes non-domestic and
wild algebras with faithful homogeneous tubes. Locator: §2, p. 8.

[Claim 18](CLAIMS.md) reformulates the accompanying conjecture: a domestic
algebra with a faithful generic module should have exactly one generic module
up to isomorphism. The equivalence is proved at agent level; the uniqueness
assertion remains unresolved.

## Problem 8 — A simultaneous basis with one exceptional matrix entry

For a tame algebra `A` with a faithful homogeneous tube, does there exist
one basis `B` of `A` such that every indecomposable representation admits
a vector-space basis for which, across all matrices representing the elements
of `B`, at most one entry lies outside `{0,1}`?

The algebra basis is fixed for all representations. The representation basis
may vary. The printed question bounds one entry in total. Its preceding
paragraph instead suggests one additional scalar value, possibly repeated.
Locator: §2, p. 9.

Status: **refuted** over every algebraically closed field. [Claim 3](CLAIMS.md#3-negative-answer-to-problem-8-for-tubular-canonical-algebras) gives a literature counterexample to each reading. The earlier [transcendental construction](notes/2026-11-06-102804-problem-8-counterexample.md) is proved/agent.

## Problem 9 — Tree modules for positive roots

For a wild hereditary quiver and a positive root `d`, is there an
indecomposable representation of dimension vector `d` with a tree as a
coefficient quiver for some choice of bases? For imaginary `d`, Ringel
further expects at least two nonisomorphic such representations.
Locator: §2, p. 9.

Literature update: Weist's [arXiv:1011.1203v3](https://arxiv.org/abs/1011.1203v3)
proves existence for Schur roots and multiplicity for isotropic roots and
imaginary Schur roots; see [claim 1](CLAIMS.md). This is a partial answer,
not a verified full resolution. Later sources and scope checks are in
[STATUS.md](STATUS.md).

## Problem 10 — Controlled wildness

Does every wild algebra admit a controlled exact embedding
`mod K(3) → mod A`? Locator: §3, definition p. 11, question p. 12.

Status: **proved/agent** over algebraically closed fields by [Claim 24](CLAIMS.md#24-finite-control-for-every-wild-algebra).

## Problem 11 — Controlled embeddings into tame module categories

For a given tame algebra `A`, characterize the algebras `B` for which
`mod B → mod A` admits a controlled exact embedding. Locator: §3, p. 13.

## Problem 12 — Realizing tubes from a Kronecker subcategory

Let `L` be the full exact subcategory of `mod K(2)` consisting of modules
with no simple direct summand, equivalently modules whose radical equals
their socle. For a connected tame algebra over an algebraically closed
field, is every homogeneous tube contained in the image of some controlled
exact embedding `L → mod A`? The embedding may depend on the chosen tube.
Locator: §3, p. 13.

Current campaign: unresolved. [Claim 4](CLAIMS.md) shows that any proposed
embedding must send a whole Kronecker homogeneous tube to the given tube,
preserving quasi-length, and gives componentwise image-dimension bounds.
[Claim 5](CLAIMS.md) characterizes exactness and faithfulness of linear
functors by one matrix test. Its [proof note](notes/2026-11-06-113226-problem-12-exactness-test.md)
also gives necessary tests for additive controlled embeddings. Realization
of the whole tube and control remain unresolved.
For the Kronecker target itself, [claim 6](CLAIMS.md) classifies the
controlled embeddings containing a tube. The accompanying
[quadratic example](notes/2026-11-06-115741-problem-12-global-control.md#1-a-functor-containing-whole-tubes-that-cannot-be-controlled)
shows why whole-tube realization alone cannot establish global control.
[Claim 7](CLAIMS.md) gives syzygy transport under exact natural
projective-cover hypotheses, with specified quaternion-algebra tube
families constructed in its evidence note. This does not cover all tubes
of that algebra or all tame targets.
[Claim 8](CLAIMS.md) additionally constructs controlled embeddings for
specified local deformed-loop tube families, including their exceptional
string mouths. It does not exhaust the homogeneous tubes of those algebras.
[Claim 9](CLAIMS.md) gives full exact Kronecker embeddings containing all
ordinary tubes meeting the module heart under a tilting complex on a
weighted projective line. It includes an annihilator bound at quasi-length
two for that class, but does not cover arbitrary tame algebras or classify
all module-category tubes of the indicated endomorphism algebras.
[Claim 10](CLAIMS.md) constructs full embeddings for ordinary canonical
tubes of concealed generalized canonical algebras, and more generally for
tilting modules with injective distinguished branch maps. The second module
of each indicated concealed generalized canonical tube is faithful. There
is no established reduction of all tame homogeneous tubes to these classes.
[Claim 11](CLAIMS.md) gives finitely controlled embeddings containing
every homogeneous stable tube of every special biserial algebra, using
a common string quotient and singular parameters for string tubes.
It also detects their annihilator at quasi-length two. Arbitrary tame
targets remain unresolved.
[Claim 12](CLAIMS.md) constructs controlled syzygy and cosyzygy embeddings
for all primitive windings through a socle-killing monomial quotient
of a selfinjective algebra. It also gives exact realizations and an
annihilator bound under broader hypotheses. The controlled result covers
the winding families of the standard weighted-surface string quotients;
there is no established reduction of all homogeneous tubes to them.
[Claim 13](CLAIMS.md) supplies a general single-pair test for directness
of a proposed control ideal. [Claim 14](CLAIMS.md) transports controlled
embeddings through vertex identifications under a semisimple factorization
hypothesis and proves Problem 12 for all radical-square-zero algebras.
[Claim 15](CLAIMS.md) realizes every homogeneous tube by a formal
k[[t]]-family with finite control, generated by proper images of radical
mouth endomorphisms. This controls one source tube; extension to L is unproved.
Its generic fiber is absolutely indecomposable, and every mouth endomorphism
lifts to the formal family. In tame type, claim 18 identifies the common
tube annihilator with that of a generic module whose endolength equals
the mouth dimension. This does not identify the original formal lattice
with the completion of that generic module's realization.
[Claim 16](CLAIMS.md) supplies full exact embeddings for every cycle-finite
homogeneous tube, and more generally when the faithful quotient has no
external short cycle through the tube. It also covers generalized standard
tubes whose faithful quotients are derived canonical. A counterexample
must therefore have an external short cycle in its faithful quotient.
[Claim 17](CLAIMS.md) transfers a full Kronecker embedding through a Galois
covering when its finite support has trivial stabilizer, supplying controlled
realizations downstairs. Existence of such a lift for a general tube remains
unproved.
[Claim 19](CLAIMS.md) proves that every homogeneous stable tube already
has its common annihilator detected at quasi-length two, without tameness
or an embedding hypothesis. Thus delayed annihilators cannot supply a
counterexample. [Claim 20](CLAIMS.md) constructs a faithful exact functor
from the whole Kronecker category containing any prescribed homogeneous
tube with a brick mouth. [Claim 21](CLAIMS.md) gives a finite sufficient
condition for its two fixed factors to control it. Its socle-extension
argument makes the required lift automatic and proves control whenever
the orthogonal factors are indecomposable, with a full embedding if either
factor is a brick. A multiplicity-one simple composition factor of a brick
mouth guarantees a cut with brick factors and a full realization.
Existence of an indecomposable cut is not proved for every brick mouth;
decomposable factors can fail to control the pencil. Filtered realization can
therefore obstruct only non-brick mouths, while global control remains
unresolved in general. The full tame-target problem is unresolved.
Claims 14–15 also cover all tubes with mouth composition length two: the
faithful quotient then has radical square zero. A counterexample must have
mouth composition length at least three.

## Problem 13 — Combinatorial reconstruction for Artin algebras

For a representation-finite Artin algebra `A`, can its module category be
constructed from `A` by purely combinatorial means? This is a methodological
question: division-ring data are already part of the input, and the survey
does not give a formal definition of the permitted constructions.
Locator: §4, p. 14.

## Problem 14 — One-parameter families over Artin algebras

Formulate a suitable notion of one-parameter family for tame Artin algebras,
including mixed-characteristic examples. The source discusses why families
coming only from tame hereditary algebras over fields may be insufficient.
Locator: §4, pp. 14–15.

## Problem 15 — Openness of bounded domesticity

For a fixed nonnegative integer `n`, is the locus of algebras that are
`m`-domestic for some `m ≤ n` open? Interpret openness in the usual
variety of algebra structures of a fixed vector-space dimension.
Locator: §5, p. 16; deformation context pp. 15–16.

## Problem 16 — Degeneration to special biserial algebras

Characterize algebras that admit a degeneration to a special biserial
algebra. The source discusses associated graded algebras of filtrations
as one way to produce these degenerations. The direction is from the
original algebra to the special biserial limit. Locator: §5, p. 18.

## Further questions and expectations in the text

These headings are catalog labels, not additional numbered problems of Ringel.
Their differing literature statuses are recorded in [STATUS.md](STATUS.md).

- **Domestic structure theory (§2, p. 8).** Develop a description of domestic
  module categories and their departure from representation-finite behavior.
- **Endomorphism-ring characterization of wildness (§3, p. 10).** Compare
  Drozd wildness with the property that every finite-dimensional `k`-algebra
  occurs as a quotient of the endomorphism algebra of a finite-dimensional
  `A`-module. The source raises both implications; controlled wildness is
  proposed as a bridge.
- **Self-embeddings and controlled equivalence (§3, pp. 12–13).** Determine
  when a module category admits a proper controlled exact self-embedding,
  and study equivalence classes under controlled exact embeddings in both
  directions. The source already supplies examples, so mere existence of
  an example is not a new target.
- **Division rings in the representation-finite Artin case (§4, p. 14).**
  The text expects a sincere representation-finite basic Artin algebra to
  have at most two isomorphism types of division-ring factors in `A/J`,
  with one an extension of the other of degree at most two if distinct.
  The precise intended sincerity and extension conventions need clarification
  before turning this expectation into a formal conjecture.
- **Openness of tame type (§5, pp. 15–16).** Is tameness open in the variety
  of algebra structures? The source distinguishes this from preservation of
  tameness when an algebra degenerates to a tame algebra.
- **Hall constructions for elliptic Lie algebras (§6, p. 19).** Investigate
  whether Hall methods for tubular/canonical categories produce the proposed
  quantizations. This is an outlook in the survey, not an allocated research
  direction in this thread.
