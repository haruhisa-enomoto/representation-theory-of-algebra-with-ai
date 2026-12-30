# Monochromatic path extremality and the hook barrier

Date: 2026-08-30T23:21:52+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue the cover-free terminal Hall route of Claims 57--59.  This note
records a stronger exact finite pattern on the individual colour paths and
audits whether the available Liu--Brenner propagation theorems prove it.

The path pattern is `verified-computationally` in the stated 749 terminal
states.  Its universal form is open.  The literature audit gives a durable
obstruction: the standard sectional, pre-sectional, and degree arguments
propagate along the squarefree opposed paths, but none crosses the
same-index turn at a one-middle mesh.  No covering or unfolding is used.

## 1. The extremality pattern

Use the corrected coordinated local matching of Claim 59.  For a selected
monic path, count the matched three-mesh passages on that path before it is
joined to any epic path.  Do the dual count on selected epic paths.

In the exact 749-state `GF(2)` corpus, every monic path carrying a type `33`
passage has that passage as its only matched three-mesh passage.  Its endpoint
is either the projective boundary or an unmatched lower monic port of type
`(0,2)`.  Dually, every epic path carrying a type `00` passage has that
passage as its only matched three-mesh passage and ends either at the
injective boundary or at an unmatched upper epic port of type `(1,3)`.

The exact occurrence counts are

```text
type 33 passages on monic paths: 519 = 513 boundary + 6 type (0,2),
type 00 passages on epic paths:  546 = 540 boundary + 6 type (1,3).
```

There are 173 type `33` demands and 182 type `00` demands, so these are
exactly their three selected passages.  No marked path contains another
matched three-mesh passage of any type.

This is stronger than the individual-path part of colour uniqueness.  It is
not yet Claim 59's property `(CU)`: one alternating component may contain
several mono or epi paths joined through source and boundary turns.

Evidence and regeneration:

- [`alternating-component-mark-diagnostics.md`](../../../results/magnitude-module-categories/alternating-component-mark-diagnostics.md)
- [`verify_alternating_component_mark_diagnostics.py`](../../../experiments/magnitude-module-categories/verify_alternating_component_mark_diagnostics.py)
- local machine-readable output
  `data/magnitude-module-categories/alternating-component-mark-diagnostics.json`

The computation uses the source-faithful `qpa` Python binding, `GF(2)`, right
modules, left-to-right path composition, uncapped AR knitting, and all 749
terminal states listed in the result manifest.  The finite scope is not a
universal proof.

## 2. Charge and staircase formulation

Along a selected monic path, the indecomposable cokernel charge is constant
through every two-mesh and strictly decreases at a matched three-mesh.  At a
passage pairing

```text
a_i:A -> B_i,                 b_j:B_j -> X,       i!=j,
```

Claim 56 gives

```text
0 -> B_k -> coker(b_j) -> coker(a_i) -> 0,
```

where `k` is the remaining index.  The epic path has the dual strictly
decreasing kernel charge.  Thus a type `33` creates three marked monic
trajectories, and a nonmonochromatic mesh has exactly `q-p` unmatched lower
monic ports at which such trajectories may be absorbed.  The universal
candidate can be stated without the chosen lexical order:

> Choose the local opposed matchings so that every trajectory created at a
> type `33` is absorbed at its first later three-mesh, unless it reaches the
> projective boundary; dually for type `00`.

The finite profile says more: the only nonboundary absorber reached after
`33` is type `(0,2)`, and dually the only absorber after `00` is `(1,3)`.
This is the current **token-absorption lemma**.  If proved, it would give at
most one demand of the relevant colour on each individual colour path.

The fixed-charge two-mesh strand can also be drawn as a sectional staircase.
A type `33` supplies an outgoing irreducible-monic fork at the start of this
staircase.  Brenner's composition-length argument propagates monic diagonals
along it.  This explains why the token-absorption formulation is compatible
with the sectional lift of Claim 59.

## 3. What the standard propagation theorems do and do not give

Crawley-Boevey--Happel--Ringel prove directly from the bounded composition-
length function that an irreducible arrow in the AR quiver of a
representation-finite algebra has no sectional bypass.  Chaio--Coelho--
Trepode give the equivalent degree obstruction: a sectional bypass forces
both degrees of the arrow to be infinite, whereas the radical of a
representation-finite module category is nilpotent.  These results can keep
a sectional staircase from folding into a bypass.

