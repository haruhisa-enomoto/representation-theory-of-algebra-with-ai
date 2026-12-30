# Chan--Iyama--Marczinzik acyclic Ext-quiver conjecture: campaign obstruction

Date: 2026-08-20T14:13:22+09:00
Agent: Codex (GPT-5)

Correction (2026-09-10): Tomonaga, arXiv:2510.26206v2, already refutes
both assertions over C. See the [exact source correction](../../homological-implications/notes/2026-09-10-234143-existing-refutation-of-fractional-calabi-yau-acyclicity.md).
The following open-status conclusion records the incomplete historical
search; the bounded computations retain their scope.

## Target and status

Chan--Iyama--Marczinzik, *Fractionally Calabi--Yau algebras and cluster
tilting*, arXiv:2604.19582v1, formally conjecture at
`references/items/arxiv/2604.19582v1/source/Mainnew.tex:987-1003` that, for a
finite-dimensional algebra `A` of finite global dimension,

1. twisted fractionally Calabi--Yau periodicity of `A` forces the Ext-quiver
   of `A` to be acyclic; and
2. `d`-representation-finiteness of `A` forces the Ext-quiver of `A` to be
   acyclic.

The source proves the two assertions equivalent.  Its standing convention is
finite-dimensional algebras over a field and finitely generated right modules
(`Mainnew.tex:418-420`).  The internal settled-conjecture registry contained no
matching resolution, and exact-phrase and current-primary-source searches did
not locate a later settlement.

Status: **open**.  This investigation produced neither a proof nor a
counterexample.  It is released at the precise obstruction below, rather than
being recorded as campaign success.

## Exact diagnostics

The QPA Python-binding preflight passed before the calculations.  The engine
was the source-faithful QPA Rust/Python checkout at incidental revision
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  All displayed algebra and
complex calculations used the prime field `GF(101)`, QPA right-module
conventions, and QPA's path-algebra quotient presentation.  QPA constructed
the algebras, modules, complexes, Hom spaces, cones, and decompositions.  The
Python search layer performed only orchestration, modular linear algebra on
the returned Hom complexes, deduplication, and extraction of the
radical-square quotient that gives the endomorphism quiver.

The most informative seed was

```text
N12R3 = k(1 -> 2 -> ... -> 12) / rad^3.
```

Direct exact QPA computation over `GF(101)` gave

```text
dim(N12R3) = 33,
gldim(N12R3) = 7,
nu^21(N12R3) is isomorphic to N12R3[22].
```

Thus this finite-field instance passes a chain-level fractional
Calabi--Yau test, not merely the weaker periodic-Coxeter-matrix test.  Its
ordinary quiver is acyclic.  Starting from its regular tilting object, an exact
deduplicated mutation screen through depth eight made `14,629` mutation
attempts, found `3,188` new tilting states, encountered `11,876` distinct
complex signatures in total (including candidates rejected by the tilting
test), and found no endomorphism quiver with a directed cycle.  The command
was

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  .research-scratch/paper-conjecture-resolutions/2026-08-09-fcy-quiver/derived_tilting_probe.py \
  --seed N12R3 --depth 8 --quiet
```

The direct Serre-period command was

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  .research-scratch/paper-conjecture-resolutions/2026-08-20-fcy-acyclic/n12r3_serre.py
```

These programs remain disposable scratch probes because their negative output
does not support a mathematical claim.  The counts above are diagnostic and
field-specific; they are not an exhaustive tilting-object census and are not
evidence that the conjecture holds.

Smaller guaranteed fractionally Calabi--Yau seeds also produced only acyclic
endomorphism quivers in their tested mutation shells: stable Auslander
algebras of linearly oriented `A4` and leaves-to-center `D4`, and tensor-product
seeds `A2 x A2`, `A2 x A3`, `A2 x D4`, and `A3 x A3`.  These negative screens
were route selection only and carry no conclusion beyond their finite scopes.

A separate two-simple cyclic-quiver diagnostic showed why numerical filters
cannot replace the chain-level condition.  Examples of global dimension two
had symmetric Cartan matrix and Coxeter transformation `-I`, yet their regular
Serre complexes showed no period through twelve iterations.  Coxeter
periodicity therefore supplied candidates but no certificate of twisted
fractional Calabi--Yau periodicity.

## Precise obstruction

Derived invariance turns a putative counterexample search into the following
categorical problem.  In a twisted fractionally Calabi--Yau derived category,
must every basic tilting object `T` have an acyclic Gabriel quiver for
`End(T)`?  Equivalently, must the indecomposable summands of every such `T`
admit a topological ordering compatible with all irreducible degree-zero
morphisms?

The fractional Serre relation supplies no presently available height or phase
function with that monotonicity property.  Its numerical shadow on the
Grothendieck group is too weak, as the cyclic two-simple diagnostics show.
Conversely, a bounded mutation screen cannot close the gap: the relevant
tilting graph need not be finite, and neither mutation connectivity nor an
exhaustive radius is established here.  Continuing to greater depth would
therefore increase a non-certifying finite shell without approaching a proof
or a certified refutation.

A worthwhile resumption needs a qualitatively new input: either a categorical
height/phase function extracted from the chain-level natural Serre periodicity
that orders irreducible maps between arbitrary tilting summands, or an explicit
construction of a cyclic endomorphism quiver outside the screened component.

## Canonical implications

- Release the Chan--Iyama--Marczinzik target as open at this obstruction.
- Add no claim and no settled-conjecture entry.
- Do not resume the same bounded-mutation route without a new exhaustiveness
  argument, ordering invariant, or explicit counterexample construction.
