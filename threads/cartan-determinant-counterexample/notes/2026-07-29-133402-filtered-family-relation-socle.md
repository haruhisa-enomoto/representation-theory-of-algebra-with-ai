# Filtered-family relation-socle closure

Date: 2026-07-29T13:34:02+09:00

Agent: codex

Status: superseded by the corrected family criterion; the corrected
`GF(2)` P17835 certificate remains verified computationally

> Correction (2026-07-29): the polynomial flatness chart must be supplemented
> by an exact `RI+IR` rank and nonzero-quotient-coordinate gate. P17835 still
> closes under that corrected certificate, but the old proof and `3.7`-second
> timing are withdrawn. The first P9666 orbit supplies an explicit flat tail
> on which both former witnesses become decomposable. See
> [`2026-07-29-172959-filtered-minimality-correction.md`](2026-07-29-172959-filtered-minimality-correction.md).

## Outcome

A polynomial unit-pivot chart can prove that every flat member of a filtered
tail family has a defining-relation simple summand before enumerating the
tail cube. The maintained binary runner now implements a completion-safe
fixed-relation instance. On the first production bottleneck,

```text
D36-S041-(2,3)-P17835,
```

it closes all `2^31` raw tails symbolically. A focused end-to-end
reconstruction takes about `3.7` seconds and performs no tail census,
equal-ideal classification, filtered action, or QPA computation. The former
recorded presentation run took `178.588` seconds, of which `173.181` seconds
lay in stages now bypassed.

## Polynomial unit-pivot theorem

Let `R=k[x_1,...,x_n]` parameterize same-parity filtered relation tails.
Order a truncated path space `P` by degree, and let `M(x)` be the complete
ideal-row matrix. Assume every row has a fixed homogeneous leading part,
every parameter-dependent term has strictly higher path degree, and the
leading rows span a homogeneous ideal `I_0` of rank `rho`.

Constant row combinations select `rho` chart rows whose pivot block is

```text
I+U(x),
```

with `U` strictly upper triangular in degree blocks. It has the polynomial
inverse `I-U+U^2-...`. Polynomial row operations therefore give

```text
[ I  A(x) ]
[ 0  S(x) ].                                         (1)
```

At every specialization,

```text
rank M(a)=rho+rank S(a),                              (2)
```

and the entries of `S` generate the exact `(rho+1)`-minor ideal of `M`.
Indeed, each residual entry is the minor obtained by adjoining it to the
identity pivot block, while every larger minor of (1) contains a residual
entry.

For the maintained filtered lifts, terminal rank equality also forces every
prescribed prefix rank set-theoretically. The specialized initial ideal
contains `I_0`, so every actual associated-graded quotient dimension is at
most the prescribed one. Equality of their total sums forces equality in
every degree.

## Fixed defining-relation criterion

Let `r` be a minimal homogeneous relation with no tail coordinate, and fix
one module side. Deconcatenating `r` and multiplying by compatible arrows
gives finitely many path columns `w_c`. Reduce them in the chart (1). If
every nonzero coordinate polynomial occurring in every reduced `w_c` is an
entry of `S`, then every flat specialization kills every channel. The
relation remains nonzero in `I/(RI+IR)`, so Claim 41 splits the corresponding
simple from a second syzygy.

For a nonsemisimple finite-global-dimension algebra with two simples, Claim
43 forbids such a summand. Hence the full raw family satisfies

```text
nonflat (profile mismatch) or infinite global dimension.               (3)
```

Matching residual polynomials directly is only a sufficient test. A miss,
unsupported chart, or exceeded symbolic budget falls through to the exact
tail census and removes no coverage.

More generally, for a relation block let `Phi_b` be its polynomial
annihilation-column map on the flat coordinate ring and let `D_b` be its
full-column-rank minor ideal. The block is deficient exactly on `V(D_b)`.
One block covers the flat locus if `D_b` lies in `radical(I_flat)`; several
blocks cover it if their product does. In greater rank, use products over
same-side directed cycles rather than an individual block. Over the binary
Boolean coordinate ring every ideal is radical, so ordinary containment is
the exact finite-field condition.

## Exact P17835 certificate

For the first homogeneous orbit of P17835, the terminal family has:

```text
tail coordinates                         31
raw tail assignments                   2^31
complete affine ideal rows             13,989
homogeneous ideal rank                  4,369
quotient path coordinates                  29
distinct flatness residuals                 28
```

The degree-six start-zero relation

```text
23384026197294446691258957323460528314494920687616
```

has no tail. On the left in endpoint block `(0,0)`, eight of its nine
annihilation channels reduce to zero. The sole nonzero residual is `x_30`,
which is itself one of the terminal flatness residual entries. Thus every
terminal-flat specialization has the forbidden simple summand, proving (3)
for all `2^31` raw tails.

An independent stronger Boolean incidence calculation found the same
relation to be annihilated on every raw specialization, not only the flat
locus. After fixed-span reduction it used `31` tail variables, `125` dual
variables, `146` affine rows, and one residual channel; Z3 `5.0.0` returned
`unsat`. The maintained certificate uses the smaller direct flatness
identity and needs no solver.

The regression fixture reconstructs the exact homogeneous signature,
certificate, compact cover, and raw-tail count. Focused verification passed
the new test together with the compact-cover schema, audit, reverify, and
filtered-presentation suites (`70` tests).

The next live bottleneck, `D36-S042-(2,4)-P9666`, has `52` tail coordinates,
`51,105` ideal-row templates, homogeneous ideal rank `12,836`, and two
tail-independent relations. On its first of `75` homogeneous orbits, the
same exact screen closes all `2^52` raw tails in `25.509` seconds: its
degree-eight start-zero relation has `16` left annihilation channels, all
reducing identically to zero. The narrow diagnostic took `109.998` seconds
including homogeneous reconstruction and relation/template preparation.
This directly replaces the raw census at which the live process was
operationally killed. The maintained completion-safe row/rank budgets are
therefore `60,000` and `15,000`; the other polynomial budgets were unchanged
and were not reached.

## Maintained implementation

- `lib/cartan_rank_two/filtered_family.py` builds the sparse Boolean chart
  and fixed-relation certificate.
- `lib/cartan_campaign/presentations.py` runs it after universal `HH_0` and
  before gauge testing or tail enumeration.
- `lib/cartan_campaign/compact_cover.py` reconstructs and audits the
  certificate rather than trusting stored closure counts.

The size and polynomial-operation limits are optimization budgets, not
search caps: every budget miss continues to exact work.

## Canonical implications

- Extend Claim 41 with the exact filtered-family/Fitting version of the
  relation-socle criterion.
- Record P17835 as a binary full-family closure and add the pre-tail screen
  to the present-facing hunter pipeline.
