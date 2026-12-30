# Computer-assisted coverage audit for Sections 4 and 6

Date: 2026-08-29T08:10:23+09:00
Agent: Codex

## Status

This is a proof-design and exact finite-scope audit.  The finite inventories
specified below are `verified-computationally` for the manuscript occurrences
transcribed in the audit.  The proposed human/computer division is
`proved/agent`.  A public combined checker and the remaining crown proof DAGs
are not yet implemented, so the multiplicative-basis theorem retains its
existing status and proof dependencies.

The calculations use standard Python 3.12.11, integer arithmetic, typed words,
and the source-tree enumeration in
`lib/normalization_form/exact_cleaving.py`.  They do not use QPA, a coefficient
field, finite-field sampling, or field-dependent linear algebra.

## 1. Certificate interface

For every local obstruction the human proof should provide:

1. the finite occurrence quiver and its path relations;
2. the map of occurrence objects and arrows into the target ray category;
3. a proof that every selected nonzero source path survives in the chosen
   quotient;
4. the relevant semantic facts, such as relative irreducibility, fullness,
   endpoint control, or a previously excluded factorization;
5. an infinite-type witness for the source.

The program may then:

1. enumerate occurrence paths and source relations;
2. derive every maximal branch test in Lemma 3.4;
3. group tests with the same target-ray labels only after retaining their
   occurrence-edge provenance;
4. check a proof DAG reducing each test to one of the human semantic facts;
5. enumerate both directions of every adjacent crown comparison;
6. check Tits vectors and orbit-dimension arithmetic.

The program supplies finite exhaustion.  It does not choose the quotient or
prove the semantic ray-category statements.

## 2. Fixed tree occurrences

The audit transcribed all 26 fixed tree-shaped occurrences in Sections 4 and
6.  The counts are as follows.  “Occurrence tests” retain distinct source
arrows even when they have the same target-ray label.  “Label signatures”
identify tests only after replacing every occurrence arrow by its target
label.  The last column is merely a transcription of how many residual rows
the manuscript displays after its human reductions; it is not asserted to be
in bijection with the preceding columns.

| Location | Fixed trees | Occurrence tests | Label signatures | Displayed residual rows |
|---|---:|---:|---:|---:|
| Lemma 4.2 | 2 | 15 | 11 | 9 |
| Proposition 4.3 | 2 | 12 | 12 | 10 |
| Proposition 4.4 | 1 | 10 | 8 | 6 |
| Lemma 6.1 | 7 | 64 | 64 | 18 |
| Proposition 6.2 | 8 | 41 | 40 | 28 |
| Proposition 6.3 | 3 | 22 | 22 | 22 |
| Proposition 6.4 before the final bound source | 3 | 19 | 17 | 14 |
| **Total** | **26** | **183** | **174** | **107** |

For 24 hereditary occurrences, the displayed integral dimension vector has
Tits value zero.  The two relation-bearing Section 4 sources have the exact
orbit estimates

```text
Lemma 4.2 zero-product source:
arrow dimension 20, relation bound 2,
variety dimension at least 18, orbit dimension at most 17.

Proposition 4.3 final critical seam:
arrow dimension 31, relation bound 1,
variety dimension at least 30, orbit dimension at most 29.
```

The Proposition 6.4 bound source, which is not counted among the 26 trees,
has ten occurrence-directed branch tests and the already recorded
`40−4=36>35` orbit estimate.

### Occurrence identity is essential

A label-only generator would report 174 tests and silently omit nine
occurrence distinctions.  The omissions occur in exactly four diagrams:

```text
Lemma 4.2 zero-product source                  11 -> 7
Proposition 4.4 common singular arrow          10 -> 8
Proposition 6.2 bridge exponent                 5 -> 4
Proposition 6.4 terminal diagram with copies   10 -> 8.
```

The grouping is legitimate only because the repeated occurrence arrows have
the same target data and the corresponding arguments are symmetric or
functorial.  A public certificate must therefore enumerate with edge
identities first and record the proof of every grouping.  The historical
`cleaving_conditions` helper groups by labels and is suitable for compact
tables, but not by itself as the complete public enumeration layer.

## 3. Fixed crowns and separated cycles

There are ten fixed crown or separated-cycle occurrences in Section 6.  Their
ray types alternate correctly between common-source and common-target
comparisons.  Altogether they have 92 directed adjacent comparisons:

| Location | Cycles | Directed comparisons | Present machine status |
|---|---:|---:|---|
| Lemma 6.1 states I and II | 3 | 32 | typed enumeration only |
| Proposition 6.2 fold supplement | 1 | 8 | typed enumeration only |
| Proposition 6.3 shared fold vertex | 1 | 12 | typed enumeration only |
| Proposition 6.4 four residual crowns | 4 | 32 | complete rewrite/cancellation DAG |
| Proposition 6.4 final two-object cycle | 1 | 8 | direct separated-graph argument |

Thus every fixed comparison direction is now mechanically enumerated.  The
four residual crowns of Proposition 6.4 are completely checked.  For the
other 52 crown directions, the manuscript gives the terminal semantic
arguments but these have not yet been encoded as proof DAGs.  The last eight
directions need no such DAG because the separated-cycle source is immediate.

This distinction matters: applicability of the same method is confirmed at
the enumeration level, but full machine verification of the 52 remaining
semantic reductions is still an implementation task.

## 4. Separated-graph enumerations

Two prose exhaustions admit especially clean exact certificates.

### Fold parameter in Proposition 6.2

The four mandatory arrows on `{x,y,z}` leave exactly four possible single
supplements:

