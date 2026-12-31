# Campaign strand: pure injective lattice distributivity

Status: conjecture resolved (proved/agent); theory-development follow-up dormant (legacy results updated 2026-12-31)

The owner authorized the full-resolution umbrella campaign to pivot among any
conjectures and asked that substantial targets be separated into threads. The
parent campaign contract [`terminal-ideas-campaign/CAMPAIGN.md`](../terminal-ideas-campaign/CAMPAIGN.md) is completed.

## Theory-development program (2026-08-05)

After the conjecture was proved and audited, the owner judged the single
result too small for a paper and authorized autonomous theory development
around it in this thread: new conjectures, guesses, proofs, and computations
are all in scope. Approved territory: purity of minimal injective
coresolutions for incidence algebras of lattices and posets, including
per-degree purity, one-sided versus two-sided purity, classification
problems, and supporting exact computations. Exclusion: the
Gottesman--Klász--Kleinau--Marczinzik question for arbitrary
finite-dimensional algebras is the standing target of
[`pure-coresolution-auslander-regularity`](../pure-coresolution-auslander-regularity/LEDGER.md)
and is not pursued here as a target, though poset-level results may inform
it.

## Exact target

Let `L` be a finite lattice, let `K` be a field, and let `A = KL` be its
incidence algebra. Prove or refute:

```text
if A has a pure minimal injective coresolution, then L is distributive.
```

This is the conjecture of Gottesman--Klász--Kleinau--Marczinzik in
arXiv:2511.03385v2, TeX lines 473--477. Their definition of a pure minimal
injective coresolution is the one at lines 338--346.

## Scope and resolution standard

- Literature discovery, proof development, exact finite computation, and a
  certified counterexample search are authorized within the umbrella.
- A proof must cover every finite lattice and every field allowed by the
  source statement. A narrower lattice class is progress, not completion.
- A refutation requires an explicit lattice, exact incidence-algebra data, and
  a checkable verification of purity and nondistributivity.
- The broader question at source lines 468--471, asking the same implication
  for arbitrary finite-dimensional algebras of finite global dimension, may
  be used as a route but is not required for this strand.
- The strand may use the terminal-coverage criterion owned by
  `bounded-poset-coxeter-converse:1` and the lattice argument in
  arXiv:2608.03856v1.

## Resolution

Claim 2 proves the target over every field. Its maximal-outside-filter
construction gives an injective summand in `I^1`, and the forbidden diamond or
pentagon gives a submodule of that summand with grade at least two. This
contradicts the source definition of purity.

Proof record:
[2026-08-05-161327](notes/2026-08-05-161327-maximal-outside-filter-proof.md).
