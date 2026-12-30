# Torsion-simple modules over semiprimary rings

Date: 2026-09-07T09:09:17+09:00
Agent: codex
Status: proved/agent; authoring-agent proof audit, not owner-checked

## Source question

Sergio Pavon, *Torsion-simple objects in abelian categories*,
arXiv:2312.04384v1, asks whether a module over an Artinian ring with
a possibly transfinite filtration by copies of one simple module must
be torsion-simple. The precise question is the unnumbered paragraph
after Proposition 3.6, in Section 3.2. In the versioned source
`references/items/arxiv/2312.04384v1/source/torsion-simple.tex`, the
filtration convention and proposition are at lines 784–812, and the
question is at lines 814–818. The definition of torsion-simple and the
torsion-part Hom criterion are at lines 442–469.

The paper appeared in *Journal of Pure and Applied Algebra* 229 (2025),
no. 1, article 107818, DOI 10.1016/j.jpaa.2024.107818. The exact question
above is verified in the arXiv version. The publisher's accessible
introduction still describes its complete classification as restricted
to finitely generated objects, but the published body was not accessible
for exact version comparison.

This is a question from the existing Pavón torsion-part strand of the
brick pool, rather than a formally labelled conjecture. It is eligible
under the owner's four-source campaign mandate. The theorem below
answers it affirmatively in its full Artinian-ring scope, and more
generally for semiprimary rings. No field or finite-generation
restriction is imposed.

## Classification

Use right modules. A ring R is **semiprimary** if its Jacobson radical
J is nilpotent and R/J is semisimple Artinian. Every right Artinian
ring is semiprimary. Modules may have arbitrary cardinality.

A nonzero module M is **torsion-simple** if, for every torsion pair
(T,F) in Mod-R, M belongs to T or to F. Equivalently its torsion
part is always zero or all of M. This is not the condition of being
simple in one specified torsion class.

Call a simple module a **simple subquotient** of M if it is isomorphic
to V/U for submodules U⊆V⊆M. A transfinite filtration is continuous:
at every limit stage its term is the union of the preceding terms.

**Theorem.** For a nonzero right module M over a semiprimary ring R,
the following are equivalent:

1. M is torsion-simple in Mod-R.
2. All simple subquotients of M are isomorphic to a single simple S.
3. For some simple S, M has a continuous, possibly transfinite,
   filtration whose successive factors are all isomorphic to S.

Moreover, M and S have the same torsion type: for every torsion pair
(T,F), one has M∈T if and only if S∈T, and M∈F if and only if S∈F.

### Simple quotients and simple submodules

Choose L with J^L=0. Every nonzero module X, without a finite-generation
assumption, has a nonzero semisimple quotient X/XJ. Indeed X=XJ would
imply X=XJ^L=0. Since R/J is semisimple, X/XJ has a simple quotient.

Every nonzero X also contains a simple submodule. If r is least with
XJ^r=0, the nonzero module XJ^(r−1) is annihilated by J and therefore
semisimple. This argument gives both assertions for every nonzero
submodule and quotient of M.

### Proof of 2⇒1 and of the torsion-type assertion

Let 0<U<M. By the preceding observations and condition 2, there
are an epimorphism U→S and a monomorphism S→M/U. Their composite
is nonzero, so

`Hom_R(U,M/U) ≠ 0`.

If U were a torsion part, the defining orthogonality of its torsion
pair would instead give Hom_R(U,M/U)=0. Hence M has no proper nonzero
torsion part and is torsion-simple.

The same observations give nonzero maps S→M and M→S. Once M and S
are each known to be torsion-simple, these two maps prohibit their
lying on opposite sides of any torsion pair. This proves the assertion
about their torsion type.

### Proof of 1⇒2

Choose a simple submodule S of M. Let H_S be the class of modules all
of whose simple subquotients are isomorphic to S, including zero.
This class is closed under submodules, quotients, extensions and
arbitrary direct sums.

For clarity, the last two closure assertions do not assume finite
generation. For an extension, a simple subquotient meets the first
term either trivially or in the whole simple, and hence is a
subquotient of one of the two end terms. For a direct sum, lift a
generator of the simple subquotient to the submodule defining it.
That lift has finite support, so the simple is already a subquotient
of a finite subsum; apply the extension assertion finitely many times.

Consequently H_S is a hereditary torsion class. One can see the torsion
pair directly: for any module X take t_S(X) to be the sum of all its
H_S-submodules. The sum belongs to H_S. If a nonzero H_S-module had a
nonzero map into X/t_S(X), the inverse image of its image would be a
larger H_S-submodule, by extension closure. Thus X/t_S(X)∈H_S^perp,
giving the required torsion pair.