```text
a loop at y, a loop at z, y -> z, z -> y.
```

There are six unordered pairs of supplements.  Exact leaf peeling finds a
cycle in every pair, and value one on that cycle has Tits value zero.  Hence
at most one supplement can occur.  This is a complete derivation of the
five-shape list, not a check of a supplied list.

### Endpoint stars in Proposition 6.4

The two three-leaf stars have six occupied ordered arrow types.  Among the
sixteen ordered types on four objects there are ten missing types.  There are
also six possible parallel-arrow types.  The audit gives a nonpositive Tits
vector in all sixteen cases:

- the edge joining the two star centers has Tits value `−2` on the displayed
  center/leaf vector;
- each of the other nine new ordered types joins two leaves and has Tits
  value zero;
- a parallel arrow has Tits value zero on its two endpoints.

Thus the claim that no additional relative arrow occurs at this stage has a
complete sixteen-case graph certificate.

## 5. Parameterized families should remain human

Two arguments are uniform rather than genuinely finite.

1. A directed cycle of bridges gives a separated cycle of arbitrary even
   length.  Value one at every vertex gives Tits value zero.
2. In Proposition 6.3, a bridge path joining two fold bases can have arbitrary
   length.  Put value two on the path between the two degree-three vertices
   and value one on the direct leaf and the two-vertex arm at each end.  The
   central path contributes `4`; each end contributes `−2`; hence the total
   Tits value is zero independently of the path length.

Instantiating these families up to a computer cutoff would weaken the proof.
The displayed formulas are shorter, exact for every length, and should remain
human lemmas.  A program may regression-test examples but should not be cited
as their proof.

The unbounded endpoint migration of a repeated vertex, choice of a decisive
quotient, path-survival proof, and contour interlacing arguments likewise
remain human.

## 6. Section 4 verdict

The same occurrence generator covers the entire finite-table layer of Section
4: 37 occurrence-directed tests, grouped into 31 label signatures, together
with the two bound-source orbit calculations and three hereditary Tits
calculations.

This does not replace the conceptual proof.  The human core is a short package
of endpoint statements:

1. the second-layer inclusions for opposite controls;
2. their third-layer strengthening after the middle product is made zero;
3. stability of a nonzero ray product;
4. the first-layer reverse-seam exclusion;
5. fullness or relative-arrow depth exclusions;
6. the cross-factor exclusion for two singular pairs with a common arrow.

Once the Section 6 certificate framework exists, adding the Section 4 fixtures
is worthwhile and cheap.  Building a separate Section 4 program would not be
worthwhile: those six human facts, critical-path propagation, and singular-pair
disjointness remain the mathematical content.  The likely paper saving is
about two pages of repeated finite tables, not a replacement of the section.

## 7. Section 6 verdict

The same method is well suited to the fixed local layer:

- 146 occurrence-directed tree tests, grouped into 143 label signatures;
- ten additional tests in the final bound source;
- 92 directed crown or cycle comparisons;
- six fold-supplement pairs and sixteen diamond-endpoint supplements;
- all displayed Tits vectors and the final orbit inequality.

The main implementation gap is now precise:

1. make the path/branch generator occurrence-aware;
2. encode the 52 remaining crown comparison proof DAGs;
3. attach every branch test to a named human semantic fact;
4. let the checker verify the padding of a branch path to the displayed
   protected proper divisor;
5. keep the arbitrary-target reduction and parameterized families in the
   paper.

The expected compression of Section 6 remains about six to nine pages.  The
program would replace completeness prose and repeated tables, while the paper
would retain the structural reductions and a small library of semantic
lemmas.

## 8. Historical exact skeletons

Several earlier programs construct finite target skeletons, kill all paths
beyond a fixed length, and solve integral Hom-retraction equations.  They are
useful regression evidence.  They cannot by themselves be the public proof
for an arbitrary ray category: the paper must first prove that every ambient
coefficient relevant to the occurrence is represented by that skeleton.

The safer public design is source-driven.  It enumerates source paths and
branches, then uses human-proved semantic atoms about the arbitrary target.
It does not declare an artificial finite target to be exhaustive.

## 9. Recommended artifact

Build one standard-Python `local_obstruction_certificate.py`, separate from
the present four-object diamond checker.  Its public data should contain:

- occurrence vertices, edge identities, target labels, and relations;
- nonzero path and proper-divisor witnesses;
- Tits or orbit vectors;
- semantic atom identifiers with references to paper lemmas;
- explicit proof DAGs for derived rewrite and cancellation steps.

The generated report should give both occurrence-directed and grouped counts.
The article can then state one finite-obstruction certificate theorem and move
the case tables to a compact appendix or the public data file.

## 10. Reproducibility of this audit

The deterministic probes are currently under
`.research-scratch/multiplicative-basis-away-from-two/expanded-certificate-20260829/`:

```text
uv run python section46_tree_audit.py
uv run python section6_cycle_audit.py
uv run python section6_separated_graph_audit.py
uv run python local_obstruction_probe.py
uv run python crown_comparison_probe.py
```

Scratch is not public evidence.  The exact finite statements and their
human-checkable arithmetic are recorded in this note; the programs should be
consolidated and promoted only if the owner authorizes implementation of the
expanded public certificate.

## Canonical implications

- Computer assistance can replace substantially more finite exhaustion than
  the current manuscript delegates, especially in Section 6.
- This does not justify replacing the structural ray-category proof by a
  finite target skeleton.
- The certificate generator must preserve occurrence identities; label-only
  enumeration is not a sound completeness boundary.
- The next decision is an implementation and paper-refactor decision, not a
  mathematical search for more local obstruction cases.