Brenner's remark after her no-hook lemma is also intrinsic.  An outgoing
irreducible-monic fork propagates monic diagonal arrows along a sectional
chain by composition-length inequalities.  It does not assert that an
arbitrary chain through a hook remains sectional.

Liu's pre-sectional definition permits a same-index turn

```text
Y_(r-1)=tau Y_(r+1)
```

only when two copies of that vertex occur in the relevant almost-split
middle term.  Claim 59's squarefreeness theorem rules out precisely this
multiplicity at a one-middle mesh.  Hence the source turn

```text
B -> X -> tau^(-1)B
```

is neither sectional nor pre-sectional.  The corresponding two-arrow
composition is the one-term mesh relation, so it is zero.  Liu's no
pre-sectional-cycle and strict-degree propagation therefore stop there.

The stronger propagation theorem in Auslander--Bautista--Platzeck--Reiten--
Smalø assumes condition `(A)`: Auslander translation preserves irreducible
monomorphisms throughout the component.  Their own three-middle conclusion
under that assumption has the opposite arm polarization from a type `33`
mesh.  Thus condition `(A)` is a special component hypothesis and cannot be
imported into the present arbitrary representation-finite category.

Source locators:

- William Crawley-Boevey, Dieter Happel, and Claus Michael Ringel, *A bypass
  of an arrow is sectional*, Archiv der Mathematik 58 (1992), Proposition 2
  and its representation-finite application on printed page 527; local
  derivative
  `references/derived/text/crawley-boevey-happel-ringel-bypass-sectional.txt`.
- Claudia Chaio, Flávio Coelho, and Sonia Trepode, *On the composite of
  irreducible morphisms in almost sectional paths*, Journal of Pure and
  Applied Algebra 212 (2008), Lemma 1.9 on printed page 247; local derivative
  `references/derived/text/chaio-coelho-trepode-almost-sectional-paths.txt`.
- Shiping Liu, *Degrees of irreducible maps and the shapes of Auslander--
  Reiten quivers*, Journal of the London Mathematical Society 45 (1992),
  Definition 1.4 and Propositions 1.6, 1.13, and 1.16; local derivative
  `references/derived/text/liu-degrees-irreducible-maps-1992.txt`.
- Sheila Brenner, *A combinatorial characterisation of finite Auslander--
  Reiten quivers*, in LNM 1177 (1986), Lemma 3.4 and the following remark on
  printed page 29; local derivative
  `references/derived/text/brenner-combinatorial-finite-ar-quivers.txt`.
- M. Auslander, R. Bautista, M. I. Platzeck, I. Reiten, and S. O. Smalø,
  *Almost split sequences whose middle term has at most two indecomposable
  summands*, Canadian Journal of Mathematics 31 (1979), condition `(A)` and
  Theorem 1.6 on printed pages 945--948; local derivative
  `references/derived/text/abprs-two-middle-summands.txt`.

## 4. Exact remaining split

The terminal Hall route now has two visibly different obligations.

1. **Individual-path absorption.**  Prove the token-absorption lemma, or at
   least prove that one selected mono path cannot contain two type `33`
   demands and one selected epi path cannot contain two type `00` demands.
   Sectional staircases, no sectional bypasses, and fixed-charge order are
   available here.
2. **Hook stitching.**  Prove that the one-middle source turns and finite
   arrow-orbit boundary turns cannot join two distinct marked paths of the
   same colour in one open alternating component; prove the degree-one
   privacy statement at the same time or separately.

The first obligation is strictly inside the squarefree sectional part of the
finite AR quiver.  The second crosses the same-index mesh-zero turns and is
the exact place where the familiar unfolding argument would separate
ancestry.  None of the audited cover-free theorems currently supplies that
crossing.

## Canonical implications

- Keep `(CU)` and `(PI)` open; the new finite profile is not a proof.
- Refine the first half of `(CU)` to the token-absorption lemma on individual
  colour paths.
- Treat same-index source/boundary stitching as a separate obstruction, not
  as part of sectional-path propagation.
