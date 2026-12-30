# Dimension-19 direct-`(3,2)` first reduction

Date: 2026-07-24T04:08:22+09:00
Agent: codex, with exact computations by `gf2_dim18_recon`,
`dim19_3x1_theory`, and `dim19_p9p11_second_audit`, and independent theory
and P3-module audits by `direct32_theory_audit`
Status: proved/agent arbitrary-field reductions and
verified-computationally exact `GF(2)` closures

## Outcome

Let `A` be a split basic algebra with repository Cartan matrix

```text
[[4,3],[7,5]]
```

and three arrows `0->1` and two arrows `1->0`. The nine necessary
radical-layer profiles are denoted `P1,...,P9` in increasing lexicographic
order.

The first finite-field-first pass gives the following exact checkpoint.

- `P4` is impossible over every field.
- `P3`, `P5`, `P6`, `P7`, and `P8` are impossible over `GF(2)`.
- In `P2`, the branch with distinct forced `U`-lines is impossible over
  `GF(2)`; the aligned branch remains.
- Over every field, the nonpure cubic branches of `P5` are impossible, while
  every residual `P6` cubic is a repeated pure tensor. A compressed exact
  `GF(2)` screen of those pure families reduces to `150` QPA records, all
  closed by reverified syzygy-summand cycles.
- `P1`, aligned `P2`, and `P9` remain open over `GF(2)`.

Thus the dimension-19 arbitrary-field frontier drops from `31` to `30`
profiles, and the binary frontier drops from `30` to `24`.

## The nine profiles and exact binary flag counts

Writing successive nonzero radical layers as ordered pairs gives:

| Profile | Radical layers | Homogeneous `GF(2)` flags |
|---|---|---:|
| P1 | `(3,2)|(2,2)|(2,1)|(1,2)|(2,0)` | 1,953 |
| P2 | `(3,2)|(2,2)|(3,1)|(1,2)|(1,0)` | 2,835 |
| P3 | `(3,2)|(2,2)|(4,1)|(1,2)` | 567 |
| P4 | `(3,2)|(2,3)|(2,1)|(1,1)|(2,0)` | 0 |
| P5 | `(3,2)|(2,3)|(3,1)|(1,1)|(1,0)` | 165,921 |
| P6 | `(3,2)|(2,3)|(4,1)|(1,1)` | 77,679 |
| P7 | `(3,2)|(2,4)|(4,1)|(1,0)` | 259,455 |
| P8 | `(3,2)|(3,2)|(4,1)|(0,2)` | 4,851 |
| P9 | `(3,2)|(3,3)|(4,1)|(0,1)` | 18,032,931 |

The count program uses quotient-dual radical-layer flags and stabilizer
chains under `GL(3,2) x GL(2,2)`. The large P9 count was not followed by a
raw orbit batch; the modified strategy first seeks factor normal forms.

## Characteristic-free compression

Put

```text
U=(k^3)*, V=(k^2)*.
```

For P4, let its one-dimensional cubic and quartic quotient-dual spaces be

```text
Q=kq,
W0=k(a tensor q),
W1=k(q tensor l).
```

The quintic space must satisfy

```text
Z0 <= (W0 tensor U) intersect (U tensor W1)
   = k(a tensor q tensor l),
```

whose right side is one-dimensional. P4 requires `dim Z0=2`, a
characteristic-free contradiction.

For P5/P6, write the two contraction ranks of `q` as
`(lambda_q,rho_q)`. The exact contraction trichotomy has ranks `(2,2)`,
`(1,2)`, or `(1,1)`.

- P6 has universal cubic capacity three in the `(2,2)` and `(1,2)`
  branches, but requires a four-plane. In the pure `(1,1)` branch, distinct
  exterior `V`-lines also have capacity at most three. Hence every residual
  P6 tensor is

  ```text
  q=b tensor u tensor b.
  ```

- In P5, the `(2,2)` branch has a right simple splitting from its second
  syzygy after tail gauge. The `(1,2)` branch has the same split on one
  incidence; on the other incidence, the quintic overlap equation forces
  the sole obstructing tail coefficient to vanish and gives the
  opposite-side split. Hence every residual P5 tensor is

  ```text
  q=b0 tensor u tensor b1.
  ```

The remaining pure-P5 minimal-cubic extensions form an affine extension
space modulo the natural triangular arrow-lift gauge. No unsupported claim
that this is a canonically linear quotient is used.

For P7, the exact tail quotient is

```text
(U tensor V)/(E + U tensor V_R(q) + ka tensor V).
```

It vanishes whenever `q` is nonpure. Thus every nonpure P7 algebra is
filtered-isomorphic to a path-length graded algebra over an arbitrary field.
For a pure tensor `q=b tensor u tensor c`, the residual has at most one
invariant relation

```text
x y = scalar * a b u c,   a(x)=0, c(y)=0.
```

The arbitrary-field pure branch remains open.

These arguments were independently audited. The syzygy statements above
use right modules; equivalently one may translate them by passing to the
opposite algebra.

## Exact `GF(2)` reductions

### P2 distinct-line branch

There are six normalized incidences and `256` tail-gauge cosets per
incidence. Of the resulting `1,536` cosets, `888` have an exact same-simple
quadratic top-socle summand in some arrow section and the other `648` admit
a strictly positive integral arrow grading. No residual remains. Because the
screen includes every projected tail assignment, including assignments later
discarded by overlaps, it covers a superset of the actual algebras.

