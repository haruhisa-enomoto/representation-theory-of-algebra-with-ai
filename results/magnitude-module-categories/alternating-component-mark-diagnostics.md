# Alternating-component Hall diagnostics

## Question

For Claim 57's opposed-port path decompositions, pair the mono and epi paths
at their common one-mesh sources, at the two ends of each finite
arrow-translation orbit, and once at every nonmonochromatic three-mesh.
The resulting multigraph is a disjoint union of paths and cycles.  Its open
components are the positive reserve in the terminal magnitude formula.

For each type `33` or `00` mesh, join that demand to every open alternating
component containing one of its three selected passages.  The primary
diagnostic asks whether this demand--resource graph has a left-saturating
matching.  It also tests two proposed separation properties:

```text
an open component meets at most one distinct demand of each colour;
a demand with one neighboring open component has a private neighbor.
```

These imply Hall by a degree count.  Finally, the diagnostic retains the
stronger two-mark shortcut as a regression:

```text
each demand has at least two open passage occurrences;
each open component contains at most two passage occurrences.
```

## Exact scope

- Engine: `qpa` Python binding to the source-faithful Rust port.
- Field: `GF(2)`.
- Modules: right modules; path composition is left-to-right.
- Enumeration: uncapped AR knitting, followed by every terminal
  Drozd--Kirichenko rejection state.
- Local choices: the lexicographically first coordinated pair of genuine
  distinct-middle-index mono/epi matchings; at a nonmonochromatic mesh, the
  ordinary unmatched mono/epi pair is also required to have distinct middle
  indices.
- Corpus: all 472 orientations of `D4`--`D8`, `E6`, `E7`, and `E8`; 131
  positive-definite connected incidence algebras on five or six points; 75
  prior bound-path examples; 70 tested `S5` examples; and the
  radical-square-zero bidirected three-star.

This gives 749 algebras and 749 terminal states.

## Corrected result

There is no Hall failure.  The 749 states have 5,327 open alternating
components and 355 monochromatic demands in total.  Among the 351 states
with a demand, the minimum distinct-resource degree is one in 26 states, two
in 152, and three in 173.  The demand--resource graph has a left-saturating
matching in every state.

The two separation properties also have no failure.  Among the 855 marked
open components, 852 meet one distinct demand and three meet two distinct
demands.  The three shared components form the `K_(2,3)` graph between the
unique `33` and `00` demands in `incidence_6_21`; no component meets two
distinct demands of the same colour.  The 355 demands have degree profile

```text
degree one: 26,     degree two: 155,     degree three: 174.
```

Every one of the 26 degree-one demands has a private resource.  This is the
exact finite pattern needed by the conditional two-colour Hall argument; it
is not a universal proof of the separation properties.

The marked individual colour paths satisfy a stronger extremality pattern.
The 173 type `33` demands give 519 marked monic paths.  Every such path has
the `33` passage as its only matched three-mesh passage; 513 end at the
projective boundary and six end at an unmatched lower monic port of type
`(0,2)`.  Dually, the 182 type `00` demands give 546 marked epic paths, each
with `00` as its only matched three-mesh passage; 540 end at the injective
boundary and six end at an unmatched upper epic port of type `(1,3)`.

```text
monic marked paths:  519 = 513 boundary + 6 unmatched type (0,2)
epic marked paths:   546 = 540 boundary + 6 unmatched type (1,3)
```

Thus same-colour recurrence cannot occur inside one selected colour path in
this scope.  This does not prove colour uniqueness for an entire alternating
component: distinct colour paths may still be joined through the same-index
one-mesh and arrow-orbit boundary turns.

The fixed-charge refinement identifies a smaller reason for the individual
path pattern.  At a type `33` mesh, each of the 519 incoming marked mono
occurrences belongs to the same two-mesh fixed-cokernel component as the
canonical one-mesh occurrence of that cokernel.  Dually, all 546 outgoing
marked epi occurrences at type `00` belong to the same two-mesh fixed-kernel
component as their canonical one-mesh occurrence.

This is special to the marked endpoint.  Fixed charges are not connected in
general.  Counting each charge label once in each terminal state gives

```text
mono charge components: 11,573 labels with one, 1,778 with two, 10 with three;
epi charge components:  11,543 labels with one, 1,808 with two, 10 with three.
```

Thus a proof may target the localized anchor-incidence statement at `33` and
`00`; it cannot assume that every fixed charge forms one interval of
two-middle smoothings.

The complete endpoint census gives a second, matching-independent
localization.  A fixed-cokernel monic component which does not start at its
one-mesh anchor starts at an upper port of a three-mesh.  In this corpus all
1,816 such components with a boundary endpoint reach the projective boundary,
and all ten with a finite endpoint terminate at a lower three-mesh with
`p=0`.  None terminates where another upper monic arm is available.  In
particular, the 519 components starting at an upper port of type `33` split as

```text
513 projective-boundary endpoints + 6 lower endpoints of type (0,2).
```

Dually, 1,846 non-anchor fixed-kernel epic components reach the injective
boundary and all ten finite ones terminate at an upper three-mesh with `q=3`.
The 546 components starting at a lower port of type `00` split as

```text
540 injective-boundary endpoints + 6 upper endpoints of type (1,3).
```

This is the exact finite **no-second-fork** pattern.  It is independent of the
lexicographically selected three-mesh matching and directly explains the
marked individual-path endpoint counts above.  Its universal form is not
proved.

The two-mark shortcut is false for this opposed decomposition:

- in 16 states a monochromatic demand has only one open passage occurrence;
- in `incidence_6_69` and `incidence_6_78`, one open component contains all
  three passages of a demand.

The first failures occur in `incidence_6_15`, `incidence_6_16`,
`incidence_6_32`, `incidence_6_35`, `corpus_E6_quot_10`, and the `D8`
orientation masks `24,40,48,56,72,80,88,96,104,112,120`.  Thus the Hall
statement survives, but it cannot be proved by the proposed uniform
degree/load-two count for these choices.

This corrects the initial run, whose port-index test compared AR endpoint
coordinates rather than the upper and lower middle-summand indices and could
therefore accept same-arm splices.  The corrected verifier compares the
upper target middle index with the lower source middle index, and dually.

All statements remain finite computational evidence, not universal proofs.

## Reproduction

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/verify_alternating_component_mark_diagnostics.py \
  --output data/magnitude-module-categories/alternating-component-mark-diagnostics.json
```

Machine-readable output:
`data/magnitude-module-categories/alternating-component-mark-diagnostics.json`.
