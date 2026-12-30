# Stratum closed: Loewy length <= 3 and all commutative cases

Date: 2026-08-07T22:27:09+09:00
Agent: claude

Two hand proofs that close the first stratum of the profile-exclusion
program in ALL dimensions (not just `d <= 8`).  Base field `k`, local
algebras with `Λ/rad Λ = k`.

## Lemma A (proved/agent): symmetric local with `rad³ = 0` is commutative

Let `Λ` be symmetric local with form `φ` and `rad³ Λ = 0`.  Then
`rad·rad² = 0 = rad²·rad`, so `rad² ⊆ soc Λ`, which is one-dimensional,
say `= ks`, and `φ(s) ≠ 0` (else the ideal `ks` lies in `ker φ`,
contradicting nondegeneracy, since `s·rad = 0` makes `φ(sΛ) = kφ(s)`).
For `a, b ∈ rad`: `ab = αs`, `ba = βs` with `αφ(s) = φ(ab) = φ(ba) =
βφ(s)`, so `ab = ba`.  General elements differ from their rad-parts by
central scalars.  ∎

(Loewy length 2 gives `k[x]/x²`; length 1 gives `k`.)

## Lemma B (proved/agent, folklore-style): cyclic modules over commutative local artinian rings are never rigid

Let `Λ` be commutative local artinian, `0 ≠ u ∈ rad Λ`,
`M = Λ/(u) ≠ 0`.  Then `Ext^1_Λ(M, M) ≠ 0`.

Proof.  Apply `Hom(-, M)` to `0 → (u) → Λ → M → 0`:
`Ext^1(M,M) ≅ Hom((u), M) / im(Hom(Λ, M))`.  The image is ZERO: a map
`Λ → M` is `t·(-)`, and its restriction sends `u ↦ tu + (u) = 0`
because `tu ∈ (u)` by commutativity.  And `Hom((u), M) ≠ 0`: `(u)` is
cyclic, so `(u)/(u)rad ≅ k`, and composing `(u) ↠ k ≅ ks ⊆ soc M`
(any `0 ≠ s ∈ soc M`) is a nonzero homomorphism.  ∎

Note self-injectivity is NOT needed, and no chain/principality of the
annihilator is needed — this strictly strengthens the normality-lemma
route for the commutative case.  The proof also isolates exactly where
noncommutativity is the obstruction: for noncommutative `Λ`, `tu ∉ uΛ`
in general, so the restriction map is nonzero and can kill `Ext^1`.

## Stratum closure (durable)

Combining A + B: over ANY symmetric local algebra of Loewy length
`<= 3`, and over ANY commutative Frobenius local algebra of any
dimension, no cyclic module is rigid — in particular no cyclic
full-window `(W)`-counterexample and no cyclic bounded `ed = 0` module
`(W')` exists there.  This is the campaign's first unconditional
exclusion theorem covering an infinite family of algebras, strictly
beyond Schulz's periodic exclusion (which needs periodicity) and beyond
the `q = 1` rank-one orbit argument of the round-20 note.

## Reduced remaining list for `d <= 8`

A noncommutative symmetric local algebra needs Loewy length `>= 4` and
`rad/rad²` of dimension `>= 2` (one generator forces `k[x]`-quotient,
commutative).  With the palindromy-type bound
`dim rad^{L-i} <= d - dim rad^i` and `dim soc = 1`, the possible Loewy
layer profiles with `d <= 8` are:

```text
d = 6: (1,2,2,1)
d = 7: (1,3,2,1), (1,2,2,1,1)
d = 8: (1,3,3,1), (1,2,2,2,1), (1,2,2,1,1,1), (1,4,2,1), (1,3,2,1,1), (1,2,3,1,1)*
```

(*subject to the same rank inequalities; the exact d = 8 sublist to be
re-derived when attacked.)  Each profile is a finite-dimensional
classification-plus-transporter computation; the known realizations at
`d = 8` are the quaternion group algebra (char 2) and the Liu--Schulz
family, both with returns at `i <= 2`.  Next session: close `d = 6, 7`
by hand (profile `(1,2,2,1)` via the cyclic triple-product form
`T(v,w,z) = φ(vwz)` on the 2-dimensional generator space).

## Canonical implications

- Ledger: round 21; first infinite-family stratum of `(W')` closed;
  remaining `d <= 8` work is noncommutative Loewy length `>= 4` only.
