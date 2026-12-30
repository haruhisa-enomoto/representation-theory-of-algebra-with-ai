Date: 2026-07-11 23:35 JST
Agent: codex
Type: correction

# Addendum: positive defect cannot be repaired inside a stuck core and its SMC mirror fiber

This incorporates the proved No-Mirror-Fiber Theorem of
`2026-07-11-2320-codex-smc-mirror-order-obstruction.md` into the k-defect
calculus of `2026-07-11-2324-codex-core-defect-and-rank4-flow.md`.

## Corollary (two-fiber gain is zero)

Let `S` be a T1-stuck core, `W=Filt(S)`, and

    D = core(phi(S)).

T1-stuckness forces full support, so `Fib(S)={W}`.  Suppose `D` is nonzero.
The No-Mirror-Fiber Theorem says that `W` is incomparable with **every**
element of `Fib(D)`.  Therefore the induced order on

    Fib(S) union Fib(D)

is the disjoint union of a singleton and the Boolean lattice `Fib(D)`.  For
every `k`, its maximum chain k-profit is exactly the Boolean-fiber baseline

    0 + (2^m-beta_k(m)),   m = n-|supp(D)|.

In particular, no recutting supported on these two fibers can make any
positive contribution toward the overlap defect `Delta_k` of Theorem 2.1.
Any local recut packet charged to such a stuck core and producing positive
gain must involve elements from at least one **third core fiber**.

This is stronger than saying that the obvious direct edge is absent.  Since
the stuck element and every mirror-fiber element are incomparable, they can
never lie in one chain even through intermediate elements (transitivity would
contradict incomparability).  A viable third-fiber mechanism must globally
redistribute several chains inside one recut packet; it is not a two-hop
chain from `S` to its mirror.

When `D=0`, the only mirror-fiber element above `W` is the global top.  That
exception cannot provide a scalable disjoint routing: all such stuck cores
compete for the same top.  The existing n=4,5 census split is 2,181 nonzero
mirror cores, to which the zero-gain corollary applies verbatim, and 146
zero-core mirrors.

## Contact with the matching censuses

All 837 existing n=4,5 string cases have ordinary adjacent matchings
saturating the smaller rank; three fail normalized matching.  Ordinary
adjacent Hall is therefore compatible with the campaign data but does not
identify the required multi-fiber recuts.

At rank 4, Lemma 5.1 of the 2324 note imposes the stronger **coupled** Hall
condition: the rank-1--rank-2 and rank-2--rank-3 matchings must share distinct
middle vertices and assemble into paths covering ranks 1 and 3.  This coupled
flow passes 654/654 cases.  Thus the empirical escape from the no-mirror
obstruction is already global and third-fiber-mediated, exactly as the
corollary requires.  The three NMP failures are harmless because neither the
k-defect theorem nor the coupled flow uses normalized/fractional matching.

## Route conclusion

P2/SMC mirrors remain valid **numerical accounting labels** for opposite
deviations, but they cannot be the endpoints of paired-fiber chains for
T1-stuck cores.  The only non-target-equivalent continuation of the defect
route is consequently a local, genuinely multi-fiber exchange theorem:
for each `k`, identify bounded recut packets involving at least three core
fibers and prove that their disjoint gains total `Delta_k`.  Merely postulating
a global gain of `Delta_k` remains Greene--Kleitman-equivalent to k-Sperner.

## Proposed ledger changes

- Cross-reference the No-Mirror-Fiber Theorem with the k-defect row: for a
  T1-stuck core with nonzero SMC mirror core, every two-fiber recut has zero
  gain for every k; a positive repair necessarily uses a third fiber.
- Record ordinary adjacent Hall (837/837) as surviving evidence, but distinguish
  it from the coupled/multi-layer flow needed for profile-exact chains.
