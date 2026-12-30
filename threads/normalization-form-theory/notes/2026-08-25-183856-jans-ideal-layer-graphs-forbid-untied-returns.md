# Jans ideal-layer graphs forbid cycles and double branching

Date: 2026-08-25T18:38:56+09:00

Agent: codex

## Purpose

The port reduction leaves closed alternating walks as the ordinary
alternative to a local folded return.  Jans's independent 1957 theorem gives
the exact representation-infinite certificate once such an untied walk is
realized in one ideal layer.  This note audits the theorem, its graph
construction, and its scope.  It does not yet assert that every port walk is
such an ideal-layer cycle; proving that realization is the next step.

## Source and exact graph

James P. Jans, *On the Indecomposable Representations of Algebras*, Annals of
Mathematics (2) **66** (1957), 418–429,
<https://doi.org/10.2307/1969899>.

Let `A` be a finite-dimensional basic algebra over an infinite field, with
radical `N`, and assume its ideal lattice is finite.  For an ideal `J⊂N`, let

```text
J₁,…,J_m
```

be the ideals contained in `N` which cover `J`.  Since `J_r/J` is annihilated
on both sides by `N`, it is a simple `A/N`-bimodule and has unique endpoint
primitive idempotents.  Jans defines the oriented graph `G(J)` as follows:

- its vertices are the simple summands, equivalently the primitive endpoint
  labels `1,…,n` of `A/N`;
- a cover `J_r` gives one edge `i→j` when
  `e_iJ_re_j` properly contains `e_iJe_j`.

Successive edges in a Jans chain alternate orientation.  A cycle is a chain
which extends itself, hence has even length.  The order of a vertex is the
maximum of its in-degree and out-degree.  A chain branches at an end when it
has at least two distinct extensions there.

These definitions and the uniqueness of the endpoint pair are on published
page 424.  They were checked against the source image.  The reusable
page-delimited derivative is
`references/derived/text/jans-on-the-indecomposable-representations-of-algebras.txt`,
pages 7–8 of the file.

### Theorem 124 (Jans ideal-layer obstruction)

If some `G(J)` has any of the following, then `A` is of strongly unbounded
representation type:

1. a cycle;
2. a vertex of order greater than three; or
3. a chain which branches at both ends.

Consequently none of these configurations occurs in a representation-finite
algebra.

**Status:** `proved/literature`.

### Exact source match

This is Jans's Theorem 3.2 on published page 425.  The cycle proof occupies
published pages 426–427; the branching proof begins on page 427.  The
hypothesis throughout Section 3 is precisely a finite-dimensional algebra
over an infinite field whose ideal lattice is finite/distributive.  Claim 1
supplies that hypothesis for the present algebraically closed
representation-finite setting.

The theorem is constructive.  Lemma 3.1 chooses one algebra element and one
finite-dimensional representation for every edge.  For a cycle, Jans inserts
a Jordan block `M_{c,s}` on one edge and identity blocks on the others.  The
commuting algebra forces any isomorphism to intertwine `M_{c,s}` and
`M_{d,s}`; different parameters `c≠d` therefore give nonisomorphic
indecomposable summands.  This supplies a matrix-pencil certificate rather
than an appeal to a classification list.  The construction and conclusion
were visually checked on published pages 424–427.

## Campaign consequence

At a fixed simple layer, each untied one-dimensional port occurrence has a
source and target primitive endpoint and is therefore a candidate edge of a
Jans graph.  If the alternating closed walk produced by the labelled
reduction uses distinct occurrence layers, Theorem 124 will exclude it
uniformly.  A return can escape only when two occurrence edges are the same
ideal cover rather than merely adjacent edges of `G(J)`.  That is precisely
the fold which the port language records as a repeated input label.

The remaining proof obligation is exact:

```text
support-minimal untied port walk
        ⇒ cycle in one G(J).                        (125.1)
```

Radical degrees must be synchronized and comparison chords must be
contracted before `(125.1)` is valid.  This note does not assume that
realization.

## Canonical implications

- Admit Jans's cycle, valency-four, and double-branching obstructions as an
  independent representation-infinite criterion.
- Use its explicit ideal-cover graph, not an informal quiver analogy.
- Reduce the ordinary-return problem to synchronizing a minimal port walk in
  one ideal layer; a repeated cover is the only possible escape from the
  cycle obstruction.
