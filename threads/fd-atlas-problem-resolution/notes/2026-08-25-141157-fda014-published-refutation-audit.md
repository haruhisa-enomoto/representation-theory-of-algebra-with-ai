# FDA23-014 was already refuted by *Universal quivers*

Date: 2026-08-25T14:11:57+09:00<br>
Agent: codex<br>
Status: literature correction with independent agent evidence

## Corrected resolution

Fomin--Igusa--Lee, *Universal quivers*, *Algebraic Combinatorics* 4
(2021), no. 4, 683--702, Theorem 6.2, already refutes `FDA23-014`.
Their convention makes a quiver a finite oriented graph without loops or
oriented 2-cycles.  For each of two explicit six-vertex quivers in their
Figures 5 and 6, they prove

```text
for every potential S, dim J(Q,S) = infinity.
```

One example is the extended Somos-4 quiver, which has six vertices and
14 arrows.  These statements are checked in exact arXiv v3 source at lines
190--202, 498--500, 578--581, and 2552--2573; see [`FIL21`](../SOURCES.md).
The theorem is stronger than the Atlas negation because it excludes
Jacobi-finiteness for every potential, whether non-degenerate or not.

Over `C`, this is not vacuous at the non-degeneracy stage: DWZ Corollary 7.4
gives a non-degenerate potential on every 2-acyclic quiver over an uncountable
field.  Thus the Fomin--Igusa--Lee examples possess non-degenerate potentials,
but none has a finite-dimensional Jacobian algebra; see [`DWZ08`](../SOURCES.md).

## Hom-finite additive categorification

The claimed categorification consequence is exact after retaining the source's
definition.  Fomin--Igusa--Lee work with a Hom-finite Krull--Schmidt
2-Calabi--Yau triangulated category carrying the additive cluster structure of
their Definition 6.1.  They keep two objects `T_u,T_v` fixed while mutating only
the other vertices.  The number of arrows from `u` to `v` is a quotient
dimension bounded by `dim Hom(T_u,T_v)`, whereas their mutation calculation
makes that arrow number unbounded.  This proves that no such Hom-finite
categorification exists.  Amiot's construction would supply one if `J(Q,S)`
were finite-dimensional, yielding the all-potentials conclusion.

The source explicitly leaves monoidal categorification outside its discussion.
The theorem therefore does not exclude that alternative, nor every broader
notion of categorification.

## Reddening sequences and combinatorial DT invariants

Let `Q` be any counterexample to `FDA23-014` over `C`.  By `DWZ08`, choose a
non-degenerate potential `W`.  Keller's Corollary 5.2 says that if `Q` has a
reddening sequence, then `J(Q,W)` is finite-dimensional.  This contradicts the
counterexample property.  Hence `Q` has no reddening sequence and, a fortiori,
no maximal green sequence; see [`KEL18`](../SOURCES.md).

The converse fails.  Ladkani proves that `X_7` has no reddening sequence, while
his non-degenerate potential `W_1` has a finite-dimensional Jacobian algebra
over every field.  Thus absence of reddening is necessary here but not
sufficient; see [`LAD23`](../SOURCES.md).

Keller defines his combinatorial Donaldson--Thomas invariant from a reddening
sequence, and every such sequence gives a finite ordered quantum-dilogarithm
product.  Consequently this particular construction and product expansion are
unavailable for the counterexamples.  This does not prove that every
Donaldson--Thomas invariant in every sense is absent; see
[`KEL17`](../SOURCES.md).

## Propagation and natural-looking classes

The source's propagation statement is exact but should not be enlarged:
Theorem 6.2 applies to quivers satisfying the conditions of its gluing lemma
and to any quiver mutation equivalent to a quiver containing such a bad quiver
as a full subquiver.  This produces the asserted families.

- The extended Somos-4 example has a planar rendition, so planar quivers
  already contain counterexamples.
- Proposition 2.4 replaces a quiver, up to mutation and full-subquiver
  containment, by one in which every vertex has total degree at most three.
  Applying the propagation statement yields sparse counterexamples; it does
  not say that the original extended Somos-4 quiver itself has this degree
  bound.
- Every planar quiver embeds as a full subquiver in the quiver of a general
  plabic graph, with the extended Somos embedding drawn explicitly.  Hence
  general plabic quivers contain counterexamples.
- Quivers of reduced plabic graphs have reddening sequences.  This separates
  all reduced examples from the bad family above, but it is not an if-and-only-
  if classification of non-reduced plabic graphs.  The phrase “the exact
  boundary” in the supplied report is therefore too strong.

## Complete Ginzburg dg algebra and broader categorification

Keller--Yang identify

```text
H^0 Gamma-hat(Q,S) = J(Q,S).
```

Therefore every complete Ginzburg dg algebra associated with one of the bad
quivers has infinite-dimensional zeroth cohomology and is not proper in the
standard sense of finite-dimensional total cohomology.  The complete Ginzburg
algebra still exists and is topologically homologically smooth and bimodule
3-Calabi--Yau; see [`KY09`](../SOURCES.md).

Plamondon constructs cluster characters on an appropriate mutation-invariant
subcategory of a possibly Hom-infinite cluster category and applies them to
arbitrary skew-symmetric cluster algebras, whether or not the potential is
Jacobi-finite.  Thus the published counterexamples show that the ordinary
Hom-finite/Jacobi-finite framework is insufficient, not that categorification
in all senses is impossible; see [`PLA10`](../SOURCES.md).

No failure of Laurent positivity, sign coherence, equality with the upper
cluster algebra, theta-basis existence, exchange-graph connectivity, or
monoidal categorification follows merely from the Fomin--Igusa--Lee theorem.
Each would need separate evidence.

## Status of the independent three-vertex example

The project's cyclic triangle `Q_5`, with five parallel arrows on each of its
three sides, remains an independent all-potentials counterexample by the
[completed matrix Golod--Shafarevich proof](2026-08-25-092120-five-arrow-triangle-refutes-fda014.md).
It has three vertices and 15 arrows, compared with six vertices and 14 arrows
for the extended Somos-4 example.

It is vertex-minimal among possible counterexamples.  A 2-acyclic quiver on at
most two vertices is acyclic: all arrows between two vertices, if any, point in
one direction.  Its zero potential is non-degenerate and its path algebra is
finite-dimensional.  Hence no counterexample can have fewer than three
vertices.

This audit checked the local source catalog, exact-statement and terminology
searches, and a complete two-provider forward-citation retrieval for `FIL21`
(nine deduplicated records).  No earlier three-vertex quiver for which every
potential is Jacobi-infinite was located.  Scholarly indexes are not exhaustive,
so this establishes neither priority nor publication novelty for `Q_5`.

## Canonical implications

- Correct `FDA23-014` from `refuted/agent` to `refuted/literature`, with
  `FIL21` as the primary resolution evidence.
- Retain the `Q_5` proof as independent `proved/agent` evidence for a
  vertex-minimal counterexample, without a novelty claim.
- Record the no-reddening, Hom-finite-categorification, Ginzburg-properness,
  and broader-categorification statements only with the qualifications above.