Since S⊆M, its torsion part t_S(M) is nonzero. Torsion-simplicity
forces t_S(M)=M, proving M∈H_S and condition 2.

### Equivalence with a homogeneous transfinite filtration

Assume 2. The finite radical filtration

`0=MJ^L ⊆ MJ^(L−1) ⊆ ... ⊆ MJ ⊆ M`

has semisimple layers, each a direct sum of copies of S. Well-order a
set of summands in each layer and take inverse images of the partial
sums. Concatenating these refinements gives a continuous transfinite
filtration of M by S, after omitting zero layers. This proves 3.

Conversely, suppose 3 and let V/U be any simple subquotient. Intersect
the filtration with V and take images in V/U. These images form a
continuous increasing filtration from zero to V/U. Its first nonzero
term occurs at a successor stage: a limit-stage union of zero images
is zero. The resulting nonzero simple factor is a subquotient of the
corresponding S-factor of M, and is therefore S. This proves 2 and
completes the theorem. QED.

## Consequences and a boundary example

For an Artinian ring, the theorem completes Pavón's finite-module
classification for all modules. Infinite multiplicities and transfinite
filtration lengths cause no additional torsion types. In particular,
over an Artinian local ring every nonzero module is torsion-simple.
The same holds over any semiprimary ring with just one isomorphism
class of simple modules, whether or not the ring is basic.

The ambient assumption matters. As a Z-module,

`C_(p^infinity) ⊕ Z/pZ`

has a continuous filtration by Z/pZ, but is not torsion-simple.
The Prüfer summand is a proper nonzero submodule U with
Hom_Z(U,Z/pZ)=0: every element of U is p times another element,
whereas p annihilates Z/pZ. More explicitly, the divisible/reduced
torsion pair has U as its torsion part. Thus a homogeneous transfinite
filtration alone does not suffice over an arbitrary ring. Our proof
uses both the nonzero semisimple top and nonzero socle supplied by
the semiprimary hypothesis.

This classification concerns torsion-simplicity in Mod-R. It neither
classifies all torsion pairs nor imposes a brick-finiteness condition.
It also does not extend the finite-module bound on the number of
torsion parts to arbitrary infinite modules.

## Literature and proof audit

The local catalog, existing Ringel/Pavón notes, brick overview and
settled-conjecture index were checked before selection. They contain
the finite-length result and the separate torsion-part finiteness
theorem, but no resolution of this infinite-module question.
The current arXiv record still has only v1. The author's webpage and
publisher identify the publication as January 2025; October 2024 is
the online-publication date.

The initial forward-citation command

```bash
uv run python tools/reference_citations.py arxiv:2312.04384v1 --json
```

failed with Semantic Scholar HTTP 429 and OpenAlex HTTP 503. A targeted
DOI retry succeeded:

```bash
uv run python tools/reference_citations.py doi:10.1016/j.jpaa.2024.107818 --provider openalex --json
```

It completed OpenAlex pagination and returned one deduplicated work:
Hrbek–Pavon–Vitória, *Mutation and the Gabriel spectrum*, Selecta
Mathematica 32 (2026), article 22, DOI 10.1007/s00029-026-01127-z.
Its arXiv:2503.16226v1 source was fetched with the repository helper.
The torsion-simple passages in `Mutation_and_the_Gabriel_spectrum.tex`,
lines 936–1008, 2475–2535 and 3590–3620, concern hereditary torsion
pairs, Gabriel spectra and commutative-ring residue fields; they do
not give the present arbitrary-module classification over semiprimary
rings. The Semantic Scholar audit remains incomplete.

Focused public searches found no matching answer. The argument is
elementary and may have older formulations in torsion theory; no
standalone publication-novelty claim is made. The proof above was
produced in this campaign and does not depend on a claimed literature
resolution. Its audit checks arbitrary cardinalities, the distinction
between simple quotients and subquotients, coproduct closure, continuity
at limit ordinals, and the two semiprimary hypotheses. No independent
or owner audit, and no numerical computation, is claimed.

## Canonical implications

- Pavón's explicitly stated Artinian-ring converse is proved in full,
  together with the stronger semiprimary classification and torsion-type
  assertion, at proved/agent.
- The result is owned by the Ringel/Pavón thread and linked from the
  brick overview; it does not change the manuscript's authorized scope.
- This is allocation twenty-four and resolution nineteen of the
  four-source union: twelve positive results and seven refutations.
  General homological finiteness and brick BT questions remain open.
