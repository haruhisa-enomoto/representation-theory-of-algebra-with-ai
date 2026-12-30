# Theorem E: Loewy length 4 with middle layer <= 2 forces commutative

Date: 2026-08-07T22:37:31+09:00
Agent: claude

`Λ` symmetric local, `Λ/rad = k`, `rad⁴ = 0`, `n = dim V`
(`V = rad/rad²`), `T(v,w,z) = φ(vwz)` the cyclic triple form.

## Theorem E (proved/agent, any characteristic, any n)

If `dim rad²/rad³ <= 2`, then `Λ` is commutative.

Proof.  (1) Kernel descent.  The first-slot map `z ↦ T(z,·,·)`
factors through pairing with `μ: V⊗V → rad²/rad³`, so its kernel `W₀`
has `dim W₀ >= n - 2`.  By cyclicity, `z ∈ W₀` kills EVERY slot
(`T(v,z,w) = T(z,w,v) = 0`, `T(v,w,z) = T(z,v,w) = 0`), so `T`
descends to a cyclic form on `V̄ = V/W₀` with `dim V̄ <= 2`.

(2) On a space of dimension `<= 2`, cyclic trilinear forms are fully
symmetric (round-22 word-orbit argument, characteristic-free).  Hence
`T` is symmetric on `V`.

(3) Commutators die by nondegeneracy of `(a,b) ↦ φ(ab)`: for
`v, w ∈ V`-lifts, `[v,w]` is orthogonal to `1` (symmetry of `φ`), to
`rad`-lifts (symmetry of `T`; and `φ(rad²·[v,w]) ⊆ φ(rad⁴) = 0`), so
`[v,w] = 0`.  Likewise `[V, rad²] ⊥ Λ` (degree and symmetry) gives
`[V, rad²] = 0`, and `[rad², rad²] ⊆ rad⁴ = 0`.  Generators commute,
so `Λ` is commutative.  ∎

This subsumes Theorems C and D.  Profiles closed now include
`(1,3,2,1)` (`d = 7`) and `(1,4,2,1)` (`d = 8`).

## Consequence for the stratum program

For Loewy length 4 and `d <= 8` the ONLY profile that can carry a
noncommutative symmetric local algebra is `(1,3,3,1)` at `d = 8` — the
`(S, ω)`-family with alternating modulus `ω ∈ Λ³V*` (round 22),
containing Liu--Schulz and the char-2 quaternion algebra.  Every
noncommutative symmetric local algebra of dimension `<= 7` has Loewy
length `>= 5` and `dim rad/rad² = 2` — wait: `L >= 5` with `n >= 3`
needs `d >= 1+3+1+1+1 = 7`: profile `(1,3,1,1,1)` (`d = 7`) remains
too.  Exact remaining list for `d <= 7`:
`(1,2,1,1,1)` (`d = 6`), `(1,2,2,1,1)`, `(1,2,1,1,1,1)`,
`(1,3,1,1,1)` (`d = 7`) — all Loewy length `>= 5`; plus at `d = 8` the
`(1,3,3,1)` family and the `L >= 5` profiles.  Everything else of
`d <= 8` is commutative, where cyclic modules are never rigid
(round 21, Lemma B): those strata carry no `(W')`-counterexample.

Open question now precise: extend kernel descent past `rad⁴ = 0` — the
`L = 5` obstruction is the cyclic quadruple form, where the word
argument fails exactly at `xxyy` vs `xyxy` (the quantum-plane
parameter).  A bound "cyclic quartic symmetric modulo the image of
`μ`-degeneracies" would close the thin `L = 5` list.

## Canonical implications

- Ledger: round 23; Loewy-4 case finished below the `(1,3,3,1)` wall;
  the noncommutative frontier at `d <= 8` is one `L = 4` family plus a
  short `L >= 5` list.
