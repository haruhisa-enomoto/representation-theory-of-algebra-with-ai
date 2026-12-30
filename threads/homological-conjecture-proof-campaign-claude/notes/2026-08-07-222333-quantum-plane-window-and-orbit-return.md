# Quantum-plane windows in closed form; the orbit-return principle; normality lemma

Date: 2026-08-07T22:23:33+09:00
Agent: claude

Test of the transporter/f-machinery on the smallest bounded aperiodic
chain family: the quantum plane `Λ_q = k<x,y>/(x², y², yx - qxy)`,
`q` of infinite order.  `dim Λ_q = 4`, local self-injective, NOT
symmetric (symmetric ⟺ `q = 1`).  Family `M_λ = Λ_q/u_λΛ_q`,
`u_λ = x - λy`, `λ ≠ 0`.

## Complete Tate window by hand (proved/agent)

- `u_λ·(x - λ'y) = -(qλ + λ')xy`, so `ann_r(u_λ) = u_{-qλ}Λ` and
  `Ω M_λ ≅ M_{(-q)λ}`: the chain is the `(-q)`-orbit in the parameter
  line — bounded (all syzygies dim 2) and aperiodic.
- Transporter computation for `M_α -> M_β` (`w = s + tx + vy + rxy`,
  `w·u_α = s·u_α + (vq - tα)xy`): the transporter is `rad Λ` for
  `α ≠ β`; `ann_l(u_α)` has degree-1 line `x + (α/q)y`; `u_βΛ` has
  degree-1 line `x - βy`.  The two lines coincide iff `α = -qβ`.  Hence

```text
\underline{Hom}(M_α, M_β) ≠ 0  ⟺  α = -qβ  (then dim 1);
\underline{End}(M_λ) = k·id.
```

- Therefore `\widehat{Ext}^i(M_λ, M_λ) = \underline{Hom}(M_{(-q)^iλ}, M_λ)`
  is nonzero iff `(-q)^{i-1} = 1` iff `i = 1`, besides `i = 0`:

```text
window of M_λ  =  {0, 1}   (both dim 1);   ed(M_λ) = 1.
```

  In particular untwisted Tate degree `-1` VANISHES here — legal because
  `Λ_q` is not symmetric (Serre/AR duality is ν-twisted; the dual class
  sits in the twisted slot).  A one-sided window `{0, 1}` exists over
  non-symmetric self-injective algebras; the `(W)`-window `{-1, 0}`
  question is genuinely symmetry-specific.  (Exact ν-parameter
  bookkeeping is convention-sensitive and deliberately not recorded as
  proved; nothing below uses it.)

This is the first COMPLETE closed-form Tate computation of a bounded
aperiodic family in the campaign, and it validates the machinery: an
earlier slip ("all cross-maps stably vanish") was self-corrected by the
transporter criterion, which detects nonvanishing exactly at the
syzygy-parameter coincidence.

## Orbit-return principle (proved for parameter families of this shape)

For cyclic twist-chains whose steps move a parameter along an orbit,
nonvanishing of `\widehat{Ext}^i(M, M)` is EXACTLY an orbit-return
event: the degree-`i` chain line must hit the φ/ann-partner line of the
base.  Window degrees = orbit returns.  Consequences:

- Over `Λ_q` the return at `i = 1` is forced: the ann-partner of
  `u^{(i)}` is one orbit-step along the chain.
- Rank-one rigidity of symmetry: within this model class, symmetry
  forces `q = 1`, which makes the orbit 2-periodic, hence `M` periodic,
  hence `Ext^{2j} ≠ 0` — full windows are impossible.  Liu--Schulz evade
  this only by hiding the quantum pair `x, y` inside a THREE-generator
  symmetric algebra (the `z`-generator carries the compensating twist);
  their return is at `i = 1` (`ed = 1`).
- Sharpened form of `(W')`-cyclic, now with a mechanism: over a
  symmetric local algebra, every bounded cyclic chain returns at some
  `i >= 1`, because the symmetrizing form couples the chain twist to its
  inverse (as `z` does in Liu--Schulz).  True in every known case
  (commutative: periodic; Liu--Schulz: `i = 1`; rank-one models:
  excluded outright).

## Normality lemma (proved/agent, QF-general)

If `Λ` is local self-injective and `Λu = uΛ` (`u` normal), then
`Ext^1(Λ/uΛ, Λ/uΛ) ≠ 0`.  Proof: `f(0) = dim(Λu ∩ uΛ) = m`; the socle
of `Λ` is one-dimensional and lies in every nonzero one-sided ideal, so
`f(1) = dim(Λu' ∩ uΛ) >= 1`; the f-formula gives
`dim Ext^1 = f(1) + f(0) - m >= 1`.  ∎

So any full-window (or `ed = 0`) cyclic counterexample has `u`
non-normal at EVERY chain step — the chain lives strictly off the
two-sided locus, matching the profile bound `a <= m - 1`.

## Canonical implications

- Ledger: round 20; machinery validated on `Λ_q` with a complete
  closed-form window; normality lemma added to the exclusion arsenal;
  the `d <= 8` stratum should be organized by orbit-return (parameter
  geometry), not raw structure constants.
