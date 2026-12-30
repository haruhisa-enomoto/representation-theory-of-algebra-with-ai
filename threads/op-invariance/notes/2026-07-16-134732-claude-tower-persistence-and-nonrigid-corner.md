Date: 2026-07-16T13:47:32+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Tower persistence, and the exact profile of the non-rigid corner

## Persistence lemma (proved)

In the base-case configuration, iterate Zwara's Lemma 3.4(ii): given the
tower stage `Y_n` (with `Y_1 = Y`) and `delta_n := [., Y_n] - n [., T_Y]`,
each nonsplit extension `0 -> Y -> Y_(n+1) -> Y_n -> 0` chosen by the
lemma has defect `delta_(xi_n) <= delta`, whence

    delta_(n+1) = delta_n + delta - delta_(xi_n) >= delta_n >= delta.

So the driving positivity `delta_n(Y) >= delta(Y) >= 1` never dies: the
tower of nonsplit extensions continues indefinitely, with exact
`E`-equality `[X, Y_n] = n [X, T_Y]` (`X in E`) at every stage and
`T_Y^n <=_Hom Y_n` throughout.  Representation-finiteness forces the
`Y_n` (dimension vectors `n . dvec Y`) to decompose into boundedly many
indecomposable types with growing multiplicities — the tower is an
infinite family of `delta`-bounded nonsplit configurations inside a
finite category, which is where the collision with the package must be
extracted (the tower's summand arithmetic against unimodularity of
`H_EE`).

## The corner's exact profile

A violation escaping every proved sector must simultaneously satisfy:
`Ext^1(Y, Y) != 0` (non-rigid: `2026-07-16-134420`), stable maps
`Y -> tau Y` (equivalently), defect support mapping stably into `tau Y`
and receiving stably from an `add E`-kernel; and the ambient algebra
must be outside the representation-directed class.  The orienting
example `k[x]/x^2` (its simple is exactly such a non-rigid module) shows
the corner is inhabited BUT there the package always breaks at
unimodularity/integrality instead (`H_EE = [2]`, half-integral trace) —
consistent with the conjecture that periodic/non-rigid Hom-columns force
even principal minors or non-integral traces.  The corner is empirically
EMPTY on every control (the criterion is exact there); the remaining
knitting work is to prove this emptiness from the tower's summand
arithmetic, plus the `N'`-induction.

## Proposed ledger changes

- Record the persistence lemma at `proved/agent`; the knitting gap is
  the tower-versus-unimodularity collision on the stated non-rigid
  corner plus the `N'`-induction.
