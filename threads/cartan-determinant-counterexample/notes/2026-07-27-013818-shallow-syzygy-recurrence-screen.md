# Shallow syzygy-recurrence screen

Date: 2026-07-27T01:38:18+09:00

Agent: codex

Status: proved/agent for the recurrence theorem; verified-computationally for
the stated `GF(2)` presentation audits and benchmarks

## The recurrence theorem

Let `A` be a finite-dimensional algebra and let `M` be a finitely generated
module on either fixed module side. Take syzygies in a minimal projective
resolution. If

```text
0 <= a < b,    Omega^a(M) != 0,
Omega^a(M) is a direct summand of Omega^b(M),
```

then `pd(M)=infinity`.

Indeed, suppose `pd(M)=d<infinity`. The nonzero hypothesis gives `a<=d`. If
`b>d`, then `Omega^b(M)=0`, a contradiction. If `b<=d`, then

```text
pd(Omega^a(M))=d-a,
pd(Omega^b(M))=d-b.
```

Projective dimension cannot increase on taking a direct summand, so
`d-a<=d-b`, contradicting `a<b`.

The nonzero hypothesis on the earlier syzygy is indispensable: after a finite
resolution terminates, the zero module is trivially a summand of every later
zero syzygy.

## The five residual presentations

The generalized minimal-relation screen left five presentations in the
maintained forced `D=20`, `G<=5` presentation fixture. Their common exact
scope is:

```text
field                         GF(2)
arrows                        (2,2)
dimension                     20
Cartan matrix                 [[4,5],[5,6]]
Loewy length                  7
path multiplication           left-to-right
QPA module side               right
engine                        qpa-rust 0.1.0 through import qpa
```

Exact ideal comparison gives three classes under opposition:

```text
P1^op=P3,    P2^op=P4,    P5^op=P5.
```

The production order closes `P1` and `P3` by the reduced-basis Saorín guard.
For the three remaining right-module presentations, QPA gives

```text
M=Omega(S0),    dim M=(3,5),    M | Omega^2(M)=Omega^3(S0).
```

The exact recurrence rows are:

| Presentation | Orbit/class | `dim Omega^2(S0)` | `dim Omega^3(S0)` |
|---|---:|---:|---:|
| `P2` | `38/4` | `(7,7)` | `(10,14)` |
| `P4` | `40/4` | `(7,7)` | `(5,8)` |
| `P5` | `41/6` | `(7,7)` | `(9,13)` |

Each direct-summand assertion was recomputed from a fresh simple-syzygy chain
and replayed by QPA before serialization. The theorem therefore proves
infinite right projective dimension in all three rows, rather than only
projective dimension greater than five. The compact machine record is
`cartan-hunt-d20-p17-shallow-syzygy-recurrence.json`.

The maintained screen uses

```text
max depth              3
source dimension cap  64
target dimension cap 256
```

Only `recurrence_certified` is a closure. Termination, a depth bound, or
either dimension cap has no infinite-projective-dimension implication and
continues to bounded GSZ.

## Why a cheaper monomial screen is not yet justified

`P1,P2` have identical leading tips, nontips, and overlap graph, as do
`P3,P4`, but the paired rows have different reduced Saorín and shallow
recurrence outcomes. Thus leading-tip, Anick-chain, or overlap data alone
does not determine the required cancellation in the original filtered
algebra. Infinite global dimension of the associated monomial algebra cannot
be transferred without an additional theorem.

The self-opposite row `P5` gives a second obstruction. Its minimal matrices
contain a suggestive block, but the recurrent copy of `Omega(S0)` is not the
literal image of that block; QPA must solve an actual splitting problem.
Consequently a support-only presentation test is presently unsafe.

## Runner integration and benchmark

The runner now applies the shallow right-module QPA screen after the
completely reduced Gröbner grading/Saorín test and before bounded GSZ. Its
certificate records the fixed bounds, both dimension vectors, the syzygy
trace, the direct-summand decision, a fresh replay flag, and QPA provenance.
Cache validation checks the structural consistency of that serialized record;
the relation-to-summand assertion itself is trusted generation-time QPA
evidence, as with the other QPA certificates.

On the completed `D20/P17` achievement fixture, the same five QPA entries now
partition as two Saorín closures and three recurrence closures. Relative to
the immediately preceding implementation:

| Measurement | Pre-recurrence | With recurrence |
|---|---:|---:|
| External wall | `60.87 s` | `23.52 s` |
| Internal pipeline | `49.65 s` | `15.10 s` |
| QPA wall | `37.80 s` | `3.17 s` |
| QPA worker sum | `36.34 s` | `1.13 s` |
| Bounded-GSZ rows | `3` | `0` |

Because that fixture no longer exercises bounded GSZ, it is now an
achievement/regression record rather than the current Presentation/QPA
frontier.

The initial replacement fixture used 19 historical serialized presentations
in homogeneous orbit `589` of binary `D20/P20`. Eight closed by the new
recurrence and eleven reached bounded GSZ. With five spawned workers, the
exact one-run comparison on that raw cover was:

| Measurement | Pre-syzygy | Optimized |
|---|---:|---:|
| External wall | `38.19 s` | `36.73 s` |
| Internal benchmark | `28.85 s` | `25.64 s` |
| QPA wall | `25.90 s` | `22.76 s` |
| QPA worker sum | `82.70 s` | `61.70 s` |
| Bounded-GSZ rows | `19` | `11` |

Thus the screen reduces summed QPA worker time by `25.4%`, QPA wall time by
`12.1%`, and internal time by `11.1%` on the successor fixture. These are
machine-specific one-run measurements, not scaling claims.

Correction, 2026-07-27: this 19-row cover precedes exact filtered-action
quotienting and is not the production workload. The corrected orbit-`589`
fixture has 20 filtered-action components, 10 pre-QPA closures, and 10 QPA
entries; adaptive depth four closes all 10 QPA entries. Orbit `589` is now an
achievement fixture, and the current benchmark is `D23/P25` orbit `1183`.
See
[`2026-07-27-024542-adaptive-depth-four-and-benchmark-correction.md`](2026-07-27-024542-adaptive-depth-four-and-benchmark-correction.md).

## Canonical implications

- Add the general recurrence theorem as Claim 45.
- Insert the shallow QPA recurrence stage before bounded GSZ in the autonomous
  rank-two runner.
- Preserve `D20/P17` as a completed achievement. The initially selected raw
  `D20/P20` orbit-`589` benchmark was later corrected and superseded as
  described above.
- Do not adopt a leading-tip or overlap-only recurrence screen without a new
  transfer theorem.
