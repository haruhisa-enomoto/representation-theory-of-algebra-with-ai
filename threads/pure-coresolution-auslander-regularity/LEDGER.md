# Thread: pure coresolutions and Auslander regularity

Status: parked
Last updated: 2026-10-01T23:03:15+09:00 by /root (paper attribution only)
Campaign contract: [CAMPAIGN.md](CAMPAIGN.md)
Claims: [CLAIMS.md](CLAIMS.md)

## Paper attribution — 1 October 2026

The checked v2 purity paper still asks whether finite global dimension and a pure minimal injective coresolution imply Auslander regularity. Its distributive-lattice classification does not settle the general parked question.

Statement and version comparisons: [purity](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#purity). Proofs were not audited in this update.

## Owner direction

The owner parked this unresolved full-resolution campaign on 2026-08-05 after
the investigation reached a substantial proof wall. Resume only by owner
direction. The target remains the Gottesman--Klász--Kleinau--Marczinzik
question for arbitrary finite-dimensional algebras of finite global dimension;
only a universal proof or certified counterexample resolves it.

## Exact question

Let `A` be a finite-dimensional algebra over an arbitrary field, and use
finitely generated right modules. Assume `gldim A < infinity` and that the
minimal injective coresolution

```text
0 -> A -> I^0 -> I^1 -> ... -> I^d -> 0
```

is pure: every nonzero submodule of `I^i` has grade `i`. Must `A` be
Auslander regular?

The question is posed in Gottesman--Klász--Kleinau--Marczinzik,
arXiv:2511.03385v2, TeX lines 468--471. An exact arXiv search on 2026-08-05
found no later proof or refutation; absence of a search hit is not itself
evidence of openness.

This is the paper's genuinely stronger version of its finite-lattice
conjecture at TeX lines 473--477: taking `A=KL` specializes the general
question to the incidence algebra of a finite lattice, and Iovanov--Marczinzik
identify Auslander regularity of `KL` with distributivity of `L`. The nearby
poset-classification, antichain-module, and two-sided-perfection problems are
related structural questions, but they do not logically contain this general
implication.

## Exact reduction

The general consequence
[`pure-injective-lattice-distributivity:1`](../pure-injective-lattice-distributivity/CLAIMS.md)
applies without an incidence-algebra hypothesis. If `S` is simple and
`p=pd S`, then

```text
grade S = p,
I(S) occurs in the regular coresolution term I^p and no other term,
grade I(S) = p.
```

Every indecomposable injective occurs in some regular coresolution term.
Consequently, under the campaign hypothesis the following missing assertions
are equivalent routes to the target:

1. every indecomposable injective `I` is perfect, `pd I = grade I`;
2. every summand of `I^i` has projective dimension at most `i`;
3. `A` satisfies the Auslander condition, hence is Auslander regular;
4. the terminal projective terms of the indecomposable injectives define a
   well-defined bijective Auslander--Reiten map, by arXiv:2608.03856v1.

Thus a minimal obstruction is an indecomposable injective `I` which is pure
of grade `g`, occurs in `I^g`, and has `pd I > g`.

## Known positive boundary

- The finite-lattice incidence-algebra case is proved in
  [`pure-injective-lattice-distributivity:2`](../pure-injective-lattice-distributivity/CLAIMS.md).
  There, an excess first-layer obstruction creates a wrong-grade interval
  submodule.
- If `A` is already Auslander regular, arXiv:2511.03385v2, TeX lines 398--425,
  characterizes purity by diagonality together with perfection of all
  indecomposable injectives. This result cannot be used before establishing
  Auslander regularity.
- arXiv:2608.03856v1, TeX lines 365--520, identifies Auslander--Gorenstein
  algebras with those having a well-defined bijective Auslander--Reiten map.
  Finite global dimension then upgrades Auslander--Gorenstein to Auslander
  regular.

## Restart map

- Prove the local terminal-grade-submodule lemma: under simple perfection, an
  injective `I` of projective dimension `d` contains a nonzero submodule of
  grade `d`. Claim 5 verifies this throughout the exact four-vertex boundary;
  combined with purity, the lemma would force `pd I=grade I`.
- Prove Hall's condition for the top-support graph
  `S--U iff U is a quotient of D Ext_A^{grade S}(S,A)`. By
  [`pure-coresolution-auslander-regularity:2`](CLAIMS.md), this strictly weaker
  substitute for a well-defined grade bijection already proves the target.
  Claim 3 proves the analogous matching for full composition supports, so the
  precise remaining step is to move matched factors into the tops.
- Extract from a hypothetical terminal term in degree `d>g` a submodule of
  the injective with grade greater than `g`, generalizing the lattice interval
  construction.
- Use terminal coverage: prove that purity makes every indecomposable
  projective occur among the terminal terms of injective resolutions, then
  apply the terminal-coverage criterion from the bounded-poset strand.
- A further exact search should test one of these mechanisms. Merely extending
  the unfinished five-vertex monomial range has low theoretical leverage.

## Current evidence

- Purity orders injective composition factors by simple projective dimension:
  `[I(S):T]!=0` implies `pd T>=pd S`; see
  [`pure-coresolution-auslander-regularity:1`](CLAIMS.md).
- Every admissible ideal on every connected simple acyclic quiver through four
  vertices, and on every connected three-vertex forward quiver with at most
  two parallel arrows per pair, has been tested over `GF(2)`, with no
  non-Auslander purity candidate. All 70 non-Auslander survivors of the
  earlier sparse acyclic terminal census fail purity inside a single
  indecomposable injective summand of `I^1`; see
  [`pure-coresolution-auslander-regularity:4`](CLAIMS.md).
- In the same 190-presentation boundary, all 188 indecomposable injectives over
  simple-perfect algebras contain a submodule whose grade equals the host's
  projective dimension; see
  [`pure-coresolution-auslander-regularity:5`](CLAIMS.md).
- The full parked handoff, including later exploratory searches and the exact
  noncancellation wall, is in the
  [campaign handoff](notes/2026-08-05-211139-campaign-parked-handoff.md).

## Durable cautions

- Simple perfection is already forced and therefore cannot distinguish a
  counterexample.
- `grade I=i` for an injective summand of `I^i` gives the lower bound
  `pd I>=i`, whereas Auslander regularity needs the opposite bound.
- Checking indecomposable injective summands individually does not verify
  purity of their direct sum: mixed submodules can be the obstruction.
- Björk's double-Ext characterization of pure modules in the cited paper is
  stated under an Auslander-regular hypothesis and is circular here.  Its
  proof uses the Auslander condition to control the incoming differentials to
  the diagonal double-Ext terms; see the
  [double-Ext literature audit](notes/2026-08-05-182526-double-ext-literature-audit.md).
- Ajitabh--Smith--Zhang's converse from pure injective resolutions assumes
  two-sided purity and exact canonical dimension, neither of which follows
  from the one-sided campaign hypothesis.
- Miyachi's embedding-cogenerator and injective-hull criteria reformulate the
  desired upper projective-dimension bound but do not prove it from purity.
