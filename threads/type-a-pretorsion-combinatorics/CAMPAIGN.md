# Campaign: Rank-four bipartite image-closure extremality

Status: complete

## Exact target

For every `n`, every field, and every orientation `Q` of the path `A_n`, prove
or refute

```text
[q^4]R_I(Q;q) <= [q^4]R_I(Q_bip;q),
```

with equality only for the two alternating bipartite orientations when the
coefficient distinguishes orientations.  Here `R_I` uses kept-set grading and
`Q_bip` is either alternating orientation.

## Scope and exclusions

The campaign may use the oriented-interval circuit model, the universal finite
subsequence kernel, exact phase polynomials, and closed finite computations that
discriminate proof mechanisms.  It is an in-program subcampaign of the approved
type-`A_n` theory-development program.

The owner has excluded analytic-number-theory-flavoured development,
approximations, and `n -> infinity` asymptotics.  The conjectural sharp
second-largest coefficient is not part of the first resolution target; it may
be revisited only after rank-four bipartite maximality is settled or when a
route produces a direct global implication.

## Resolution standard

Resolution requires an all-`n`, all-orientation, field-independent proof, or a
certified counterexample consisting of a mathematical witness, machine-readable
certificate, and exact verifier.  A bounded orientation census, a theorem for a
bounded number of phase breaks, or reduction to an equivalent cross inequality
is progress but not resolution.

## Resolution

Claim 22 proves the exact target. Claim 20 reduces the global defect gap to
two-sided phase increments, and Claim 21 records the resulting all-phase
endpoint-cross positivity and cap theorem. The degree-drop, positive Newton
layers, degree-zero reduction, small-phase certificates, and one-break seam
used in that proof remain in the linked resolution and campaign notes rather
than as separate catalog claims.

Phase-interval Möbius inversion therefore makes every nonbipartite defect gap
strictly positive.  Since the image-closed coefficient is the complementary
total minus that defect, the bipartite orientations maximize `[q^4]R_I` in
every path rank and over every field, with the stated equality class.

Primary resolution record:
[`2026-08-13-051019-rank-four-bipartite-maximality.md`](notes/2026-08-13-051019-rank-four-bipartite-maximality.md).

## Return conditions

The campaign has met its resolution standard and returns to the owner.  The
sharp second-extremal conjecture and the higher coefficients of full `BIP-I`
remain outside this completed target.
