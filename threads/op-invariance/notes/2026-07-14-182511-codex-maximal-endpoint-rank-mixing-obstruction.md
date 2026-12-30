Date: 2026-07-14T18:25:11+09:00
Agent: codex
Type: computation
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: maximal-endpoint charge; claimant incidence; supportwise curvature

# Maximal-endpoint reduction necessarily mixes base ranks

## 1. Outcome

Reducing every localized five-support current to the unique maximal good
base does not leave Q/S endpoint charges which can be paired at the same
base, or even at the same maximal-base cardinality.

The mandatory hereditary-`D4` control already has the exact endpoint-rank
difference

```text
maximal-base size 4:  Q-S = -3/2,
maximal-base size 5:  Q-S = +3/2.                  (1.1)
```

The total is zero, as required by the known equality of the corank-five
coefficient on this control, but cancellation must move `3/2` of charge
between ranks four and five.  The independent `loop_two_exits` and
`star_tail` controls also require rank-changing transport.  Even the
commutative-square control, whose rank totals happen to agree, has 106
underlying maximal bases with unequal Q/S charges.

Consequently the proposed support-labelled maximal-endpoint complex cannot
finish with only common-base fence identifications or rank-preserving
support exchanges.  It must contain genuine rank-changing incidence, or
else avoid the maximal-endpoint reduction and close earlier cells before
they are pushed to their maxima.

## 2. Canonical endpoint charge

Fix one of the exact FAC/SUB Horn systems and a five-support `D`.  Let
`F_D` be its induced family of good deleted bases.  This family is nonempty
and union-closed, so

```text
m(D)=union_(B in F_D) B                              (2.1)
```

is its unique maximal good base.  Let `kappa_5(D)` be the established
localized six-term curvature.  Any actual-Hasse reduction of the
degree-zero current within `F_D` to its maximum leaves exactly

```text
kappa_5(D) [m(D)]                                   (2.2)
```

because Hasse boundaries have augmentation zero.  Therefore the canonical
maximal-endpoint charge is

```text
E_side(G)=sum_(|D|=5, m_side(D)=G) kappa_side(D),
E_side(r)=sum_(|G|=r) E_side(G).                    (2.3)
```

This definition forgets all path, color, and claimant labels.  It is used
only as a necessary-condition discriminator: any terminal differential
which preserves the underlying base (respectively its cardinality) forces
`E_Q(G)=E_S(G)` (respectively `E_Q(r)=E_S(r)`).

## 3. Exact mandatory-control table

The reproducible computation gives:

| control | `n` | total Q=S | bases with `E_Q(G)!=E_S(G)` | nonzero `E_Q(r)-E_S(r)` |
|---|---:|---:|---:|---|
| `D4_hereditary` | 12 | 196 | 123 | `r=4:-3/2`, `r=5:+3/2` |
| `comm_square` | 11 | 168 | 106 | none |
| `loop_two_exits` | 11 | 205/2 | 71 | `r=4:+1/2`, `r=5:-1/2` |
| `star_tail` | 14 | 3031/6 | 265 | `r=3:+1/2`, `r=4:-9`, `r=5:+17/2` |

For example, the complete `D4_hereditary` rank distributions are

```text
              r=3       r=4       r=5
Q              18       177/2      179/2
S              18        90         88.             (3.1)
```

All omitted ranks carry zero charge.  For `star_tail`, the displayed
deltas sum to `1/2-9+17/2=0`; the other rows likewise retain equal total
curvature.

The calculation regenerates the already existing exact Horn systems rather
than extending a census.  It evaluates every five-support and asserts both
the known Q/S profile equality of each control and the exact values above.

Artifacts:

```text
script:  experiments/op-invariance/c5_maximal_endpoint_rank_obstruction.py
data:    data/op-invariance/c5_maximal_endpoint_rank_obstruction.json
summary: results/op-invariance/c5_maximal_endpoint_rank_obstruction.md
command: uv run python experiments/op-invariance/c5_maximal_endpoint_rank_obstruction.py
```

Conventions are right modules over `GF(2)`; FAC uses joint direct-sum traces
and SUB uses joint kernels.  The recorded run used at most 142824 KiB RSS.

## 4. Exact no-go statement

Suppose a proposed proof first applies (2.2) independently on every
five-support and then closes the resulting endpoint current by a chain
whose every generator has two endpoints of equal maximal-base cardinality.
The augmentation of its boundary in each fixed cardinality is zero.
Equation (1.1) contradicts this on hereditary `D4`.  Hence no such
rank-preserving endpoint proof exists.

The stronger same-underlying-base version is refuted in all four controls.
The commutative square shows that equality by cardinality is not sufficient:
its 106 basewise discrepancies cancel only after aggregating different
bases of the same rank.

This does not refute a fully decorated maximal-endpoint complex.  It says
that its generators must include at least one of:

```text
- rank-changing support/contact incidence;
- a higher cell whose boundary has endpoints in several base ranks;
- an earlier cancellation before maximal Hasse reduction.             (4.1)
```

In particular, the local bridges `T_Q-T_S`, `T_W-T_D`, and
`c_Pc_R-qa` cannot by themselves be the complete global endpoint complex:
the first two preserve a common four-base, while the last lives below the
full maximal-rank distribution.  Additional rank-changing contacts are
forced by (3.1).

## 5. Scope audit

- The certificate refutes a mechanism, not corank five or OP.
- It uses the full exact Horn closures on four existing controls; it does
  not infer AR realizability from an abstract marked translation quiver.
- Equality of total endpoint charge is already equivalent here to the
  known equality of the control coefficient, so no global proof is claimed.
- The no-go applies only after independent maximal-endpoint reduction.  A
  successful chain may cancel nonmaximal cells across supports first.
- Cardinality five enters through `kappa_5`; this is not an all-corank
  mechanism and does not trigger full-OP escalation.

## Proposed ledger changes

- Add the maximal-endpoint rank obstruction: hereditary `D4`,
  `loop_two_exits`, and `star_tail` have unequal Q/S endpoint-charge totals
  by maximal-base cardinality despite equal global curvature.
- Refute same-base and rank-preserving closure after independent maximal
  Hasse reduction; require rank-changing incidence or earlier cross-support
  cancellation in the global claimant complex.
- Cite the matching script, JSON certificate, and result summary above;
  keep universal corank five and global occurrence assembly open.
