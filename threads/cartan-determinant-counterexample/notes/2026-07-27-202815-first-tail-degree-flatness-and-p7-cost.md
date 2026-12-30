# First-tail-degree flatness and the P7 cost map

Date: 2026-07-27T20:28:15+09:00

Agent: codex

Status: proved/agent for the first-target theorem;
verified-computationally for the stated `GF(2)` P7 census

## Automatic first target

Let `I` be a homogeneous ideal in a finite truncated path algebra, and choose
homogeneous minimal relation spaces

```text
R_d subset I_d
```

complementary to `(JI+IJ)_d`. Lift the chosen basis relations to filtered
relations by adding later same-parity tails, as in the maintained rank-two
tail parameterization. Let `t` be the smallest degree in which any tail
coordinate occurs.

Then every assignment of the tail coordinates first appearing in degree `t`
has the same quotient dimension through degree `t` as the homogeneous
quotient. In particular, the first stage of the stagewise flat-tail census
is automatic: every input branch survives and no assignment-wise rank
calculation is necessary.

### Proof

Below degree `t`, the lifted and homogeneous relations agree. Through degree
`t`, a positive path multiple of a new tail has degree greater than `t`.
Consequently the only changed truncated ideal rows are the unmultiplied
minimal relations:

```text
r  |->  r + tail_t(r).
```

The rows coming from positive path multiples still span the same product
subspace. Modulo that subspace, the chosen leading relations form a
degreewise independent minimal-relation basis. Replacing some of those
basis vectors by their graphs into the degree-`t` component preserves their
linear independence and the dimension of their span. Hence the truncated
ideal rank, and therefore the truncated quotient dimension, is unchanged
for every new tail assignment.

This is only a first-target statement. Multiples of the tails enter at later
degrees, where genuine flatness obstructions remain.

## Implementation and regression

`stagewise_flat_tail_census` now records the same exact first-stage
distribution without calling the binary rank routine once per branch. The
checked-in P2 regression is unchanged:

```text
first target degree 4:
256 input branches, 256 survivors, quotient dimension 18
```

An instrumented test verifies that the number of binary-rank calls equals
the sum of the later stage branch counts, with no calls from the first
target.

## D26/P7 cost map

The new transverse degree-two orbit generator exposes the first previously
capped `(4,2)` profile

```text
D26-S004-(4,2)-P7
layers = ((4,2),(2,4),(4,1),(1,3),(3,0)).
```

Its exact homogeneous cover is

```text
17,754 degree-two orbits
   -> 37 degree-three orbits
   -> 2 degree-four orbits
   -> 2 degree-five orbits
   -> 2 terminal degree-six orbits.
```

Each terminal orbit has raw weight 5,040 and stabilizer order 24. Each has
18 tail bits, all from quadratic relations to degree four: six at source
zero and twelve at source one.

The theorem removes the old degree-four loop over all `2^18=262,144`
assignments. The two remaining exact censuses take 42.946 and 39.992 seconds
respectively. Both have the same distributions:

| Stage | Quotient-dimension distribution | Survivors |
|---|---|---:|
| degree 4 | `23: 262,144` | 262,144 |
| degree 5 | `23: 229,376; 25: 28,672; 26: 4,096` | 4,096 |
| degree 6 | `26: 4,096` | 4,096 |

Thus the true next bottleneck is the degree-five rank obstruction; degree
six is automatic on its survivors in these two orbits.

Correction: the first linear-obstruction probe was defective. It keyed
equations only by quotient coordinate and XORed equations belonging to
different homogeneous dependencies. The corrected isolated two-block
calculation has rank six and cuts out exactly the 4,096 flat tails in each
orbit; see
[`2026-07-27-212314-isolated-two-block-tail-obstruction.md`](2026-07-27-212314-isolated-two-block-tail-obstruction.md).
The rank-three output below is retained only as the historical cost-map input
and must not be used as evidence.

The machine-readable pilot is
`rank-two-d26-p7-flat-tail-pilot-gf2.json`.
The computation uses the maintained Python combinatorial layer and no QPA
module calculation. It stops after flatness, so it neither closes P7 nor
produces a candidate.

## Canonical implications

- Add the automatic first-tail-degree statement as Claim 48.
- Keep P7 as the current natural Presentation/QPA benchmark candidate.
- Optimize the exact degree-five obstruction next; do not spend work on the
  now-vacuous degree-four stage or the observed automatic degree-six pass
  alone.
