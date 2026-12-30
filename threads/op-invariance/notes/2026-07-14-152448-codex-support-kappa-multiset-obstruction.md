Date: 2026-07-14T15:24:48+09:00
Agent: codex
Type: counterexample
Campaign: universal corank five
Strand: boundary-moment current
Related strands: occurrence-current conservation; support-uniformity audit

# Local curvature and induced-family multisets do not reverse

## 1. Verdict

The supportwise localization

```text
kappa_5(S)
 =N_(4,1)+(1/2)N_(3,1)+(1/6)N_(2,1)
  -(1/6)N_(2,2)-(1/6)N_(1,2)
```

does not admit a Q/S proof by matching its scalar values support by support,
or even by matching the unmarked isomorphism types of the induced feasible
families.  Both candidate refinements fail already on the mandatory
hereditary `D4` control, while the total curvature still agrees exactly.

Thus the root, contact, return, and sigma-occurrence decorations in the
current campaign are genuinely load-bearing.  This is not an OP or
corank-five counterexample.

## 2. Exact mechanism check

The permanent artifacts are

```text
experiments/op-invariance/c5_support_kappa_multiset_obstruction.py
data/op-invariance/c5_support_kappa_multiset_obstruction.json
results/op-invariance/c5_support_kappa_multiset_obstruction.md.
```

The exact command is

```text
uv run python experiments/op-invariance/c5_support_kappa_multiset_obstruction.py
```

For each of the four already established controls

```text
D4_hereditary, comm_square, loop_two_exits, star_tail,
```

the script regenerates the FAC and SUB Horn systems over `GF(2)`, using joint
direct-sum traces and joint kernels.  For every five-subset `S`, it extracts
the induced good-deletion family, computes `kappa_5(S)`, and canonically
minimizes the 32-bit feasible-family signature over all `5!` relabellings.
This is a targeted discriminator on closed controls, not a census extension.

The full run was reproduced under a 1 GiB virtual-memory cap.  Peak RSS was
`142892` KiB and no swap was used.

## 3. Scalar multiset failure

For hereditary `D4`, both total curvatures are

```text
sum_(|S|=5) kappa_5^Q(S)
 =sum_(|S|=5) kappa_5^S(S)=196.
```

Nevertheless the local value distributions differ in thirteen places.  The
nonzero Q-minus-S multiplicities are

```text
0:       +2,       2/3:     +9,       5/6:    -21,
1:      +10,       5/3:     +3,      11/6:     -3,
5/2:     +6,       3:       -3,      19/6:    -12,
7/2:     +1,      23/6:     +3,       4:       +6,
5:       -1.
```

Their count and weighted sums are both zero, as required, but the multisets
are not equal.  The asymmetric `loop_two_exits` and `star_tail` controls have
respectively nine and fifteen nonmatching curvature values.  The commutative
square happens to match and is therefore not a sufficient discriminator.

Consequently there is no Q/S bijection which preserves only the five-support
and its scalar localized curvature.  In particular the endpoint/root-seat
current cannot be replaced by a scalar potential `kappa_5(S)` on unmarked
supports.

## 4. Induced antimatroid types fail more strongly

The multiset of induced feasible-family isomorphism types also differs.  In
hereditary `D4` there are `18` Q types and `23` S types, with `32` nonzero
type-count differences.  The largest exchange is instructive.

The canonical signature

```text
0x8b = {empty, 0, 01, 012}
```

is the unique three-step feasible chain, with f-vector
`(1,1,1,1,0,0)` and curvature `1/6`.  Its Q-minus-S multiplicity is `-60`.
The signature

```text
0xaf = {empty, 0, 1, 01, 02, 012}
```

is the elementary branched-root family, with f-vector
`(1,2,2,1,0,0)` and the same curvature `1/6`.  Its multiplicity difference
is `+60`.  The same `-60/+60` exchange occurs in `loop_two_exits`; in
`star_tail` the corresponding differences are `-90/+93`, with the remaining
three units entering other occurrence packets.

This pair is consistent with the strict endpoint chain being transported to
a direct-root/satellite chart while preserving its `1/6` seat.  The
computation does not identify the AR occurrence map and is not a proof of
that transport.  It does prove that forgetting the occurrence provenance is
too coarse even when the scalar curvature is retained.

## 5. Consequence for the active mechanism

The exact negative result is

```text
multiset {kappa_5^Q(S)} != multiset {kappa_5^S(S)},
multiset {G_Q|S up to relabelling} !=
multiset {G_S|S up to relabelling}.
```

Therefore a successful current must move weight between different local
curvature values and different induced-family types inside a larger sigma
component.  The newly emerging augmented root-Cech complex is compatible
with this requirement: it retains root-chart, overlap, and lower-root
provenance rather than selecting a scalar owner for each support.

The result also blocks a misleading support-uniform escalation.  The
supportwise curvature formula is uniform as a combinatorial coordinate, but
its local-value distribution is not invariant; a full-OP mechanism would
still need a proved decorated component transport at every corank.

## Proposed ledger changes

- Add the exact mandatory-control refutation of scalar supportwise curvature
  matching and induced-feasible-family multiset matching to the adversarial
  checklist.
- Keep the total curvature equality open and require root/contact/return
  provenance in the sigma current.
- Cite the `0x8b <-> 0xaf` equal-seat exchange only as a mechanism control,
  not as an established AR bijection.
