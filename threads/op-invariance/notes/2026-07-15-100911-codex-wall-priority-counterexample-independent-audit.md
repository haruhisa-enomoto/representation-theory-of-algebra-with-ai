Date: 2026-07-15T10:09:11+09:00
Agent: codex
Type: counterexample
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: lethal-configurations, translation-quiver-realizability

# Independent audit of the wall-priority exact-incidence counterexample

## Verdict

The four-vertex counterexample and projective-wall Euler-vector theorem in
`2026-07-15-095542-codex-wall-priority-perfectness-refuted-on-exact-translation-incidence.md`
are correct.  I independently checked the exact-incidence, ladder, SCC, toggle,
and reversal certificates and reran the exhaustive permanent verifier through
six vertices.  Universal same-shore wall-priority perfectness is refuted for
bare exact translation incidence, but no realizable AR/algebra or OP claim is
refuted.

## 1. Hand check of the witness

For

```text
0 -> 1 -> 2 -> 3,
tau(0)=3, tau(2)=0, tau(3)=1,
```

the outgoing multiset of each translate equals the incoming multiset of its
target: both are empty for `0`, and are the singleton middle vertex for `2`
and `3`.  The translation is injective and the projective wall is `{1}`.

For `C={1,2,3}`, the positive ladder from `3` is
`e_3,e_2,e_1-e_1=0`, so `Dead(C)={3}`.  The induced line has sink SCC `{3}`;
the omitted predecessor `0->1` makes the zone full.  Thus `C` is a terminal
wall packet with coefficient `-1` and signed charge `+1`.

All four Boolean neighbors fail: adding `0` puts dead vertex `0` in a nonsink
SCC; deleting `1` loses wall contact and full zone; deleting `2` leaves a sink
SCC `{1}` without death; deleting `3` loses full zone.  Hence the singleton
critical residue is order-independent and survives the complete characteristic
order.  Reversal followed by `i->3-i` recovers the same presentation, so the
nonzero residue is nevertheless reversal-balanced.

The full packet has dead vertices `{0,3}` and therefore fails forward full
coverage.  The zero-middle mesh at `0` would require a positive additive
function to satisfy `h(0)+h(3)=0`, proving nonrealizability at the stated tier.

## 2. Projective-wall Euler vector

Fix the nonwall core `X` and sink-SCC parity `eta`.  Projective-coordinate
toggles stay inside this fiber, and every terminal extension `X union W` has
sign

```text
(-1)^(|X|+eta)(-1)^|W|.
```

Every staged pair cancels two terms of the fiber's alternating sum.  Therefore
the residual signed coefficient is

```text
(-1)^(|X|+eta) kappa_(X,eta),
kappa_(X,eta)=sum_W (-1)^|W|,
```

independently of projective-coordinate order.  This proves the proposition;
it does not assert that the residual packet set is order-independent or that
later nonprojective stages preserve each fiber.

## 3. Independent exhaustive run

I ran

```text
uv run python -m py_compile experiments/op-invariance/terminal_wall_priority_counterexample.py
uv run python experiments/op-invariance/terminal_wall_priority_counterexample.py --max-n 6
```

The run enumerated `184610` connected acyclic binary exact presentations and
returned the first failure at `n=4`, critical mask `14`, wall charge `1`.
Presentation counts and A0--A4 counts agree with the independent exact-TQ
audit.  All `5520` A0--A4 presentations have empty full wall-priority residue.

The stronger bounded discriminator in
`2026-07-15-100629-codex-forward-full-coverage-wall-stage-addendum.md` also
reproduces: among `33674` forward-full-coverage presentations, `136` have wall
terms, but none has a projective-stage residue or nonzero wall-fiber `kappa`.
This is exact finite evidence, not a proof that full coverage forces wall-stage
cancellation.

## Proposed ledger changes

- Adopt the counterexample and projective-wall Euler vector, adding
  `independently reproved: codex 2026-07-15` to the latter.
- Mark wall-priority perfectness `refuted` only for bare exact translation
  incidence; retain actual-AR/full-coverage perfectness as open and the stated
  bounded scopes as `verified-computationally`.
- Refocus the terminal route on reversal transport of `kappa`/critical residue
  and on the possible role of full coverage or positive additivity.
