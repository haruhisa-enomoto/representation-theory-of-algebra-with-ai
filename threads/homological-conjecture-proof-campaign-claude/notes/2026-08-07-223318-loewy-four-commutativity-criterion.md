# Loewy-length-4 commutativity criterion; the alternating-form modulus at d = 8

Date: 2026-08-07T22:33:18+09:00
Agent: claude

Setting: `Λ` symmetric local, `Λ/rad = k`, form `φ`, `L` = Loewy
length, `V = rad/rad²` with lifted basis generating `Λ`.  Throughout,
`T(v,w,z) := φ(vwz)` — the triple form on `V` (well defined: changing
lifts by `rad²` shifts `vwz` by `rad⁴`-terms plus `rad²·rad²`-terms,
and for `L = 4` these have `φ = 0`).  In ANY symmetric algebra `T` is
CYCLIC: `T(v,w,z) = T(w,z,v)`.

## Theorem C (proved/agent, any characteristic): `L = 4`, `dim V = 2` forces commutative

For `dim V = 2`, cyclic trilinear forms are automatically fully
symmetric: the cyclic orbits on length-3 words in two letters
(`xxx; yyy; xxy,xyx,yxx; yyx,yxy,xyy`) coincide with the `S₃`-orbits,
because every such word repeats a letter.  (Pure word combinatorics —
no averaging, so no characteristic hypothesis.)

Hence `φ(z[v,w]) = T(z,v,w) - T(z,w,v) = 0` for all `z ∈ V`, and
`φ(rad²·[v,w]) ⊆ φ(rad⁴) = 0`, so `[v,w] ∈ (rad)^⊥ = rad³ = soc`
(dimension count: `dim (rad)^⊥ = d - dim rad = 1` and `soc ⊆ (rad)^⊥`).
Finally `φ([v,w]) = φ(vw) - φ(wv) = 0` kills the socle component
(`φ(soc) ≠ 0` as in the round-21 note).  So the generators commute;
commutators `[V, rad²] ⊆ soc` die the same way, `rad²·rad² = 0`, and
`Λ` is commutative.  ∎

In particular the profile `(1,2,2,1)` (`d = 6`) admits NO
noncommutative symmetric algebra: `d = 6`, Loewy length 4 is closed.

## Theorem D (proved/agent, any characteristic): `L = 4`, thin middle forces commutative

If `L = 4` and `dim rad²/rad³ = 1` (profiles `(1,n,1,1)`, any `n`),
write `rad² = kw + soc`, `vv' ≡ β(v,v')w mod soc`, `λ(z) := φ(zw) ≠ 0`.
Then `T(z,v,v') = λ(z)β(v,v')` (the socle part of `vv'` contributes
`φ(z·soc) = 0`).  Cyclicity `λ(z)β(v,v') = λ(v)β(v',z) = λ(v')β(z,v)`
forces `β(V, ker λ) = β(ker λ, V) = 0`, hence `β = c·λ⊗λ`, which is
SYMMETRIC.  The Theorem-C ending then gives commutativity.  ∎

## Criterion and moduli (proved/agent)

For `L = 4` the argument shows: `Λ` commutative ⟺ `T` symmetric — the
entire noncommutativity of a Loewy-length-4 symmetric local algebra is
the non-symmetric part of its cyclic triple form.  Moduli count for
`dim V = n` (char `k` not 3, so that `ℤ/3`-averaging applies):

```text
dim {cyclic trilinear} = (n³ + 2n)/3,   dim Sym³(V*) = C(n+2,3):
n = 2:  4 = 4    -> always symmetric (Theorem C; holds in ALL char)
n = 3:  11 = 10 + 1  -> cyclic = Sym³ ⊕ Λ³V*
```

So for `n = 3` (profile `(1,3,3,1)`, `d = 8`) the noncommutative
modulus is a single ALTERNATING 3-form `ω ∈ Λ³V*`: noncommutative
symmetric local algebras with this profile are exactly the pairs
`(S, ω)`, `ω ≠ 0` — the quantum-type family, containing Liu--Schulz
(`ω` is the `(q-1)`-direction).  This explains structurally why `d = 8`
is the first dimension carrying the boundary phenomenon: it is the
first `L = 4` layer profile whose generator space supports an
alternating 3-form.

## State of the `d <= 8` program after rounds 21--22

Closed unconditionally: all `L <= 3`; all commutative; all `L = 4` with
`dim V = 2` or thin middle — in particular every profile of `d <= 6`
except possibly `(1,2,1,1,1)` (`L = 5`; realizability by a
noncommutative symmetric algebra is doubtful and is the next check).
Remaining at `d = 7`: `(1,3,2,1)` (rank-2 middle: try the Theorem-D
factorization with two functionals), `(1,2,2,1,1)` (`L = 5`: the
obstruction moves to the cyclic QUADRUPLE form, where `xxyy ≠ xyxy`
cyclically — the quantum-plane degeneration parameter).  Remaining at
`d = 8`: `(1,4,2,1)`, `(1,3,3,1)` = the `(S, ω)`-family (finite
`GL₃`-classification), and `L >= 5` thin profiles with `dim V = 2`.

## Canonical implications

- Ledger: round 22; Loewy-4 commutativity criterion established; the
  noncommutative frontier of the stratum program is now two explicit
  moduli (the `Λ³` form at `L = 4`, the `xxyy - xyxy` quartic parameter
  at `L = 5`), both quantum-degeneration directions.
