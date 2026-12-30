Date: 2026-07-16T12:31:07+09:00
Agent: claude
Type: computation
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot
Related strands: tau-mesh-calculus

# The violation swap: distance-one rung of the transport, injective

## The law, read off inward A3

At level 3 on inward `A3` the four unbalanced slide-components are four
singletons, paired as

    {M12, S1, S3} <-> {M12, S2, S3},
    {M23, S1, S3} <-> {M23, S1, S2},

and in both pairs the partners **exchange their mutual violations**: the
quotient-closed member `E` has unique Sub-violation `v` (`cl_S(E) - E`),
the submodule-closed partner `F` has unique Fac-violation `x`
(`cl_Q(F) - F`), and `F = (E - {x}) + {v}` with the roles exactly
reciprocal.  On inward `A3` the swapped pair is top-versus-socle of the
kept projective, and it crosses tau-orbits — which is why mesh slides
cannot see it (`2026-07-16-120443-...md`).

## Measured scope of the single-swap law

Implemented as: `E` in `Q - S` maps to `F = (E - {x}) + {v}` when `E` has
a UNIQUE Sub-violation `v` and there is a UNIQUE member `x` making `F`
submodule-closed with Fac-violation exactly `{x}`.  On the real controls
(closure families from the trace/joint-kernel oracles, GF(2) scope):

| control | `|Q - S|` | single-swap mapped | injective | remaining (multi-violation etc.) |
|---|---:|---:|---|---:|
| inward A3 | 11 | 4 | yes | 7 |
| lollipop r3 | 9 | 1 | yes | 8 |
| loop two exits | 74 | 4 | yes | 70 |
| string 2-cycle | 71 | 9 | yes | 62 |
| hereditary D4 | 157 | 12 | yes | 145 |

Wherever defined, the swap is injective into `S - Q` — no collisions on
any control.  The unmapped majority carries several violations at once:
the exchange there must be a multi-swap, and the natural orchestration is
exactly the radical-layer bookkeeping of the invertible-pair transport
(`Tr(J^i L) = J^(n-i) M`, [I3] section 6): the single swap is its
distance-one rung (one violation, one layer), and the layer grading
should order the deeper exchanges — the precise construction the
ownership problem always demanded.

## Next discriminators

1. Multi-swap: for `E` with violation set `V`, test the candidate
   `F = (E - X) + V'` with `X, V'` selected by ladder distance (compute
   radical layers of the defect module `Omega^2(B_E)` and pair layers by
   transpose per [I3] 6.2); verify against the unmapped 7 cases of inward
   A3 first, where the full component data is known.
2. If the layered multi-swap closes inward A3 exactly, formalize the
   transport map and test lollipop and loop-two-exits; then attempt the
   general statement at phi-calculus generality.

## Proposed ledger changes

- Record under O14: the distance-one violation swap is an injective
  partial pairing on every tested control (scope above); the remaining
  correspondence is multi-violation and is the exact target of the
  invertible-pair transport ([I3] section 6).

## Addendum (2026-07-16T12:32:54+09:00): the unordered full-set swap

Extending the swap to exchange the FULL mutual violation sets
(`F = (E - X) + V`, `|X| = |V|`, mutuality required) was measured on the
same five controls: it maps more configurations uniquely (inward A3
5/11, hereditary D4 27/157) but develops exactly the pathologies the
layer bookkeeping must cure: multiple mutual partners (ambiguity: 6/11
on inward A3, 97/157 on D4), configurations with no equal-size partner
(staged exchanges needed: 33 on D4), and — decisively — injectivity
FAILURE of the uniquely-mapped part on the string 2-cycle and D4.  So
the radical-layer ordering of the invertible-pair transport is necessary
structure: it must select among partners, stage the orphans, and restore
injectivity.  The layered implementation (pair the radical layers of
`Omega^2(B_E)` by transpose per [I3] 6.2, exchange layer by layer) is
the next unit.
