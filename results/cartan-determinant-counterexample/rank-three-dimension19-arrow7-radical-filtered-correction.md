# Corrected radical-filtered rank-three dimension-19 seven-arrow frontier

Date: 2026-07-24T17:33:23+09:00
Agent: codex, with independent filtered-basis and finite-quotient audits by
`rank3_g3_independent_audit` and `rank2_g4_independent_audit`
Status: proved/agent (coverage and arbitrary-field grading exclusion);
verified-computationally (exact `GF(2)` and QPA scopes)

## Correction

Claims 97 and 98 enumerated ordinary length-first reduced Gröbner bases.
Those computations are exact for their presentation charts, but an
inhomogeneous ordinary basis can have normal-word degree counts different
from the radical-layer dimensions. Consequently those charts alone did not
close the arithmetic radical profiles to which they were attached.

The corrected enumeration is adapted to the radical filtration. Let

```text
H_d(t,s)=dim e_t J^d/J^(d+1)e_s
```

and suppose `H_L` is the final nonzero layer. Fix lexicographic order within
each path length. The homogeneous initial ideal defining `gr_J A` has a
factorial normal language whose degree-`d` corner counts are `H_d`. Lifting
its reduced homogeneous basis to the original ideal gives relations in
which:

- the shortest path-length term leads;
- a tail is an earlier normal path of the same length or a longer parallel
  normal path; and
- every path of length `L+1` vanishes.

Conversely, a confluent finite rewriting system of this form has the
prescribed radical layers. Thus these finite radical-filtered charts, unlike
the earlier ordinary-order charts, cover every algebra in a fixed arithmetic
profile. The inverse-length convention is used only in this truncated finite
rewriting space; it is not asserted to be a global monomial well-order.

## Corrected exact frontier

For the eight seven-arrow profiles in Claim 96, exact enumeration gives:

| Profile index | Languages | Raw `GF(2)` | Overlap valid | Homogeneous valid | Inhomogeneous valid |
|---:|---:|---:|---:|---:|---:|
| 0  | 12  | 420     | 420     | 105    | 315 |
| 46 | 0   | 0       | 0       | 0      | 0 |
| 47 | 270 | 710,892 | 382,788 | 95,697 | 287,091 |
| 52 | 64  | 77,760  | 29,376  | 1,215  | 28,161 |
| 53 | 12  | 420     | 420     | 105    | 315 |
| 54 | 144 | 19,926  | 10,206  | 5,103  | 5,103 |
| 57 | 24  | 3,024   | 1,728   | 189    | 1,539 |
| 58 | 46  | 921     | 525     | 525    | 0 |
| **Total** | **572** | **813,363** | **425,463** | **102,939** | **322,524** |

Raw vectors are coefficient assignments in fixed labeled charts, not
algebra-isomorphism classes. Profile 46 has no factorial language and was
already excluded over every field in Claim 96.

For profile 58, all `161` possible tail coordinates over all `46` languages
are same-degree:

```text
quadratic -> quadratic: 121,
cubic    -> cubic:       40.
```

There is no longer tail over any field. Hence every algebra in this complete
radical profile has path-length-homogeneous admissible relations. Claim 10
(Wilson) says finite global dimension would force Cartan determinant one,
whereas this profile has determinant `-1`. Therefore profile 58 has infinite
global dimension over every field.

## Corrected binary bounded search

QPA exhausts the complete radical-filtered `GF(2)` boxes for profile indices
`0,52,53,54,57`:

```text
raw coefficient vectors        101,550
overlap rejected                59,400
valid dimension-19 quotients    42,150
nonzero right Omega^4           42,150
within gldim <= 3                    0.
```

Every accepted quotient is checked to be admissible of dimension `19`, to
have the target Cartan matrix, and to have exactly the prescribed radical
series on all three indecomposable right projectives. Finite left and right
global dimensions agree, so a nonzero right fourth syzygy excludes left
global dimension at most three.

An independent numerical reducer and a separate truncated path-space
two-sided-ideal rank computation exhaustively agree with the maintained
overlap equations on profiles `0,53,57,58`: all `4,785` assignments and all
`3,093` accepted dimension-19 quotients match exactly. An independent QPA
reconstruction also verifies their Cartan matrices, radical layers, and
Loewy lengths. A separate implementation independently reproduces every
language and tail coordinate in all eight profiles.

Thus seven of the eight seven-arrow arithmetic profiles are now closed over
`GF(2)` at global dimension at most three. Profile 47 remains. Its `95,697`
homogeneous valid points are Wilson-excluded, leaving exactly `287,091`
genuinely filtered valid binary presentations for the next bounded screen.

## Implementation

- Corrected maintained presentation API:
  [`lib/cartan_search`](../../lib/cartan_search)
- Filtered frontier program:
  [`rank-three-dimension19-arrow7-radical-filtered-frontier-gf2.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension19-arrow7-radical-filtered-frontier-gf2.py)
- Filtered frontier data:
  `rank-three-dimension19-arrow7-radical-filtered-frontier-gf2.json`
- Bounded QPA program:
  [`rank-three-dimension19-arrow7-gldim3-gf2-radical-filtered.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension19-arrow7-gldim3-gf2-radical-filtered.py)
- QPA outputs:
  `small profiles`,
  `profile 54`,
  and
  `profile 52`
- Ordinary-chart diagnostic:
  [`program`](../../experiments/cartan-determinant-counterexample/rank-three-dimension19-arrow7-profile177723-path-grading.py)
  and
  `data`

The QPA runs use the `qpa-rust` Python package `0.1.0` over `GF(2)`, right
modules, and left-to-right path products. The machine-readable files record
their direct reproduction commands.

## Canonical implications

- Interpret Claims 97 and 98 as ordinary-order presentation-chart
  computations, not by themselves as radical-profile closures.
- Reduce the arbitrary-field dimension-19 numerical frontier from `140` to
  `139` profiles using the complete profile-58 grading exclusion.
- Reduce the `GF(2)` dimension-19 `gldim<=3` frontier to `134` profile
  orbits.
- Within the seven-arrow lane, retain only profile 47 and its `287,091`
  inhomogeneous valid binary presentations.
