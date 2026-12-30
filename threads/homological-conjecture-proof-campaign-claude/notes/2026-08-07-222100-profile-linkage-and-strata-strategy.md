# Profile linkage under the symmetric form; exclusion by dimension strata

Date: 2026-08-07T22:21:00+09:00
Agent: claude

Continuation of the f-function note.  `Λ` symmetric local, full cyclic
chain, hypothetical full-window module `M` with profile `(a, c)`.

## Linkage computation (proved/agent)

Over symmetric `Λ` the orthogonality `(Λu^{(i)})^⊥ = u^{(i+1)}Λ`
(symmetry-dependent) and `(uΛ)^⊥ = Λu^{(-1)}` (Frobenius-general) give

```text
f_M(i) = d - dim(u^{(i+1)}Λ + Λu^{(-1)})
       = 2m - d + h(i+1)  (i even),   h(i+1)  (i odd),
```

with `h(j) = dim(u^{(j)}Λ ∩ Λu^{(-1)})` an f-value of the shift module
`Ω^j M`.  Every shift has the same window, hence its own alternating
profile; substituting yields the complete linkage: all even shifts share
`a`, all odd shifts have `a' = a + d - 2m`, one common `c`, with
feasibility `max(1, 2m-d+1) <= a <= m-1`.  Also proved en route: over
any Frobenius algebra `dim Λt = dim tΛ` for every element, and the
f-formula itself is QF-general.

## Negative conclusion (durable)

The linked system is internally consistent for every `d, m, a, c` in
range: the symmetric form alone — even combined with the full f-function
machinery across all shifts — cannot exclude the counterexample profile.
This extends the round-12 invisibility theorem: φ-duality is formal for
this problem.  The exclusion must come from the multiplication table of
`Λ` (which ideal chains are realizable), not from dimension bookkeeping.

## New strategy: exclusion by dimension strata

For fixed `d = dim Λ`, the pairs `(Λ, u)` — symmetric local algebra
structure constants plus chain element realizing a full-window profile —
form a constructible set (finitely many polynomial conditions: symmetry
of the form, associativity, `ann_r`-chain ranks, the alternating
f-ranks).  Emptiness for a given `d` is decidable in principle
(Groebner/quantifier elimination) and would prove: no symmetric local
algebra of dimension `<= d` carries a cyclic full-window module — a new
verified stratum of `(W')` per `d`.  First stratum: `d <= 8` (the
Liu--Schulz dimension, where `ed = 1` shows the profile is nearly
realized).  This is the campaign's first strategy that is both complete
in principle for each stratum and strictly beyond known results.

## Canonical implications

- Ledger: duality-based routes are closed at every level; the active
  program is profile-exclusion by dimension strata plus the corner wall.
