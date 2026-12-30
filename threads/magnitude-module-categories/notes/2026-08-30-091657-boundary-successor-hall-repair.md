# Projective--injective successors repair the exceptional boundary graph

Date: 2026-08-30T09:16:57+09:00
Agent: Codex (GPT-5.6)

## Scope

Continue after Claims 37--39 in the terminal category of Claim 30.  The
endpoint-only Hall graph fails, while expanding an exceptional endpoint
through its support mesh works in every current diagnostic but has no general
one-step proof.  This note gives a different repair.  It uses only classical
almost-split sequences at projectives and their duals.  The local labels are
proved to be one-arm labels; only the global Hall condition remains open.

## 1. A simple presentation with two indecomposable projectives

The following lemma is the local step extracted from the proof of
Martínez-Villa's Proposition 14.

**Lemma.**  Suppose that a simple module `S` has a minimal projective
presentation

```text
0 -> P -> Q -> S -> 0                                      (1)
```

with `P` and `Q` indecomposable projectives.  Then the almost-split sequence
ending at `S` has indecomposable middle term.  In the campaign notation,
`alpha(S)=1`.

Indeed, dualizing `(1)` gives the beginning of the minimal injective
copresentation

```text
0 -> DTr S -> D(P*) -> D(Q*).
```

Map the almost-split sequence

```text
0 -> DTr S -> E -> S -> 0
```

to this copresentation by the identity on `DTr S`.  The induced map
`S->D(Q*)` is nonzero: if it vanished, the map from `E` would factor through
`DTr S` and split the almost-split sequence.  Since `S` is simple, this map
is a monomorphism.  The map `E->D(P*)` is consequently a monomorphism as
well.  The module `D(P*)` is an indecomposable injective and therefore has
simple essential socle; every nonzero submodule of it is indecomposable.
Hence `E` is indecomposable.

This is precisely the local argument on printed pages 1145--1146 of:

Roberto Martínez-Villa, *Almost projective modules and almost split
sequences with indecomposable middle term*, Communications in Algebra 8
(1980), 1123--1150, DOI `10.1080/00927878008822512`.

The lemma has two immediate consequences.

1. If `P->Q` is irreducible between indecomposable projectives, then
   `coker(P->Q)` is a one-arm label.  The cokernel is indecomposable.  If it
   is nonsimple, Claim 31 applies; if it is simple, `(1)` applies.
2. Dually, if `J->I` is irreducible between indecomposable injectives, then
   `tau^(-1)ker(J->I)` is a one-arm label.

No terminal hypothesis is needed for these two conclusions.

## 2. The successor-augmented Hall graph

Return to the terminal representation-finite category.  Let `A_1` be the set
of nonprojective indecomposables `X` with `alpha(X)=1`.  A finite
arrow-translation orbit has an initial boundary arrow starting at an
indecomposable injective `I` and a terminal boundary arrow ending at an
indecomposable projective `P`.

Retain an endpoint candidate of Claim 38 when it is a one-arm label.  Only
when that endpoint is exceptional, replace it as follows.

- At the projective end, add `coker(P->Q)` for every irreducible arrow
  `P->Q` between projectives.  Also add `tau^(-1)P` when
  `alpha(tau^(-1)P)=1`.
- At the injective end, add `tau^(-1)ker(J->I)` for every irreducible arrow
  `J->I` between injectives.  Also add `I` when `alpha(I)=1`.

All added objects belong to `A_1`: the successor and predecessor labels do
so by Section 1, and the two terminal candidates do so by their displayed
hypotheses.  The replacement set on each side is nonempty.  At an exceptional
projective endpoint, `rad P` is indecomposable and the standard almost-split
sequence starting at `P` is

```text
0 -> P -> Q_P direct_sum tau^(-1)(rad P) -> tau^(-1)P -> 0.    (4)
```

