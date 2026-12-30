# Diamond overlaps have one unresolved shape

Date: 2026-08-26T03:36:45+09:00
Agent: codex
Status: verified-computationally for the exact finite overlap census;
common-endpoint exclusion remains open

## Result

Take two exact clean diamonds of claim 56 and suppose that they share a
quiver arrow.  Local fullness of claim 55 forces their induced quivers to
agree on every shared vertex set: an arrow present in only one diamond would
be a forbidden supplementary arrow in the full four-object category of the
other.

There are exactly 18 partial identifications of the two four-object role sets
which satisfy this induced-subquiver condition and share an arrow.  Exact
Cartan testing of the union separated graph leaves seven:

```text
1 identical embedding;
2 embeddings with the same endpoint pair and the whole return spine shared;
4 embeddings sharing exactly one bidirected bitransit pair.       (157.1)
```

For the last four embeddings, the common arrows are precisely one reverse
pair.  If common-endpoint overlaps are forbidden, no third diamond can share
an arrow with either member while keeping the union separated graph Dynkin.
Thus every nontrivial arrow-overlap component is then a single pair of
diamonds sharing one bitransit pair; each diamond retains its other
bitransit pair privately.

This is a finite reduction, not yet the diamond-disjointness theorem.  The
only unresolved overlap shape is the common-endpoint configuration in which
two diamonds share their entire return spine and have distinct plain arms.

## Exact census

Fix the six-arrow diamond role quiver

```text
t <-> y <-> x,              t -> z -> x.
```

The verifier enumerates every partial bijection between the role sets of two
copies, adds fresh names for unshared roles, and applies three exact filters:

1. both diamonds induce the same ordered arrows on their common objects;
2. at least one ordered quiver arrow is shared; and
3. every component of the union separated graph has positive-definite
   simply-laced Cartan matrix.

It then recursively adds a third diamond along an existing shared arrow,
forbids common endpoint pairs, and repeats the same local-exactness and
Cartan tests.  No extension survives.

The exact command

```text
uv run python \
  experiments/normalization-form-theory/simple_diamond_overlap_census.py
```

reports

```text
diamond-overlap {
  'raw_arrow_sharing_identifications': 18,
  'dynkin_pair_identifications': 7,
  'identical_embeddings': 1,
  'common_endpoint_embeddings': 2,
  'single_bitransit_pair_embeddings': 4,
  'three_diamond_overlap_extensions': 0}
```

All tests are finite integer graph calculations and are
characteristic-independent.

## Normalization relevance

The formal correction theorem in
`NonDeepContourCorrection.lean` proves that changing only bitransit arrow
representatives preserves every zero path of the global zero-detecting lift.
In one clean diamond, either forward arrow on the return spine is bitransit
and its endpoint-unit change alters `ab` by an arbitrary multiple of the
socle descendant `mu p`, while leaving `b lambda=kappa a` unchanged because
the next corner square is zero.

For the four single-pair overlaps in `(157.1)`, choose the other bitransit
pair in each diamond; the choices are private and the corrections are
independent.  Therefore simultaneous diamond correction is reduced exactly
to excluding, or otherwise solving, the common-endpoint whole-spine overlap.

## Canonical implications

- Pairwise diamond overlap no longer requires an open-ended case analysis.
- The common-endpoint whole-spine shape is the sole unresolved compatibility
  configuration.
- A proof that distinct essential diamonds cannot share both endpoints would
  immediately give pairwise-disjoint bitransit correction variables and,
  with the no-triple census, simultaneous zero-preserving correction of all
  diamonds.
