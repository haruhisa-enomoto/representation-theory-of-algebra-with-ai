# Thread: odd Ext multiplicities for Auslander--Gorenstein Nakayama algebras

Status: resolved (literature; campaign-ineligible)
Active mode: closed directed investigation (strand of `terminal-ideas-campaign`)
Last updated: 2026-08-05T14:30:18+09:00 by codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: [ACTIVE.md](ACTIVE.md)

## Owner direction

This was a dedicated strand of the owner-authorized
[`terminal-ideas-campaign`](../terminal-ideas-campaign/LEDGER.md). Prove the
odd-Ext conjecture posed by Klász--Kleinau--Marczinzik in
arXiv:2604.02146v1, using the terminal-term method of arXiv:2608.03856v1 or
a materially analogous idea.

## Exact target

Let `A` be an Auslander--Gorenstein Nakayama algebra over a field `K`. Prove
that

```text
dim_K Ext_A^i(S,A) <= 1
```

for every simple right `A`-module `S` and every odd integer `i>=1`.

This is the conjecture at arXiv:2604.02146v1, TeX lines 1516--1527. The paper
works with finite-dimensional quiver algebras over a field and finitely
generated right modules (lines 224--230 and 354--355).

## Conventions

- Reduce componentwise to a connected basic split Nakayama algebra. Its
  indecomposable modules are uniserial and its simples are one-dimensional.
- For a simple `S`, `I(S)` is its indecomposable injective envelope.
- `I^r(M)` is the degree-`r` term in a minimal injective coresolution of `M`.
- For a connected cyclic Nakayama algebra, use the integer interval notation,
  Kupisch map `f(j)=j+c_j`, and co-Kupisch map `g(j)=j-d_j` from
  arXiv:2604.02146v1, TeX lines 748--793.

## Current theory map

Minimality gives

```text
Ext_A^i(S,A) ~= Hom_A(S,I^i(A)).
```

Since `A` is the direct sum of its indecomposable projectives and an
injective term in the coresolution of an indecomposable Nakayama module is
indecomposable, the desired dimension bound is equivalent to:

```text
for odd i, I(S) occurs in I^i(P) for at most one indecomposable
projective P.
```

The initial route proposed using the terminal-term characterization for global
uniqueness: because `A` is Auslander--Gorenstein, the inverse
Auslander--Reiten assignment sends each indecomposable projective bijectively
to the terminal injective in its finite minimal coresolution.

The proposed remaining local lemma was a Nakayama tail-coalescence statement:

```text
if I^i(P) ~= I^i(Q) for an odd i and indecomposable projectives P,Q
of finite injective dimension, then the two coresolutions have the
same terminal injective (in fact, the same tail from degree i).
```

The full tail lemma was stronger than necessary. A direct proof instead uses
the Auslander--Gorenstein inequality `id P(U)<=id U` and injectivity of the
odd coresolution-label map. More importantly, a current-literature check found
that Dawei Shen had already proved a stronger Artin-algebra statement in
arXiv:2607.17497v1, submitted on 2026-07-20, before this strand began.

## Durable claims

See [CLAIMS.md](CLAIMS.md). Claim 1 is `proved/literature`; the linked note also
contains an independently audited direct proof in the original split
quiver-algebra scope.

## Resolution

- Literature proof: Shen, arXiv:2607.17497v1, TeX lines 1349--1458.
- Exact source match and direct alternative proof:
  [2026-08-05-143018](notes/2026-08-05-143018-literature-resolution-and-direct-proof.md).
- Campaign consequence: this result cannot complete the campaign because it
  was no longer open when selected.

## Corrections and durable obstructions

The conjecture is not merely the assertion that the terminal Ext group at an
odd grade is one-dimensional. Nonzero odd Ext can occur above an even grade,
so the proof must control every odd coresolution layer.

The initial literature screen missed arXiv:2607.17497v1. Future strand
selection must search the exact conjecture statement as well as the original
source title before treating a recent conjecture as open.