The projective summands of `Q_P` are exactly the projective successors.  If
there is no such summand, `(4)` makes `tau^(-1)P` a one-arm label; otherwise
the successor labels give the nonempty replacement.  The dual argument
applies at the injective end.  Leave the neighborhood of every three-arm
demand exactly as in Claim 38, using the normalized one-arm labels on its
incoming and translated outgoing arms.

Call the resulting bipartite graph `G_succ`.  If `G_succ` has a matching
saturating its left side, its distinct right vertices give

```text
ell+E_3 <= E_1.                                           (2)
```

Thus `(2)` proves the terminal magnitude inequality by Claim 30.  This is a
strictly better sufficient graph than the endpoint-only graph: it changes no
three-arm neighborhood and resolves Claim 39's isolated boundary demand.

In the six-point obstruction of Claim 39, the bad orbit had no endpoint
candidate.  Its successor neighborhood contains the two one-arm modules

```text
(1,1,1,1,0,0),                 (0,1,1,1,0,0),             (3)
```

coming respectively from the injective and projective terminal mechanisms.
The matching size rises from eight to nine.

## 3. Exact finite diagnostic

The standalone verifier is

[`verify_boundary_successor_hall_diagnostics.py`](../../../experiments/magnitude-module-categories/verify_boundary_successor_hall_diagnostics.py).

Run from the repository root:

```text
uv run python experiments/magnitude-module-categories/verify_boundary_successor_hall_diagnostics.py \
  --output data/magnitude-module-categories/boundary-successor-hall-diagnostics.json
```

Over `GF(2)`, using right modules, left-to-right path composition, and
uncapped QPA knitting, it exhausts:

- all 29 positive-definite incidence algebras of connected unlabelled
  five-point posets;
- all 102 such six-point incidence algebras;
- every terminal rejection state of those algebras, 131 states in total;
- the boundary-normalization counterexample of Claim 37; and
- the exceptional endpoint-only Hall obstruction of Claim 39.

There are no successor-Hall failures in these 133 states.  In all 131
incidence states, every Hall subset containing a three-arm demand has slack
at least one.  The local projective-successor and injective-predecessor label
checks have no violations.

Both sides are genuinely needed.  The projective-only successor graph fails
in the six-point incidence algebra with Hasse arrows

```text
0->4, 0->5, 1->2, 1->3, 2->4, 3->4,                      (5)
```

while its injective-only dual fails in the census algebra with Hasse arrows

```text
0->2, 0->3, 0->5, 1->5, 2->4, 3->4.                     (6)
```

More strongly, each one-sided graph fails in seven census states, and both
fail in state `incidence_6_90_0`, the incidence algebra with Hasse arrows

```text
0->1, 0->2, 1->3, 1->4, 2->3, 3->5, 4->5.               (7)
```

Their two-sided union has a saturating matching in every case. Consequently
a proof may not discard either boundary colour.

The machine-readable result is

`boundary-successor-hall-diagnostics.json`,
with the human-readable summary in
[`boundary-successor-hall-diagnostics.md`](../../../results/magnitude-module-categories/boundary-successor-hall-diagnostics.md).

## 4. Remaining theorem

The local normalization problem is now removed from this route: every added
successor label is proved to lie in `A_1`.  What is not proved is that
`G_succ` always satisfies Hall.  The remaining cover-free target is therefore
the following exact statement.

> Every subset of finite arrow-orbit and three-arm demands in `G_succ` has
> at least as many successor labels; if the subset contains a three-arm
> demand, it has at least one extra label.

The weak part gives `(2)`.  The strict mixed part would also force positive
terminal surplus whenever `E_3>0`.  The finite incidence evidence supports
both statements, but it is not a proof.

## Canonical implications

- Record the simple-presentation lemma and the projective/injective
  successor labels as Claim 40.
- Replace the unresolved one-step support lemma as the leading boundary
  normalization route by the successor-augmented Hall condition.
- Record the exact 133-state regression and the failure of either one-sided
  successor graph as Claim 41.
- Keep universal and strict mixed Hall for `G_succ` open.
