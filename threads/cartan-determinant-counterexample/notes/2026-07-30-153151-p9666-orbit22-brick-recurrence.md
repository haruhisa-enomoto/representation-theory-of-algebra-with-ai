# P9666 orbit 22 brick recurrence

Date: 2026-07-30T15:31:51+09:00

Agent: codex

Status: verified-computationally over `GF(2)`.

## Exact family

This is homogeneous census orbit 22 of
`D36-S042-(2,4)-P9666`, with Cartan matrix `((8,9),(9,10))`, arrows `(2,4)`,
and radical layers

```text
((2,4),(3,4),(3,2),(2,2),(2,2),(2,2),(2,1),(0,1)).
```

Its exact fingerprint has 46 same-parity tail coordinates. Degree-four
through degree-nine flatness gives a 23-parameter Boolean chart of
dimension-36 quotients, so there are exactly `2^23` flat completions among
the `2^46` raw tail assignments.

## The fixed brick

Use right modules and left-to-right path multiplication. Let `M_22` have
dimension vector `(2,2)` and arrow matrices

```text
x0=((0,0),(1,0)), x1=((0,1),(0,0)),
y0=((0,0),(0,1)), y1=y2=y3=0.
```

The row `(1,1)` at vertex zero generates `M_22`. Exact symbolic
projective-cover checks on the whole chart give

```text
dim P(M_22)=(8,9),  dim Omega(M_22)=(6,7).
```

The radicals of the two vertex spaces of `Omega(M_22)` have uniform unit
ranks five and six. Standard kernel coordinates one and two give one
uniform top generator at each vertex. Their projective cover has

```text
dim P(Omega(M_22))=(17,19),
dim Omega^2(M_22)=(11,12).
```

Both covers are uniformly surjective module maps with kernel inside the
source radical, so these are the actual first and second syzygies.

## Constant splitting atlas

The ordinary symbolic Hom solver stops because the dimensions and bases of
the two Hom spaces vary on the Boolean chart. Coordinate specialization
would require an unnecessarily large partition. Instead the verifier uses
constant splitting maps.

Only the 18 chart variables

```text
1,2,4,5,6,7,8,11,12,14,15,16,17,18,19,20,21,22
```

occur in the arrow matrices of `Omega^2(M_22)`. At the first uncovered
active assignment, the verifier computes the two Hom spaces, enumerates
their constant linear combinations with composition equal to
`id(M_22)`, and chooses the pair covering the largest still-uncovered
Boolean region. For a proposed injection and retraction, every module-map
identity is evaluated simultaneously on all active assignments as a
Python-integer truth table.

The deterministic construction terminates after 288 constant pairs. Their
new-coverage masks are disjoint by construction and contain all `2^18`
active assignments. Five unused chart parameters multiply this by `2^5`,
so all `2^23` flat tails are covered. Every covered fiber has maps

```text
M_22 -> Omega^2(M_22) -> M_22
```

whose composite is the identity. Therefore

```text
M_22 | Omega^2(M_22)
```

on every flat completion, proving infinite global dimension throughout
orbit 22.

## Verification

Run:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit22-brick-recurrence/verify.py
```

The completed CPython 3.12.11 / `qpa-rust` 0.1.0 run took `163.470`
seconds. Its ignored certificate is

```text
data/cartan-determinant-counterexample/
p9666-orbit22-brick-recurrence/certificate.json
```

The 872 KiB certificate records all 288 constant map pairs. Two
source-faithful QPA fibers independently reproduce

```text
dim A=36, dim M_22=(2,2), End(M_22)=GF(2),
dim P(M_22)=(8,9),
dim Omega(M_22)=(6,7),
dim Omega^2(M_22)=(11,12),
```

with Hom dimension/pairing-rank triples `(5,4,1)` and `(4,4,2)`.

The tracked manifest is
[`p9666-orbit22-brick-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbit22-brick-recurrence.md).

## Canonical implications

- Claim 56 expands from 21 to 22 exact P9666 recurrence-closed homogeneous
  orbits; 53 remain outside the certificates.
- The canonical pre-tail registry closes orbit 22 before constructing ideal
  templates or enumerating its `2^46` raw tail cube.
- A varying Hom basis need not force a coordinate atlas: a compact atlas of
  constant split pairs can certify a uniform direct-summand recurrence by
  exact Boolean truth-table coverage.
