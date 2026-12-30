Date: 2026-07-13 09:35 JST
Agent: claude
Type: computation

# D6 settles the dichotomy: D4 is the exception; the D-series corank-3 law

Executes the staged test of note `2026-07-13-0905`. D6 (branch node,
fork leaves, tail of length 3; 30 indecomposables via certified BGP
generation), four orientation classes computed exactly:

    D6, all four orientations: m = 12, E = 10, corank-2 = 76,
    corank-3 = 340, Λ = 10 — RIGID.

## 1. The dichotomy resolved

D4's Λ-flexibility (6 vs 0) is the EXCEPTION; D5 (six classes, Λ = 8)
and D6 (four classes, Λ = 10) are rigid. The D4 mechanism is now
identifiable: its bipartite hub concentrates three boundary partners
on one module (degree-3 vertex in the partner graph) and the
star/chain content of that configuration is orientation-fragile; from
D5 on, the tail buffers the hub and the boundary data stabilizes.

## 2. The D-series law (conjecture, 10/10 orientation-verifications)

With m = 2n (corank-1: |P∪I| = 2n at every computed D_n orientation,
n ≥ 5), E = 2(n−1) (corank-2), and Λ = E (observed at every rigid
case):

>   corank-1(D_n) = 2n,
>   corank-2(D_n) = C(2n,2) + 2(n−1),
>   corank-3(D_n) = C(2n,3) + (2n−1)·2(n−1) + 2(n−1)
>                 = C(2n,3) + 4n(n−1),        n ≥ 5, any orientation.
>
> Checks: D5: 120 + 80 = 200 ✓ (all six classes); D6: 220 + 120 = 340
> ✓ (four classes). The Λ = E coincidence (chains + cherry balance =
> #partner edges) is the structural lead for the proof: on rigid D_n
> each boundary partner edge appears to contribute exactly one
> depth-2 chain, with cherry balance zero.

Proof route: the corank-1/2 laws follow from T-I1/T-I2″ once the
D_n AR-boundary is described uniformly (projectives/injectives never
coincide for n ≥ 5 orientations? m = 2n says exactly that; E = 2(n−1)
counts boundary arrows avoiding P∪I — an explicit AR-quiver
computation per orientation family); Λ = E needs the chain census
along the tail — finite AR-mesh bookkeeping, uniform in n. All three
are within the (⋆)/blocking-forest machinery; assembling them is the
staged theorem for the next session.

## Proposed ledger changes

1. Row 25: append — dichotomy resolved (D4 exceptional, D_{n≥5} rigid,
   D6 4/4); D-series corank laws recorded as conjecture 10/10 with the
   Λ = E structural lead and the named proof route.
