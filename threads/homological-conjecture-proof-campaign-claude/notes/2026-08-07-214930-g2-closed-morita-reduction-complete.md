# G2 closed: the Morita-stratum reduction to (W) is complete

Date: 2026-08-07T21:49:30+09:00
Agent: claude

Setting as in the Tate-window note: `A` a Morita algebra with QF-3
idempotent `e`, corner `B' = eAe` self-injective with Nakayama
automorphism `ν`, `M' = Ae`.

## Lemma (G2; proved/agent)

`D(Ae) ≅ (eA)` twisted by `ν` as `(B', A)`-bimodules; consequently, in
the round-8 collapse, `Hom_A(D(Ae), A)` is the Nakayama-twisted `Ae`, so
under `(H1)`:

```text
Ext_A^i(D(A), A) ≅ Ext_{B'}^i(M', ν^{±1}M')   (i >= 1),
```

with a fixed twist direction to be used consistently.

Proof.  Tensor-hom duality gives `D(Ae) ≅ Hom_{B'}(Ae, D(B'))`
unconditionally, and `D(B') ≅ B'` twisted by `ν` since `B'` is
self-injective.  So it remains to identify `Hom_{B'}(Ae, B')` with `eA`.
The pairing `eA × Ae -> B'`, `(ex, ye) ↦ exye`, induces a natural
bimodule map `Φ : eA -> Hom_{B'}(Ae, B')`.  `Φ` is injective whenever
`domdim A >= 1`: if `ex·Ae = 0` then `ex` annihilates the faithful left
module `Ae`, so `ex = 0`.  For dimensions: on the Morita stratum
`Ae ≅ M` and `eA ≅ Hom_B(M, B)`, and `B` self-injective gives
`Hom_B(M, B) ≅ Hom_B(M, D(B))`-twisted `≅ D(M)`-twisted, so
`dim eA = dim M = dim Hom_{B'}(Ae, B')` (the last by
`Hom_{B'}(Ae, B') ≅ Hom_{B'}(Ae, D(B'))`-twisted `≅ D(Ae)`-twisted).
An injective map between spaces of equal finite dimension is an
isomorphism.  ∎

## Consequence

With G2 closed, round 8 is unconditional: on the entire Morita stratum
(`pd_B D(B) = 0`), `GBC(A)` is equivalent to the Tate-window statement

```text
(W): no self-injective algebra has a nonprojective module N with
     stable self-Ext concentrated in Tate degrees {-1, 0},
```

using twisted Serre duality to convert the `ν`-twisted `(H2)` into the
negative half of the window.  Consistency check performed: the two
surviving degrees are exactly the stable identity (`degree 0`) and the
Auslander--Reiten class (`degree -1` after `τ = νΩ²` normalization,
Serre-dual to the identity), so `(W)` cannot be disposed of by
AR-formalities alone — it asserts precisely that a nonprojective `N`
must carry stable cohomology beyond its identity and its AR-class.

Campaign state: `GBC_all = (W) + wall 2` exactly, with stratum 2 vacuous.

## Concurrent-session note

The codex campaign is actively working the Keller thread in this same
repository right now (uncommitted notes and ledger edits, Agent: codex).
The Keller route is therefore excluded from this campaign's pivot
options by the independence rules, and this session's commits remain
scoped to this thread's paths only.

## Canonical implications

- Ledger: G2 closed; Morita-stratum reduction to `(W)` is now
  `proved/agent` end to end.