### P3 closure

The `567` homogeneous flags form four graded orbits. Their `16,384` projected
tails form `1,280` cubic-arrow-gauge cosets. Positive weights remove `1,228`
cosets and recursive Saorin guards remove eight.

The remaining six filtered classes have canonical tails

```text
43, 47, 119, 123, 127, 158.
```

Tail `158`, of weight four gauge cosets, has a previously reverified
same-simple recurrence. For each of the other five classes, define right
modules of dimension `(1,1)` by making `a,b,c` act as zero and

```text
M_y:       x=0, y=1,
M_x+y:     x=1, y=1.
```

QPA verifies in every class that both modules are indecomposable and
nonprojective and that

```text
M_x+y | Omega^2(M_y),
M_y   | Omega^2(M_x+y).
```

The two projective-dimension inequalities contradict simultaneous finiteness.
This closes the final `40` gauge cosets, or `320` raw tails, and hence all of
P3 over `GF(2)`.

### P7 closure

The pure-tensor normalization has four ordered outer-line incidence types.
It represents `249,039` homogeneous flags and `976,500` tail-gauge classes
by `2,283` residual-stabilizer orbits. Exact coverage is:

| Route | Stabilizer orbits | Expanded gauge classes |
|---|---:|---:|
| Same-simple top-socle test | 969 | 349,776 |
| Zero-tail path grading | 15 | 9,450 |
| Positive weight with nonzero tail | 1,271 | 595,224 |
| QPA residual | 28 | 22,050 |

Every one of the final `28` QPA presentations is admissible, has dimension
`19`, Loewy length `5`, and repository Cartan matrix `[[4,3],[7,5]]`.
Each has a reverified syzygy-summand cycle accessible from a simple. The
other `10,416` homogeneous flags have nonpure `q` and zero tail quotient.
Thus all `986,916` filtered gauge classes are excluded and P7 is closed over
`GF(2)`.

### P8 closure

The `4,851` homogeneous flags form `25` graded orbits. The `6,400` raw tails
give `800` cubic-arrow-gauge cosets and `386` filtered-isomorphism classes.
Positive weights remove `365` classes, recursive guards remove eight, and a
tail-valid opposite-side split removes two. For the final eleven valid QPA
presentations:

```text
four have S0 | Omega^3(S0),
seven have Omega(S0) | Omega^3(S0).
```

One representative of each recurrence type was repeated independently.
The weighted coverage closes all `386` classes, `800` gauge cosets, and
`6,400` tails.

### P5/P6 closure

The characteristic-free reduction leaves three binary fixed-tensor slices:
P5 with distinct exterior lines, P5 with a repeated exterior line, and P6
with a repeated exterior line. Their exact homogeneous-orbit and tail-gauge
counts are:

| Slice | Homogeneous orbits | Tail-gauge records | QPA cycle records |
|---|---:|---:|---:|
| P5 distinct | 30 | 111 | 2 |
| P5 repeated | 408 | 1,246 | 5 |
| P6 repeated | 228 | 6,352 | 143 |
| **Total** | **666** | **7,709** | **150** |

The screens use path and positive gradings, exact quadratic self-summands,
and Saorin guards computed from QPA's completely reduced supports. All
`1,404` QPA presentations in the prefilter residual have dimension `19`.
The final `150` representatives were then rebuilt and structurally rechecked.
Every one has a direct-side syzygy-summand cycle accessible from a simple,
and every access and cycle edge was recomputed as a direct-summand
inclusion. The cycle-length distribution is

```text
length 1: 1, length 2: 143, length 3: 2, length 4: 1, length 5: 3.
```

These are parameter records based on one homogeneous-orbit representative
times one tail-gauge class; the remaining homogeneous stabilizers were not
quotiented. This redundancy does not affect exhaustive coverage. Hence both
P5 and P6 are closed over `GF(2)`.

## Caller-interface audit

The maintained factor-space helpers accept an enumerated subspace, not only
a basis. The P2, P5/P6, and P7 callers now pass `gf2_span(basis)`. All
affected exact screens were rerun. The exclusive P2 and P5/P6 partitions
were unchanged; nonexclusive P5/P6 summand-hit counts changed and are
recorded only in the corrected artifacts. P3 and P8 do not call these
helpers. The older dimension-16 G43 computation already supplied enumerated
spans and was unaffected.

## Reproduction

The principal verification commands are:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-recon-gf2.py

uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-p2-distinct-gf2.py

uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-gf2-summaries.py

uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-dimension19-direct-3x2-p3-module-cycle-python-qpa.py \
  --all-five-cycle --summary-only

uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-p7-gf2.py

uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-p5-p6-compressed-gf2.py

uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-p5-p6-cycles-gf2.py
```

QPA computations use the Python binding, `qpa-rust 0.1.0`, `GF(2)`, right
modules, and left-to-right path multiplication. The session preflight passed.

## Canonical implications

- Close P4 over every field and P3, P5, P6, P7, and P8 over `GF(2)`.
- Set the dimension-19 frontier to `30` profiles over arbitrary fields and
  `24` profiles over `GF(2)`.
- In direct `(3,2)`, continue over `GF(2)` only with P1, aligned P2, and P9.
- For arbitrary-field work, retain only the pure P5 family, repeated-pure P6
  family, and pure one-tail P7 family described above.
