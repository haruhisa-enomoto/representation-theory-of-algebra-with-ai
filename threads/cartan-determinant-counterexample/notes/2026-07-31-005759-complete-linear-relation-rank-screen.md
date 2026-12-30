# Complete-linear relation-rank screen

Date: 2026-07-31T00:57:59+09:00

Agent: codex

## Result

Claim 41's full relation-socle rank formula now gives a generic exact
pre-enumeration screen on every binary filtered family whose flat locus is a
linear subspace of the raw tail space.

For an endpoint block, let `W=RI+IR`, let `T` be the displayed defining
relations, and let `L` be the right- or left-arrow annihilation-channel map
after reduction modulo the ideal. Put `B=L(W)` and `A=L(T)`. At every flat
specialization the relation-socle block has rank

```text
rank([W T])-rank(W)-rank([B A])+rank(B).
```

The complete linear flat chart supplies a basis of tail parameters. Filtered
degree order gives unit-pivot charts for the ideal and for `W`. Reducing `T`,
`B`, and `[B A]` against those charts turns the displayed rank into

```text
rank(T mod W)-rank([B A])+rank(B).
```

Each of the three polynomial matrices is reduced by literal unit pivots.
Its specialized rank is the unit rank plus the rank of its exact residual
matrix. Parameters absent from all three residuals cannot change the answer,
so it is sufficient to enumerate the Boolean cube on their union. A positive
minimum certifies a nonzero relation-socle block on every flat tail. Nonflat
tails do not realize the prescribed radical profile. A nonlinear chart, a
symbolic work-budget exit, too many active residual parameters, or a
nonpositive minimum is only a miss and falls through to the older exact
screens or explicit census.

This is the full rank formula, not the earlier restriction to one uniformly
minimal defining relation or one small fixed-dual candidate block. Those
screens remain exact fallbacks.

## P14184 exact audit

The discovery fixture was
`D36-S042-(2,4)-P14184`, with Cartan matrix
`[[8,9],[9,10]]` and layers
`((2,4),(4,4),(4,3),(3,3),(3,2),(0,2))` over `GF(2)`.
Its terminal homogeneous cover has 47 orbits.

The durable verifier closed all 47 orbits before explicit flat-tail
enumeration or QPA. Across the cover:

- the minimum certified recurrence rank is one;
- at most five flat parameters occur in any residual rank calculation;
- the exact screen accounts for `7,649,336,754,176` raw tails and
  `138,412,032` flat tails; and
- the complete run took 13.787 seconds for the homogeneous prefix and
  terminal cover plus 94.457 seconds for the 47 family screens
  (108.244 seconds total on this machine; informational, not a benchmark
  contract).

In the former first bottleneck after the live hunt reached P14184, the old
pipeline began checking `4,194,304` representatives individually. The new
screen closes that orbit by one exact family rank calculation. On the next
orbit, for example, the left self-endpoint block has unit ranks
`(6,11,15)` for `T mod W`, `B`, and `[B A]`; four residual parameters are
active, and all 16 assignments have recurrence rank two.

The machine-readable certificate is
`data/cartan-determinant-counterexample/p14184-complete-linear-relation-rank/certificate.json`.
It is reproduced by:

```bash
uv run python \
  experiments/cartan-determinant-counterexample/p14184-complete-linear-relation-rank/verify.py
```

The computation uses exact Python integer and Boolean-polynomial arithmetic;
QPA is not used.

## Implementation and verification

The maintained implementation is
`gf2_complete_linear_family_relation_socle_certificate` in
`lib/cartan_rank_two/filtered_family.py`. The presentation pipeline runs it
before the older common-relation and adjusted-candidate screens. Complete
linear flat charts now retain their final parameter basis, and the automatic
line-recurrence screen can also consume such charts directly.
Compact-cover reconstruction dispatches from the recorded certificate method,
so it replays the same complete-linear screen rather than substituting an
older candidate-relation certificate.

Focused tests cover the complete-linear chart, the automatic line screen, the
P14184 next-orbit rank certificate, and the older symbolic fallback methods.

## Canonical implications

- Claim 41 needs no new catalog entry: its existing full four-rank statement
  already proves this screen.
- The maintained hunter should use the complete-linear rank screen before
  explicit tail enumeration.
- P14184 is now a durable presentation-lane regression fixture whose complete
  47-orbit cover is closed by a generic self-selecting screen, not by orbit
  fingerprints.
